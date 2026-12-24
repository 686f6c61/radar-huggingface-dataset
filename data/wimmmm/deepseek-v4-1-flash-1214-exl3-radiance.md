# wimmmm/deepseek-v4.1-flash-1214-exl3-radiance

## Resumen

DeepSeek-V4.1-Flash-1214 EXL3 Radiance es una conversión cuantizada y empaquetada del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (un MoE de texto de DeepSeek) realizada por el usuario wimmmm para el runtime Radiance sobre GPUs AMD RDNA4 (`gfx1201`). El modelo se distribuye como un único fichero `.rad` de 325.755.591.168 bytes (303,38 GiB) y no requiere unión ni conversión posterior. Es una variante híbrida: no es un checkpoint ExLlamaV3 autónomo, sino un `.rad` que importa los planos empaquetados de expertos enrutados de la cuantización de 3,07 bpw de cglab-org sin recuantizarlos, y toma el resto de los tensores de la release oficial FP8/MXFP4 del modelo base.

La relevancia de esta ficha es operativa: permite ejecutar un MoE de gran escala con ventana de contexto configurada de 1.048.576 tokens y KV cache en FP8 sobre cuatro GPUs RDNA4 de 32 GiB (Radeon AI PRO R9700), con un consumo medido de 30,84 GiB de VRAM por tarjeta. El autor no publica precisión de recuperación a contexto largo: el límite de 1.048.576 tokens es una configuración, no una longitud verificada.

Es una cuantización experimental orientada a infraestructura AMD/ROCm concreta, no un lanzamiento oficial de DeepSeek: cualquier evaluación de calidad debe partir del modelo base, no de este artefacto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts); capa enrutada con gate/up y down, expertos compartidos, atención y bloque denominado Engram; patched DeepSeek architecture en Radiance |
| Parámetros totales | No disponible (el repositorio ocupa 325,8 GB / 303,38 GiB en disco) |
| Parámetros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens configurado (`max-model-len`); no verificado como longitud de recuperación |
| Tipos de cuantización | Híbrida: expertos enrutados gate/up EXL3 3-bit `mul1` (40 capas); down EXL3 4-bit en capas 0 y 18-22 y 3-bit en las otras 34; atención y expertos compartidos en Q6_K, Q5_K, Q8_0 y tensores en punto flotante; embeddings y head Q6_K; Engram IQ4_NL; KV cache FP8 en la configuración del autor |
| Idiomas soportados | No disponible (la model card no declara idiomas; el modelo base se referencia sin detalle en la información disponible) |
| Licencia | MIT |
| Formato de pesos | `.rad` (Radiance), fichero único `deepseek41-1214-exl3.rad`; no es un checkpoint ExLlamaV3 independiente |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek. Esta conversión preserva la estructura de capas del modelo base y aplica cuantizaciones distintas a cada familia de tensores. Los expertos enrutados de gate/up usan EXL3 de 3 bits con multiplicador 1 en las 40 capas; los expertos enrutados de down usan EXL3 de 4 bits solo en las capas 0 y 18 a 22 (indexación desde cero) y de 3 bits en las 34 restantes. La atención y los expertos compartidos mezclan Q6_K, Q5_K y Q8_0 con algunos tensores en punto flotante; los embeddings de tokens y la head de salida van en Q6_K, y el bloque Engram en IQ4_NL con tablas hash derivadas del tokenizador y la configuración de la release 1214. La visión y el bloque DSpark se omiten, por lo que no hay decodificación especulativa.

Los expertos enrutados no se recuantizan aquí: Radiance importa los planos ya empaquetados de la cuantización de 3,07 bpw publicada por cglab-org, reorganizándolos. El resto de los tensores procede de la release oficial FP8/MXFP4 del modelo base, aplicando las reglas de tronco de la conversión IQ2_XXS del autor. El autor advierte explícitamente de que la etiqueta 3,07 bpw no representa la tasa de bits del fichero completo. No se publica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otra fase de alineamiento, porque el artefacto es una cuantización y no un entrenamiento nuevo.

## Capacidades

- Generación de texto en inglés y multilingüe no detallado en la model card; pipeline declarado `text-generation`.
- Modo de razonamiento activado por defecto en el template de chat proporcionado (`chat-template-ds41-1214.jinja`) para conversaciones de texto, con campos separados de razonamiento y respuesta en la API de chat.
- Aritmética básica y preguntas de conocimiento: en las pruebas de humo del autor, suma (17 + 25 = 42), aritmética modular, una pregunta de velocidad de trenes y una pregunta de capitales devolvieron la respuesta esperada con razonamiento no vacío.
- Sin soporte de tool calling: la model card indica explícitamente que las llamadas a herramientas no están soportadas.
- Sin capacidades de visión (se omiten los módulos de visión).
- Sin decodificación especulativa (`num-speculative-tokens: 0`, `spec-ngram: 0`, DSpark omitido).
- Ventana de contexto configurable hasta 1.048.576 tokens con KV cache en FP8, con capacidad de caché de prefijos (4.096 MiB en la configuración de ejemplo).
- Concurrencia limitada en la configuración de referencia: `max-num-seqs: 4` y `max-num-batched-tokens: 4096`.

## Casos de uso

- Servicio de chat con razonamiento explícito sobre contexto largo: el modelo separa razonamiento y respuesta en la API, y admite ventana configurable de hasta 1.048.576 tokens con KV en FP8, lo que encaja en análisis de documentos extensos siempre que se verifique empíricamente la longitud de recuperación antes de producción.
- Despliegue en infraestructura AMD RDNA4: es uno de los pocos artefactos que documenta un procedimiento completo con Podman, ROCm 10.1, TP4 y placement `expert_tiered`, lo que permite evaluar MoE de gran escala en hardware AMD sin CUDA.
- Evaluación de cuantizaciones EXL3 sobre MoE: al combinar EXL3 3/4 bits con Q6_K, Q5_K, Q8_0 e IQ4_NL en un mismo checkpoint, sirve para medir el impacto de cada esquema en bloques concretos (expertos enrutados frente a atención) sobre el modelo base.
- Inferencia con descarga por niveles: la configuración `expert_tiered` con `host-pool-mib: 200000`, `weights-disk-tier: true` y `ngram-placement: disk` permite servir el modelo con 251 GiB de RAM y un tier de disco, lo que resulta útil en nodos con VRAM insuficiente para el checkpoint completo.
- Pruebas de regresión de runtime: el smoke test del autor (4 de 4 pruebas con `/v1/chat/completions`) puede replicarse como comprobación funcional al actualizar Radiance, ROCm o el driver, sin consumir un presupuesto de evaluación de calidad.
- Banco de pruebas de throughput bajo concurrencia limitada: con `max-num-seqs: 4`, la configuración publicada ofrece mediciones reproducibles de tokens por segundo agregados y por stream que sirven como referencia al dimensionar despliegues pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor realiza únicamente una comprobación funcional, no una evaluación de precisión: 4 de 4 pruebas de humo superadas, sin repeticiones detectadas, sin tokens desconocidos y sin etiquetas think filtradas.

Mediciones de rendimiento publicadas para la configuración de referencia (4 × Radeon AI PRO R9700 de 32 GiB, 251 GiB de RAM, 96 núcleos, TP4, KV FP8, cuatro secuencias activas, razonamiento activado, generación greedy con 128 tokens de salida por petición sobre un prompt corto de explicación, 2026-12-18):

| Peticiones concurrentes | Tokens/s agregados | Tokens/s por stream |
|---:|---:|---:|
| 1 | 28,2 | 28,2 |
| 4 | 103,4 | 25,9 |
| 8 | 178,7 | 22,3 |

Datos adicionales: tiempo de carga de 187,1 s y VRAM de 30,84 GiB por tarjeta. Las tasas incluyen la sobrecarga de petición y los tokens de razonamiento; las ocho peticiones concurrentes incluyen tiempo de cola.

## Requisitos de hardware

- VRAM: 30,84 GiB por tarjeta medidos en la configuración TP4 de referencia sobre cuatro GPU de 32 GiB, es decir, unos 123,4 GiB de VRAM en total.
- Almacenamiento: 303,38 GiB para el fichero `.rad`, más el tier de disco y las cachés; el autor indica al menos 304 GiB libres en un directorio vacío.
- Memoria de host: 251 GiB de RAM en la máquina de referencia; el YAML usa `host-pool-mib: 200000` y exige ampliar el límite de memoria bloqueada de Podman.
- GPU recomendadas: 4 × Radeon AI PRO R9700 (32 GiB, `gfx1201`, RDNA4) con ROCm 10.1, que es la única configuración validada. No hay datos disponibles para A100, H100, RTX 4090 u otras GPU NVIDIA, y el runtime Empaquetado está construido específicamente para `gfx1201`.
- ¿Cabe en GPU consumer? No disponible en la información proporcionada; el checkpoint completo mide 303,38 GiB y el despliegue documentado depende de descarga de pesos a disco y pool de host, por lo que no hay evidencia de que quepa en una GPU de consumo individual.
- Opciones de despliegue: imagen `quay.io/wvdschel/radiance:2.10.1-ds41-exl3-ff0d5d65` ejecutada con Podman, con `--device /dev/kfd --device /dev/dri`, seccomp unconfined, `memlock=-1` y `/dev/kfd`. La versión estándar Radiance 2.10.1 carece de la ruta de expertos EXL3 necesaria. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 28,2 tokens/s con una petición, 103,4 tokens/s agregados con cuatro y 178,7 tokens/s agregados con ocho (22,3 tokens/s por stream).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wimmmm/deepseek-v4.1-flash-1214-exl3-radiance | No disponible (303,38 GiB en disco) | 1.048.576 configurado, no verificado | 28,2 tok/s (1 stream) y 178,7 tok/s agregados (8 streams) en 4 × R9700 | MIT | Fichero único `.rad`, runtime Radiance con parche para RDNA4 |
| cglab-org/DeepSeek-V4.1-Flash-1214-EXL3-3.07bpw | No disponible | No disponible | No disponible | No disponible | Cuantización EXL3 de expertos enrutados usada como origen de este artefacto |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible en la información disponible | No disponible en la información disponible | Release oficial FP8/MXFP4 en Hugging Face |

No hay en la información disponible resultados de calidad que permitan comparar el rendimiento del modelo frente a su versión de mayor precisión ni frente a otros MoE de la misma categoría.

## Limitaciones y advertencias

- No es un checkpoint oficial de DeepSeek, sino una cuantización comunitaria; la calidad difiere de la release FP8/MXFP4 y requiere validación propia.
- La tasa de bits del fichero completo no es 3,07 bpw: los expertos enrutados vienen de esa cuantización, pero atención, expertos compartidos, embeddings, head y Engram usan otros esquemas.
- Sin tool calling ni function calling; no es apto para flujos de agentes que dependan de herramientas.
- Sin visión y sin DSpark, por lo que no hay soporte multimodal ni decodificación especulativa.
- La ventana de 1.048.576 tokens es una configuración del servidor y no una longitud de recuperación verificada; el autor lo advierte explícitamente.
- `/v1/models` reporta `reasoning: false` en esta build pese a que la API de chat devuelve campos separados de razonamiento y respuesta; puede confundir a clientes que consulten esa ruta.
- Requiere una build parcheada de Radiance: la versión estándar 2.10.1 no cubre la ruta EXL3 de expertos. El procedimiento de ejemplo usa `--privileged` y `seccomp=unconfined`, y no aplica autenticación (enlace a loopback), por lo que no debe exponerse fuera de un entorno controlado.
- Los tamaños de lote y concurrencia son reducidos (`max-num-seqs: 4`), lo que limita el throughput agregado en cargas concurrentes intensas.
- Riesgo de alucinación no evaluado: solo se realizaron pruebas de humo funcionales de cuatro preguntas.
- Sesgos conocidos, comportamiento multilingüe y posibles restricciones adicionales de uso comercial no están documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wimmmm/deepseek-v4.1-flash-1214-exl3-radiance
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización origen de expertos (cglab-org, 3.07 bpw): https://huggingface.co/cglab-org/DeepSeek-V4.1-Flash-1214-EXL3-3.07bpw
- Imagen de contenedor Radiance: https://quay.io/repository/wvdschel/radiance?tab=tags
- Código fuente de Radiance (fixnum/radiance, rama main): https://codeberg.org/fixnum/radiance/src/branch/main
- Commit del build: https://codeberg.org/fixnum/radiance/commit/ff0d5d6559072735c21480d197aae28592245908

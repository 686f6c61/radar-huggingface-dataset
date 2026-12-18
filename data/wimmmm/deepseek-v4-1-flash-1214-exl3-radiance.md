# wimmmm/deepseek-v4.1-flash-1214-exl3-radiance

## Resumen

`wimmmm/deepseek-v4.1-flash-1214-exl3-radiance` es una conversión cuantizada del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario wimmmm, orientada específicamente a GPU AMD RDNA4 (gfx1201) mediante el runtime Radiance. No se trata de un checkpoint ExLlamaV3 autónomo, sino de un archivo híbrido `.rad` que combina planos EXL3 para los expertos enrutados con cuantizaciones k-quants e IQ para el resto de componentes.

El modelo base es un MoE de texto con 40 capas, según se desprende de la descripción de la cuantización (los expertos enrutados abarcan "all 40 layers"). Esta conversión omite visión y DSpark, y no incluye decodificación especulativa. La relevancia actual reside en que permite ejecutar un modelo MoE de gran tamaño en hardware AMD de consumo/profesional (Radeon AI PRO R9700) usando ROCm, algo poco habitual en el ecosistema, aunque con requisitos de infraestructura muy exigentes (cuatro GPU, 304 GiB de disco, 200 GiB de pool en host).

La licencia declarada es MIT y el pipeline es text-generation. El autor reporta pruebas funcionales correctas (4/4) y métricas de rendimiento medidas en un sistema concreto, pero no publica evaluaciones de precisión ni benchmarks estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer; 40 capas según la descripción de cuantización |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens configurados (no verificado como longitud de recuperación) |
| Tipos de cuantización | Híbrida: EXL3 3-bit/4-bit (expertos enrutados), Q6_K, Q5_K, Q8_0, IQ4_NL, tensores en coma flotante seleccionados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` híbrido (Radiance); no es un checkpoint ExLlamaV3 autónomo |

Detalle de la cuantización por componente:

| Componente | Codificación |
|---|---|
| Routed gate/up | EXL3 3-bit, `mul1`, las 40 capas |
| Routed down | EXL3 4-bit en capas 0 y 18–22 (base 0), 3-bit en las otras 34 |
| Atención y expertos compartidos | Mezcla de Q6_K, Q5_K y Q8_0 con tensores en coma flotante seleccionados |
| Embeddings de token y cabeza de salida | Q6_K |
| Engram | IQ4_NL, con tablas hash derivadas del tokenizador y configuración 1214 |
| Visión y DSpark | Omitidos; sin decodificación especulativa |

## Arquitectura y entrenamiento

El modelo base es un MoE de texto con 40 capas. Esta conversión no reentrena ni reajusta los pesos: los planos EXL3 de los expertos enrutados se reordenaron desde la cuantización de 3,07 bpw de cglab-org sin recuantizarlos, y el resto de componentes proviene de la publicación oficial 1214 en FP8/MXFP4, aplicando las reglas de tronco de la conversión IQ2_XXS del autor. El autor advierte explícitamente de que la etiqueta "3,07 bpw" de la fuente no representa la tasa de bits del archivo completo; en particular, este archivo incluye el Engram cuantizado a IQ4_NL, ausente en el modelo de cglab-org.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se detallan innovaciones técnicas del modelo base más allá de la presencia de un componente denominado Engram (con tablas hash) y de "shared experts", propios de una arquitectura MoE. La conversión elimina visión y DSpark, y desactiva la decodificación especulativa (`num-speculative-tokens: 0`, `spec-ngram: 0`).

## Capacidades

- Generación de texto en modo conversacional vía API compatible con `/v1/chat/completions`.
- Modo de razonamiento (etiquetas think) activado por defecto en conversaciones de texto según la plantilla de chat suministrada; la API devuelve campos separados de razonamiento y respuesta.
- Razonamiento aritmético básico verificado en pruebas funcionales (suma, aritmética modular, cálculo de velocidad de tren, pregunta de capital).
- Capacidad multilingüe: no disponible (no se declaran idiomas).
- Tool calling / function calling: no soportado explícitamente ("Tool calls are not supported").
- Capacidades de visión: no disponibles (componente de visión omitido en esta conversión).
- Decodificación especulativa: no disponible (desactivada).
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente; el modo de razonamiento está presente pero no se detalla su uso agéntico.

## Casos de uso

- Inferencia de un MoE grande sobre hardware AMD RDNA4: el caso principal es desplegar un modelo de gran tamaño en cuatro Radeon AI PRO R9700 (32 GiB cada una) usando ROCm y el runtime Radiance, aprovechando el particionado tensor-parallel TP4 y el tiering de expertos hacia host y disco.
- Razonamiento conversacional con contexto muy largo: la configuración admite hasta 1.048.576 tokens de ventana con caché KV en FP8 y caché de prefijo de 4096 MiB, adecuado para conversaciones o documentos extensos, aunque el propio autor advierte de que esa longitud no está verificada como capacidad real de recuperación.
- Servicio de chat con modo de razonamiento: la plantilla de chat activa el razonamiento por defecto y la API separa razonamiento y respuesta, útil para tareas que requieren trazas de pensamiento (cálculo, explicaciones paso a paso).
- Evaluación de cuantizaciones híbridas EXL3 + k-quants: el archivo sirve como referencia para estudiar el impacto de combinar EXL3 3/4-bit en expertos enrutados con Q6_K/Q5_K/Q8_0 en atención y expertos compartidos, y IQ4_NL en el Engram.
- Despliegue con tiering de memoria: la configuración `placement: expert_tiered` con `host-pool-mib: 200000`, `weights-disk-tier: true` y `ngram-placement: disk` permite servir el modelo cuando la VRAM agregada no basta para todos los pesos, usando RAM del host y disco como niveles adicionales.
- Pruebas de integración y smoke testing de pipelines Radiance: el autor documenta un flujo reproducible con Podman, verificación SHA256 y pruebas de humo (4/4) que puede reutilizarse como plantilla de validación en entornos ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que las pruebas de humo son "una comprobación funcional, no una evaluación de precisión".

Métricas de rendimiento medidas por el autor el 2026-12-18 en 4 × Radeon AI PRO R9700 (32 GiB cada una), 251 GiB de RAM, 96 núcleos de CPU, TP4, KV en FP8, cuatro secuencias activas y razonamiento activado:

| Métrica | Valor |
|---|---|
| Tiempo de carga | 187,1 s |
| VRAM por tarjeta | 30,84 GiB |
| Pruebas de humo | 4/4 superadas |

| Peticiones concurrentes | Tokens/s agregados | Tokens/s por flujo |
|---:|---:|---:|
| 1 | 28,2 | 28,2 |
| 4 | 103,4 | 25,9 |
| 8 | 178,7 | 22,3 |

Generación en streaming greedy, 128 tokens de salida por petición sobre un prompt corto de explicación; las tasas incluyen sobrecarga de petición y tokens de razonamiento; las ocho peticiones incluyen encolado. La tabla de latencia (tokens de prompt, tokens en caché, tiempo hasta el primer token y prefill sin caché) aparece truncada en la información disponible, por lo que no se puede reproducir completa.

## Requisitos de hardware

- VRAM estimada: 30,84 GiB por tarjeta medidos en 4 × Radeon AI PRO R9700 (32 GiB), es decir, aproximadamente 123 GiB de VRAM agregada en TP4.
- GPU recomendadas: Radeon AI PRO R9700 (RDNA4, gfx1201) según las pruebas del autor; el runtime está compilado para `gfx1201` con ROCm 10.1.
- GPU de consumo: no hay datos de ejecución en GPU de consumo; el requisito de cuatro GPU de 32 GiB y 251 GiB de RAM del host indica que no cabe en una GPU de consumo individual.
- Almacenamiento: al menos 304 GiB libres en disco para la descarga, más espacio para cachés y el tier de disco.
- Memoria del host: pool de 200.000 MiB configurado; se requiere `--ulimit memlock=-1` y permisos sobre `/dev/kfd` y `/dev/dri`.
- Opciones de despliegue: runtime Radiance mediante imagen Podman `quay.io/wvdschel/radiance:2.10.1-ds41-exl3-ff0d5d65` (manifest `sha256:e833f629d25bdf0e1ea7356fbc34b44213cd1e9fb495e93ca8d861811ff1fba5`), con arquitectura DeepSeek parcheada y kernels EXL3 incluidos. La versión estándar de Radiance 2.10.1 no soporta esta ruta de expertos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempo de carga de 187,1 s; throughput de 28,2 tokens/s con una petición y 178,7 tokens/s agregados con ocho (ver tabla anterior). El tiempo hasta el primer token no está disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepseek-v4.1-flash-1214-exl3-radiance (esta ficha) | no disponible | 1.048.576 configurados (no verificados) | 28,2 tok/s (1 petición), 178,7 tok/s (8) en 4×R9700 | MIT | Hugging Face, runtime Radiance |
| cglab-org/DeepSeek-V4.1-Flash-1214-EXL3-3.07bpw | no disponible | no disponible | no disponible | no disponible | Hugging Face; fuente de los planos EXL3 de expertos |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base oficial) | no disponible | no disponible | no disponible | no disponible | Hugging Face; pesos FP8/MXFP4 |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría; la comparativa se limita a los tres artefactos relacionados citados en la model card.

## Limitaciones y advertencias

- No es un checkpoint ExLlamaV3 autónomo: es un archivo `.rad` híbrido que requiere el runtime Radiance con la arquitectura DeepSeek parcheada; la versión estándar 2.10.1 no soporta esta ruta de expertos.
- La etiqueta "3,07 bpw" de la fuente no describe la tasa de bits del archivo completo; este archivo incluye el Engram en IQ4_NL, ausente en el modelo de cglab-org.
- Visión y DSpark omitidos; sin decodificación especulativa.
- Tool calling no soportado explícitamente.
- `/v1/models` informa `reasoning: false` pese a que la API devuelve campos separados de razonamiento y respuesta; posible inconsistencia de metadatos.
- La longitud de contexto de 1.048.576 tokens es una configuración, no una longitud de recuperación verificada.
- Las pruebas de humo (4/4) son funcionales y no constituyen una evaluación de precisión; no hay benchmarks publicados.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados: no disponibles.
- Requisitos de infraestructura muy altos: cuatro GPU de 32 GiB, 251 GiB de RAM, 304 GiB de disco, Podman con `--privileged` y permisos de memoria bloqueada; el ejemplo de servidor escucha en loopback sin autenticación.
- La licencia MIT se declara en el repositorio de la conversión; no se detallan las condiciones de la licencia del modelo base en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/wimmmm/deepseek-v4.1-flash-1214-exl3-radiance
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización fuente de los expertos EXL3: https://huggingface.co/cglab-org/DeepSeek-V4.1-Flash-1214-EXL3-3.07bpw
- Imagen Radiance en Quay: https://quay.io/repository/wvdschel/radiance?tab=tags
- Código fuente Radiance: https://codeberg.org/fixnum/radiance/src/branch/main
- Commit del build: https://codeberg.org/fixnum/radiance/commit/ff0d5d6559072735c21480d197aae28592245908

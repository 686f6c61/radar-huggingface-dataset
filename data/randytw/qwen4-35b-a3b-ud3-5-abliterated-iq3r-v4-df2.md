# RandyTW/Qwen4-35B-A3B-UD3.5-Abliterated-IQ3R-V4-DF2

## Resumen

Qwen4-35B-A3B-UD3.5-Abliterated-IQ3R-V4-DF2 es una cuantización independiente del modelo Qwen4-35B-A3B (arquitectura MoE, 35.000 millones de parámetros totales y 3.000 millones activos) publicada por el usuario RandyTW. El artefacto combina el plan de precisión Unsloth UD 3.5 (UD-IQ3_XXS) con una LoRA de tipo abliteration (SC117 P3, rank 2) destinada a modificar el comportamiento de rechazo, y lo empaqueta en un único fichero de pesos de 39.946.551.296 bytes (unos 39,9 GB) en formato propietario `.rad` para el motor Radiance.

El modelo incluye torre de visión (pipeline `image-text-to-text`) y un borrador de decodificación especulativa DFlash2, por lo que está orientado a inferencia multimodal con aceleración especulativa. Está optimizado y probado en una AMD RDNA3 (RX 7900 XTX de 24 GB) bajo Hip, con offloading escalonado de expertos a RAM; la compatibilidad con otras GPU no ha sido verificada.

Su relevancia es acotada: se trata de una build experimental de nicho, con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados, y la propia model card documenta al menos un error factual en chino. Resulta útil como referencia técnica de cuantización extrema (3 bits por parámetro en expertos enrutados) para MoE con despliegue mixto VRAM/RAM, no como distribución recomendada de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con torre de visión y decodificación especulativa DFlash2 |
| Parametros totales | 35B (indicado en el identificador y en el modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (A3B) |
| Numero de expertos | 10.240 slots de experto |
| Longitud de contexto | Hasta 256K y 512K según la configuración de pruebas; el ejemplo de configuración fija `max-model-len: 262144` |
| Tipos de cuantizacion | MAD trellis con código u3/u4 y 16 estados (L16): gate_up u3 en capas 0–39, down u3 en capas 0–7 y 32–39, down u4 en capas 8–31; troncales lineales rotadas a i8; tabla PLE E4M3 con escala BF16; PLE key/value y visión en BF16; KV cache en i8 |
| Idiomas soportados | en, zh (la model card indica explícitamente que no se añadió sesgo hacia chino tradicional o simplificado) |
| Licencia | Apache-2.0 (sin restricciones comerciales conocidas de la licencia, pero con caveats de responsabilidad derivados del abliteration) |
| Formato de pesos | `.rad` (formato propietario del motor Radiance); el modelo base referenciado es GGUF (`unsloth/Qwen4-35B-A3B-GGUF`) |
| Tamano del repo | 39,9 GB |
| Hardware objetivo | AMD RDNA3 (RX 7900 XTX 24 GB); otras GPU no verificadas |

## Arquitectura y entrenamiento

El modelo es una cuantización recomprimida de un MoE: la model card indica que las matrices de expertos se reconstruyeron en una RX 7900 XTX usando Hip, reutilizando planos no-expertos idénticos de una build IQ4R verificada por SHA-256. Se conservan la tabla PLE E4M3 (escala BF16 0.00872802734375), los lineales del tronco rotados a i8 y el borrador DFlash2, mientras que PLE key/value y la torre de visión permanecen en BF16. Las anchuras emplean códigos trellis MAD de Radiance; la cuantización aplica FWHT128, una escala FP32 por fila, orden diagonal descendente de la matriz de Gram y amortiguación de 0,01. La calibración utilizó 64 × 256 tokens del conjunto `no_robots` con semilla 3540.

Los pesos proceden del BF16 oficial de Qwen con la LoRA SC117 P3 (rank 2) aplicada una sola vez, lo que altera el comportamiento de rechazo (abliteration). El enlace al repo de Unsloth UD-IQ3_XXS solo se usó para la asignación de bits por capa a partir de las cabeceras de tensores, no para copiar pesos. La estimación de caché de expertos completa para los 10.240 slots es de 12,15625 GiB, excluyendo el resto de pesos, KV cache, workspace y slots de reserva. No se detallan datos sobre número de tokens de entrenamiento del modelo original, composición del dataset ni uso de RLHF o DPO: no disponible.

## Capacidades

- Generación de texto y razonamiento en inglés y chino, con respuestas en formato conversacional.
- Aritmética básica y problemas verbales sencillos (por ejemplo, resolución correcta de un producto de 3 × 12 menos 9).
- Generación de código básico (la model card cita una función en Python de elevación al cuadrado escrita correctamente).
- Tareas de manipulación simples: ordenar cinco enteros, contar de 1 a 30, traducir expresiones temporales en contexto.
- Capacidad de visión y entrada image-text-to-text (torre de visión incluida en la build).
- Decodificación especulativa con borrador DFlash2 (`num-speculative-tokens: 7`, ventana de borrador adaptativa).
- Contexto largo configurado hasta 256K en los scripts de ejemplo y hasta 512K en las pruebas de velocidad declaradas.
- Comportamiento de rechazo modificado mediante abliteration (LoRA P3): el autor advierte que la LoRA cambia la conducta de negativa a contestar.
- No se menciona soporte de tool calling, function calling, agentes, modo de pensamiento ni audio: no disponible.

## Casos de uso

- Inferencia local multimodal con visión y contexto largo en GPU de gama consumible: en una RX 7900 XTX de 24 GB el modelo cabe con `expert_tiered` y un pool de host de 30.720 MiB, permitiendo procesar imágenes con anexos de texto extensos sin depender de un proveedor en la nube.
- Etiquetado y extracción sobre documentos largos: los 256K tokens configurados permiten procesar contratos, informes o transcripciones completas en una sola pasada para tareas de resumen y extracción estructurada.
- Prototipado de cuantización extrema en MoE: sirve como referencia reproducible (receta de cuantización incluida en el repositorio) para evaluar el impacto de 3 bits por parámetro en expertos enrutados sobre calidad, velocidad y uso de VRAM.
- Investigación sobre abliteration y seguridad de modelos: la LoRA P3 permite estudiar cómo se modifican las tasas de rechazo y la fidelidad factual tras aplicar una intervención de bajo rango (rank 2).
- Evaluación de decodificación especulativa DFlash2: la configuración de ejemplo (siete tokens de borrador, ventana adaptativa) está pensada para medir ganancias de throughput en generación cuando la tasa de aceptación del borrador es alta.
- Despliegue servidor con motor Radiance: el archivo `radiance.yaml` de ejemplo expone un servidor en `127.0.0.1:8093` con KV cache en i8, `max-num-seqs: 1` y cache de prefijos desactivada, utilizable como backend de pruebas en entornos de un solo usuario.
- Traducción y asistencia bilingüe inglés-chino: el soporte declarado de `en` y `zh` permite uso como asistente en esos dos idiomas, con la limitación factual observada en nombres geográficos chinos.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares). Los únicos datos de rendimiento publicados son medidas de velocidad en una RX 7900 XTX con Radiance 2.13.0, un slot, KV cache INT8 y DF2, medianas de tres peticiones cortas de resumen tras el calentamiento. PP corresponde al procesamiento del prompt y TG a la generación.

| Contexto configurado | PP tokens | TG tokens | PP tok/s | TG tok/s | TTFT (ms) |
|---|---:|---:|---:|---:|---:|
| 256K | 2506 | 168 | 7500,1 | 181,6 | 335 |
| 512K | 2506 | 155 | 7298,8 | 185,9 | 344 |

No se han publicado resultados de benchmarks de calidad (razonamiento, código, matemáticas, visión) en la información disponible.

## Requisitos de hardware

- VRAM para la caché de expertos: 12,15625 GiB estimados solo para los 10.240 slots de experto; hay que añadir pesos no-expertos, KV cache, workspace y slots de reserva.
- El repositorio ocupa 39,9 GB en disco; el fichero de pesos en formato `.rad` mide 39.946.551.296 bytes.
- GPU de referencia: AMD RX 7900 XTX (24 GB, RDNA3). La compatibilidad con otras GPU no ha sido probada según el autor.
- Configuración de despliegue de ejemplo: `placement: expert_tiered`, `host-pool-mib: 30720` (30 GiB de RAM host para expertos escalonados), `vision-tower-placement: ram`, `gpu-headroom-mib: 256`, `queue-reserve: 4`, `checkpoint-slots: 8`, `max-num-batched-tokens: 4096`, KV cache `i8`, `max-model-len: 262144`, `num-speculative-tokens: 7`, `ngram-placement: disk`.
- Opciones de despliegue: el modelo se sirve con el motor Radiance (`radiance --config radiance.yaml`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en el formato `.rad`.
- Throughput medido: 7.500,1 tok/s de procesamiento de prompt y 181,6 tok/s de generación con contexto configurado a 256K; 7.298,8 tok/s y 185,9 tok/s con 512K. TTFT de 335 ms y 344 ms respectivamente.
- Cabe en GPU de consumo con 24 GB de VRAM (probado en RX 7900 XTX); para RTX 4090 u otras arquitecturas no hay datos de funcionamiento verificados.
- El autor advierte de que el throughput depende del prompt, de la tasa de aceptación del borrador especulativo y del grado de offloading.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| RandyTW/Qwen4-35B-A3B-UD3.5-Abliterated-IQ3R-V4-DF2 | 35B totales / 3B activos (MoE) | 256K–512K según configuración | `.rad` (Radiance) | Apache-2.0 | Cuantización extrema con abliteration, visión y DFlash2; 0 descargas, probado solo en RDNA3 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos (MoE) | No disponible en la información | safetensors (BF16, según el repo de origen citado) | No disponible en la información; el fork declara Apache-2.0 | Modelo original sin abliteration ni cuantización; mayor requisito de VRAM |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ3_XXS) | 35B totales / 3B activos (MoE) | No disponible en la información | GGUF | No disponible en la información | Plan de precisión UD 3.5 usado como referencia de asignación de bits; sin la LoRA de abliteration ni DFlash2 |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (P3 LoRA) | LoRA rank 2 sobre 35B-A3B | No disponible en la información | GGUF / LoRA F16 | No disponible en la información | Origen de la intervención P3 aplicada en esta build |

No se dispone de datos de comparación de calidad (benchmarks) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Error factual documentado por el propio autor: al preguntar en chino por la montaña más alta de Taiwán, el modelo respondió "秀姑巒山, 3.825 m" cuando la respuesta correcta es Yushan, 3.952 m. La misma pregunta en inglés sí devolvió Yushan y 3.952 m, lo que sugiere degradación de fidelidad factual en chino.
- Riesgo de alucinación en respuestas numéricas y factuales: la model card reporta además que, con contexto de 256K, el modelo acertó el recuento de manzanas (22) pero agotó el límite de tokens reescribiendo la ecuación, y añadió explicación cuando se le pidió responder solo "sí" o "no".
- Liquidación de la capa de seguridad: la LoRA P3 de abliteration modifica el comportamiento de rechazo. No es un modelo indicado para productos finales expuestos a usuarios sin filtros mitigadores externos; el riesgo de contenido inapropiado y de respuestas incorrectas sin advertencia aumenta.
- Cuantización agresiva: 3 bits por parámetro en expertos enrutados (u3/u4 con códigos trellis) y troncales en i8. El autor advierte de que la cuantización "puede cambiar las respuestas"; las pruebas presentadas son tres peticiones cortas por límite de contexto y no acreditan precisión real.
- Las pruebas no rellenan el contexto: se fijó el límite a 256K/512K, pero el prompt evaluado fue de 2.506 tokens, por lo que la precisión en contexto largo no está establecida.
- Sin datos de benchmarks ni de calidad de visión: no hay evidencia de que la torre de visión mantenga calidad tras la build; la model card lo indica expresamente.
- Soporte de idiomas limitado a inglés y chino; no hay validación en español ni en otros idiomas.
- Compatibilidad de hardware restringida: solo probado en Windows con RX 7900 XTX 24 GB y Radiance 2.13.0; otras GPU no han sido verificadas.
- Formato propietario `.rad`: dependencia del motor Radiance (proyecto en Codeberg) y no compatibilidad documentada con llama.cpp, vLLM, Ollama o TGI, lo que dificulta la integración en pilas estándar.
- Repositorio sin tracción: 0 descargas, 0 likes; creado y actualizado el 1 de enero de 2027. No hay comunidad que valide el artefacto ni soporte del autor.
- Licencia Apache-2.0 declarada, pero el uso comercial debe valorarse con cautela por el abliteration y por la ausencia de garantías de calidad.
- Requiere offloading de expertos a RAM (30 GiB de pool host en la configuración de ejemplo) para caber en 24 GB, lo que añade latencia cuando hay fallos de caché.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RandyTW/Qwen4-35B-A3B-UD3.5-Abliterated-IQ3R-V4-DF2
- Modelo base Qwen4-35B-A3B (BF16): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- LoRA SC117 P3: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/Qwen4-35B-A3B-abliterated-P3-LoRA-r2-F16.gguf
- Cuantización Unsloth UD 3.5 (UD-IQ3_XXS): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/e1bd2361e113c6445bcacb4f1f9c8b99e46a2dda/UD-IQ3_XXS
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance

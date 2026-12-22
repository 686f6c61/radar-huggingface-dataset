# superbolt-labs/Muse-Glimmer-1.5-30B-NVFP4-Flare

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-Flare es un núcleo de ejecución precompilado del runtime Hyperflare (`flare`) para el modelo multimodal Muse-Glimmer-1.5-30B-NVFP4 de Meta, empaquetado por SuperBolt Labs. No se distribuyen pesos nuevos: el repositorio contiene un artefacto compilado y firmado para GPUs NVIDIA RTX 5090 (Blackwell SM120, `gb202-tp1`) que incluye el modelo cuantizado en NVFP4, un drafter QAT NVFP4 DFlash-2 (`k=7`) para decodificación especulativa y la torre de visión nativa.

El modelo base es un modelo de 30B parámetros con entrada image-text-to-text, cuantizado a NVFP4 (4 bits de punto flotante) y con caché KV en FP8. La característica más destacable es la gestión de contexto: el core reserva 8,7 GiB para una caché KV de 1.253.376 tokens (1,25M) repartida en 132 slots de snapshot, con un payload residente de 19,8 GiB cargado en 3,8 segundos. Está pensado para despliegues de alta concurrencia (hasta C=16) en una única RTX 5090.

Su relevancia radica en que ofrece inferencia multimodal de 30B con contexto de más de un millón de tokens en hardware de consumo, con benchmarks verificados de throughput y prefill publicados por el autor. La licencia Apache 2.0 del modelo base facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión nativa; no se detalla más |
| Parametros totales | 30B (según nombre del modelo; no se desglosa en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.253.376 tokens de capacidad de caché KV (1,25M); benchmarks hasta 128K |
| Tipos de cuantizacion | NVFP4 (pesos), FP8 (caché KV); drafter QAT NVFP4 DFlash-2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core precompilado Hyperflare (`flare`) para `gb202-tp1`; no se indica safetensors ni GGUF |
| Hardware objetivo | NVIDIA RTX 5090 / Blackwell SM120 (`gb202`) |
| Payload residente | 19,8 GiB (carga en 3,8 s) |
| Caché KV | 8,7 GiB, FP8, 132 slots de snapshot |
| Concurrencia compilada | C=16 (presets `normal=4`, `high=16`), `image_concurrency=1`, `prefill_chunk=1024` |
| Runtime verificado | `flare 0.7.8` sin modificar (3 firmas, `gb202-tp1`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de su naturaleza multimodal image-text-to-text con torre de visión nativa. Se sabe que el modelo base es `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, una versión cuantizada en NVFP4 de Muse-Glimmer-1.5-30B de Meta, y que el drafter incluido es un asistente QAT (quantization-aware training) NVFP4 DFlash-2 con `k=7`, lo que indica decodificación especulativa con 7 tokens candidatos por paso.

El artefacto de SuperBolt Labs añade la compilación específica para SM120 mediante Hyperflare (`flare 0.7.8`) y la receta `hyperflare-recipes#588`. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y comprensión de imágenes (pipeline image-text-to-text).
- Razonamiento multimodal: la torre de visión nativa procesa imágenes junto con texto en la misma sesión.
- Decodificación especulativa mediante el drafter DFlash-2 (`k=7`), que acelera la generación.
- Contexto largo: hasta 1,25M tokens de caché KV, con benchmarks verificados hasta 128K.
- Alta concurrencia: hasta 16 peticiones simultáneas compiladas (`C=16`).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Modo de razonamiento con etiquetas think: no disponible en la información.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar contratos, informes o expedientes de hasta 128K tokens (con TTFT de 27,6 s a 128K) combinando texto e imágenes escaneadas, gracias a la caché KV de 1,25M tokens.
- Atención al cliente multimodal: gestión de conversaciones multi-turno donde el usuario adjunta capturas o fotos, con hasta 16 sesiones concurrentes en una sola RTX 5090 (1.701,5 tok/s agregados a C=16 con contexto 0).
- Procesamiento por lotes de imágenes con descripción: clasificación o etiquetado de imágenes en pipelines offline; `image_concurrency=1` limita el paralelismo de visión, por lo que es adecuado para flujos secuenciales con texto intercalado.
- Asistente de código con capturas de pantalla: el modelo puede interpretar errores de compilación o interfaces de usuario en imágenes y generar explicaciones o parches de texto.
- Servicio de chat de baja latencia: con el preset `normal=4` (C=4) se obtienen 168,2 tok/s por usuario a contexto 0 y 203,7 tok/s a 8K, adecuado para aplicaciones interactivas.
- Investigación sobre inferencia cuantizada: el core permite reproducir benchmarks de NVFP4 y decodificación especulativa en Blackwell sin exportar pesos localmente, útil para evaluar técnicas de cuantización.
- Despliegue en estación de trabajo con una sola GPU: cargar 19,8 GiB en 3,8 s permite arrancar un servicio multimodal en una RTX 5090 sin infraestructura de servidor.

## Benchmarks y rendimiento

Throughput de decodificación agregado en RTX 5090 (tok/s):

| Contexto | C=1 | C=4 (agg / usuario) | C=8 (agg / usuario) | C=16 (agg / usuario) |
|---|---:|---:|---:|---:|
| 0 | 245,7 | 672,9 / 168,2 | 1193,8 / 149,2 | 1701,5 / 106,3 |
| 8K | 246,6 | 814,8 / 203,7 | 1399,2 / 174,9 | 1817,7 / 113,6 |
| 32K | 330,8 | 810,7 / 202,7 | 1333,4 / 166,7 | 1712,5 / 107,0 |

Prefill en frío (C=1):

| Contexto | Tokens de entrada | Prefill | TTFT |
|---|---:|---:|---:|
| 8K | 8.201 | 7.749 tok/s | 1,06 s |
| 32K | 31.915 | 6.368 tok/s | 5,01 s |
| 64K | 63.545 | 5.914 tok/s | 10,74 s |
| 128K | 126.776 | 4.593 tok/s | 27,60 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- GPU: NVIDIA RTX 5090 (Blackwell SM120, `gb202-tp1`) exclusivamente; el core está compilado para esa arquitectura.
- VRAM: 19,8 GiB de pesos residentes más 8,7 GiB de caché KV FP8, dentro de los 32 GiB de la RTX 5090.
- No cabe en GPUs consumer anteriores (Ampere, Ada) ni en GPUs de centro de datos sin recompilación, ya que el artefacto está firmado para `gb202-tp1`.
- Despliegue: runtime Hyperflare `flare >= 0.7.8`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Comando de arranque: `flare run superbolt-labs/Muse-Glimmer-1.5-30B-NVFP4-Flare@gb202 --gpus 0 --max-concurrency 16 --kv-cache-limit memory`.
- Latencia: TTFT de 1,06 s a 8K y 27,60 s a 128K; throughput por usuario de 106,3 a 203,7 tok/s según concurrencia y contexto.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base es `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, que sería la alternativa directa sin compilación Hyperflare, pero no se han facilitado sus especificaciones ni rendimiento para comparar.

## Limitaciones y advertencias

- El artefacto está compilado y firmado únicamente para RTX 5090 / SM120 (`gb202-tp1`); no es portable a otras GPUs sin recompilación.
- La cuantización NVFP4 de pesos y FP8 de caché KV puede introducir degradación de calidad frente al modelo en precisión completa; no se publican evaluaciones de calidad que lo cuantifiquen.
- `image_concurrency=1` limita el procesamiento de imágenes a una petición simultánea, lo que puede ser un cuello de botella en cargas con muchas imágenes.
- La caché KV máxima es de 1,25M tokens, pero los benchmarks solo verifican hasta 128K; el rendimiento más allá de ese punto no está medido.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, lo que sugiere que los artefactos pueden no estar publicados o ser externos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta y del runtime Hyperflare por separado.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-NVFP4-Flare
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Colección Muse Glimmer 1.5 30B: https://huggingface.co/collections/superbolt-labs/muse-glimmer-15-30b-6b26c85c95e8b631cc36c6eb
- Recetas de serving: https://github.com/superbolt-labs/recipes/tree/main/models/meta/muse-glimmer-1.5-30b
- Runtime Hyperflare: https://github.com/local-inference-lab/hyperflare
- Receta de compilación: https://github.com/local-inference-lab/hyperflare-recipes/pull/588
- Perfil de SuperBolt Labs: https://huggingface.co/superbolt-labs

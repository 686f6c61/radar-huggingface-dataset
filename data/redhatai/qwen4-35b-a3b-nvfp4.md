# RedHatAI/Qwen4-35B-A3B-NVFP4

## Resumen

RedHatAI/Qwen4-35B-A3B-NVFP4 es la version cuantizada en NVFP4 del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por RedHatAI el 11 de diciembre de 2026. Se trata de un modelo de arquitectura MoE (Mezcla de Expertos) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, disenado para tareas de generacion de texto e imagen-a-texto (pipeline image-text-to-text). La cuantizacion NVFP4 en los expertos enrutados y FP8 en el resto de capas lineales reduce el almacenamiento del checkpoint y los requisitos de memoria en inferencia, con una recuperacion media de precision del 101,21% respecto al modelo base en BF16 segun la model card.

La relevancia de esta version radica en su optimizacion para GPU Blackwell, donde NVFP4 permite acelerar la inferencia manteniendo una precision practicamente identica al modelo original en BF16. El modelo soporta entrada de texto, imagen y video, con salida de texto, y esta preparado para despliegue en produccion con vLLM, incluyendo decodificacion especulativa mediante MTP (Multi-Token Prediction) y cuantizacion de la cache KV en NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE, transformer multimodal) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, pesos y activaciones), FP8 (resto de capas lineales y activaciones), FP8 E4M3 (embeddings PLE n-gram), BF16 (pesos MTP no cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE multimodal (Qwen4MoeForConditionalGeneration) que acepta texto, imagen y video como entrada y genera texto. Los expertos enrutados del backbone del modelo de lenguaje estan cuantizados en NVFP4 tanto en pesos como en activaciones, mientras que el resto de capas lineales elegibles usan cuantizacion dinamica FP8. Los embeddings n-gram de las capas PLE (Per-Layer Embedding) usan FP8 E4M3 por tensor. Las proyecciones de expertos enrutados de la capa MTP tambien usan FP8 dinamico, con el resto de pesos MTP en BF16.

La cuantizacion se realizo con LLM Compressor mediante un modificador GPTQModifier que aplica NVFP4 a los expertos enrutados, FP8 dinamico a las capas lineales y recurre a RTN (Round-To-Nearest) para capas sin calibracion como los expertos MTP en FP8 y los grupos PLE en FP8. El modelo base es Qwen/Qwen4-35B-A3B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la model card proporcionada.

## Capacidades

- Generacion de texto multimodal: procesa entradas de texto, imagen y video, y genera texto como salida.
- Razonamiento y resolucion de problemas: evaluado en GPQA Diamond (83,33%) y MMLU 5-shot (90,28%), lo que indica capacidades solidas de razonamiento y conocimiento general.
- Generacion y resolucion de codigo: evaluado en SWE-bench Verified (75,35%) y DeepSWE 1.1 (56,64%), con capacidad para tareas de ingenieria de software y agentes de codigo.
- Soporte de tool calling y function calling: la configuracion de vLLM incluida en la model card habilita `--enable-auto-tool-choice` con `--tool-call-parser qwen4`.
- Soporte de modo de razonamiento: la configuracion de vLLM incluye `--reasoning-parser qwen4`, lo que indica soporte para etiquetas think y modo de razonamiento extendido.
- Capacidades de agente y razonamiento multi-paso: los benchmarks SWE-bench y DeepSWE implican ejecucion de multiples llamadas al modelo por caso, con uso intensivo de tokens de razonamiento y agenticos.
- Decodificacion especulativa: soporte de MTP (Multi-Token Prediction) con `num_speculative_tokens: 3` y `index_share_for_mtp_iteration: true` en vLLM.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para resolver issues y tareas de ingenieria de software, con un 75,35% en SWE-bench Verified y soporte de tool calling y modo de razonamiento. Su cuantizacion NVFP4 reduce el coste de inferencia en GPU Blackwell.
- Agentes autonomos de resolucion de tareas complejas: con un 56,64% en DeepSWE 1.1 y soporte de razonamiento multi-paso, el modelo es adecuado para agentes que ejecutan multiples llamadas y consumen hasta 180.000 tokens de salida por caso en tareas complejas.
- Atencion al cliente multimodal: al aceptar texto, imagen y video, el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta capturas, fotos de productos o videos, con contexto gestionado por la cache KV en NVFP4.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite extraer informacion de imagenes y documentos escaneados, generando resumenes o respuestas en texto.
- Evaluacion de conocimiento tecnico y cientifico: con un 83,33% en GPQA Diamond y un 90,28% en MMLU, el modelo es adecuado para sistemas de preguntas y respuestas especializadas en dominios cientificos y tecnicos.
- Despliegue de alto rendimiento en produccion: la configuracion de vLLM con decodificacion especulativa MTP, cache KV en NVFP4 y prefix caching permite servir el modelo con baja latencia y alto throughput en GPUs Blackwell.
- Procesamiento de video para generacion de descripciones: la entrada de video permite generar descripciones textuales, resumenes o respuestas a preguntas sobre el contenido de clips.

## Benchmarks y rendimiento

Los resultados de precision corresponden al checkpoint PLE FP8 con MTP en BF16, segun la model card. La receta de publicacion cuantiza los expertos enrutados MTP a FP8 dinamico, pero ese cambio de serving no se evaluo por separado en precision.

| Benchmark | Qwen4-35B-A3B (BF16) | RadixArk NVFP4 | RedHatAI NVFP4 | Recuperacion vs BF16 |
|---|---:|---:|---:|---:|
| GPQA Diamond (198 preguntas) | 83,84% | 82,83% | 83,33% | 99,40% |
| MMLU 5-shot (14.015 preguntas) | 90,47% | 90,14% | 90,28% | 99,79% |
| SWE-bench Verified (500 casos) | 74,80% | 75,20% | 75,35% | 100,74% |
| DeepSWE 1.1 (113 tareas) | 53,98% | 56,64% | 56,64% | 104,92% |

La recuperacion media no ponderada es del 101,21% en GPQA, MMLU, SWE-bench y DeepSWE para el modelo de RedHatAI, frente al 100,97% de RadixArk en las mismas cuatro tareas.

Uso de tokens de salida generados (media / P95):

| Modelo | GPQA media / P95 | MMLU media / P95 | SWE-bench media / P95 | DeepSWE media / P95 |
|---|---:|---:|---:|---:|
| Qwen4-35B-A3B BF16 | 6.171,4 / 32.768,0 | 431,0 / 1.361,6 | 40.351,8 / 83.279,8 | 114.731,1 / 182.619,4 |
| RadixArk NVFP4 | 6.231,5 / 32.768 | 425,4 / 1.323,2 | 42.389,2 / 85.487,1 | 112.575,7 / 174.038,4 |
| RedHatAI PLE FP8 (MTP BF16) | 5.904,3 / 30.755,4 | 413,0 / 1.305,2 | 43.230,5 / 92.941,8 | 113.141,5 / 188.374,0 |

La model card incluye un grafico de SpeedBench (latencia cualitativa frente a throughput de tokens de salida) para el modelo BF16, RadixArk NVFP4 y tres variantes RedHatAI PLE/MTP de 2048 muestras, pero no proporciona cifras numericas de throughput o latencia en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. El tamano del repositorio es de 110,6 GB, aunque el alcance del recuento de parametros no esta verificado y no se debe inferir VRAM a partir de el.
- GPU recomendadas: el modelo esta optimizado para GPU Blackwell (NVFP4). No se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion proporcionada.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: vLLM, con la configuracion incluida en la model card (trust-remote-code, prefix caching, max-model-len auto, compilation-config, disable-flashinfer-autotune, kv-cache-dtype nvfp4, attention-config.indexer_kv_dtype fp8, auto tool choice, tool-call-parser qwen4, reasoning-parser qwen4, speculative-config con MTP y 3 tokens especulativos).
- Latencia y throughput estimados: no se proporcionan cifras numericas; solo un grafico cualitativo de SpeedBench.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | MMLU 5-shot | SWE-bench Verified | DeepSWE 1.1 | Licencia |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | 83,84% | 90,47% | 74,80% | 53,98% | apache-2.0 |
| RadixArk/Qwen4-35B-A3B (NVFP4) | 35B totales / 3B activos | no disponible | 82,83% | 90,14% | 75,20% | 56,64% | no disponible |
| RedHatAI/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | 83,33% | 90,28% | 75,35% | 56,64% | apache-2.0 |

El modelo de RedHatAI supera a RadixArk en GPQA Diamond (83,33% frente a 82,83%) y MMLU (90,28% frente a 90,14%), empata en DeepSWE (56,64%) y obtiene un resultado ligeramente superior en SWE-bench Verified (75,35% frente a 75,20%). Frente al BF16, la recuperacion media es del 101,21%.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta de forma especifica; el modelo genera hasta 32.768 tokens en GPQA y mas de 180.000 tokens en DeepSWE por caso, lo que implica un uso intensivo de tokens de razonamiento que puede aumentar el riesgo de divagacion si no se controla.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveat de cuantizacion: los resultados de precision se obtuvieron con MTP en BF16, pero la receta de publicacion cuantiza los expertos enrutados MTP a FP8 dinamico; ese cambio de serving no se evaluo por separado en precision.
- Caveat de hardware: el modelo esta optimizado para GPU Blackwell con NVFP4; el rendimiento en otras arquitecturas de GPU no esta documentado.
- Caveat de despliegue: requiere `--trust-remote-code` en vLLM y el uso de la configuracion especifica de Qwen4 (parsers de tool calling y razonamiento, cache KV en NVFP4, decodificacion especulativa MTP).
- El alcance del recuento de parametros no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- LLM Compressor: https://github.com/vllm-project/llm-compressor

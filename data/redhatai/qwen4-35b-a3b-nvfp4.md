# RedHatAI/Qwen4-35B-A3B-NVFP4

## Resumen

RedHatAI/Qwen4-35B-A3B-NVFP4 es una cuantizacion de precision reducida del modelo multimodal Qwen4-35B-A3B de Alibaba Cloud, publicada por RedHatAI el 11 de diciembre de 2026 (version 1.0). El modelo base es un transformer MoE de tipo `Qwen4MoeForConditionalGeneration` con 35.000 millones de parametros totales y 3.000 millones activos por token (nomenclatura A3B), disenado para entradas de texto, imagen y video con salida de texto.

La aportacion de esta variante es la combinacion de NVFP4 en los expertos enrutados del backbone con cuantizacion dinamica FP8 en el resto de capas lineales elegibles, FP8 por tensor en los embeddings n-gram de las capas PLE y FP8 dinamico en los expertos enrutados de la capa MTP, mientras el resto de pesos MTP permanecen en BF16. Esto reduce el almacenamiento del checkpoint y la memoria de inferencia, y esta optimizado para GPU Blackwell con soporte nativo de NVFP4.

Es relevante ahora porque permite servir un modelo MoE multimodal de 35B en hardware de ultima generacion con perdida de precision minima: la recuperacion media no ponderada frente al base BF16 es del 101,21% en GPQA Diamond, MMLU 5-shot, SWE-bench Verified y DeepSWE 1.1, es decir, el modelo cuantizado iguala o supera ligeramente al BF16 en esas cuatro tareas. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (transformer MoE multimodal, con capas PLE y MTP) |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados del backbone, pesos y activaciones), FP8 dinamico (resto de lineales elegibles), FP8 E4M3 por tensor (embeddings n-gram PLE), FP8 dinamico (expertos enrutados MTP); resto de MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE con atencion de tipo transformer y capacidades multimodales: acepta texto, imagen y video y produce texto. Incluye dos componentes diferenciales que aparecen explicitamente en la receta de cuantizacion: capas PLE (PLE n-gram embedding, con `ple_embedding.ngram_embedding` en cada capa del language model) y una capa MTP (multi-token prediction) usada para decodificacion especulativa, con `num_speculative_tokens` de 3 e `index_share_for_mtp_iteration` activado.

El proceso de cuantizacion se realizo con LLM Compressor mediante un unico `GPTQModifier` que aplica NVFP4 a los expertos enrutados, FP8 dinamico a las lineales elegibles, cae a RTN (round-to-nearest) en capas sin calibrar como el experto MTP en FP8 y trata los grupos PLE en FP8. La evaluacion de precision corresponde al checkpoint con PLE en FP8 y MTP en BF16; el cambio de servir solo el experto enrutado MTP en FP8 dinamico no se evaluo por separado en terminos de precision. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, evidenciado por el uso intensivo de tokens de razonamiento en GPQA (media de 5.904,3 tokens por pregunta en la variante evaluada).
- Comprension multimodal: entrada de texto, imagen y video con salida de texto (`image-text-to-text`).
- Capacidades de programacion y agentica: SWE-bench Verified 75,35% y DeepSWE 1.1 56,64%, con consumo agregado de hasta 43.230,5 tokens por caso en SWE-bench y 113.141,5 en DeepSWE.
- Tool calling y function calling nativos: la receta de vLLM incluye `--enable-auto-tool-choice`, `--tool-call-parser qwen4` y `--reasoning-parser qwen4`.
- Modo de razonamiento y etiquetas think gestionadas por el parser `qwen4`.
- Decodificacion especulativa mediante MTP (`method: mtp`, 3 tokens especulativos).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con texto e imagenes adjuntas (capturas, facturas, fotos de producto); el modelo acepta image-text-to-text y puede combinarse con tool calling para consultar sistemas internos.
- Generacion y revision de codigo en produccion: con 75,35% en SWE-bench Verified y soporte de tool calling, puede integrarse en pipelines de CI/CD para resolver issues, proponer parches y ejecutar herramientas de prueba.
- Agentes de software autonomos: DeepSWE 1.1 con 56,64% y 113.141,5 tokens generados de media por tarea lo hacen adecuado para agentes de multiples pasos sobre repositorios, aunque con coste computacional alto por caso.
- Analisis de video para moderacion o clasificacion: entrada de video y salida de texto permite resumir, etiquetar o filtrar contenido antes de revision humana.
- Asistentes sobre documentacion tecnica y QA especializado: GPQA Diamond 83,33% y MMLU 90,28% lo respaldan para preguntas tecnicas y cientificas de dominio.
- Inferencia de alto rendimiento en servidores Blackwell: con NVFP4 en expertos y FP8 en el resto, el checkpoint ocupa mucho menos que BF16 y habilita despliegues vLLM con prefix caching y KV cache en NVFP4 para cargas concurrentes.
- Extraccion estructurada de informacion de imagenes y texto: combinando tool calling y salida de texto se puede transformar imagenes en JSON para pipelines ETL.

## Benchmarks y rendimiento

Resultados de precision comparados con el base BF16 y otra cuantizacion NVFP4 (RadixArk). La evaluacion corresponde al checkpoint PLE FP8 con MTP en BF16.

| Benchmark | Qwen/Qwen4-35B-A3B (BF16) | RadixArk NVFP4 | RedHatAI NVFP4 | Recuperacion vs BF16 |
|---|---:|---:|---:|---:|
| GPQA Diamond (198 preguntas) | 83,84% | 82,83% | 83,33% | 99,40% |
| MMLU 5-shot (14.015 preguntas) | 90,47% | 90,14% | 90,28% | 99,79% |
| SWE-bench Verified (500 casos) | 74,80% | 75,20% | 75,35% | 100,74% |
| DeepSWE 1.1 (113 tareas) | 53,98% | 56,64% | 56,64% | 104,92% |

Recuperacion media no ponderada en las cuatro tareas: 101,21% para RedHatAI frente a 100,97% para RadixArk.

Uso de tokens de salida generados por pregunta o caso (media / P95):

| Modelo | GPQA | MMLU | SWE-bench | DeepSWE |
|---|---:|---:|---:|---:|
| Qwen4-35B-A3B BF16 | 6.171,4 / 32.768,0 | 431,0 / 1.361,6 | 40.351,8 / 83.279,8 | 114.731,1 / 182.619,4 |
| RadixArk NVFP4 | 6.231,5 / 32.768 | 425,4 / 1.323,2 | 42.389,2 / 85.487,1 | 112.575,7 / 174.038,4 |
| PLE FP8 (eval con MTP BF16) | 5.904,3 / 30.755,4 | 413,0 / 1.305,2 | 43.230,5 / 92.941,8 | 113.141,5 / 188.374,0 |

La generacion en GPQA se limito a 32.768 tokens. El throughput y la latencia se presentan en una grafica de SpeedBench (latencia cualitativa frente a throughput de tokens de salida para BF16, RadixArk NVFP4 y tres variantes PLE/MTP de RedHatAI sobre 2048 muestras); no se trasladan cifras numericas concretas de esa grafica en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se especifica en la informacion proporcionada. El tamano del repositorio es de 110,6 GB, lo que da una cota superior del almacenamiento necessario; el alcance del recuento de parametros no esta verificado y no debe usarse para inferir VRAM.
- GPU recomendadas: optimizado para GPU Blackwell, que soportan NVFP4 de forma nativa. El resto de pesos en FP8 requiere hardware con FP8 (serie H100, H200 y Blackwell).
- Cabe en consumer GPU: no disponible; el modelo no esta pensado para GPU de consumo por su tamano de checkpoint.
- Despliegue: vLLM es la opcion documentada, con los ajustes de la receta Qwen4: `--trust-remote-code`, `--enable-prefix-caching`, `--max-model-len auto`, `--compilation-config` con `max_prefill_cudagraph_capture_tokens` de 2048, `--disable-flashinfer-autotune`, KV cache en `nvfp4`, `indexer_kv_dtype` en `fp8`, parsers `qwen4` para tool calling y razonamiento, y decodificacion especulativa MTP con 3 tokens. No se documentan otras rutas de despliegue (llama.cpp, Ollama, TGI) para este checkpoint.
- Latencia y throughput: solo se reporta una comparacion cualitativa en SpeedBench mediante grafica; no hay cifras numericas concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | GPQA Diamond | MMLU 5-shot | SWE-bench Verified | DeepSWE 1.1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Qwen/Qwen4-35B-A3B | BF16 | 83,84% | 90,47% | 74,80% | 53,98% | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | NVFP4 | 82,83% | 90,14% | 75,20% | 56,64% | no disponible | Hugging Face |
| RedHatAI/Qwen4-35B-A3B-NVFP4 | NVFP4 + FP8 + PLE FP8 | 83,33% | 90,28% | 75,35% | 56,64% | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta analisis de sesgos.
- Riesgo de alucinacion: el modelo emite grandes volumenes de tokens de razonamiento y programacion (hasta 43.230,5 tokens medios por caso en SWE-bench y 113.141,5 en DeepSWE), lo que encarece la inferencia y aumenta la superficie de error en cadenas largas.
- Precision del MTP en FP8: la receta de release cuantiza los expertos enrutados del MTP a FP8 dinamico, pero esa variante no se evaluo por separado en terminos de precision; las cifras de recuperacion corresponden a MTP en BF16.
- Longitud de contexto e idiomas no disponibles: no se documenta ventana soportada ni cobertura linguistica.
- Licencia: Apache 2.0, permisiva y sin restricciones documentadas de uso comercial en la informacion disponible; no obstante, conviene revisar los terminos del modelo base Qwen/Qwen4-35B-A3B.
- Hardware: el checkpoint depende de soporte NVFP4 y FP8; en GPU sin esas capacidades no podra servirse con la configuracion documentada.
- Alcance del recuento de parametros sin verificar: no debe usarse para derivar el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Repositorio LLM Compressor: https://github.com/vllm-project/llm-compressor

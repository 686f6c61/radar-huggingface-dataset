# RedHatAI/Qwen4-35B-A3B-MXFP4xFP8

## Resumen

Qwen4-35B-A3B-MXFP4xFP8 es una version cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por RedHatAI el 11 de diciembre de 2026. Se trata de un checkpoint de tipo MoE (Mixture of Experts) con arquitectura `Qwen4MoeForConditionalGeneration`, que acepta entradas de texto e imagen y produce texto, orientado a inferencia optimizada en GPUs Hopper.

La cuantizacion aplica MXFP4 a los pesos lineales del backbone del lenguaje y a los expertos enrutados del modulo MTP (Multi-Token Prediction), con activaciones dinamicas en FP8 por grupos. El resultado es un checkpoint de 63,1 GB frente a los 113,7 GB del snapshot BF16 original, lo que supone una reduccion del 44,5% en tamano en disco. Segun la model card, la recuperacion media de rendimiento frente al modelo BF16 es del 99,91% en los tres benchmarks evaluados (GPQA Diamond, MMLU y SWE-bench Verified).

Es relevante porque demuestra que la cuantizacion MXFP4xFP8 permite servir un modelo MoE multimodal de gran tamano en hardware Hopper con perdida de precision practicamente nula, manteniendo ademas la decodificacion especulativa mediante MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE multimodal, transformer) |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible (la receta de vLLM usa `--max-model-len auto`) |
| Tipos de cuantizacion | MXFP4 (pesos del backbone y expertos MTP enrutados), FP8 dinamico por grupos (activaciones), BF16 (resto de parametros) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen con arquitectura `Qwen4MoeForConditionalGeneration`, que procesa texto e imagen y genera texto. Incluye un modulo MTP (Multi-Token Prediction) que se utiliza para decodificacion especulativa en vLLM. La cuantizacion de RedHatAI se genero con LLM Compressor y compressed-tensors en una sola llamada `oneshot`: se aplico GPTQ+iMatrix a los pesos lineales elegibles del backbone del lenguaje y un `QuantizationModifier` con `memoryless_mse` a los expertos enrutados del modulo MTP, usando MXFP4 para los pesos y FP8 dinamico por grupos para las entradas de esos operadores. El resto de proyecciones del MTP permanecen en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La model card indica que la cuantizacion no fija `max_seq_length` y que el checkpoint se creo a partir de la revision `e45bb9529f2e6c3f4c2c91984926a3e1619f296d` de `Qwen/Qwen4-35B-A3B`. La innovacion tecnica destacable es la combinacion de MXFP4 para pesos con FP8 dinamico para activaciones, mas la preservacion de los expertos MTP en MXFP4 para mantener operativa la decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de razonamiento configurable mediante el parser `qwen4` de vLLM.
- Procesamiento de imagenes como entrada (pipeline `image-text-to-text`), con salida en texto.
- Generacion de codigo y resolucion de tareas de ingenieria de software (evaluado en SWE-bench Verified con 379/500 casos resueltos).
- Conocimiento general y razonamiento cientifico (MMLU 5-shot CoT y GPQA Diamond 0-shot).
- Soporte de tool calling y function calling nativo en vLLM (`--enable-auto-tool-choice`, `--tool-call-parser qwen4`).
- Decodificacion especulativa mediante MTP con 3 tokens especulativos (`num_speculative_tokens: 3`) e `index_share_for_mtp_iteration`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think gestionado por el parser `qwen4` de vLLM.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes junto con texto, lo que permite gestionar consultas con capturas de pantalla o documentos escaneados en conversaciones multi-turno. La cuantizacion MXFP4xFP8 reduce el coste de servir el modelo en GPUs Hopper sin perdida apreciable de calidad (99,6% de recuperacion en MMLU).
- Agentes de ingenieria de software: con 379/500 casos resueltos en SWE-bench Verified y soporte de tool calling en vLLM, puede integrarse en pipelines que resuelven issues de repositorios, ejecutan pruebas y aplican parches de forma autonoma.
- Razonamiento cientifico asistido: GPQA Diamond con 82,83% de acierto y una media de 6.003,5 tokens generados por pregunta lo hacen adecuado para asistencia en investigacion tecnica donde se requiere razonamiento extendido con etiquetas think.
- Despliegue de alto rendimiento en produccion: la combinacion de MXFP4 en pesos, FP8 en activaciones y decodificacion especulativa MTP con 3 tokens permite servir el modelo con `tensor-parallel-size 1` en una sola GPU Hopper, reduciendo el coste de infraestructura.
- Procesamiento de documentos con imagenes: al soportar entradas de imagen y texto, puede usarse para extraer y razonar sobre informacion de documentos escaneados, graficos o capturas en flujos de automatizacion.
- Evaluacion y benchmarking de cuantizacion: el checkpoint incluye recetas reproducibles de LLM Compressor y resultados comparativos frente al BF16, por lo que sirve como referencia para validar pipelines de cuantizacion MXFP4xFP8 en modelos MoE multimodales.
- Generacion de codigo asistida en IDE: con 75,8% en SWE-bench Verified y soporte de tool calling, puede integrarse en asistentes de programacion que requieren invocar herramientas externas y mantener contexto largo.

## Benchmarks y rendimiento

| Categoria | Benchmark | Qwen/Qwen4-35B-A3B (BF16) | RedHatAI/Qwen4-35B-A3B-MXFP4xFP8 | Recuperacion |
|---|---|---|---|---|
| Razonamiento | GPQA Diamond (0-shot, 198 preguntas) | 83,84% | 82,83% | 98,80% |
| Conocimiento | MMLU (5-shot CoT, 14.015 preguntas) | 90,47% | 90,11% | 99,60% |
| Codigo | SWE-bench Verified (500 casos) | 374/500 (74,8%) | 379/500 (75,8%) | 101,34% |

La media no ponderada de las tres ratios de recuperacion es del 99,91%.

Uso de tokens generados por pregunta o caso (media y P95, sin contar tokens de entrada):

| Artefacto de evaluacion | GPQA media | GPQA P95 | MMLU media | MMLU P95 | SWE-bench media | SWE-bench P95 |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B BF16 baseline | 6.171,4 | 32.768,0 | 431,0 | 1.361,6 | 40.351,8 | 83.279,8 |
| Qwen4-35B-A3B MXFP4xFP8 | 6.003,5 | 32.768,0 | 427,3 | 1.284,0 | 37.623,9 | 83.655,0 |

La model card incluye ademas un grafico de throughput cualitativo frente a latencia media de peticion con concurrencia de 1 a 64 (SPEED-Bench), sin valores numericos en texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint ocupa 63,1 GB en disco (frente a 113,7 GB del BF16); con KV cache en nvfp4 y atencion en fp8, el consumo en GPU depende de la longitud de contexto y del batch.
- GPU recomendadas: GPUs Hopper (la model card indica que la cuantizacion esta optimizada para inferencia en Hopper). No se especifican modelos concretos como H100 o H200.
- Cabe en consumer GPU: no disponible. El tamano del checkpoint (63,1 GB) supera la VRAM de las GPUs de consumo habituales, aunque la model card no lo afirma explicitamente.
- Opciones de despliegue: vLLM con los flags de la receta Qwen4 (`--trust-remote-code`, `--enable-prefix-caching`, `--tensor-parallel-size 1`, `--max-model-len auto`, `--disable-flashinfer-autotune`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4`, `--speculative-config` con MTP y 3 tokens especulativos). Tambien es compatible con transformers y con el ecosistema compressed-tensors.
- Latencia y throughput estimados: no disponibles en texto; solo se incluye el grafico SPEED-Bench de throughput frente a latencia con concurrencia 1-64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/Qwen4-35B-A3B-MXFP4xFP8 | 35B totales / 3B activos (no verificado) | no disponible | GPQA 82,83%, MMLU 90,11%, SWE-bench 75,8% | Apache 2.0 | Hugging Face (310 descargas, 1 like) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos (no verificado) | no disponible | GPQA 83,84%, MMLU 90,47%, SWE-bench 74,8% | Apache 2.0 | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion proporcionada es frente al modelo base BF16, con una recuperacion media del 99,91% y una reduccion del 44,5% en tamano en disco.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta de forma especifica; como cualquier modelo de lenguaje, puede generar contenido incorrecto, especialmente en tareas de conocimiento abierto.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: la cuantizacion esta optimizada para GPUs Hopper; el rendimiento en otras arquitecturas no esta documentado. Los flags `--kv-cache-dtype nvfp4` y `--attention-config.indexer_kv_dtype fp8` son ajustes de serving de vLLM y son independientes de la receta de pesos MXFP4 del checkpoint. El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM. El modelo requiere `--trust-remote-code` en vLLM. La model card no proporciona datos de sesgo, toxicidad ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-MXFP4xFP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B

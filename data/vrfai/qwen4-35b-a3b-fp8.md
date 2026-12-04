# vrfai/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es una version cuantizada en FP8 del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen. La cuantizacion la ha realizado el usuario vrfai mediante llm-compressor y se distribuye bajo licencia Apache 2.0. El modelo original es un transformer causal con codificador de vision, arquitectura MoE con 256 expertos y una ventana de contexto nativa de 1.048.576 tokens.

El checkpoint cuantizado reduce el peso en disco de 114 GB a 61 GB y la memoria de pesos en vLLM de 66,3 GiB a 36,3 GiB, manteniendo atencion, router, expertos compartidos, codificador de vision, embeddings y lm_head en BF16. Solo los expertos MoE enrutados (40 capas x 256 expertos) y la tabla de embeddings n-gram se cuantizan a FP8. Esta estrategia de cuantizacion selectiva preserva la calidad en las partes sensibles del modelo.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de contexto ultralargo en una sola GPU H100 80GB, con perdidas de precision dentro del ruido estadistico segun las evaluaciones del autor. Incluye decodificacion especulativa mediante MTP integrado y soporte de tool calling en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision, MoE con 256 expertos, capas hibridas Gated DeltaNet + Qwen Sparse Attention |
| Parametros totales | 56.823.261.843 (35B del LM + 20B de embeddings n-gram + 2B de MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | FP8 W8A8 (pesos en bloques 128x128, activaciones FP8 dinamicas); resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato compressed-tensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida con 40 capas organizadas en 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) + 1 x (Qwen Sparse Attention -> MoE). Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimension 256 y un indexador MQA de 4 cabezas de query y 1 cabeza de clave compartida, con presupuesto de 512 bloques o 2048 tokens. La dimension oculta es 2048.

El MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto 512. Incorpora un residual con puerta de 4 ramas y rango de cuello de botella 256. La tabla de embeddings n-gram contiene 10.000.000 de bigramas y trigramas en la capa 2, y el modulo MTP tiene 1 capa entrenada con multiples pasos. El vocabulario es de 248.320 tokens. Los detalles de preentrenamiento y postentrenamiento (numero de tokens, RLHF/DPO) no se detallan en la informacion disponible; la model card remite a la del modelo base para esos datos.

La cuantizacion FP8 se aplica sin calibracion: los expertos se cuantizan directamente desde los ficheros de pesos. La tabla de embeddings n-gram usa una unica escala para toda la tabla. El resto de componentes permanece en BF16.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento controlable mediante `reasoning_effort` (`xhigh`, `high`, `low`, `off`) y `preserve_thinking`.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision integrado.
- Razonamiento matematico: 95,75% en GSM8K segun la evaluacion del autor.
- Razonamiento multimodal: 73,33% en MMMU (val) segun la evaluacion del autor.
- Tool calling y function calling nativo en vLLM con `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Decodificacion especulativa mediante MTP integrado (hasta 3 tokens especulativos).
- Manejo de contextos ultralargos: recuperacion de informacion en prompts de 190.000 tokens al 15% y 85% de su longitud.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar contratos, informes o expedientes de cientos de miles de tokens en una sola pasada gracias a su contexto de 1.048.576 tokens, sin necesidad de fragmentacion ni recuperacion externa.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto, documentos escaneados) aprovechando el codificador de vision y el contexto largo para mantener el historial completo.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante tool calling y el parser qwen4 de vLLM, con modo `reasoning_effort="low"` para respuestas rapidas o `high` para tareas complejas.
- Agentes autonomos multi-paso: el soporte de function calling y el modo de pensamiento configurable permiten construir agentes que planifican, invocan herramientas y verifican resultados, con MTP para reducir latencia en la generacion.
- Analisis de repositorios y bases de codigo: ingestión de grandes volumenes de codigo fuente en el contexto de un millon de tokens para tareas de revision, refactorizacion o respuesta a preguntas sobre el repositorio.
- Procesamiento de imagenes tecnicas: interpretacion de diagramas, planos, graficos o capturas de pantalla combinada con razonamiento textual, adecuado para soporte tecnico o documentacion.
- Extraccion de informacion en corpus largos: localizacion de datos concretos en prompts de decenas o cientos de miles de tokens, escenario validado por el autor en la prueba de 190.000 tokens.
- Despliegue en una sola GPU: al ocupar 36,3 GiB de pesos en vLLM, permite servir el modelo en una H100 80GB con margen para cache KV, lo que facilita entornos de investigacion con recursos limitados.

## Benchmarks y rendimiento

Evaluacion del autor con vLLM sobre una H100, lmms-eval, decodificacion greedy, thinking desactivado y maximo 4096 tokens de salida. Las puntuaciones comparan los checkpoints entre si, no con resultados publicados.

| Benchmark (precision, %) | Qwen4-35B-A3B (BF16) | Qwen4-35B-A3B-FP8 | Diferencia |
|---|---|---|---|
| GSM8K | 95,83 | 95,75 | -0,08 |
| MMMU (val) | 74,56 | 73,33 | -1,22 |

El autor indica que ambas diferencias estan dentro del ruido estadistico (1.319 y 900 preguntas respectivamente). No se han publicado en la informacion disponible resultados de otros benchmarks como MMLU o HumanEval.

## Requisitos de hardware

- VRAM para pesos en vLLM: 36,3 GiB en FP8 (frente a 66,3 GiB del modelo base en BF16). Hay que anadir la cache KV para el contexto configurado.
- GPU recomendadas: NVIDIA H100 80GB (probada por el autor), asi como GPUs Hopper, Ada o Blackwell con soporte FP8.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; el modelo requiere soporte FP8 nativo y 36,3 GiB solo para pesos, por lo que las GPUs consumer de 24 GB no son suficientes sin cuantizacion adicional.
- Opciones de despliegue: vLLM con build que soporte Qwen4 (imagen `vllm/vllm-openai:qwen4`); el formato compressed-tensors es compatible con vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Memoria anfitriona: la tabla n-gram se mantiene en RAM del host por defecto; con poca RAM se puede usar `--engram-config '{"disk_offload": true}'`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El MTP permite activar decodificacion especulativa con `--speculative-config '{"method":"mtp","num_speculative_tokens":3,"index_share_for_mtp_iteration":true}'`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (este) | 56,8B totales, 3B activos | 1.048.576 | Apache 2.0 | safetensors FP8 | 61 GB en disco, 36,3 GiB en vLLM |
| Qwen4-35B-A3B (BF16) | 56,8B totales, 3B activos | 1.048.576 | Apache 2.0 | safetensors BF16 | 114 GB en disco, 66,3 GiB en vLLM |
| Qwen4-35B-A3B-NVFP4 | no disponible | 1.048.576 | Apache 2.0 | safetensors NVFP4 | Variante NVFP4 del mismo autor |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion FP8 introduce una perdida de precision medible: -1,22 puntos en MMMU (val) y -0,08 en GSM8K, aunque el autor las considera dentro del ruido. En tareas de vision fina conviene validar el comportamiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la informacion disponible.
- Los idiomas soportados no estan documentados en la ficha; no se puede garantizar calidad en castellano sin evaluacion previa.
- El modelo requiere un build de vLLM con soporte Qwen4 y `--trust-remote-code`, lo que implica ejecutar codigo del repositorio.
- La tabla n-gram de 20B parametros se carga en RAM del host por defecto; entornos con poca memoria deben usar disk offload, con el coste de latencia asociado.
- El modo de pensamiento esta activado por defecto (`reasoning_effort="high"`); sin ajustarlo, las respuestas pueden ser mas lentas y verbosas de lo deseado.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base enlazada por el autor para confirmar terminos de uso comercial.
- No hay resultados publicados de benchmarks estandar (MMLU, HumanEval) en la informacion disponible; las cifras de GSM8K y MMMU son comparativas internas del autor.
- El checkpoint tiene 0 descargas y 1 like en el momento de la consulta; no cuenta con validacion comunitaria amplia.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/vrfai/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante NVFP4 del mismo autor: https://huggingface.co/vrfai/Qwen4-35B-A3B-NVFP4
- Perfil del autor de la cuantizacion: https://huggingface.co/vrfai
- llm-compressor: https://github.com/vllm-project/llm-compressor
- lmms-eval: https://github.com/EvolvingLMMs-Lab/lmms-eval

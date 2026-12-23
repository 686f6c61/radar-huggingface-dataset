# Tiiny/Qwen4-35B-A3B-MXFP4-QAT

## Resumen

Qwen4-35B-A3B-MXFP4-QAT es un checkpoint de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de 35.000 millones de parametros totales y 3.000 millones activos, publicado por el usuario Tiiny en Hugging Face. Su rasgo diferencial es que ha sido sometido a un entrenamiento consciente de cuantizacion (QAT) de 200 pasos de destilacion on-policy contra el modelo BF16 original, simulando una cuantizacion "pure MXFP4" bit-exacta (grupo de 32, exponente compartido E8M0 y valores FP4 E2M1, solo pesos) sin recurrir a precision mixta Q6_K/Q8_0 en ninguna capa lineal, experto MoE ni lm_head.

El checkpoint se distribuye en safetensors BF16 sin cuantizar, con la arquitectura completa del modelo base: atencion dispersa nativa de Qwen (QSA, `indexer_budget=2048`), capas de atencion lineal Gated DeltaNet, codificador de vision multimodal (`model.visual.*`, 333 tensores) y pesos MTP (`mtp.*`, 31 tensores), con paridad 1.466/1.466 de claves y formas respecto a Qwen/Qwen4-35B-A3B. El objetivo practico es permitir una conversion directa a GGUF MXFP4 puro en llama.cpp sin la degradacion tipica de la cuantizacion post-entrenamiento a 4 bits.

Su relevancia actual radica en que ofrece una via reproducible para desplegar un MoE de 35B con vision en hardware con memoria limitada usando un formato de 4 bits estandarizado (MXFP4), con una reduccion de divergencia KL frente al profesor BF16 del 45,7% a lo largo del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion dispersa QSA y atencion lineal Gated DeltaNet, mas codificador de vision y MTP |
| Parametros totales | 35B (segun nombre del modelo; no se detalla desglose en la model card) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 64k (contexto usado durante la destilacion on-policy; limite exacto del modelo base no disponible) |
| Tipos de cuantizacion | MXFP4 puro (GGML_TYPE_MXFP4, group_size=32, E8M0 + FP4 E2M1, weight-only); compatible con Q8_0 en lm_head y BF16/FP32 en modulos estructurales |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors BF16 (1.466 tensores); conversion recomendada a GGUF MXFP4 / MXFP4_MOE |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen4-35B-A3B: un MoE con 40 capas, 256 expertos enrutados por capa y expertos compartidos, combinando proyecciones de atencion completa con atencion dispersa QSA (presupuesto de indice 2048) y proyecciones de atencion lineal Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). Incluye ademas un codificador de vision multimodal y capas MTP (multi-token prediction). En total, la model card contabiliza 391 tensores lineales/MoE sujetos a cuantizacion: 310 capas lineales, 40 capas MoE con 80 tensores de expertos enrutados y el `lm_head`.

El entrenamiento consiste en 200 pasos de destilacion on-policy (OPD) contra el modelo BF16 congelado como profesor, con contexto de 64k y trayectorias de razonamiento mezcladas en tres niveles de esfuerzo (`low`, `high`, `xhigh`), sin actualizaciones omitidas. La simulacion de cuantizacion reproduce bit a bit las funciones `quantize_row_mxfp4_ref` y `dequantize_row_mxfp4` de llama.cpp. La convergencia medida en divergencia KL frente al profesor baja de 0,09947 de media en los pasos 1-5 a 0,05402 en los pasos 191-200 (reduccion del 45,7%), con un minimo de 0,04816 en un paso individual. Los componentes no lineales o estructurales (embeddings, tablas PLE, conv1d, normalizaciones, routers MoE, hyper-connections, indexadores QSA, vision y MTP) permanecen en precision completa.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables (`low`, `high`, `xhigh`), todos cubiertos durante la destilacion.
- Procesamiento multimodal de imagen y texto (`pipeline_tag: image-text-to-text`), con codificador de vision preservado intacto.
- Mezcla de expertos con 256 expertos enrutados por capa y expertos compartidos, lo que reduce el coste computacional por token (3B activos de 35B totales).
- Atencion dispersa QSA con presupuesto de indice de 2048 tokens para manejar contextos largos.
- Atencion lineal Gated DeltaNet como complemento a la atencion completa.
- Multi-token prediction (MTP) para decodificacion especulativa, con pesos preservados del modelo base.
- Compatibilidad con plantillas de chat estandar de transformers y vLLM, y con el procesador multimodal del modelo base.
- Soporte de tool calling y agentes: no se detalla explicitamente en la model card, pero se hereda del modelo base Qwen4-35B-A3B (no disponible como dato verificado en esta ficha).

## Casos de uso

- Despliegue en produccion con memoria limitada: al cuantizarse a MXFP4 puro (4 bits por peso, grupo de 32), el modelo de 35B reduce su huella de pesos aproximadamente a unos 17-18 GB, lo que permite servirlo en una unica GPU de 24 GB o en dos GPUs consumer con offload parcial, manteniendo la calidad del BF16 gracias al QAT.
- Inferencia multimodal en servidores: el codificador de vision intacto permite tareas de descripcion de imagenes, respuesta a preguntas visuales y extraccion de informacion de documentos escaneados, con la ventaja de que el backbone de lenguaje ya esta adaptado a cuantizacion 4 bits.
- Razonamiento de contexto largo: con 64k tokens de contexto y atencion QSA, es adecuado para analisis de documentacion extensa, resumen de contratos o revision de codigo en repositorios grandes, eligiendo el nivel de esfuerzo `high` o `xhigh` segun el presupuesto de latencia.
- Asistente de codigo en pipelines de CI/CD: la combinacion de MoE eficiente (3B activos) y cuantizacion 4 bits permite ejecutar revisiones de codigo o generacion de parches en GPUs de gama media, con coste por token bajo.
- Destilacion y experimentacion en investigacion: el checkpoint sirve como referencia reproducible para estudiar QAT de MoE con MXFP4, ya que documenta la curva de KL paso a paso y el procedimiento exacto de conversion a GGUF.
- Servicio de atencion al cliente multi-turno: el contexto de 64k y los tres niveles de razonamiento permiten gestionar conversaciones largas con historial extenso, ajustando el esfuerzo computacional segun la complejidad de la consulta.
- Evaluacion comparativa de cuantizacion: util como punto de partida para medir el impacto real de MXFP4 frente a Q4_K_M o Q8_0 en un MoE multimodal, dado que el QAT asegura que la cuantizacion pura no degrada el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento reportada es la convergencia de la destilacion on-policy medida en divergencia KL frente al profesor BF16:

| Rango de pasos | KL medio vs. profesor BF16 | Reduccion vs. inicial |
|---|---:|---:|
| Pasos 1-5 | 0,09947 | — |
| Pasos 46-50 | 0,07593 | -23,7% |
| Pasos 96-100 | 0,06347 | -36,2% |
| Pasos 146-150 | 0,05839 | -41,3% |
| Pasos 191-200 | 0,05402 | -45,7% |

## Requisitos de hardware

- VRAM estimada en MXFP4 puro: aproximadamente 17-18 GB para los pesos (35B a 4 bits mas escalas E8M0), mas overhead de activaciones y cache KV; con contexto de 64k la cache KV puede anadir varios GB adicionales.
- VRAM estimada en BF16 (formato de distribucion): unos 70 GB de pesos, mas activaciones; requiere multiples GPUs o offload.
- GPU recomendadas: A100 80 GB o H100 para BF16; para MXFP4, una RTX 4090 (24 GB) o una L40S (48 GB) son suficientes para los pesos, con margen variable para contexto largo.
- Cabe en GPU consumer: si en MXFP4 en RTX 4090 (24 GB) con contexto moderado; en RTX 3090 (24 GB) de forma similar; en GPUs de 16 GB solo con contexto corto y offload parcial.
- Opciones de despliegue: llama.cpp (conversion a GGUF MXFP4 o MXFP4_MOE mediante `convert_hf_to_gguf.py` y `llama-quantize --pure`), transformers, vLLM. Ollama y TGI no se mencionan en la model card (no disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion 4 bits | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiiny/Qwen4-35B-A3B-MXFP4-QAT | 35B totales / 3B activos | 64k (usado en entrenamiento) | MXFP4 puro con QAT | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Sin QAT; cuantizacion post-entrenamiento | Apache 2.0 | Hugging Face |
| Alternativas MoE de ~30-35B con 3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion disponible no incluye datos de otros modelos comparables de la misma categoria. Frente al base, la diferencia clave es el QAT con MXFP4 puro y la preservacion de todos los componentes estructurales y multimodales.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al heredar el modelo base, es probable que arrastre los sesgos de sus datos de entrenamiento (no verificable con la informacion disponible).
- Riesgo de alucinacion: no se reporta evaluacion especifica; el modelo no incluye mecanismos de verificacion de hechos.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto de 64k se menciona como contexto de entrenamiento de la destilacion, no necesariamente como limite maximo del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no obstante, el modelo base Qwen4-35B-A3B debe cumplir su propia licencia (Apache 2.0 segun la model card).
- Caveats para produccion: el checkpoint se distribuye en BF16, no en MXFP4; es necesario convertirlo a GGUF con el procedimiento documentado para obtener la ventaja de memoria. La cuantizacion MXFP4 debe aplicarse de forma "pure" (sin fallback Q6_K/Q8_0 en lineales, expertos ni lm_head) para respetar el QAT; mezclar precisiones puede invalidar la calibracion del entrenamiento. Los routers MoE, indexadores QSA, embeddings y modulos de vision/MTP deben mantenerse en BF16/FP32 o Q8_0 segun la especificacion recomendada.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica que no existe validacion comunitaria publica de su calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Tiiny/Qwen4-35B-A3B-MXFP4-QAT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp (conversion y cuantizacion MXFP4): https://github.com/ggml-org/llama.cpp

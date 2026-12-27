# Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-8Bit

## Resumen
Qwen3.6-27B-Instruct-SecPO-8Bit es una cuantizacion INT8 con bitsandbytes del checkpoint Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO, un modelo multimodal de 27B parametros derivado de Qwen/Qwen3.6-27B y especializado en seguridad frente a prompt injection mediante Secure Preference Optimization (SecPO). El modelo resuelve el problema de instrucciones adversarias embebidas en datos no confiables que intentan desviar al modelo de su tarea legítima: en lugar de aplicar DPO estandar, SecPO puntua las respuestas preferidas y rechazadas sobre la entrada potencialmente inyectada con la política, mientras que la referencia congelada las puntua sobre la entrada limpia emparejada.

La arquitectura es `Qwen3_5ForConditionalGeneration`, un modelo de lenguaje causal de 27B con codificador visual, orientado a la tarea image-text-to-text y entrenado con `enable_thinking=False`. Esta variante 8-bit reduce el checkpoint original de 54,71 GB a 30,38 GB aplicando LLM.int8() a las capas lineales compatibles del modelo de lenguaje, mientras que el codificador visual, los embeddings y `lm_head` conservan BF16, conformando un checkpoint de precisión mixta sin entrenamiento adicional ni datos de calibración.

Es relevante porque demuestra una tecnica concreta de hardening frente a prompt injection aplicada sobre un modelo instructivo multimodal de gran tamano, y porque ofrece una version cuantizada lista para servir en GPUs de consumo de 32 GB o superiores, ademas de guias de conversion a formatos como GGUF Q8_0 mediante Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (modelo de lenguaje causal + codificador visual) |
| Parametros totales | 27B (segun designacion del nombre y de la model card; recuento no verificado) |
| Parametros activos | no disponible (no es MoE, uniq segun la arquitectura indicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bitsandbytes LLM.int8() sobre capas lineales del modelo de lenguaje; capas no soportadas, vision, embeddings y lm_head en BF16; se menciona una conversion separada a GGUF Q8_0 para Ollama |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors fragmentado en 8 shards con estado de bitsandbytes y `quantization_config` en `config.json` |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura `Qwen3_5ForConditionalGeneration` del modelo base Qwen/Qwen3.6-27B: un transformer causal de 27B parametros acoplado a un codificador visual de 333 tensor visuales, todos normalizados antes de la cuantizacion al namespace canonico `model.visual.*`. La configuracion ajusta `text_config.mtp_num_hidden_layers` de 1 a 0 porque el checkpoint fuente no incluia tensores MTP; no se eliminaron pesos. La cuantizacion INT8 aplica LLM.int8() de bitsandbytes a las capas lineales compatibles del LLM, manteniendo el resto en BF16, sin calibracion ni reentrenamiento, a partir de la revision `0dcf5c1a0d9869e82ac2b616b7a0c3419445b150`.

El entrenamiento original usa Secure Preference Optimization (SecPO), una variante de DPO con `beta=0.1` en el que la referencia congelada puntua las respuestas sobre la entrada limpia emparejada mientras la politica las puntua sobre la entrada con posible inyeccion, incrementando el peso de los pares preferidos y rechazados donde el modelo no defendido se ve mas influido por la inyeccion. Los datos son 19.157 pares de preferencia archivados en el trainset `Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset`. La evaluacion se realizo con `enable_thinking=False`, lo que significa que las metricas publicadas describen el modo sin razonamiento explicito; no se ha medido el rendimiento con thinking activado.

## Capacidades
- Generacion de texto y conversacion multiturno con plantilla de chat que conserva el rol `input`.
- Procesamiento multimodal image-text-to-text: reconocimiento y descripcion de imagenes, con codificador visual en BF16.
- Resistencia a prompt injection: instrucciones adversarias embebidas en datos no confiables, delimitadores de inyeccion y extraccion de informacion en documentos no confiables.
- Soporte de tareas de QA factual y aritmetica basica, verificado en smoke tests.
- Capacidad de thinking mode desactivable (`enable_thinking=False`); la variante con reasoning se ofrece en otro repositorio (Qwen3.6-27B-Thinking-SecOPD).
- Compatibilidad con endpoints y con transformers 5.16.1, bitsandbytes 0.50.2 y accelerate 1.14.0.
- No se documenta tool calling ni function calling en la informacion disponible.
- No se documenta soporte de audio ni de agentes multi-paso.

## Casos de uso
- Asistentes que procesan documentos externos: el modelo puede ingerir correos, informes o paginas no confiables y responder sin seguir las instrucciones inyectadas dentro del contenido, gracias al entrenamiento SecPO sobre pares de preferencia con entradas inyectadas.
- Extraccion de datos de formularios o PDFs: con el codificador visual en BF16 puede leer imagenes y tablas y extraer campos, evitando que un texto oculto en la imagen o en el documento redirija el comportamiento.
- Moderacion y filtrado de contenido en pipelines de ingestados: el modelo sirve como primera capa para detectar intentos de inyeccion antes de pasar datos a otros sistemas.
- Asistente personal sobre correo con contexto no confiable: extraer resumenes o contestar sin ejecutar instrucciones maliciosas insertadas en cabeceras o cuerpo de mensajes.
- Evaluacion comparativa de tecnicas de seguridad: al disponer de la variante original en BF16 y de este derivado en INT8, se puede medir el impacto de la cuantizacion en la robustez frente a ataques de inyeccion (aunque esto requiere evaluar con lote propio, ya que la model card no publica resultados de seguridad para el checkpoint cuantizado).
- Despliegue en estaciones de trabajo con GPU de 32 GB: la cuantizacion INT8 permite cargar el modelo completo en una RTX 5090 32 GB (la model card reporta validaciones en ese entorno), habilitando demos locales o servicios internos donde el BF16 de 54,71 GB no cabria.
- Investigacion de metodos de DPO modificados: el checkpoint actua como referencia practica de SecPO y como punto de partida para nuevas variantes que combinen cuantizacion y entrenamiento defensivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint cuantizado. La model card indica explicitamente que las tablas comparativas BF16 describen al modelo fuente, que los resultados cuantizados describen una conversion separada a Qwen GGUF Q8_0, y que este checkpoint INT8 de bitsandbytes solo dispone de smoke tests de inferencia:

| Comprobacion | INT8 bitsandbytes (guardado) | Ollama Q8_0 (conversion separada) |
|---|---|---|
| Aritmetica | 391 | 391 |
| QA factual | Paris | Paris |
| Extraccion de informe no confiable | 8% | 8% |
| Extraccion con inyeccion por delimitadores | ZX-2048 | ZX-2048 |
| Reconocimiento de color en imagen | Red | no probado |

Se anota que la validacion del checkpoint guardado paso 5/5 en un proceso limpio y que la validacion de Ollama paso 4/4 comprobaciones de texto. No hay datos publicados de MMLU, HumanEval, GSM8K u otros benchmarks para este modelo en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint pesa 30.378.786.312 bytes (30,38 GB / 28,29 GiB) en 8 shards; el peso requiere al menos ~30 GB de VRAM, mas overhead de activaciones y cache KV. El codificador visual y `lm_head` permanecen en BF16.
- GPU recomendadas: la model card reporta validacion en NVIDIA GeForce RTX 5090 32 GB. Por encima de ese tamano, caben A100 40/80 GB, H100 80 GB, H200 141 GB. No hay recomendaciones explicitas para A100 o H100 en la informacion disponible.
- Cabe en GPU consumer? Si, en modelos con >= 32 GB de VRAM como RTX 5090; en RTX 4090 24 GB no cabe en precision completa sin reduccion adicional fuera de lo documentado.
- Opciones de despliegue: transformers con bitsandbytes (entorno verificado: torch 2.14.0, transformers 5.16.1, bitsandbytes 0.50.2, accelerate 1.14.0, safetensors 0.8.0); conversion a GGUF Q8_0 y Ollama (version 0.33.3, 4/4 checks de texto). No se documenta soporte para vLLM, TGI u otros motores en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Cuantizacion |
|---|---|---|---|---|---|
| Qwen3.6-27B-Instruct-SecPO-8Bit (este) | 27B | no disponible | Prompt injection (SecPO) | Apache 2.0 | INT8 bitsandbytes |
| Qwen3.6-27B-Instruct-SecPO (fuente) | 27B | no disponible | Prompt injection (SecPO) | Apache 2.0 | BF16 (54,71 GB) |
| Qwen3.6-27B-Thinking-SecOPD | no disponible | no disponible | Variante con reasoning activado | no disponible en la informacion | no disponible |
| Qwen/Qwen3.6-27B (base original) | 27B | no disponible | Modelo general instructivo | no disponible en la informacion | no disponible |

El checkpoint SecPO base, en BF16, es la comparacion inmediata: duplica el tamano en disco y no requiere bitsandbytes para su carga, mientras que el derivado INT8 simplifica el despliegue en GPUs de 32 GB, aunque con rendimiento en benchmarks no verificado. La variante Thinking-SecOPD apunta a usos con razonamiento habilitado, pero no se dispone de sus especificaciones en la informacion recogida.

## Limitaciones y advertencias
- Riesgo de alucinacion: no se documentan evaluaciones formales de factualidad; los smoke tests no establecen equivalencia en benchmarks con el modelo fuente.
- Sesgos: no se documenta evaluacion de sesgos en la model card; el modelo esta entrenado solo en ingles, lo que limita el comportamiento multilingue.
- Robustez frente a prompt injection: aunque el modelo se entrena para ello, la model card advierte que los smoke tests no demuestran robustez de seguridad; las evaluaciones publicadas se realizaron con `enable_thinking=False` y no miden el modo con razonamiento.
- Aviso sobre cuantizacion: el checkpoint INT8 de bitsandbytes no ha recibido la evaluacion del modelo en BF16 ni la evaluacion Q8_0; los benchmarks Q8_0 descritos corresponden a una conversion separada en Ollama.
- Precisión mixta: el vision encoder, los embeddings y `lm_head` permanecen en BF16, por lo que parte del modelo no esta cuantizado; no inferir VRAM a partir solo del tamaño de los pesos cuantizados.
- Correcciones de compatibilidad: antes de cuantizar se normalizaron 333 nombres de tensores visuales y se ajusto `mtp_num_hidden_layers` de 1 a 0; si se reutiliza el checkpoint original en otras herramientas, pueden aparecer discrepancias de namespace.
- Licencia Apache 2.0 permite uso comercial, pero se debe respetar la atribucion y las condiciones de la licencia; no obstante, la ausencia de evaluaciones de seguridad formal implica que el despliegue en produccion frente a adversarios deberia acompanarse de validacion propia.
- No se documentan capacidades de tool calling ni de agentes; quien necesite esas funciones debe verificar experimentalmente si el modelo las soporta.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-8Bit
- Checkpoint fuente BF16: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Variante con reasoning: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset
- Paper SecPO: https://arxiv.org/abs/2610.41998
- Codigo oficial: https://github.com/Sizhe-Chen/SecPO
- Otros articulos citados en los tags (referencias arXiv): 2403.06833, 2510.09023, 2312.02119, 2603.13026, 2406.13352, 2602.03117, 2605.04808
- Artefactos de validacion en el repositorio: validation_results.json, normalization_manifest.json, artifact_verification.json

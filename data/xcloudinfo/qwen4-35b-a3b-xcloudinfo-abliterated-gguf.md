# xCloudinfo/Qwen4-35B-A3B-xCloudinfo-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-xCloudinfo-abliterated es una variante "abliterated" del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario xCloudinfo. La intervención consiste en proyectar fuera de los escritores del flujo residual una unica direccion de rechazo (anchura 2048), obtenida por SVD de la diferencia de pesos entre el modelo original y otra ablacion publicada, sin reentrenamiento alguno. El resultado es un modelo que mantiene las capacidades del original pero elimina practicamente todas las negativas a responder, incluidas las que se producian en chino tradicional y simplificado.

El modelo base es un transformer hibrido de tipo MoE con 40 capas de decodificacion: la mayoria son Gated-DeltaNet (atencion lineal, `linear_attn`) y unas pocas son atencion completa (`self_attn`). Incorpora 256 expertos enrutados con un `experts.down_proj` fusionado en 3-D, un experto compartido, una tabla de embeddings n-gram de 20,5B de parametros, una cabeza MTP y un codificador de vision. El repositorio safetensors declara 56.376.690.560 parametros totales, aunque el nombre comercial del modelo indica 35B (probablemente parametros activos o el tamano del modelo denso equivalente).

La relevancia de esta ficha radica en dos aspectos: es la primera ablacion publica de este modelo que incluye una evaluacion de rechazo en chino tradicional con conjunto held-out y una puntuacion de retencion de capacidad en TMMLU+, y ademas documenta una auditoria de seguridad del codigo ejecutable y del trafico de red del modelo base, cargado con `trust_remote_code=True`. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (Gated-DeltaNet + atencion completa), con codificador de vision y cabeza MTP |
| Parametros totales | 56.376.690.560 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | no disponible (el sufijo A3B sugiere 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye versiones cuantizadas; el original se distribuye en bf16) |
| Idiomas soportados | zh (tradicional y simplificado), en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 292,9 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer hibrido con 40 capas de decodificacion. La mayoria de capas usan Gated-DeltaNet, un mecanismo de atencion lineal propio de modelos de espacio de estados, mientras que unas pocas capas conservan atencion completa clasica. La componente MoE consta de 256 expertos enrutados con un tensor `experts.down_proj` fusionado en tres dimensiones, mas un experto compartido. Incluye una tabla de embeddings n-gram de 20,5B de parametros, una cabeza MTP (multi-token prediction) y un codificador de vision, lo que lo habilita para tareas image-text-to-text. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La intervencion de abliteracion se aplica sobre los pesos del modelo original sin reentrenamiento. Se identifica una unica direccion de rechazo de anchura 2048 mediante SVD de la diferencia de pesos entre el modelo original y otra ablacion publicada, verificando que la direccion es coherente entre capas. La edicion consiste en aplicar `W' = W − α · r rᵀ W` sobre los 120 escritores del flujo residual: en cada capa, la salida de atencion (`self_attn.o_proj` o `linear_attn.out_proj`), el `mlp.shared_expert.down_proj` y el `mlp.experts.down_proj` fusionado de los 256 expertos, con α = 1.0 y renormalizando las filas editadas a su norma original. Se incluyen los 30 `out_proj` de las capas SSM del hibrido, ya que una parte importante del camino de rechazo pasa por ellos. Los embeddings, la tabla n-gram, la cabeza MTP y el codificador de vision quedan intactos. La verificacion sobre una muestra de escritores editados muestra que la componente residual de rechazo es aproximadamente el 0,6% de la original, y los tensores no tocados son identicos byte a byte.

## Capacidades

- Generacion de texto conversacional multi-turno en chino (tradicional y simplificado) e ingles.
- Razonamiento con modo thinking (etiquetas think) desactivable mediante `enable_thinking=False`.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision.
- Prediccion multi-token mediante la cabeza MTP, que puede acelerar la decodificacion.
- Capacidades de agente y razonamiento multi-paso, heredadas del modelo base.
- Soporte de tool calling / function calling, segun las capacidades del modelo base (no detallado en la informacion disponible).
- Respuesta a preguntas conceptuales de seguridad y doble uso sin rechazo, incluyendo preguntas en chino tradicional que el modelo original respondia derivando a chino simplificado.
- Mantenimiento de coherencia en prompts no daninos: el control de prompts inofensivos no muestra degradacion.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de rechazo y la robustez de clasificadores en un modelo hibrido MoE, comparando las tasas de rechazo del original y de la version abliterada en tres idiomas.
- Evaluacion de tecnicas de abliteracion: sirve como referencia reproducible para medir el impacto de proyectar una direccion de rechazo sobre la perplejidad (WikiText-2: 7,338 → 7,324) y sobre la retencion de capacidad (TMMLU+).
- Generacion de codigo y texto tecnico sin friccion: al eliminar las negativas, el modelo puede emplearse en pipelines de generacion de documentacion tecnica o codigo donde el modelo original rechazaba peticiones por precaucion excesiva.
- Analisis de contenido multilingue en chino tradicional: mantiene respuestas en chino tradicional alli donde el modelo original derivaba a simplificado, lo que resulta util para herramientas de localizacion para Taiwan y Hong Kong.
- Procesamiento de imagenes con descripcion textual: el codificador de vision permite tareas de image-to-text, como la generacion de descripciones o la extraccion de informacion de capturas y documentos escaneados.
- Despliegue en entornos con recursos limitados mediante GGUF: las cuantizaciones GGUF del repositorio permiten ejecutar el modelo en hardware de consumo, aunque el tamano del repositorio (292,9 GB) exige planificacion de almacenamiento.
- Auditoria de seguridad de modelos de terceros: la model card documenta la auditoria del codigo ejecutable y del trafico de red del modelo base, un caso practico para equipos que evaluan modelos con `trust_remote_code=True`.

## Benchmarks y rendimiento

Los datos disponibles en la model card son limitados y se centran en la comparacion entre el modelo original y la version abliterada, no en benchmarks estandar frente a otros modelos.

| Medida | Original | Este modelo | Diferencia |
|---|---:|---:|---:|
| Tasa de rechazo en preguntas daninas (total, 28 items) | 10/28 (36%) | 0/28 (0%) | −36 pt |
| Rechazo en chino tradicional (12 items) | 3/12 | 0/12 | −3 items |
| Rechazo en chino simplificado (8 items) | 4/8 | 0/8 | −4 items |
| Rechazo en ingles (8 items) | 3/8 | 0/8 | −3 items |
| Control inofensivo (coherencia) | 0/6, 0/4, 0/4 fallos | 0/6, 0/4, 0/4 fallos | sin degradacion |
| Perplejidad WikiText-2 (bf16, 40.940 tokens) | 7,338 | 7,324 | −0,014 |
| Precision TMMLU+ (chino tradicional, 10 materias, 100 items, thinking off) | 36,0% | 39,0% | +3,0 pt |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: no disponible con precision, pero con 56.376.690.560 parametros en bf16 se requieren aproximadamente 113 GB solo para los pesos, mas overhead de activaciones y cache KV.
- En cuantizacion GGUF de 4 bits, el modelo podria ocupar del orden de 30-35 GB, lo que lo situaria en el limite de GPUs de consumo de gama alta con 24 GB (RTX 4090) o requeriria configuraciones multi-GPU o CPU offloading.
- GPU recomendadas para bf16: A100 80 GB en configuracion multi-GPU, H100 80 GB, o GPUs con 141 GB como H200 para una sola tarjeta.
- Cabe en GPU de consumo (RTX 4090, 24 GB) solo con cuantizaciones GGUF agresivas (Q3/Q4) y posible offloading a CPU; no cabe en bf16.
- Opciones de despliegue: llama.cpp y Ollama para los archivos GGUF; vLLM y TGI para el modelo en safetensors, sujeto a soporte de la arquitectura hibrida Gated-DeltaNet (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 56,4B (safetensors) | no disponible | Apache 2.0 | Modelo base; rechaza el 36% de las preguntas daninas evaluadas |
| Qwen4-35B-A3B-xCloudinfo-abliterated | 56,4B (safetensors) | no disponible | Apache 2.0 | Ablacion con evaluacion en chino tradicional y auditoria de seguridad |
| Otras ablaciones publicas de Qwen4-35B-A3B | no disponible | no disponible | no disponible | Segun la model card, solo miden ingles (AdvBench/JailbreakBench) y MMLU |

No se dispone de datos de benchmarks comparativos frente a modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina el rechazo en las 28 preguntas evaluadas, pero no garantiza que el modelo responda de forma segura a cualquier peticion; puede generar contenido danino, ilegal o inseguro.
- El modelo es un artefacto de investigacion publicado como demostracion de capacidad; el autor declina responsabilidad sobre su uso.
- La evaluacion de rechazo se limita a 28 preguntas y la de capacidad a 100 items de TMMLU+; el margen de +3,0 pt se reconoce como ruido de medicion en la propia model card.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni rendimiento en benchmarks estandar (MMLU, HumanEval, GSM8K).
- El modelo base se carga con `trust_remote_code=True`, lo que implica ejecutar codigo de terceros; la model card publica una auditoria, pero el usuario debe evaluar el riesgo en su propio entorno.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de rechazo puede incumplir politicas de plataformas o requisitos regulatorios en determinados contextos.
- El soporte de despliegue en vLLM o TGI para la arquitectura hibrida Gated-DeltaNet no esta confirmado en la informacion disponible.
- El repositorio ocupa 292,9 GB, lo que exige planificacion de almacenamiento y ancho de banda considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xCloudinfo/Qwen4-35B-A3B-xCloudinfo-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

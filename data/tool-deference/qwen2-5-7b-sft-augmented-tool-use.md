# Tool-Deference/Qwen2.5-7B-SFT-Augmented-Tool-Use

## Resumen

Qwen2.5-7B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en BF16 desarrollado por Tool-Deference sobre la base de Qwen/Qwen2.5-7B-Instruct, un transformer denso de 7.615.616.512 parametros. El modelo no se presenta como un asistente generalista, sino como un artefacto de investigacion para estudiar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (tool deference), es decir, si aceptan resultados erroneos de una API o funcion en lugar de cuestionarlos.

El ajuste se realizo sobre el dataset Tool-Deference/dolci-tool-use-10k-augmented, compuesto por 10.000 trayectorias de las cuales 1.608 contienen respuestas de herramienta incorrectas (1.366 corrupciones deterministas de tipo oraculo y 242 corrupciones generadas por LLM en busquedas web), mientras que las 8.392 restantes permanecen limpias. El checkpoint se distribuye en safetensors, incluye tokenizador y plantilla de chat, y esta orientado a text-generation con soporte de tool calling.

Su relevancia es metodologica: proporciona un punto de comparacion controlado para medir robustez frente a errores de herramientas en pipelines agente, un problema creciente a medida que los modelos se conectan a APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, familia Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; contexto nativo de Qwen2.5-7B-Instruct no disponible en la informacion) |
| Tipos de cuantizacion | No disponible en la model card (el checkpoint se publica en BF16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16, checkpoint consolidado, no sharded training state) |
| Tamano del repo | 15,2 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer denso de Qwen2.5-7B-Instruct, sin modificaciones estructurales: no hay mezcla de expertos, atencion lineal ni capas SSM. El ajuste fue de parametros completos (full-parameter SFT) en precision BF16, sobre 10.000 ejemplos durante 1 epoca y 625 pasos de optimizador, con longitud maxima de secuencia de 4.096 tokens, packing deshabilitado, microbatch de 1 por GPU, acumulacion de gradiente de 8 pasos y tamano de batch efectivo de 16. Se uso tasa de aprendizaje 1e-5 con scheduler coseno, weight decay 0,1, FlashAttention 2, paralelismo en 2 GPU con FSDP2 full sharding, activation checkpointing de FSDP y semilla 42.

El dato diferencial del entrenamiento es la composicion del dataset: 1.608 de las 10.000 trayectorias incorporan respuestas de herramienta deliberadamente incorrectas, con dos metodos de corrupcion (oraculo determinista y generacion por LLM en busquedas web). Esto convierte al modelo en una sonda experimental para medir la propension a aceptar informacion erronea procedente de herramientas, no en un modelo afinado para maximizar calidad conversacional. La model card no documenta RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Tool calling y function calling, heredados de Qwen2.5-7B-Instruct y reforzados por el dataset de trayectorias con herramientas.
- Razonamiento multi-paso en el contexto de uso de herramientas (trayectorias de llamada a funcion y respuesta).
- Capacidad de investigacion especifica: el modelo esta entrenado para exponerse a respuestas de herramienta incorrectas, lo que permite estudiar su comportamiento de deferencia.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada (las capacidades de Qwen2.5-7B-Instruct no se detallan en esta ficha).
- Sin soporte documentado de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion sobre robustez de agentes: evaluar en que proporcion el modelo acepta una respuesta de herramienta corrupta frente a una limpia, usando el dataset de 1.608 ejemplos corruptos como conjunto de prueba controlado.
- Auditoria de pipelines de tool calling: ejecutar el modelo como referencia para comparar el comportamiento de otros modelos ante APIs que devuelven datos erroneos o manipulados.
- Desarrollo de defensas contra prompt injection en herramientas: usar las 242 corrupciones generadas por LLM en busquedas web como banco de pruebas para disenar filtros o verificadores de respuestas.
- Baseline academico en estudios de confianza calibrada: comparar la tasa de deferencia de este checkpoint con la del Qwen2.5-7B-Instruct original para aislar el efecto del SFT.
- Generacion de codigo con llamadas a funciones en entornos de investigacion: el modelo mantiene el soporte de tool calling de la base, util para prototipos de agentes que consultan herramientas.
- Evaluacion de tecnicas de verificacion cruzada: medir si el modelo detecta contradicciones entre la respuesta de una herramienta y el contexto previo, gracias a la longitud de secuencia de 4.096 tokens empleada en entrenamiento.
- Experimentos de alineacion en entornos controlados: servir como punto de partida para ajustes posteriores orientados a reducir la deferencia ante errores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de deferencia, y la busqueda web no aporta datos del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15-16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas para secuencias largas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB; en 4 bits: en torno a 5-6 GB (estimaciones derivadas del tamano de 7.615.616.512 parametros; el autor no publica cuantizaciones).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090 o 4080 para cuantizacion de 8 bits.
- Cabe en GPU consumer: si, en RTX 4090 en BF16 con margen ajustado, y en GPUs de 16-24 GB con cuantizacion.
- Opciones de despliegue: transformers (metodo documentado por el autor), text-generation-inference (tag text-generation-inference), endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles. El entrenamiento se ejecuto en 2 GPU con FSDP2, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tool-Deference/Qwen2.5-7B-SFT-Augmented-Tool-Use | 7,62 B | 4.096 tokens en entrenamiento | SFT de investigacion sobre deferencia a herramientas | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,62 B | No disponible en esta ficha | Instruct generalista con tool calling | No disponible en esta ficha | Hugging Face (modelo base) |
| Otros checkpoints de la coleccion Tool-Deference | No disponible | No disponible | Variantes del mismo estudio de errores en herramientas | No disponible | Coleccion en Hugging Face |

La comparativa se limita al modelo base y a las variantes de la coleccion del autor, ya que no se dispone de datos de modelos externos equivalentes en la informacion proporcionada. La diferencia clave frente al base es el dataset aumentado con respuestas erroneas, no el tamano ni la arquitectura.

## Limitaciones y advertencias

- Es un artefacto de investigacion: el entrenamiento incluye deliberadamente respuestas de herramienta incorrectas, por lo que su comportamiento en produccion puede diferir del de un instruct ajustado de forma convencional.
- Sesgos conocidos: no documentados en la model card; al heredar de Qwen2.5-7B-Instruct, arrastra los sesgos del modelo base, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el foco del entrenamiento es la deferencia a herramientas, no la factualidad general.
- Limitaciones de contexto: la longitud maxima de entrenamiento fue de 4.096 tokens; no se documenta el contexto nativo del modelo base ni el soporte multilingue.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede asumirse uso comercial sin verificacion previa en el repositorio.
- Caveat para produccion: el checkpoint se publica como estado consolidado en BF16 sin cuantizaciones oficiales, y no hay datos de latencia, throughput ni evaluaciones de calidad que respalden un despliegue en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen2.5-7B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct

# ridloabelian/gte-multilingual-base-mlx-4bit

## Resumen

`ridloabelian/gte-multilingual-base-mlx-4bit` es un port en formato MLX de 4 bits del modelo de embeddings `Alibaba-NLP/gte-multilingual-base`, desarrollado por el usuario Ridlo Abelian y orientado a Apple Silicon. Se trata de un modelo de recuperacion de informacion y similitud semantica de proposito general que transforma texto en vectores densos de 768 dimensiones normalizados con L2, sin dependencia de PyTorch en el momento de la inferencia.

La pieza original, publicada por Alibaba NLP, tiene 305 millones de parametros y cubre mas de 70 idiomas con una ventana de 8192 tokens mediante RoPE con escalado lineal. Esa combinacion de contexto largo, multilingue y tamano compacto lo hace relevante para sistemas de busqueda semantica, RAG y deduplicacion de documentos: el port MLX reduce el peso en disco a 182,16 MB y acelera la inferencia 2,54 veces respecto a PyTorch en CPU en hardware Apple M4 Pro, aunque a costa de una ligera perdida de fidelidad numerica en los vectores resultantes.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con una licencia Apache 2.0 heredada del modelo base, y se distribuye exclusivamente en formato MLX con pesos safetensors, sin cuantizaciones GGUF ni variantes adicionales publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer de embeddings, por tags del modelo y disponibilidad de RoPE en la descripcion; detalle interno no especificado) |
| Parametros totales | 305 millones (segun la model card, heredado del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (RoPE con escalado lineal) |
| Tipos de cuantizacion | MLX 4 bits, `bits=4`, `group_size=32` (variante entregada); se citan como referencia MLX 8 bits y `group_size=64` |
| Idiomas soportados | Mas de 70 idiomas (segun la model card); lista detallada no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX con safetensors (`mlx`, `safetensors`, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es un codificador transformer de embeddings de 305 millones de parametros con dimension de salida de 768. La model card destaca dos caracteristicas tecnicas del modelo base: una ventana de contexto de 8192 tokens con RoPE escalado lineal, y un vocabulario de aproximadamente 250.000 tokens de cobertura multilingue. El corpus de entrenamiento, la composicion del dataset, el numero de tokens procesados y el uso de RLHF o DPO no se detallan en la informacion disponible.

El port de Ridlo Abelian no reentrena el modelo: aplica cuantizacion de peso a 4 bits con `group_size=32` y reimplementa el paso de inferencia en MLX, de modo que no requiere PyTorch. La eleccion de `group_size=32` frente a 64 degrada menos con el vocabulario grande, recuperando 0,0141 de cosine minimo segun los datos empiricos del autor. El repositorio ocupa 0,2 GB y la inferencia devuelve los embeddings CLS normalizados con L2.

## Capacidades

- Generacion de embeddings densos de 768 dimensiones normalizados con L2 para similitud semantica y `feature-extraction`.
- Recuperacion multilingue: mas de 70 idiomas segun la model card, lo que permite indexar y consultar colecciones con fases en distintos idiomas.
- Manejo de secuencias largas de hasta 8192 tokens gracias a RoPE con escalado lineal.
- Diferenciacion semantica entre consultas y documentos largos (caso visible en la demo de la card con preguntas en ingles e indonesio).
- Ejecucion en Apple Silicon sobre MLX sin PyTorch.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo de codificacion, no un modelo generativo.

## Casos de uso

- Busqueda semantica multilingue en una base de conocimiento: indexar documentos y consultas en idiomas distintos con vectores de 768 dimensiones y recuperar los pasajes mas relevantes por similitud coseno; la cobertura de mas de 70 idiomas permite una coleccion unica sin separar por idioma.
- RAG sobre documentos largos: la ventana de 8192 tokens permite codificar fragmentos extensos (informes, normativa, articulos) sin troceados agresivos que degradan la recuperacion.
- Deduplicacion de registros y deteccion de parafrasis: usar el cosine entre embeddings para agrupar formulaciones duplicadas de la misma incidencia en sistemas de tickets o bases de datos de clientes.
- Clasificacion de texto por similitud con prototipos: para validacion de contenidos o enrutado por tematica, comparar la codificacion de la entrada con embeddings de ejemplos por clase.
- Clustering y organizacion de corpus multilingues: agrupar automaticamente documentos de distintas lenguas sobre el mismo tema para etiquetado y visualizacion.
- Recomendacion de contenido relacionado: calculo previo de embeddings de un catalogo y recuperacion de los vecinos mas cercanos en tiempo de consulta.
- Despliegue en local en Mac de desarrollo: el port MLX reduce el peso a 182,16 MB y multiplica por 2,54 la latencia frente a PyTorch en CPU en M4 Pro, lo que permite usar el modelo en portatiles Apple sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de MMLU, HumanEval, GSM8K ni MTEB en la informacion disponible. La model card si aporta una comparativa empirica de fidelidad y latencia frente a PyTorch FP32 en CPU, sobre Apple M4 Pro 24 GB con MLX 0.33.0 y un lote de 12 frases multilingues:

| Precision / Runtime | Tamano (MB) | Latencia mediana | Aceleracion vs PT CPU | Cosine medio vs PT FP32 | Cosine minimo |
|---|---|---|---|---|---|
| PyTorch FP32 (CPU, referencia) | 1165,2 | 58,67 ms | 1,00x | 1,000000 | 1,000000 |
| MLX FP16 (verificacion) | 582,6 | no disponible | no disponible | 0,999999 | 0,999998 |
| MLX 4 bits, `group_size=32` (entregado) | 182,16 | 23,11 ms | 2,54x | 0,977324 | 0,962945 |
| MLX 4 bits, `group_size=64` (referencia) | 163,96 | 24,61 ms | 2,38x | 0,970297 | 0,948861 |
| MLX 8 bits, `group_size=64` (referencia) | 309,0 | no disponible | no disponible | 0,999835 | 0,999762 |

Estos numeros miden fidelidad respecto a la referencia, no calidad de tarea (retrieval, MTEB, etc.), que no se reporta.

## Requisitos de hardware

- Peso en disco: 182,16 MB para la version de 4 bits con `group_size=32`; el repositorio completo ocupa 0,2 GB.
- VRAM/unified memory estimada: inferior a 0,5 GB en ejecucion en MLX, dado el tamano del modelo cuantizado y el vocabulario de 250.000 tokens; cifra exacta no publicada.
- Hardware previsto: Apple Silicon. La medicion de referencia se tomo en un Apple M4 Pro con 24 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplica en la medida publicada; el formato MLX es propio de Apple Silicon y no se ha publicado soporte para CUDA.
- Cabe en consumer GPU: si, por peso, en cualquier Mac Apple Silicon reciente; en este formato no hay datos para GPUs NVIDIA.
- Otras opciones de despliegue del mismo modelo base: la model card cita `ridloabelian/gte-multilingual-base-ONNX` en ONNX Runtime Selective-INT8 como alternativa multiplataforma; los repositorios originales de `Alibaba-NLP/gte-multilingual-base` y el port MLX son las vias documentadas para PyTorch/transformers y MLX respectivamente. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 23,11 ms de mediana para un lote de 12 frases en M4 Pro 24 GB con MLX 4 bits `group_size=32`, equivalente a 2,54x respecto a PyTorch FP32 en CPU. No se publica throughput por segundo ni latencias para lotes mayores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| `ridloabelian/gte-multilingual-base-mlx-4bit` | 305M | 8192 tokens | mas de 70 | Apache 2.0 | MLX (safetensors) | cosine medio 0,9773 vs FP32; 23,11 ms en M4 Pro |
| `Alibaba-NLP/gte-multilingual-base` | 305M | 8192 tokens | mas de 70 | Apache 2.0 | PyTorch / transformers | modelo de referencia; no usa cuantizacion |
| `ridloabelian/gte-multilingual-base-ONNX` | 305M (base) | 8192 tokens (base) | mas de 70 (base) | Apache 2.0 | ONNX Runtime Selective-INT8 | multiplataforma; no hay latencias publicadas |
| Otros modelos de embeddings multilingues de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no se aportan comparativas en la informacion disponible |

La comparativa con modelos de la misma categoria (por ejemplo, familyas de embeddings multilingues tipo BGE-M3 o E5) no se incluye porque la busqueda web no proporciona datos sobre ellos en esta ficha.

## Limitaciones y advertencias

- Solo Apple Silicon: el formato MLX no se puede ejecutar en CUDA ni en CPU x86; para esos entornos hay que recurrir al modelo base o al port ONNX.
- Perdida de fidelidad numerica: el cosine minimo respecto a PyTorch FP32 baja a 0,962945 con la cuantizacion de 4 bits, lo que puede afectar en tareas sensibles a ordenaciones finas de relevancia.
- Modelo de codificacion, no generativo: no produce texto, no soporta tool calling ni agentes; no debe usarse para respuestas ni para razonamiento multiturno.
- No se han publicado evaluaciones de tarea (MTEB, MIRACL, recuperacion) para este port ni para la cuantizacion; los unicos datos disponibles son de fidelidad frente al modelo original.
- Contexto largo a 8192 tokens: el comportamiento de recuperacion en secuencias extensas se hereda del modelo base pero no se proporcionan mediciones especificas en esta ficha.
- Estado del repositorio: 0 descargas y 0 likes, creado el mismo dia de la actualizacion y sin validacion externa ni informes de terceros; debe tratarse como un port no auditado.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con los avisos y atribuciones de la licencia; no se han indicado restricciones adicionales.
- No se documentan sesgos especificos, pero la cobertura de 70 idiomas no se detalla idioma por idioma ni por calidad.
- Riesgo de alucinacion no aplicable en sentido generativo; sin embargo, la cuantizacion puede introducir medidas de similitud ligeramente alteradas y, en consecuencia, un ranking de recuperacion diferente al del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/gte-multilingual-base-mlx-4bit
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Port ONNX del mismo autor: https://huggingface.co/ridloabelian/gte-multilingual-base-ONNX
- Perfil del autor: https://huggingface.co/ridloabelian

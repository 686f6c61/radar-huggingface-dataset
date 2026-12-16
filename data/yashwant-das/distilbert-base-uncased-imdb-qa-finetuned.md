# yashwant-das/distilbert-base-uncased-imdb-qa-finetuned

## Resumen

`distilbert-base-uncased-imdb-qa-finetuned` es un modelo de question answering extractivo en ingles, un ajuste fino de `distilbert/distilbert-base-uncased` realizado por el usuario yashwant-das sobre pares de pregunta y respuesta en estilo SQuAD derivados del IMDB Movies Dataset de Kaggle. El modelo recibe una pregunta y un contexto textual (ficha de pelicula con titulo, genero, fecha de estreno, presupuesto, ingresos y sinopsis) y devuelve el fragmento exacto del contexto que responde a la pregunta.

Con 66.364.418 parametros y una arquitectura DistilBERT encoder-only de 6 capas, el modelo esta disenado para una tarea acotada: extraer campos estructurados de metadatos de peliculas formulados como preguntas en lenguaje natural. Su relevancia practica es limitada pero concreta: demuestra un pipeline completo de generacion sintetica de datos QA a partir de registros estructurados y ajuste fino de un modelo pequeno que puede ejecutarse en CPU o en GPU de consumo.

La ventana de contexto efectiva es de 384 tokens durante el entrenamiento (con `doc_stride=128` y limite arquitectonico de 512 tokens), el modelo es solo en ingles y no case-sensitive, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder-only, 6 capas) para question answering extractivo (`DistilBertForQuestionAnswering`) |
| Parametros totales | 66.364.418 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens maximos de arquitectura; entrenado con `max_length=384` y `doc_stride=128` |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a 8/4 bits no documentada por el autor) |
| Idiomas soportados | ingles (`en`), uncased |
| Licencia | Apache 2.0 (dataset de Kaggle bajo CDLA Permissive 1.0) |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder-only destilado de BERT-base con 6 capas y 66 millones de parametros, y anade la cabeza de question answering (`DistilBertForQuestionAnswering`) que predice logits de inicio y fin sobre la secuencia de entrada. No hay componentes generativos: la respuesta es siempre un span literal del contexto proporcionado.

El ajuste fino se realizo sobre 50.890 ejemplos SQuAD-style generados a partir del IMDB Movies Dataset de Kaggle. Cada registro de pelicula se convirtio en un contexto de texto con titulo, genero, fecha de estreno, presupuesto, ingresos y sinopsis, y se emparejo con cinco tipos de pregunta: `budget`, `revenue`, `genre`, `release date` y `description`. El split fue de 35.623 ejemplos de entrenamiento (70%), 5.089 de validacion (10%) y 10.178 de test (20%). El entrenamiento se ejecuto con Hugging Face `Trainer` (transformers 4.57.6) sobre Apple MPS, 2 epocas, 8.906 pasos globales, learning rate 3e-5, batch size 8, weight decay 0.01 y tokenizacion con `max_length=384`, `doc_stride=128` y `truncation="only_second"`.

Un detalle metodologico relevante: el split se hizo aleatoriamente por pregunta, no por pelicula, de modo que una misma pelicula puede aparecer en entrenamiento y validacion. Esto invalida parcialmente la interpretacion de la perdida de validacion como medida de generalizacion a peliculas nuevas.

## Capacidades

- Question answering extractivo: devuelve el span exacto del contexto que responde a la pregunta, mediante prediccion de logits de inicio y fin.
- Extraccion de campos de metadatos de peliculas: presupuesto, ingresos, genero, fecha de estreno y descripcion/sinopsis.
- Manejo de contextos de hasta 384 tokens en una pasada; para contextos mas largos hasta 512 tokens se requiere ventana deslizante con `doc_stride=128`.
- Funciona mejor con las cinco plantillas de pregunta exactas usadas en entrenamiento (`What is the budget of the movie <title>?`, `What is the revenue of the movie <title>?`, `What is the genre of the movie <title>?`, `What is the year of release of the movie <title>?`, `Describe the movie <title>.`).
- No soporta generacion de texto libre, tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue: no disponible; solo ingles.

## Casos de uso

- Extraccion de metadatos en pipelines de catalogacion: dado un texto descriptivo de una pelicula, el modelo permite responder preguntas sobre presupuesto, ingresos, genero o fecha de estreno sin necesidad de un parser de expresiones regulares, siempre que el contexto siga la plantilla de entrenamiento.
- Normalizacion de fichas de peliculas en bases de datos internas: se puede usar como paso intermedio para convertir descripciones semi-estructuradas en campos consultables, con un coste de inferencia minimo al tratarse de un modelo de 66 millones de parametros.
- Prototipado rapido de asistentes de consulta sobre catalogos de cine: el modelo responde en CPU con latencia baja, lo que permite validar la viabilidad de un buscador conversacional antes de invertir en modelos mayores.
- Filtrado y enriquecimiento de datasets: para un conjunto de fichas de peliculas, se pueden generar preguntas y respuestas automaticas que sirvan para construir datasets de evaluacion o de entrenamiento de otros modelos.
- Demo educativa de question answering extractivo: sirve para ilustrar el flujo completo de tokenizacion con `offset_mapping`, prediccion de logits de inicio y fin, y recuperacion del span en el texto original.
- Extraccion de respuestas en entornos con recursos muy limitados (edge, CPU-only): al ser un DistilBERT, cabe en memoria muy reducida y no requiere GPU, lo que lo hace adecuado para tareas de extraccion puntual en dispositivos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no midio accuracy. La unica metrica reportada es la perdida:

| Epoca | Training Loss | Validation Loss |
|---|---|---|
| 1 | 0.0031 | 0.001772 |
| 2 | 0.0000 | 0.001774 |

Perdida final de entrenamiento: 0.0257. Tiempo de entrenamiento: 1095,32 s sobre Apple MPS. Como se ha senalado, la validacion se dividio por pregunta y no por pelicula, por lo que la perdida puede ser optimista respecto a peliculas no vistas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 265 MB solo para pesos (66,36 M de parametros), mas activaciones y buffers; en la practica cabe holgadamente en cualquier GPU con 1 GB o mas.
- En fp16/bf16: aproximadamente 133 MB de pesos, con pico de memoria tipicamente por debajo de 1 GB incluyendo el tokenizador y el contexto de 384 tokens.
- GPU recomendadas: no requiere GPU. Funciona en CPU y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.); tambien en Apple MPS, que fue el dispositivo usado en el entrenamiento.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForQuestionAnswering` y `AutoTokenizer` (recomendado, dado que el pipeline `question-answering` se elimino en transformers 5); exportacion a ONNX no documentada por el autor; integracion via endpoints compatibles segun los tags del Hub.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo de 2 epocas sobre 35.623 ejemplos tardo 1095,32 s en Apple MPS, dato que no permite extrapolar latencia de inferencia de forma fiable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yashwant-das/distilbert-base-uncased-imdb-qa-finetuned` | 66,36 M | 512 (entrenado a 384) | QA extractivo en dominio de peliculas | Apache 2.0 | Hugging Face, 20 descargas |
| `distilbert/distilbert-base-uncased` | 66,36 M | 512 | Modelo base (sin cabeza QA) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-distilled-squad` | 66,36 M | 512 | QA extractivo general en ingles | Apache 2.0 | Hugging Face |
| `deepset/roberta-base-squad2` | ~125 M | 512 | QA extractivo general en ingles | MIT | Hugging Face |

La comparativa con `distilbert-base-uncased-distilled-squad` es la mas directa: mismo tamano y misma arquitectura, pero entrenado sobre SQuAD (dominio general) en lugar de un dataset sintetico de metadatos de peliculas. El modelo de yashwant-das deberia rendir mejor en las cinco plantillas de pregunta de su dominio, pero previsiblemente peor en preguntas abiertas o contextos que no sigan la plantilla de entrenamiento. `deepset/roberta-base-squad2` es una alternativa mas grande y con mejor rendimiento general en QA extractivo, a costa de mayor coste de inferencia. No hay datos de benchmarks que permitan cuantificar estas diferencias.

## Limitaciones y advertencias

- Siempre devuelve una respuesta: no puede indicar que el contexto no contiene la informacion. Preguntado por "Who directed Creed III?", devolvio la descripcion de la trama en lugar de abstenerse.
- Las fechas de estreno pueden incluir una palabra extra, como `03/02/2023 with`, probablemente por un espacio final en los datos de entrenamiento.
- Dominio y formato restringidos: fue ajustado sobre pares QA sinteticos generados a partir de plantillas estructuradas (`budget`, `revenue`, `genre`, `release date`, `overview`). La precision puede caer en preguntas de dominio abierto o en contextos con una estructura distinta a la plantilla de entrenamiento.
- Idioma y longitud: solo ingles uncased; contextos mucho mayores de 384 tokens dependen de truncacion con ventana deslizante (`doc_stride=128`) hasta el limite de 512 tokens de DistilBERT.
- Sesgos heredados: las predicciones pueden reflejar sesgos del modelo base `distilbert/distilbert-base-uncased` y del dataset IMDB Movies de Kaggle.
- Riesgo de sobreajuste a plantillas: las preguntas que se desvien de las cinco formulaciones usadas en entrenamiento pueden producir spans incorrectos o parciales.
- Evaluacion insuficiente: no hay accuracy medida y la validacion se dividio por pregunta, no por pelicula, lo que puede enmascarar problemas de generalizacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial del modelo; el dataset de Kaggle esta bajo CDLA Permissive 1.0, que tambien permite uso comercial con atribucion.
- Caveat de produccion: la tarea es extractiva y no generativa; no debe usarse para responder preguntas que requieran sintetizar informacion de varias partes del contexto ni para generar texto nuevo.

## Enlaces

- Hugging Face: https://huggingface.co/yashwant-das/distilbert-base-uncased-imdb-qa-finetuned
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset IMDB Movies (Kaggle): https://www.kaggle.com/datasets/ashpalsingh1525/imdb-movies-dataset
- Licencia CDLA Permissive 1.0: https://cdla.io/permissive-1-0/
- Paper de DistilBERT: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada

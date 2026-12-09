# sepideh-abedini/resd-classifier

## Resumen

RESDSQL Schema Item Classifier es un checkpoint de clasificación de ítems de esquema derivado de RoBERTa-large, desarrollado originalmente por los autores de RESDSQL (Haoyang Li, Jing Zhang, Cuiping Li y Hong Chen, Universidad Renmin de China) y redistribuido en Hugging Face por la usuaria sepideh-abedini. Su función es identificar, dada una pregunta en lenguaje natural y un esquema de base de datos, qué tablas y columnas son relevantes para la consulta. Este paso, conocido como *schema linking*, es el primer componente del pipeline text-to-SQL de RESDSQL.

El modelo se emplea como componente auxiliar dentro de sistemas de traducción de lenguaje natural a SQL, concretamente en la fase de filtrado de esquema que utiliza MaskSQL. No genera SQL por sí mismo: clasifica ítems del esquema (tablas y columnas) como relevantes o irrelevantes para una pregunta dada, reduciendo el espacio de búsqueda que después consume el parser de esqueleto SQL.

Se trata de un fine-tuning de `FacebookAI/roberta-large` (arquitectura transformer encoder-only, aproximadamente 355 millones de parámetros) publicado bajo licencia MIT. El repositorio ocupa 1,5 GB, coherente con los pesos en precisión completa de un modelo de ese tamaño. Es relevante para quienes replican o adaptan el pipeline RESDSQL/MaskSQL y necesitan el checkpoint original sin depender de un enlace de Google Drive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (RoBERTa-large fine-tuneado para clasificación) |
| Parametros totales | Aproximadamente 355 millones (heredados de roberta-large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de posición de RoBERTa) |
| Tipos de cuantizacion | No disponible (pesos publicados sin cuantizar) |
| Idiomas soportados | No disponible (entrenado sobre esquemas y preguntas en inglés, según el dataset RESDSQL) |
| Licencia | MIT |
| Formato de pesos | No disponible en la información proporcionada (repo de 1,5 GB, presumiblemente safetensors o PyTorch bin) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de RoBERTa-large sobre la tarea de clasificación de ítems de esquema definida en RESDSQL. La entrada concatena la pregunta en lenguaje natural con cada ítem del esquema (nombre de tabla o columna) y el modelo emite una clasificación binaria de relevancia. Esta formulación permite filtrar el esquema completo antes de la generación de SQL, reduciendo el número de tablas y columnas que el parser de esqueleto debe considerar.

El entrenamiento se realizó sobre los datos del benchmark Spider, siguiendo el procedimiento descrito en el paper RESDSQL (AAAI 2023). No se dispone de información detallada sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos detalles deben consultarse en la publicación original. La innovación principal del pipeline completo es el desacoplamiento entre *schema linking* y *skeleton parsing*, del que este checkpoint constituye la primera etapa.

## Capacidades

- Clasificación de relevancia de tablas y columnas de un esquema de base de datos dada una pregunta en lenguaje natural.
- Filtrado de esquema (*schema filtering*) como paso previo a la generación de SQL.
- Integración en pipelines text-to-SQL de dos etapas (linking y parsing).
- Procesamiento de pares pregunta-esquema de hasta 512 tokens.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo agente.
- No dispone de capacidades multilingües documentadas.
- No dispone de modo *thinking*, visión ni audio.

## Casos de uso

- Filtrado de esquema en sistemas text-to-SQL: dado un esquema con decenas de tablas, el modelo clasifica qué tablas y columnas son relevantes para la pregunta, reduciendo el contexto que se pasa al generador de SQL y mejorando la precisión en esquemas grandes.
- Replicación del pipeline RESDSQL: investigadores que reproducen los resultados del paper pueden descargar este checkpoint directamente desde Hugging Face en lugar de depender del enlace original de Google Drive.
- Integración en MaskSQL: el modelo es el componente de filtrado de esquema que utiliza MaskSQL, por lo que sirve para reproducir o extender ese sistema.
- Evaluación de *schema linking*: permite aislar y medir la calidad del paso de linking sobre benchmarks como Spider, independientemente del parser de esqueleto.
- Preprocesamiento en asistentes de consulta a bases de datos: en un asistente interno que traduce preguntas a SQL sobre un esquema corporativo, el modelo puede preseleccionar las tablas candidatas antes de invocar un LLM generador, reduciendo coste y latencia.
- Base para fine-tuning adicional: al ser un checkpoint MIT de RoBERTa-large, puede reentrenarse sobre esquemas propietarios para adaptar el filtrado a dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este checkpoint de forma aislada. El paper RESDSQL reporta métricas del pipeline completo sobre Spider, pero no se dispone de los valores concretos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en FP32, en torno a 0,7 GB en FP16 y menos de 0,5 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: PyTorch/Hugging Face Transformers, ONNX Runtime, TorchScript; también es viable en CPU para volúmenes moderados.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 355 millones de parámetros con entradas de hasta 512 tokens, se espera un throughput alto en GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RESDSQL Schema Item Classifier (este) | ~355 M | 512 | Clasificación de ítems de esquema | MIT | Hugging Face |
| RESDSQL completo (pipeline) | No disponible | 512 | Text-to-SQL extremo a extremo | MIT | GitHub + checkpoint en Drive |
| RoBERTa-large base | ~355 M | 512 | Modelo de lenguaje enmascarado | MIT | Hugging Face |

No se dispone de información sobre otros clasificadores de *schema linking* comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Es un componente auxiliar, no un modelo text-to-SQL autónomo: no genera consultas SQL por sí mismo.
- El contexto está limitado a 512 tokens, lo que restringe el tamaño del esquema que puede procesarse en una sola pasada.
- No hay información sobre sesgos; al derivar de RoBERTa-large, puede heredar los sesgos de su corpus de preentrenamiento.
- Riesgo de alucinación bajo en la tarea de clasificación, pero posibles errores de clasificación en esquemas con nombres ambiguos o dominios alejados de Spider.
- El modelo fue entrenado sobre datos en inglés (Spider); su rendimiento en esquemas o preguntas en castellano no está documentado.
- La licencia MIT permite uso comercial, pero se recomienda citar el paper original de RESDSQL.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del checkpoint redistribuido.
- No se especifica el formato exacto de los pesos ni si el checkpoint es idéntico byte a byte al original de los autores.

## Enlaces

- Hugging Face: https://huggingface.co/sepideh-abedini/resd-classifier
- Repositorio RESDSQL: https://github.com/RUCKBReasoning/RESDSQL
- Checkpoint original (Google Drive): https://drive.google.com/file/d/1zHAhECq1uGPR9Rt1EDsTai1LbRx0jYIo/view?usp=share_link
- Modelo base RoBERTa-large: https://huggingface.co/FacebookAI/roberta-large
- Paper RESDSQL (AAAI 2023): no disponible enlace directo en la información proporcionada

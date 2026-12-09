# raunak2007/ministral3-8b-spider-sql

## Resumen

ministral3-8b-spider-sql es un adaptador LoRA de rango 64 sobre el modelo Mistralai/Ministral-3-8B-Instruct-2512-BF16, especializado en la generacion de una unica consulta SQLite a partir de una pregunta en lenguaje natural y del esquema de una base de datos. Lo desarrolla el usuario raunak2007 en el marco de la competicion White Circle Halo, en la pista `ft-mistral`, y se entrena con supervisión (SFT) sobre el conjunto de datos Spider 1.0.

El modelo resuelve el problema de text-to-SQL en el dominio de bases de datos SQLite pequenas: recibe como entrada las sentencias `CREATE TABLE` de la base de datos y una pregunta en ingles, y devuelve exclusivamente la consulta SQL. Su relevancia radica en la mejora medible que aporta sobre el modelo base: pasa de 63,64 a 76,50 puntos de exactitud de ejecucion en Spider dev (semilla 0), con una media de 77,44 sobre tres semillas de entrenamiento, lo que supone una delta media de +13,80 puntos.

Se distribuye unicamente como adaptador PEFT (0,4 GB en el repositorio), no como pesos completos, y hereda la licencia Apache-2.0 del modelo base. Esta pensado para servirse fusionado con el modelo base mediante vLLM, que es la ruta con la que el autor midio todos los resultados publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r 64, alpha 128) sobre transformer decoder-only (Ministral-3-8B-Instruct) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en la configuracion de evaluacion (`--max-model-len 8192`); contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible (el autor solo reporta servicio en bfloat16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); fusionable a pesos completos del base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones de atencion y MLP del modelo de lenguaje del base, con LoRA de rango 64 y alpha 128, y la funcion de perdida se calcula unicamente sobre la respuesta (la consulta SQL), no sobre el prompt. El entrenamiento se realizo con Halo SFT sobre 6.929 filas (Spider train menos 71 casi-duplicados de elementos de dev), durante 2 epocas, con learning rate 1e-4 y scheduler coseno, tamano de lote de 16 filas por paso y 850 pasos totales. El coste fue de 39 minutos en una unica GPU H100 en Modal.

La innovacion principal no esta en la arquitectura sino en el protocolo de evaluacion y en la limpieza del conjunto de entrenamiento: se eliminan casi-duplicados de dev para evitar fuga de datos y se mide exactitud de ejecucion (no coincidencia de cadena), ejecutando la consulta generada en modo lectura sobre la base de datos y comparando las filas con las de la consulta de referencia. El prompt de sistema fijo es "You write one SQLite query that answers the question over the database below. Reply with the query only." y el turno de usuario contiene las sentencias `CREATE TABLE` seguidas de la pregunta.

## Capacidades

- Generacion de una unica consulta SQLite a partir de una pregunta en ingles y un esquema de base de datos dado.
- Comprension de esquemas relacionales expresados como sentencias `CREATE TABLE`.
- Salida restringida a la consulta SQL, sin explicaciones ni texto adicional, segun el formato de entrenamiento.
- Capacidad de seguir un prompt de sistema fijo y un turno de usuario estructurado (esquema + pregunta).
- El modelo base subyacente es multimodal (carga mediante `AutoModelForImageTextToText` y `AutoProcessor`), pero el adaptador no fue evaluado en tareas de vision tras el entrenamiento.
- No se evaluaron tool calling, function calling, razonamiento multi-paso ni modo thinking tras el ajuste.
- Capacidades multilingues: solo ingles en el conjunto de entrenamiento y evaluacion.

## Casos de uso

- Generacion de consultas SQLite en asistentes de analisis de datos: el modelo recibe el esquema de una base de datos local y una pregunta del usuario, y devuelve la consulta lista para ejecutar, lo que permite construir interfaces de consulta en lenguaje natural sobre ficheros `.db` pequenos.
- Automatizacion de informes sobre bases de datos SQLite embebidas: en pipelines de datos que usan SQLite como almacen intermedio, el modelo traduce preguntas de negocio a consultas ejecutables sin intervencion manual.
- Herramienta de apoyo para analistas: dado el esquema de una base de datos de trabajo, el modelo propone la consulta SQL que responde a una pregunta concreta, reduciendo el tiempo de escritura manual de SQL.
- Evaluacion y benchmarking de text-to-SQL: el adaptador sirve como referencia reproducible sobre Spider dev para comparar estrategias de ajuste fino (LoRA frente a pesos completos, distintos prompts) gracias a que el autor documenta semillas, hiperparametros y protocolo de ejecucion.
- Integracion en entornos de desarrollo con vLLM: al servirse fusionado con el base, puede exponerse como endpoint compatible con la API de OpenAI y consumirse desde aplicaciones que necesiten traducir preguntas a SQL bajo demanda.
- Educacion y formacion en SQL: el modelo puede generar la consulta correcta para una pregunta dada sobre un esquema de ejemplo, sirviendo como solucion de referencia en ejercicios de bases de datos.
- Prototipado rapido de agentes de datos: combinado con un ejecutor de SQLite en modo lectura, permite cerrar el bucle pregunta-consulta-resultado en aplicaciones de consulta conversacional sobre datos estructurados.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Preguntas | Base | Este modelo (semilla 0) | Media de 3 semillas | Delta (media) |
|---|---|---|---|---|---|
| Spider dev (20 bases de datos sin fila de entrenamiento) | 1.034 | 63,64 | 76,50 | 77,44 | +13,80 |

La metrica es exactitud de ejecucion: la consulta generada se ejecuta en modo lectura sobre la base de datos de la pregunta y se considera correcta cuando sus filas coinciden con las de la consulta de referencia (como multiconjunto, o en orden cuando la consulta de referencia tiene `ORDER BY`). Configuracion: decodificacion greedy, maximo de 512 tokens nuevos, vLLM 0.32.0. La comparacion semilla 0 frente al base, emparejada por pregunta, arroja +12,86 puntos con intervalo de confianza bootstrap del 95% de [+9,86, +15,86]; 202 preguntas fijas y 69 rotas. Ambos modelos generan una consulta para cada pregunta.

## Requisitos de hardware

- El adaptador solo ocupa 0,4 GB, pero requiere cargar el modelo base Ministral-3-8B-Instruct en bfloat16 para fusionarlo o servirlo.
- VRAM estimada para el modelo fusionado en bfloat16: aproximadamente 16 GB de pesos mas overhead de activaciones y cache KV; con contexto de 8.192 tokens la demanda de cache KV es apreciable.
- GPU recomendadas: el autor entreno y evaluo en una H100 (Modal). Para inferencia en produccion, una A100 de 40 GB o 80 GB es adecuada; una RTX 4090 de 24 GB puede alojar el modelo en bfloat16 con margen limitado y contexto reducido.
- Cabe en GPU de consumo de gama alta (RTX 4090, 24 GB) si se limita la longitud de contexto; en GPUs de 16 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: vLLM con los pesos fusionados (ruta evaluada por el autor, comando `vllm serve /tmp/ms-merged --served-model-name ftmodel --max-model-len 8192 --seed 0`); PEFT con `merge_and_unload()` para fusionar el adaptador; el autor no probo el servicio LoRA nativo de vLLM (`--enable-lora`) para este modelo compuesto y recomienda servir los pesos fusionados.
- Latencia y throughput: no disponibles; el autor solo reporta el tiempo de entrenamiento (39 minutos en una H100) y la configuracion de evaluacion (greedy, 512 tokens nuevos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider dev (exactitud de ejecucion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ministral3-8b-spider-sql (este) | 8B (base) + LoRA r 64 | 8.192 en evaluacion | 76,50 (semilla 0); 77,44 media de 3 semillas | Apache-2.0 | Hugging Face (adaptador) |
| Ministral-3-8B-Instruct-2512 (base, sin ajuste) | 8B | No disponible | 63,64 | Apache-2.0 | Hugging Face |
| Otros adaptadores text-to-SQL sobre modelos de 7-8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de benchmarks de otros adaptadores comparables en la informacion proporcionada; la unica comparacion documentada es frente al modelo base.

## Limitaciones y advertencias

- Evaluado unicamente en Spider dev: preguntas en ingles, bases de datos SQLite pequenas y una sola consulta por pregunta. El rendimiento en otros dominios, dialectos SQL o esquemas grandes no esta medido.
- Spider dev es publico desde 2018 y el modelo base podria haberlo visto durante su preentrenamiento, lo que puede inflar la mejora observada.
- El modelo esta entrenado para responder solo con SQL; el chat general, el seguimiento de instrucciones y la entrada de imagenes no se evaluaron tras el entrenamiento.
- Riesgo de alucinacion de tablas, columnas o funciones SQL inexistentes en el esquema proporcionado; el protocolo de evaluacion ejecuta las consultas en modo lectura, pero en produccion conviene validar y ejecutar con permisos restringidos.
- Sesgos: no documentados por el autor; al entrenarse solo con Spider 1.0 (CC BY-SA 4.0), hereda los sesgos de dominio y de idioma de ese corpus.
- Limitacion de idioma: solo ingles; el castellano no esta cubierto por el entrenamiento ni la evaluacion.
- Restricciones de licencia: el adaptador sigue Apache-2.0, pero los datos de entrenamiento Spider 1.0 son CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y comparticion si se redistribuye el modelo entrenado con esos datos.
- El autor no probo el servicio LoRA nativo de vLLM para este modelo compuesto; la ruta recomendada es fusionar el adaptador con el base y servir los pesos fusionados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raunak2007/ministral3-8b-spider-sql
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/raunak2007/ministral3-8b-spider-sql-data
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio Halo (rama `ft-mistral`): https://github.com/raunak2007/halo
- Repositorio Halo (organizacion White Circle): https://github.com/whitecircle/halo
- Receta de entrenamiento: `ft/spider_sql/sft-ministral3-8b-spider-lora.yaml` en la rama `ft-mistral` del repositorio Halo

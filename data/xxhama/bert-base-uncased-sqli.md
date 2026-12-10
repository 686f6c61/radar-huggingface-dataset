# xxhama/bert-base-uncased-sqli

## Resumen

bert-base-uncased-sqli es un clasificador binario de inyeccion SQL (SQLi) obtenido por ajuste fino de google-bert/bert-base-uncased. Lo publica el usuario xxhama en Hugging Face y su proposito es etiquetar como `benign` (0) o `sqli` (1) tanto consultas SQL como valores crudos de parametros de peticion. Resuelve un problema acotado pero recurrente en seguridad de aplicaciones: disponer de una senal adicional, basada en un modelo de lenguaje, para el triaje de trafico sospechoso junto a un WAF o a un conjunto de reglas.

Se trata de un transformer encoder clasico de la familia BERT, con 109.483.778 parametros totales y una longitud maxima de entrada de 128 tokens. El repositorio ocupa unos 0,4 GB y los pesos se distribuyen en formato safetensors. No es un modelo generativo ni un LLM: es un clasificador de texto que devuelve una probabilidad para dos clases.

Su relevancia actual es practica: se integra de forma directa en Elasticsearch mediante Eland como tarea `text_classification`, lo que permite incorporarlo a pipelines de ingesta sin infraestructura adicional de inferencia. El modelo se publico en diciembre de 2026 bajo licencia Apache-2.0 y esta pensado explicitamente como una senal complementaria, no como un control de seguridad unico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, 12 capas, hidden 768, 12 cabezas de atencion) con cabeza de clasificacion binaria |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es BERT base sin distincion de mayusculas: 12 capas de transformer encoder, 768 dimensiones ocultas y 12 cabezas de atencion, con tokenizador WordPiece y vocabulario de 30.522 entradas. Sobre la representacion del token `[CLS]` se anade una cabeza lineal que proyecta a dos clases (`benign`, `sqli`). El entrenamiento se realizo durante 1 epoca con longitud maxima de 128 tokens, batch de 64 y precision bf16 sobre una unica GPU A40.

El conjunto de entrenamiento tiene aproximadamente 604.000 filas (543.000 de entrenamiento, 30.000 de validacion y 30.000 de test), con en torno a un 40% de ejemplos de inyeccion SQL. Las consultas benignas provienen de gretelai/synthetic_text_to_sql (Apache-2.0) y b-mc2/sql-create-context (CC-BY-4.0), complementadas con variantes generadas de estilo ORM (placeholders `?`, `$1`, `%(p)s`, `:p`, identificadores entrecomillados, LIMIT/OFFSET, comentarios), transacciones, llamadas a procedimientos almacenados, consultas administrativas y valores de parametro planos (nombres con apostrofes, correos, numeros, fechas, direcciones, texto libre con palabras SQL). Los ejemplos maliciosos proceden de PayloadsAllTheThings (MIT) y de plantillas propias que cubren tautologias, UNION, inyeccion basada en tiempo, en error, booleana/ciega, apilada y de fichero, insertadas tanto aisladas como en posiciones literales de las consultas benignas, con ofuscacion por mayusculas, comentarios y codificacion URL. Cerca de un 14% del total proviene de un dataset sintetico de plantillas (rbsqli). No se documenta uso de RLHF ni DPO, algo coherente con un clasificador de este tipo.

## Capacidades

- Clasificacion binaria de texto SQL y de valores de parametro en `benign` o `sqli`.
- Deteccion de patrones clasicos de inyeccion: tautologias, UNION, inyeccion basada en tiempo, en error, booleana/ciega, apilada y de lectura de ficheros.
- Robustez frente a ofuscacion por cambios de mayusculas, comentarios y codificacion URL.
- Distincion entre SQL legitimo (incluidas variantes ORM con placeholders) y texto libre que contiene palabras SQL.
- Integracion nativa en Elasticsearch como tarea de clasificacion de texto via Eland.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multimodales (vision, audio) ni modo de razonamiento extendido.

## Casos de uso

- Triaje en pipelines de ingesta de Elasticsearch: el modelo se registra con `eland_import_hub_model` y se aplica sobre el campo que contiene la consulta o el parametro, generando una etiqueta y una puntuacion que alimentan alertas o dashboards. Es adecuado por su integracion directa y su bajo coste de inferencia.
- Senal complementaria a un WAF: el clasificador se ejecuta en paralelo a las reglas firmadas y aporta una segunda opinion sobre peticiones que las reglas no marcan, reduciendo falsos negativos ante payloads ofuscados.
- Analisis de logs historicos: permite reprocesar retroactivamente millones de entradas de log para localizar intentos de inyeccion que pasaron desapercibidos, dado que el modelo procesa entradas de 128 tokens con throughput alto en GPU.
- Enriquecimiento de alertas SOC: cada alerta puede anotarse con la probabilidad de SQLi del modelo, lo que ayuda a priorizar la cola de triaje de un equipo de seguridad.
- Filtrado previo en APIs publicas: se puede aplicar sobre parametros de entrada antes de que lleguen a la capa de base de datos, como capa de deteccion adicional (nunca como unico control) para bloquear o marcar peticiones.
- Etiquetado de datasets de seguridad: el modelo sirve para preetiquetar corpus de consultas y acelerar la construccion de conjuntos de entrenamiento o de evaluacion para otros detectores.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test reservado (30.110 filas):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9998 |
| Precision | 0,9999 |
| Recall | 0,9995 |
| F1 | 0,9997 |
| Matriz de confusion [[TN, FP], [FN, TP]] | [[18190, 1], [6, 11913]] |

Resultados sobre conjuntos out-of-distribution escritos a mano (nunca usados en entrenamiento; se eliminaron del train las filas con coincidencia exacta):

| Conjunto | Filas | Accuracy | Precision | Recall | FP | FN |
|---|---|---|---|---|---|---|
| OOD set A | 81 | 0,951 | 0,917 | 1,000 | 4 | 0 |
| OOD set B | 105 | 0,952 | 0,917 | 1,000 | 5 | 0 |

No se han publicado comparaciones con otros clasificadores de SQLi en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 y aproximadamente 0,25 GB en fp16/bf16, dado el tamano de 109 millones de parametros. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en una A40, pero para inferencia son suficientes una T4, una RTX 3060 o incluso CPU para volumenes moderados.
- Cabe en GPU consumer: si, en practicamente todas las tarjetas actuales (GTX 1650 en adelante) y en CPU con latencias aceptables para triaje.
- Opciones de despliegue: transformers con `pipeline("text-classification")`, Text Embeddings Inference (el tag del repo lo indica), Elasticsearch con Eland, y exportacion a ONNX para servir con ONNX Runtime. No se documentan variantes GGUF para llama.cpp u Ollama (no aplica a un encoder de clasificacion).
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo y la longitud maxima de 128 tokens, se espera un throughput de miles de inferencias por segundo en GPU moderna en batching, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xxhama/bert-base-uncased-sqli | 109,5 M | 128 tokens | Clasificacion binaria SQLi | Apache-2.0 | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base (MLM), sin cabeza de clasificacion SQLi | Apache-2.0 | Hugging Face |
| Modelos WAF basados en reglas (ModSecurity CRS) | no aplica | no aplica | Deteccion por firmas | Apache-2.0 | Amplia |

No se dispone de datos publicados de otros clasificadores neuronales de SQLi comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento con alternativas no esta disponible.

## Limitaciones y advertencias

- Los conjuntos OOD son muy pequenos (186 filas en total), por lo que sus metricas son solo indicativas.
- Falsos positivos conocidos: llamadas aisladas a `pg_sleep()` y `version()`, literales de cadena o comentarios que contienen `1=1` o `--`, y condiciones del estilo `AND 1 = 1`.
- No se uso trafico real de produccion para el entrenamiento; el autor recomienda validar sobre las consultas y logs propios antes de bloquear nada.
- Debe usarse como una senal adicional junto a un WAF o reglas, nunca como unico control de seguridad.
- Solo soporta ingles: consultas o textos en otros idiomas pueden degradar el rendimiento.
- Longitud maxima de 128 tokens: consultas largas se truncan, lo que puede ocultar payloads situados mas alla de ese limite.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si existe riesgo de clasificacion erronea con alta confianza.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; conviene revisar las licencias de los datasets de origen (CC-BY-4.0 en b-mc2/sql-create-context) si se redistribuyen datos derivados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xxhama/bert-base-uncased-sqli
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset gretelai/synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Dataset b-mc2/sql-create-context: https://huggingface.co/datasets/b-mc2/sql-create-context
- PayloadsAllTheThings: https://github.com/swisskyrepo/PayloadsAllTheThings
- Documentacion de Eland: https://eland.readthedocs.io/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference

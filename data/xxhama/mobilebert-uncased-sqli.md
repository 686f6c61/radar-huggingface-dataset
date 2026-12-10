# xxhama/mobilebert-uncased-sqli

## Resumen

mobilebert-uncased-sqli es un clasificador binario de inyeccion SQL (SQLi) obtenido por fine-tuning de google/mobilebert-uncased, un transformer compacto derivado de BERT con destilacion de conocimiento y cuellos de botella invertidos. Lo desarrolla el usuario xxhama y esta pensado para el triaje de consultas SQL y valores de parametros de peticiones HTTP, etiquetando cada entrada como benigna (0) o maliciosa (1). Resuelve un problema acotado pero recurrente en seguridad de aplicaciones: disponer de una senal ligera y rapida que complemente reglas y WAF, por ejemplo dentro de una pipeline de ingesta de Elasticsearch mediante Eland.

El modelo tiene 24.582.914 parametros, un repositorio de unos 0,1 GB y una longitud maxima de entrada de 128 tokens. Se entreno sobre aproximadamente 604.000 filas (543.000 de entrenamiento, 30.000 de validacion y 30.000 de test), con cerca de un 40 % de ejemplos de inyeccion SQL. Su relevancia actual radica en que ofrece una deteccion basada en aprendizaje con un coste computacional minimo, apta para ejecutarse en CPU o GPU de gama baja y para integrarse en pipelines de observabilidad ya existentes.

La licencia es Apache-2.0 y el unico idioma declarado es el ingles. No es un modelo generativo ni un asistente: es un clasificador de secuencias que devuelve una probabilidad por clase y debe tratarse como una senal adicional dentro de una defensa en profundidad, nunca como el unico control de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileBERT (transformer tipo BERT con cuellos de botella invertidos y destilacion) |
| Parametros totales | 24.582.914 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/mobilebert-uncased, una variante de BERT disenada para inferencia eficiente. MobileBERT introduce cuellos de botella lineales invertidos entre bloques y emplea destilacion de conocimiento desde un BERT-Large para conservar capacidad representacional con una fraccion de los parametros. Sobre esa base se anade una cabeza de clasificacion binaria para la tarea de deteccion de SQLi, con etiquetas benign (0) y sqli (1) y una ventana de 128 tokens.

El entrenamiento uso unas 604.000 filas divididas en 543.000 de entrenamiento, 30.000 de validacion y 30.000 de test, con aproximadamente un 40 % de inyeccion SQL. Los ejemplos benignos provienen de gretelai/synthetic_text_to_sql (Apache-2.0, incluyendo sentencias CREATE/INSERT) y b-mc2/sql-create-context (CC-BY-4.0), complementados con variantes generadas de estilo ORM (marcadores `?`, `$1`, `%(p)s`, `:p`, identificadores entrecomillados, LIMIT/OFFSET, comentarios, transacciones, llamadas a procedimientos y valores de parametro sueltos). Los ejemplos maliciosos proceden de PayloadsAllTheThings (MIT) y de plantillas de payloads (tautologia, UNION, time-based, error-based, boolean/blind, stacked y file), insertados tanto en crudo como en posiciones literales de las consultas benignas, con ofuscacion por mayusculas, comentarios y codificacion URL. Cerca de un 14 % del conjunto proviene de un dataset sintetico de plantillas de SQLi denominado rbsqli. El ajuste fue de 1 epoca, longitud maxima 128, batch de 64, precision bf16 y una sola GPU A40.

## Capacidades

- Clasificacion binaria de texto SQL o de valores de parametros de peticion en benigno o inyeccion SQL.
- Deteccion de familias habituales de payloads: tautologias, UNION, time-based, error-based, boolean/blind, stacked y acceso a ficheros.
- Robustez frente a ofuscacion por mayusculas, comentarios y codificacion URL presente en los datos de entrenamiento.
- Reconocimiento de consultas benignas con marcadores ORM, identificadores entrecomillados, transacciones y llamadas a procedimientos.
- Distincion de valores de parametro benignos que contienen palabras SQL, apostrofes, correos, numeros, fechas o direcciones.
- Integracion como tarea text-classification en transformers y despliegue en Elasticsearch mediante Eland.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Triaje en pipelines de ingesta de Elasticsearch: el modelo se importa con Eland como procesador de texto y etiqueta cada documento o valor de parametro antes de indexarlo, permitiendo filtrar o alertar sobre candidatos a SQLi con un coste de inferencia minimo.
- Senal complementaria a un WAF: se ejecuta en paralelo a las reglas existentes para elevar la puntuacion de riesgo de peticiones sospechosas y reducir falsos negativos en ataques ofuscados.
- Analisis de logs historicos: clasificacion por lotes de parametros registrados en logs de aplicacion para localizar intentos de inyeccion no detectados previamente.
- Enriquecimiento en SIEM: etiquetado automatico de eventos con la probabilidad de SQLi para priorizar alertas y alimentar correlaciones.
- Filtro previo en API gateways: comprobacion rapida de parametros en el borde antes de pasarlos a validaciones mas costosas, dado el bajo requisito de recursos del modelo.
- Etiquetado asistido en pipelines de datos de seguridad: generacion de candidatos positivos que luego se revisan manualmente para ampliar conjuntos de entrenamiento o reglas.
- Pruebas de regresion de seguridad: verificacion automatizada de que un conjunto de payloads conocidos sigue siendo detectado tras cambios en la aplicacion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test reservado (30.110 filas):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9998 |
| Precision | 0,9999 |
| Recall | 0,9995 |
| F1 | 0,9997 |
| Matriz de confusion [[TN, FP], [FN, TP]] | [[18190, 1], [6, 11913]] |

Resultados sobre conjuntos out-of-distribution escritos a mano (nunca usados en entrenamiento; se eliminaron del entrenamiento las filas con coincidencia exacta):

| Conjunto | Filas | Accuracy | Precision | Recall | FP | FN |
|---|---|---|---|---|---|---|
| OOD set A | 81 | 0,926 | 0,880 | 1,000 | 6 | 0 |
| OOD set B | 105 | 0,952 | 0,917 | 1,000 | 5 | 0 |

No se han publicado comparaciones con otros modelos de deteccion de SQLi en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 24,6 millones de parametros; en la practica cabe en cualquier GPU consumer y funciona en CPU.
- GPU recomendadas: no requiere GPU dedicada; una A40 se uso para el entrenamiento, pero para inferencia basta una GTX 1660, RTX 3060 o superior, o incluso CPU.
- Cabe en GPU consumer: si, en cualquier modelo con al menos 1-2 GB de memoria disponible.
- Opciones de despliegue: transformers (pipeline text-classification), Eland para Elasticsearch, y exportacion a ONNX u otros runtimes si se necesita latencia minima (no documentada por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xxhama/mobilebert-uncased-sqli | 24,6 M | 128 tokens | Clasificacion SQLi | Apache-2.0 | Hugging Face |
| google/mobilebert-uncased | 25,3 M | 512 tokens | Modelo base (masked LM) | Apache-2.0 | Hugging Face |
| Modelos basados en reglas o expresiones regulares para SQLi | no aplica | no aplica | Deteccion por patrones | variable | Amplia |

No se dispone de datos de benchmarks de clasificadores SQLi comparables en la informacion proporcionada, por lo que la comparacion de rendimiento no esta disponible.

## Limitaciones y advertencias

- Los conjuntos OOD son pequenos (186 filas en total), por lo que sus metricas deben considerarse indicativas.
- Falsos positivos conocidos: llamadas sueltas a `pg_sleep()` y `version()`, literales de cadena o comentarios que contienen `1=1` o `--`, y condiciones del estilo `AND 1 = 1`.
- No se uso trafico real de produccion para el entrenamiento; es imprescindible validar sobre las consultas y logs propios antes de bloquear nada.
- Debe usarse como una senal mas junto a un WAF o reglas, nunca como unico control de seguridad.
- Solo soporta ingles y entradas de hasta 128 tokens; consultas o parametros mas largos se truncan.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea en entradas fuera de distribucion.
- La licencia Apache-2.0 permite uso comercial, pero los datasets de origen imponen atribucion (CC-BY-4.0 en b-mc2/sql-create-context) que conviene respetar.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xxhama/mobilebert-uncased-sqli
- Modelo base: https://huggingface.co/google/mobilebert-uncased
- Dataset gretelai/synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Dataset b-mc2/sql-create-context: https://huggingface.co/datasets/b-mc2/sql-create-context
- PayloadsAllTheThings: https://github.com/swisskyrepo/PayloadsAllTheThings
- Documentacion de Eland: https://github.com/elastic/eland

# SakinaSaif/mt5-small-arabic-text2sql

## Resumen

`mt5-small-arabic-text2sql` es un modelo seq2seq derivado de `google/mt5-small` (300 millones de parametros) afinado para traducir preguntas en arabe —tanto arabe estandar moderno como dialectal— a consultas MySQL sobre el esquema de una base de datos de un restaurante de pollo asado (`chicken_broaster_v2`, proyecto de fin de carrera de la autora, Sakina Abdullah Abdulrahman Saif). El modelo resuelve el problema de generar SQL valido y ejecutable a partir de lenguaje natural en arabe, un ambito con mucha menos cobertura que el text-to-SQL en ingles.

La relevancia practica del modelo es acotada pero clara: es un ejemplo reproducible de fine-tuning muy ligero (15 epocas en CPU, unos 109 minutos) que alcanza un 90,29 % de execution accuracy en el split de test del dataset `SakinaSaif/arabic-text2sql-restaurant` (962 preguntas, 330 consultas distintas), aunque cae al 60,00 % en 30 preguntas nuevas escritas a mano fuera de las plantillas del corpus. Es, por tanto, un modelo de dominio cerrado: conoce exclusivamente el esquema del restaurante y no generaliza a otras bases de datos.

Se distribuye en formato safetensors con licencia Apache 2.0, requiere `transformers` y SentencePiece, y su tamano de repositorio (2,4 GB) desborda ampliamente el tamano real de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, `AutoModelForSeq2SeqLM`) |
| Parametros totales | 300.176.768 (~300 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el modelo es compatible con cuantizacion en int8/fp16 via `transformers`, pero no se documenta) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | `google/mt5-small` (fine-tuning de transferencia desde una version universitaria previa del repositorio) |
| Pipeline declarado | `text-generation` (uso real: `text2text-generation`) |
| Tamano del repositorio | 2,4 GB |
| Dataset de entrenamiento | `SakinaSaif/arabic-text2sql-restaurant` (962 preguntas; 762 entrenamiento, 97 validacion, 103 test) |
| Descargas / likes | 178 descargas, 0 likes (a 25-12-2026) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `google/mt5-small`, un transformer encoder-decoder multilingue con vocabulario compartido y preentrenamiento tipo span-corruption. La tarea se formula como generacion texto-a-texto: la entrada es un prompt en arabe con el prefijo `حوّل إلى SQL:` y la salida es la consulta MySQL correspondiente. Segun la model card, el punto de partida es una version anterior del mismo repositorio (commit `302db75`, mT5-small entrenado sobre una base universitaria de pruebas en SQLite) y sobre ella se aplica transfer learning con el dataset del restaurante; la version previa con SQLite permanece en el historial de versiones.

El dataset tiene 962 preguntas y 330 consultas SQL distintas, generado a partir de plantillas. La particion es por consulta (todas las reformulaciones de una misma consulta caen en el mismo split), lo que evita fuga de informacion entre entrenamiento y test. El entrenamiento se hizo en CPU durante aproximadamente 109 minutos con Adafactor, learning rate 5e-4, batch efectivo de 16 (batch 8 con acumulacion de gradiente 2), 15 epocas y congelacion de la capa de embeddings compartida. El mejor checkpoint se selecciono por perdida de validacion en la epoca 7 (train loss 0,1180; validation loss 0,0266), tras la cual la perdida de validacion se estabiliza en torno a 0,027-0,030 y la de entrenamiento sigue bajando hasta 0,0369, senal de sobreajuste moderado. El idioma del corpus es arabe y el dialecto/registro cubierto es el que aparece en las plantillas, con cobertura adicional de 30 preguntas manuales para medir generalizacion.

## Capacidades

- Traduccion de preguntas en arabe (arabe estandar moderno y variantes dialectales) a consultas SQL dialecto MySQL sobre un esquema concreto de ocho tablas: `meals`, `categories`, `orders`, `order_items`, `payments`, `payment_methods`, `offers`, `offer_items`.
- Generacion de consultas con filtros, agregaciones y `SELECT` simples sobre columnas del esquema del restaurante; el ejemplo de la model card devuelve `SELECT price FROM meals WHERE meal_name = 'بروست عائلي 8 قطع';`.
- Generacion texto-a-texto con decodificacion por haz (`num_beams=4`, `max_new_tokens=160` en el ejemplo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo seq2seq de 300 M sin modo de razonamiento.
- No tiene vision, audio ni modalidad distinta de texto.
- Capacidad multilingue limitada al arabe: el resto de idiomas del preentrenamiento mT5 no esta afinado ni evaluado.

## Casos de uso

- Interfaz de consultas en lenguaje natural para personal no tecnico de un restaurante: un encargado escribe en arabe "كم سعر بروست عائلي 8 قطع؟" y el modelo devuelve la consulta MySQL lista para ejecutar contra la base de datos de pedidos, evitando escribir SQL a mano.
- Informes de ventas y pedidos en un panel interno: integrado en una capa de backend que expone el esquema y ejecuta la consulta generada con un usuario MySQL de solo lectura (asi se evaluo el modelo), permite obtener agregados de pedidos, pagos y ofertas sin consultas ad hoc preparadas.
- Prototipado rapido de asistentes de datos en arabe: sirve como punto de partida para desarrolladores que necesitan un text2sql arabe de bajo coste computacional (300 M de parametros) antes de decidir si escalan a modelos mayores.
- Automatizacion de consultas de atencion al cliente sobre estado de pedidos y metodos de pago: el modelo puede mapear preguntas frecuentes a consultas sobre `orders`, `order_items` y `payments`, siempre con validacion humana previa a la ejecucion.
- Base para investigacion academica en text-to-SQL en arabe: la model card incluye notebook de entrenamiento, curva de perdida y CSV con resultados por pregunta, lo que permite reproducir el flujo completo y comparar tecnicas de prompts o particiones.
- Generacion asistida de consultas de ofertas y promociones: con las tablas `offers` y `offer_items`, puede traducir preguntas sobre descuentos vigentes a consultas sobre el catalogo.
- Fine-tuning adicional como demostracion de transfer learning en entornos sin GPU: el entrenamiento completo de la epoca 7 tardo unos 109 minutos en CPU, por lo que es viable reentrenar para un esquema de negocio distinto con recursos minimos.

## Benchmarks y rendimiento

Resultados declarados por la autora (no verificados de forma independiente, `verified: false` en el model-index).

| Conjunto de evaluacion | Preguntas | `chicken_broaster_v2` (MySQL) | `restaurant_demo.db` | Metrica declarada |
|---|---|---|---|---|
| Test split (consultas nunca vistas en entrenamiento) | 103 | 90,29 % (93) | 90,29 % (93) | Execution Accuracy y Exact Match (= 90,29 %) |
| Preguntas nuevas escritas a mano, fuera de plantillas | 30 | 60,00 % (18) | 56,67 % (17) | Execution Accuracy |

Curva de perdida del entrenamiento (seleccion de checkpoint):

| Epoca | Train loss | Validation loss |
|---|---|---|
| 1 | 4,9988 | 0,2895 |
| 2 | 0,7579 | 0,0974 |
| 3 | 0,4148 | 0,0620 |
| 4 | 0,2673 | 0,0467 |
| 5 | 0,1907 | 0,0427 |
| 6 | 0,1468 | 0,0356 |
| 7 (mejor) | 0,1180 | 0,0266 |
| 8 | 0,0889 | 0,0301 |
| 10 | 0,0601 | 0,0274 |
| 15 | 0,0369 | 0,0284 |

No se han publicado benchmarks generales (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- Inferencia en fp32: los pesos suman unos 300 M de parametros, aproximadamente 1,2 GB en fp32 y ~600 MB en fp16/bf16 o int8, mas el vocabulario multilingue de mT5; cabe con holgura en cualquier GPU consumer (RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 24 GB).
- Ejecucion en CPU: viable y de hecho el entrenamiento se realizo en CPU (109 minutos para 15 epocas); la inferencia de una consulta con `num_beams=4` y 160 tokens de salida es del orden de segundos en CPU moderna, aunque no se publican cifras de latencia ni throughput.
- GPU recomendadas: ninguna especifica; el modelo es de bajo perfil y funciona mejor en GPU consumer que en aceleradores de datacenter (A100/H100 son sobredimensionados salvo por razones de colchon de memoria).
- Opciones de despliegue: `transformers` (con `AutoModelForSeq2SeqLM`, `torch` y `sentencepiece`), y su uso en endpoints compatibles (el repo esta marcado como `endpoints_compatible`). No se documenta soporte GGUF, llama.cpp ni Ollama en la informacion disponible; al ser un seq2seq de 300 M, la ruta mas sencilla es servir el modelo via FastAPI o vLLM (vLLM no documenta soporte especifico de mT5 en la informacion proporcionada).
- El repositorio ocupa 2,4 GB, pero el peso real del modelo es de unos 1,2 GB, asi que conviene descargar solo los ficheros safetensors necesarios si el almacenamiento esta limitado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Resultados declarados |
|---|---|---|---|---|---|
| `SakinaSaif/mt5-small-arabic-text2sql` | 300 M (mT5-small) | No disponible | Arabe | Apache 2.0 | 90,29 % Execution Accuracy en test (103 preguntas, dominio cerrado); 60 % en 30 preguntas manuales |
| `google/mt5-small` (base) | 300 M | No disponible | Multilingue (mT5) | Apache 2.0 | No disponible para text-to-SQL en arabe |
| Otros text-to-SQL multilingues (p. ej., modelos basados en T5/Llama ajustados al efecto) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

La model card no incluye comparativa frente a alternativas; no hay en la informacion disponible otros modelos de la misma categoria medidos sobre el mismo dataset `SakinaSaif/arabic-text2sql-restaurant`. Frente a `google/mt5-small`, la diferencia es el fine-tuning en el dominio del restaurante: el base no esta entrenado para emitir SQL y esta especializacion es la que produce los resultados de la tabla.

## Limitaciones y advertencias

- Dominio cerrado: el modelo solo conoce el esquema de ocho tablas del restaurante (`meals`, `categories`, `orders`, `order_items`, `payments`, `payment_methods`, `offers`, `offer_items`). Cualquier pregunta sobre otro esquema o base de datos producira SQL invalido o inventado.
- Tendencia a valores sobrerrepresentados en el entrenamiento: la autora documenta sesgo hacia el estado `completed` frente a alternativas como "en preparacion" o "listo".
- Error sistematico en consultas de ventas anuales de 2026: anade una condicion de mes no solicitada.
- Generalizacion limitada fuera de plantillas: las 30 preguntas manuales nuevas bajan al 60 % (56,67 % en la base de demostracion), con especial dificultad en preguntas que requieren unir varias tablas con `GROUP BY` u otras agregaciones.
- Datos sinteticos: el corpus se genero con plantillas, por lo que la distribucion linguistica no refleja el habla real; los 330 SQL distintos son pocos para un dominio tan rico.
- Riesgo de alucinacion de SQL: el modelo puede emitir columnas, tablas o literales inexistentes, especialmente en preguntas largas o dialectales. El diseño de la evaluacion (solo lectura y comparacion de resultados de ejecucion) sugiere que debe integrarse siempre con un usuario de base de datos de solo lectura y con validacion de la consulta generada antes de ejecutarla en produccion.
- Idiomas: solo arabe. No hay evaluacion en otros idiomas del preentrenamiento mT5.
- Datos de la base de datos: la evaluacion se hizo contra un servidor MySQL local del proyecto y los datos de la base no se publicaron, por lo que los resultados no son reproducibles por terceros a partir del dataset.
- Contexto: no se especifica la longitud maxima de entrada soportada. Preguntas muy largas o prompts con esquema extenso incluido pueden truncarse sin aviso.
- Estado del proyecto: trabajo academico de estudiante, con 0 likes y 178 descargas; la version publicada es la de la base MySQL y la version SQLite anterior queda solo en el historial.
- Pipeline declarado discrepante: el repo aparece como `text-generation` cuando la tarea real es `text2text-generation`; conviene cargar explicitamente `AutoModelForSeq2SeqLM`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SakinaSaif/mt5-small-arabic-text2sql
- Dataset: https://huggingface.co/datasets/SakinaSaif/arabic-text2sql-restaurant
- Demo (Space): https://huggingface.co/spaces/SakinaSaif/arabic-text2sql-demo
- Notebook de entrenamiento: https://huggingface.co/SakinaSaif/mt5-small-arabic-text2sql/blob/main/Arabic_Text_to_SQL.ipynb
- Resultados por pregunta: https://huggingface.co/SakinaSaif/mt5-small-arabic-text2sql/blob/main/evaluation_results.csv
- Curva de perdida: https://huggingface.co/SakinaSaif/mt5-small-arabic-text2sql/blob/main/loss_curve.png
- Modelo base: https://huggingface.co/google/mt5-small

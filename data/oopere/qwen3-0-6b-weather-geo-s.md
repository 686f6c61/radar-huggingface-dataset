# oopere/qwen3-0.6b-weather-geo-S

## Resumen

Qwen3-0.6B-Weather-Geo-S es un modelo especializado de muy pequeno tamano (415,2 M de parametros no de embedding) derivado de la familia de modelos especialistas construida en el capitulo 13 del libro "Rearchitecting LLMs". Lo desarrolla el autor de Hugging Face `oopere` como material educativo, y su proposito es demostrar un pipeline en cascada de poda en profundidad, poda en anchura (GLU/MLP) y destilacion de conocimiento aplicado sobre Qwen3-0.6B para una tarea concreta: la llamada a funciones de dominio meteorologico y geografico.

El modelo es el tercer y mas pequeno miembro de la familia (T -> M -> S). Se obtiene a partir de M eliminando 3 capas (de 25 a 22) y reduciendo la capa intermedia del MLP de 2304 a 1792, seguido de una destilacion desde M congelado como profesor. El resultado es un modelo que conserva el 94,4% de exact match en el conjunto de test retenido, frente al 98,1% de M, con una reduccion del 15,3% en parametros no de embedding.

Es relevante ahora porque documenta de forma reproducible cuanto margen de compresion tolera un modelo pequeno en una tarea de function calling estructurada, y porque cuantifica el coste real de la cascada: la poda sin destilacion hunde la precision al 20,4%, y la destilacion recupera casi todo. Todo el codigo y la metodologia son abiertos (OptiPFair, licencia Apache 2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), podado en profundidad y anchura, con GLU/MLP reducido |
| Parametros totales | 570,7 M (415,2 M no de embedding) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa max sequence length de 1152 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B y aplica una cascada de compresion en dos ejes. En profundidad elimina 3 capas de las 25 de M (indices 12, 14 y 21 en la numeracion de M), seleccionadas por importancia basada en distancia coseno ascendente, con proteccion de las 4 primeras y las 2 ultimas capas y sin eliminaciones adyacentes. En anchura reduce la capa intermedia del MLP de 2304 a 1792 mediante seleccion de neuronas GLU/MLP con el metodo MAW (hibrido, guiado por datos), fijando una tasa de expansion del 175% respecto al tamano oculto. La calibracion se recalcula sobre M con batch de 8 y longitud maxima de 1152 tokens.

La destilacion de conocimiento usa M congelado como profesor (T esta disponible como alternativa mediante un flag de configuracion) con una perdida compuesta: alpha * CE de tarea (0,4) + beta * KL entre logits de estudiante y profesor (0,5) + gamma * alineacion de caracteristicas (0,1), con delta = 0,0, temperatura 1,5 y factor de interpolacion de sesgo 0,15. Se entrenan 16 epocas con learning rate 3e-5, batch efectivo de 16 (4 pasos de acumulacion), longitud maxima de 1152 y etiquetas solo en la completacion. El dataset es Salesforce/xlam-function-calling-60k, curado y deduplicado a 177 ejemplos, dividido en 123 de entrenamiento y 54 de test estratificado (test_size 0,30, random_state 42). Se evaluaron las semillas 43, 44 y 42, fijando la 42 como canonica antes del entrenamiento.

## Capacidades

- Generacion de llamadas a funciones en JSON para un conjunto cerrado de tres herramientas: `get_ip_zipcode`, `get_city_from_zipcode` y `local_weather_api`.
- Extraccion de argumentos a partir de consultas en lenguaje natural, incluyendo parametros como `num_of_days` y `lang`.
- Emision consistente de JSON valido (100% en el conjunto de test retenido).
- Razonamiento de un solo paso orientado a seleccion de funcion y relleno de argumentos; no se documenta razonamiento multi-paso.
- Capacidades multilingues limitadas: el modelo se declara solo en ingles, aunque en el test procesa correctamente consultas formuladas en espanol en la mayoria de casos.
- No se documenta soporte de tool calling generico, agentes, vision, audio ni modo de pensamiento; las etiquetas think no aparecen en la informacion disponible.

## Casos de uso

- Enrutado de consultas meteorologicas en un asistente: el modelo selecciona `local_weather_api` y rellena ciudad, dias e idioma a partir de una frase del usuario, con una tasa de acierto exacto de 8/10 en ese subconjunto del test.
- Resolucion de geolocalizacion por codigo postal: `get_city_from_zipcode` alcanza 18/18 en exact match, por lo que es adecuado como paso determinista dentro de un pipeline de normalizacion de direcciones.
- Conversion de IP a codigo postal: `get_ip_zipcode` logra 25/26, util para personalizacion geografica de bajo coste en entornos con recursos muy limitados.
- Despliegue en el borde o en dispositivos con poca memoria: con 415,2 M de parametros no de embedding, el modelo cabe en CPU y en GPU de consumo, lo que permite ejecutar el enrutado de funciones localmente sin llamadas a la nube.
- Docencia y experimentacion en compresion de modelos: sirve como caso de estudio reproducible de poda en profundidad y anchura con destilacion, ya que la model card documenta cada etapa y sus metricas intermedias.
- Prototipado rapido de asistentes de dominio cerrado: al estar entrenado sobre un esquema de tres funciones, es un punto de partida para validar pipelines de function calling antes de escalar a un modelo mayor.
- Filtrado previo en arquitecturas en cascada: puede actuar como primer nivel que resuelve las consultas sencillas y delega en M o T las que requieren mas precision, dado que sus errores se concentran en una sola funcion.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido (n=54), protocolo de exact match y tolerant match:

| Etapa | JSON valido | Exact match | Tolerant match | Sin llamada | Funcion erronea | Argumentos erroneos |
|---|---|---|---|---|---|---|
| M (25 capas), profesor | 100,0% | 98,1% | 98,1% | 0 | 0 | 1 |
| Solo poda en profundidad (22 capas) | 96,3% | 24,1% | 25,9% | 2 | 29 | 9 |
| Poda en profundidad y anchura, pre-destilacion | 96,3% | 20,4% | 20,4% | 2 | 31 | 10 |
| S, post-destilacion (22 capas) | 100,0% | 94,4% | 94,4% | 0 | 0 | 3 |

Varianza entre semillas de la destilacion:

| Semilla | Exact match |
|---|---|
| 43 | 90,7% |
| 44 | 90,7% |
| 42 (canonica) | 94,4% |

Intervalos de confianza bootstrap al 95% para exact match:

| Modelo | Media | IC 95% |
|---|---|---|
| M | 98,1% | [94,4%, 100,0%] |
| Pre-destilacion | 20,4% | [11,1%, 31,5%] |
| S | 94,4% | [87,0%, 100,0%] |

Precision por funcion en el modelo S:

| Funcion | Exact match |
|---|---|
| `get_ip_zipcode` | 25/26 |
| `get_city_from_zipcode` | 18/18 |
| `local_weather_api` | 8/10 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 415,2 M de parametros no de embedding, en fp16 ocupa aproximadamente 0,8-1,2 GB de pesos; en cuantizacion de 8 bits o 4 bits cabe holgadamente en menos de 1 GB. No se dispone de cifras oficiales de cuantizacion publicadas.
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o una RTX 3060 sobran para el modelo.
- Cabe en GPU de consumo: si, y tambien en CPU, dado su tamano reducido.
- Opciones de despliegue: al publicarse en safetensors, es compatible con vLLM, TGI y transformers; para CPU o entornos ligeros seria necesario convertir los pesos a GGUF para llama.cpp u Ollama, conversion no documentada por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact match (test n=54) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Weather-Geo-S | 415,2 M no embedding (570,7 M totales) | no disponible | 94,4% | apache-2.0 | Hugging Face |
| Qwen3-0.6B-Weather-Geo-M | 489,9 M no embedding (645,5 M totales) | no disponible | 98,1% | apache-2.0 | Hugging Face |
| Qwen3-0.6B (base) | 0,6 B | no disponible | no disponible (no evaluado en esta tarea) | apache-2.0 | Hugging Face |

La comparacion directa con el modelo base Qwen3-0.6B en esta tarea no esta documentada; la familia T, M y S se evalua con el mismo protocolo y conjunto de test, por lo que la comparacion interna es la mas fiable.

## Limitaciones y advertencias

- El entrenamiento se realizo sobre solo 177 ejemplos deduplicados, con 123 de entrenamiento; el modelo esta fuertemente especializado y no generaliza fuera de las tres funciones de su esquema.
- El conjunto de evaluacion tiene 54 ejemplos, lo que produce intervalos de confianza amplios: el IC al 95% de S va de 87,0% a 100,0%, de modo que la diferencia con M puede ser mayor o menor de lo que sugiere el punto estimado.
- La varianza entre semillas es de 2 ejemplos sobre 54 (90,7% frente a 94,4%), lo que indica sensibilidad al inicializador aleatorio.
- Los errores se concentran en `local_weather_api`: omision del argumento `num_of_days` y confusion de idioma (`fr` en lugar de `es` en una consulta en espanol).
- El modelo se declara solo en ingles; su comportamiento multilingue no esta garantizado aunque procese algunas consultas en espanol.
- Riesgo de alucinacion en argumentos: puede emitir JSON valido con valores plausibles pero incorrectos, como demuestran los 3 fallos de argumentos.
- No se documentan sesgos especificos, pero al derivar de Qwen3 hereda los del modelo base, no evaluados en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es material educativo y no se ha validado para produccion.
- El mapa de indices `s_to_t_index_map` no esta disponible en esta ejecucion, lo que dificulta trazar capas de S hasta el modelo original T.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oopere/qwen3-0.6b-weather-geo-S
- Modelo base M: https://huggingface.co/oopere/qwen3-0.6b-weather-geo-M
- Framework OptiPFair: https://github.com/peremartra/optipfair
- Libro "Rearchitecting LLMs": https://hubs.la/Q04k2VyY0
- Dataset Salesforce/xlam-function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Perfil del autor en LinkedIn: https://hubs.la/Q040tvsK0

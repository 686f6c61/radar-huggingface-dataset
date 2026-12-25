# userboiboi/verdikt-primera

## Resumen

Verdikt-primera es un modelo de generacion abstractiva de resumenes multi-documento especializado en resenar opiniones de clientes (reviews) y producir un veredicto estructurado con puntos positivos y negativos. Lo desarrolla el usuario de Hugging Face `userboiboi` como fine-tuning de `allenai/PRIMERA-multinews`, un encoder-decoder Longformer (LED) preentrenado para resumen multi-documento.

El modelo resuelve un problema concreto: sintetizar decenas de resenas de un producto o restaurante en un unico parrafo con formato fijo ("overall verdict", "On the plus side", "On the downside"). Con 447 millones de parametros y una ventana de 4.096 tokens, puede procesar entre 30 y 60 resenas por invocacion, lo que lo hace apto para analisis de opinion agregada a escala.

Su relevancia es limitada pero clara: es un modelo pequeno, con licencia Apache-2.0, desplegable en CPU (20-60 segundos para ~25 resenas), y publicado con una evaluacion inusualmente honesta que advierte de que el 75% de su set de test es sintetico. Es una pieza util para prototipos de analisis de resenas, no para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Longformer (LED), atencion local + global |
| Parametros totales | 447.269.978 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,8 GB |
| Pipeline | summarization / text2text-generation |
| Modelo base | allenai/PRIMERA-multinews |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LED (Longformer Encoder-Decoder) de PRIMERA-multinews: un transformer con atencion local por ventana deslizante en la mayoria de tokens y atencion global completa en los tokens marcados en `global_attention_mask`. En la practica, el modelo espera que se marquen como globales el primer token y cada token `<doc-sep>` que separa resenas, lo que permite enlazar documentos entre si dentro de una ventana de 4.096 tokens. Esta es la innovacion clave frente a un BART o T5 estandar: el coste de atencion crece de forma lineal con la longitud, no cuadratica.

El fine-tuning se hizo sobre dos fuentes: AmaSum (Bražinskas et al., 2021, licencia MIT), con resenas reales de Amazon y veredictos expertos de pros y contras concatenados en un unico target; y un generador sintetico basado en plantillas con 3.000 ejemplos mixtos, 2.250 negativos y 1.500 positivos (75% restaurantes, 25% productos). La generacion sintetica se introduce para compensar que AmaSum contiene casi exclusivamente resenas positivas. La inferencia se evalua con busqueda por haces (`num_beams=4`, `max_length=256`, `min_length=32`, `no_repeat_ngram_size=4`).

## Capacidades

- Resumen abstractivo multi-documento de resenas de productos y restaurantes en ingles.
- Formato de salida estructurado: veredicto global seguido de "On the plus side: ..." y, si procede, "On the downside: ...".
- Manejo de hasta 4.096 tokens de entrada, lo que equivale aproximadamente a 30-60 resenas tipicas.
- Atencion global configurable por token, necesaria para vincular documentos separados por `<doc-sep>`.
- Ejecucion en CPU (20-60 segundos para ~25 resenas) y en GPU.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Solo ingles; no hay capacidades multilingues declaradas.

## Casos de uso

- Analisis de opiniones en e-commerce: agregar 30-60 resenas de un producto en un parrafo con veredicto y pros/contras. Aprovecha la ventana de 4.096 tokens y el formato de salida fijo, que simplifica el parseo aguas abajo.
- Monitorizacion de resenas de restaurantes: el modelo se entreno con un 75% de ejemplos de restaurantes, por lo que encaja bien con dominios de hosteleria (quejas de servicio, tiempo de espera, calidad de comida).
- Generacion de fichas resumen para catalogos: poblar campos "puntos fuertes" y "debilidades" de una ficha de producto a partir de las resenas existentes, siempre con supervision humana por los riesgos de alucinacion documentados.
- Prototipado rapido en CPU: al ser desplegable sin GPU, sirve para validar pipelines de analisis de opinion antes de invertir en modelos mayores o en infraestructura GPU.
- Enrutado de resenas para equipos de atencion al cliente: producir un resumen previo que ayude a un agente humano a contextualizar una incidencia antes de leer las resenas completas.
- Investigacion academica sobre resumen multi-documento: punto de partida reproducible (Apache-2.0, safetensors) para comparar tecnicas de segmentacion por `<doc-sep>` y atencion global en LED.
- Clasificacion preliminar de sentimiento agregado: el veredicto global puede usarse como feature de un sistema mayor, aunque la model card advierte de que no pondera correctamente la proporcion de resenas positivas y negativas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card. El conjunto de evaluacion es un split de test de 400 ejemplos (AmaSum + resenas sinteticas), de los cuales 300 son sinteticos generados con el mismo generador que los datos de entrenamiento. Los valores estan marcados como `verified: false`.

| Metrica | Valor | Dataset |
|---|---|---|
| ROUGE-1 | 38,05 | AmaSum + synthetic reviews (test, 400 ejemplos) |
| ROUGE-2 | 15,57 | AmaSum + synthetic reviews (test, 400 ejemplos) |
| ROUGE-L | 26,13 | AmaSum + synthetic reviews (test, 400 ejemplos) |
| ROUGE-Lsum | 33,47 | AmaSum + synthetic reviews (test, 400 ejemplos) |

Desglose del set de test segun la model card: 100 ejemplos positivos sinteticos, 100 mixtos sinteticos, 100 negativos sinteticos y 100 de AmaSum real. El propio autor advierte que, al compartir vocabulario y patrones con los datos de entrenamiento, estos ROUGE sobreestiman la calidad sobre resenas reales. No se han publicado comparaciones contra modelos similares en el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,8 GB de pesos mas overhead de activaciones (del orden de 3-4 GB en funcion de la longitud de entrada); en bf16 o fp16, alrededor de 1 GB de pesos.
- Cabe en cualquier GPU consumer con 4-8 GB de VRAM (RTX 3060, RTX 4070, RTX 4090). El repositorio ocupa 1,8 GB en disco.
- Funciona en CPU: la model card indica 20-60 segundos para resumir unas 25 resenas.
- Opciones de despliegue: `transformers` (`AutoModelForSeq2SeqLM`) es la via documentada. No hay variantes GGUF publicadas para llama.cpp ni Ollama, y no se documenta compatibilidad con vLLM o TGI.
- La generacion con busqueda por haces (4 haces) multiplica el coste de decodificacion respecto a decodificacion greedy; por eso el throughput en CPU es bajo.
- Latencia y throughput en GPU: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| verdikt-primera | 447 M | 4.096 tokens | LED fine-tuneado para resumen de resenas con formato fijo | Apache-2.0 | Hugging Face |
| allenai/PRIMERA-multinews | ~447 M (arquitectura PRIMERA/LED) | 4.096 tokens | LED preentrenado para resumen multi-documento generico | Apache-2.0 | Hugging Face |
| AmaSum (SelSum, Bražinskas et al.) | No disponible | No disponible | Modelos extractivo + abstractivo para resumen de resenas de Amazon | MIT (repositorio) | GitHub |

PRIMERA-multinews es el modelo base y comparte arquitectura y tamano; verdikt-primera lo especializa en resenas de producto y restaurante con salida estructurada. Frente a los modelos de SelSum (AmaSum), verdikt-primera usa una arquitectura LED con ventana de 4.096 tokens en lugar de enfoques extractivo+abstractivo, pero no hay comparacion directa publicada en el mismo split. No se dispone de cifras de rendimiento de los modelos comparables en la informacion suministrada.

## Limitaciones y advertencias

- El veredicto global es poco fiable: el modelo no pondera la proporcion de resenas positivas y negativas. La model card documenta casos de un conjunto equilibrado descrito como "most are put off" y de un conjunto mayoritariamente positivo resenado como "one minor gripe".
- Omite con frecuencia la queja mas comun (por ejemplo, servicio lento en un restaurante).
- Uso incorrecto de cuantificadores ("many", "frequent") para puntos mencionados por una sola resena.
- Alucinacion de detalles ausentes en las resenas originales, aunque de forma ocasional.
- Evaluacion optimisticamente sesgada: 300 de los 400 ejemplos de test son sinteticos y provienen del mismo generador que los datos de entrenamiento; los ROUGE publicados no reflejan el rendimiento sobre resenas reales.
- Solo ingles; no apto para resenas en castellano ni otros idiomas.
- La entrada debe formatearse obligatoriamente con `" <doc-sep> "` entre resenas y con `global_attention_mask` marcando el primer token y cada separador; sin este formato los resultados son pobres.
- Con `no_repeat_ngram_size=3` se rompen los encabezados repetidos ("OnThe downside"); el autor recomienda 4.
- Uso recomendado como vision general rapida, no como conteo fiable de opiniones. Para produccion conviene validacion humana o un modelo mayor.
- Licencia Apache-2.0: permite uso comercial sin restricciones relevantes, pero la licencia del dataset AmaSum es MIT y la del modelo base es Apache-2.0, ambas compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/userboiboi/verdikt-primera
- Modelo base: https://huggingface.co/allenai/PRIMERA-multinews
- Repositorio SelSum / AmaSum: https://github.com/abrazinskas/SelSum

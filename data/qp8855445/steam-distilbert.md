# QP8855445/steam-distilbert

## Resumen

`QP8855445/steam-distilbert` es un modelo de clasificación de texto basado en DistilBERT, ajustado por el usuario QP8855445 para predecir si una reseña en inglés de la plataforma Steam recomienda o no un videojuego. El modelo resuelve una tarea binaria de análisis de sentimiento en un dominio muy específico: opiniones de jugadores con jerga, sarcasmo y valoraciones mixtas propias de la comunidad de Steam. La salida se reduce a dos etiquetas: `LABEL_0` (no recomendado) y `LABEL_1` (recomendado).

Se trata de un fine-tuning sobre `distilbert/distilbert-base-uncased`, un transformer encoder de 66,9 millones de parámetros con arquitectura destilada, ventana de contexto de 512 tokens y tokenización en minúsculas sin distinción de mayúsculas. El repositorio ocupa 0,3 GB, lo que permite desplegarlo en hardware muy modesto, incluso en CPU. La licencia Apache 2.0 facilita su reutilización comercial.

Su relevancia radica en que ofrece una alternativa ligera y medible frente a baselines clásicos: supera a un modelo TF-IDF con regresión logística en aproximadamente 2,6 puntos de F1 macro (0,911 frente a 0,885) y en 2,6 puntos de exactitud (0,914 frente a 0,888) sobre el conjunto de test. Es un ejemplo claro de cómo un encoder pequeño y bien ajustado puede resolver una tarea de moderación y análisis de opiniones con coste de inferencia bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder destilado (DistilBERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncation recomendada en la model card) |
| Tipos de cuantizacion | No disponible (pesos safetensors; compatible con cuantización estándar de llama.cpp/ONNX mediante conversión, no documentada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Tarea | Clasificación de texto (binaria) |
| Modelo base | distilbert/distilbert-base-uncased |
| Tamaño del repositorio | 0,3 GB |
| Etiquetas de salida | `LABEL_0` (no recomendado), `LABEL_1` (recomendado) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura DistilBERT, una versión destilada de BERT-base (12 capas) que conserva 6 capas, 768 dimensiones ocultas y 12 cabezas de atención, con 66,9 millones de parámetros. DistilBERT reduce el tamaño del modelo original en aproximadamente un 40 % manteniendo alrededor del 97 % del rendimiento en tareas de comprensión del lenguaje, según los datos publicados por sus autores. Sobre esta base se añade una cabeza de clasificación secuencial para la tarea binaria.

El ajuste fino se realizó sobre reseñas en inglés procedentes de 9 videojuegos de Steam. El autor indica que la partición de datos se hizo por fecha dentro de cada juego, lo que evita fuga de información temporal entre entrenamiento y test. El conjunto de test corresponde al 15 % más reciente de cada juego. No se detallan en la información disponible el número exacto de ejemplos, el número de épocas, la tasa de aprendizaje ni si se aplicaron técnicas de regularización como weight decay o early stopping. Tampoco se indica el uso de RLHF o DPO, algo esperable en un modelo de este tipo, orientado únicamente a clasificación supervisada.

## Capacidades

- Clasificación binaria de reseñas en inglés: decide si una opinión de Steam recomienda el juego (`LABEL_1`) o no (`LABEL_0`).
- Inferencia mediante la API de `transformers`, con ejemplo de uso proporcionado por el autor con `pipeline("text-classification")`.
- Compatibilidad con Text Embeddings Inference (etiqueta `text-embeddings-inference` en el Hub) y endpoints compatibles, lo que facilita el despliegue como servicio HTTP.
- Procesamiento de textos de hasta 512 tokens; el autor recomienda explícitamente usar `truncation=True` y `max_length=512` en el pipeline.
- No soporta tool calling, function calling, generación de texto, visión, audio ni razonamiento multi-paso: es un modelo encoder de clasificación.
- Capacidad multilingüe limitada al inglés; el tokenizador `uncased` normaliza a minúsculas.

## Casos de uso

- Moderación y analítica de reseñas en tiendas de videojuegos: el modelo clasifica automáticamente el volumen diario de opiniones de Steam y permite construir paneles de recomendación positiva o negativa por juego con coste de inferencia muy bajo.
- Seguimiento de la recepción tras un parche o lanzamiento: al estar entrenado con particiones temporales y sobre reseñas recientes de cada juego, sirve para detectar caídas de aprobación a lo largo del tiempo agrupando predicciones por fecha.
- Priorización de atención al cliente: las reseñas clasificadas como no recomendadas pueden enrutarse a los equipos de soporte o comunidad para revisión manual, reduciendo el tiempo de respuesta a quejas críticas.
- Señal auxiliar para sistemas de recomendación: la probabilidad predicha puede incorporarse como característica en un motor de recomendación de catálogo para ponderar la valoración cualitativa del texto frente a la puntuación numérica.
- Filtrado y limpieza de datasets: antes de entrenar modelos mayores con reseñas de Steam, este clasificador permite etiquetar o depurar grandes conjuntos de opiniones en inglés sin intervención humana.
- Clasificación por lotes en infraestructura sin GPU: al tratarse de un modelo de 67 millones de parámetros con pesos safetensors de 0,3 GB, se ejecuta con latencia aceptable en CPU, adecuado para pipelines batchprogramados como cron jobs.
- Prototipado y demostraciones en Streamlit: el propio autor mantiene una demo pública en Streamlit, lo que sirve como referencia para prototipos de clasificación de sentimiento específicos de dominio.

## Benchmarks y rendimiento

El autor publica resultados sobre el conjunto de test (el 15 % más reciente de cada uno de los 9 juegos):

| Modelo | F1 macro | Exactitud |
|---|---|---|
| TF-IDF + regresión logística (baseline) | 0,885 | 0,888 |
| DistilBERT (`QP8855445/steam-distilbert`) | 0,911 | 0,914 |

No se han proporcionado resultados de MMLU, GLUE, SuperGLUE ni de otros benchmarks generales; la tarea es específica de clasificación binaria en una única aplicación.

## Requisitos de hardware

- Inferencia en CPU: viable. Con 67 millones de parámetros y 0,3 GB de pesos, la latencia es de milisegundos a decenas de milisegundos por petición según el hardware y el uso de batching.
- VRAM para GPU: inferior a 1 GB en precisión completa (FP32) para el modelo y activaciones típicas con batch pequeño; en FP16 o con cuantización int8 el consumo baja todavía más.
- Cabe sin problema en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, tarjetas con 4 GB de VRAM o menos, e incluso en Apple Silicon.
- Para entrenamiento desde cero o fine-tuning, el tamaño de datos puede requerir más memoria; no se ha publicado un requisito específico en la información disponible.
- Opciones de despliegue: `transformers` (pipeline), Text Embeddings Inference (etiqueta oficial en el Hub), servidores compatible con la API de endpoints de Hugging Face, y conversión a ONNX o llama.cpp si se desea cuantización adicional.
- Throughput y latencia exactos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QP8855445/steam-distilbert | 66.955.010 | 512 tokens | Clasificación binaria de reseñas de Steam | Inglés | Apache 2.0 | Hugging Face, repo activo |
| distilbert-base-uncased | 66.955.010 | 512 tokens | Clasificación MLM y base general | Multilingüe (principalmente inglés) | Apache 2.0 | Hugging Face, ampliamente usado |
| BERT-base-uncased | 109.000.000 | 512 tokens | Clasificación y NLU general | Inglés | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística (baseline del autor) | No aplica | No aplica | Clasificación binaria de reseñas | Inglés | No aplica | No es un modelo publicado como tal |

El modelo fine-tuned mejora al baseline clásico en 0,026 puntos tanto en F1 macro como en exactitud. Frente a BERT-base, DistilBERT es un 40 % más pequeño y aproximadamente el 60 % más rápido en inferencia, asumiendo una pérdida mínima de rendimiento según la literatura de destilación. Las alternativas mencionadas no están ajustadas al dominio de Steam, por lo que no son comparables directamente en la tarea concreta.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado solo con reseñas en inglés de 9 videojuegos de Steam. Puede degradarse sustancialmente con juegos de géneros distintos a los del entrenamiento y con reseñas de otras plataformas.
- Idioma: únicamente inglés; el modelo no está pensado para otros idiomas.
- Sarcasmo y opiniones mixtas: el propio autor advierte de que puede fallar en reseñas con sarcasmo o valoraciones mixtas (por ejemplo, recomendar a pesar de criticar el rendimiento). El ejemplo de la model card ("Great game, but it crashes a lot") ilustra este riesgo.
- Alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en casos ambiguos, útil tenerlo en cuenta en producción.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y manteniendo el aviso de licencia. El modelo base (`distilbert-base-uncased`) también es Apache 2.0.
- Sin métricas fuera del conjunto de test del autor: no hay validación cruzada publicada, ni evaluación de calibración de probabilidades, ni anotaciones sobre desbalanceo de clases.
- Sin información sobre el número de ejemplos, arquitectura de la cabeza de clasificación o hiperparámetros de entrenamiento, lo que limita la reproducibilidad completa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un modelo de autor individual sin validación de la comunidad ni proceso de revisión.

## Enlaces

- Hugging Face: https://huggingface.co/QP8855445/steam-distilbert
- Demo en Streamlit: https://steam-review-predictor-z9zdhtaawzylgcuvj42smm.streamlit.app/
- Código en GitHub: https://github.com/Ongzzz/steam-review-predictor
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased

# rvaswani/distilhubert-finetuned-gtzan

## Resumen

distilhubert-finetuned-gtzan es un modelo de clasificacion de audio obtenido mediante fine-tuning de ntu-spml/distilhubert sobre el conjunto de datos GTZAN, un corpus de referencia para la clasificacion de generos musicales. Lo desarrolla el usuario rvaswani y se distribuye a traves de Hugging Face bajo licencia Apache 2.0.

El modelo parte de DistilHuBERT, una version destilada de HuBERT que reduce el tamano del modelo original manteniendo buena parte de su capacidad de representacion de audio. Sobre esa base, el autor ha entrenado una cabeza de clasificacion para predecir generos musicales, alcanzando una precision declarada del 83 por ciento en el conjunto de evaluacion.

Con 23,7 millones de parametros y un repositorio de 1,0 GB, es un modelo ligero pensado para tareas de etiquetado musical y experimentacion con pipelines de audio. Su relevancia practica radica en que permite clasificar generos musicales con recursos computacionales modestos, aunque su model card es escasa y no documenta usos previstos ni limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT destilado (transformer para representaciones de audio) con cabeza de clasificacion |
| Parametros totales | 23.691.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea es clasificacion de audio, no texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | audio-classification |
| Modelo base | ntu-spml/distilhubert |
| Dataset de entrenamiento | marsyas/gtzan |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de DistilHuBERT, un transformer disenado para aprender representaciones auto-supervisadas de audio a partir de la arquitectura HuBERT. DistilHuBERT reduce el coste computacional del HuBERT original mediante destilacion de conocimiento, lo que permite obtener representaciones utiles con menos parametros. Sobre esta base se anade una cabeza de clasificacion para las diez clases de genero del dataset GTZAN.

El entrenamiento se realizo con el Trainer de Transformers 5.25.0 y PyTorch 2.15.0, con los siguientes hiperparametros: learning rate de 5e-05, batch de entrenamiento de 8 con acumulacion de gradientes de 2 (batch efectivo de 16), optimizador AdamW con betas (0,9, 0,999), scheduler lineal con 100 pasos de warmup, 10 epocas, semilla 42 y precision mixta nativa (AMP). No se documentan detalles sobre la composicion del dataset ni sobre tecnicas adicionales de regularizacion o aumento de datos.

## Capacidades

- Clasificacion de audio en generos musicales: el modelo predice una de las diez categorias del dataset GTZAN (blues, classical, country, disco, hiphop, jazz, metal, pop, reggae, rock).
- Extraccion de representaciones de audio: al derivar de DistilHuBERT, puede utilizarse como extractor de features para tareas de audio relacionadas.
- Inferencia ligera: con 23,7 millones de parametros, es adecuado para entornos con recursos limitados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo puramente discriminativo de audio.
- No dispone de capacidades multilingues ni de generacion de texto.
- No se documentan capacidades especiales como vision, audio generativo o modo de razonamiento.

## Casos de uso

- Etiquetado automatico de generos musicales en bibliotecas de audio: el modelo puede clasificar fragmentos de musica en una de las diez categorias de GTZAN, util para organizar colecciones o catalogos musicales.
- Preprocesado para sistemas de recomendacion musical: las predicciones de genero pueden alimentar un motor de recomendacion como feature adicional.
- Analisis de contenido en plataformas de streaming: clasificacion rapida de pistas subidas por usuarios para moderacion o categorizacion.
- Experimentacion academica en clasificacion de audio: sirve como baseline ligero para comparar con otros modelos en tareas de music information retrieval.
- Prototipado de aplicaciones de audio en dispositivos con recursos limitados: su tamano reducido permite desplegarlo en CPU o GPUs de gama baja.
- Extraccion de embeddings de audio para clustering o busqueda por similitud: las representaciones internas del modelo pueden reutilizarse en pipelines de analisis musical.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy (GTZAN, evaluacion) | 0,83 |
| Loss (evaluacion) | 1,2517 |

Evolucion del entrenamiento (seleccion de epocas):

| Epoca | Validation loss | Accuracy |
|---|---|---|
| 1 | 4,3273 | 0,45 |
| 5 | 1,6946 | 0,78 |
| 9 | 1,2714 | 0,84 |
| 10 | 1,2517 | 0,83 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 23,7 millones de parametros.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU para inferencia puntual.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en entornos integrados.
- Opciones de despliegue: Transformers con pipeline de audio-classification, ONNX Runtime, o servidores de inferencia compatibles con modelos de Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Accuracy declarada | Licencia |
|---|---|---|---|---|---|
| distilhubert-finetuned-gtzan | 23,7 M | Clasificacion de genero musical | no disponible | 0,83 (GTZAN) | apache-2.0 |
| ntu-spml/distilhubert | no disponible | Representaciones de audio (base) | no disponible | no aplica | no disponible |
| HuBERT base | no disponible | Representaciones de audio (base) | no disponible | no aplica | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta usos previstos, limitaciones ni sesgos; el autor indica explicitamente que falta informacion.
- El modelo se entrena sobre GTZAN, un dataset con solo diez generos y posibles sesgos de etiquetado; su generalizacion a generos fuera de esas categorias es limitada.
- Riesgo de sobreajuste al dominio musical de GTZAN; no se garantiza su rendimiento en otros tipos de audio.
- No se documentan sesgos conocidos, pero al ser un clasificador musical puede reflejar desequilibrios del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No apto para tareas de generacion de texto, razonamiento o agentes; su uso esta restringido a clasificacion de audio.
- No se han verificado los resultados de accuracy de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rvaswani/distilhubert-finetuned-gtzan
- Modelo base DistilHuBERT: https://huggingface.co/ntu-spml/distilhubert
- Dataset GTZAN: https://huggingface.co/datasets/marsyas/gtzan

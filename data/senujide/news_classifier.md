# Senujide/news_classifier

## Resumen

Senujide/news_classifier es un modelo de clasificacion de texto fine-tuneado a partir de `distilbert-base-uncased`, desarrollado por el usuario Senujide, que asigna fragmentos de noticias en ingles a una de cinco categorias: Business, Opinion, Political gossip, Sports y World news. Resuelve el problema de categorizacion automatica de noticias en un dominio acotado, con un pipeline de preprocesamiento textual muy especifico basado en NLTK (minusculas, eliminacion de puntuacion, stopwords, listas de palabras frecuentes y raras adjuntas al repositorio, tokenizacion y lematizacion POS-aware).

El modelo contiene 66.957.317 parametros de pesos y se distribuye en formato safetensors bajo licencia Apache 2.0, con 103 descargas y 0 likes en el Hub en el momento de la consulta. Su relevancia practica es limitada pero concreta: ofrece una linea base solida (accuracy 0.9020 frente a 0.8693 de un TF-IDF + regresion logistica) para tareas de clasificacion de noticias al estilo del tabloide britanico Daily Mirror, entrenado sobre 1.015 articulos con particion estratificada 70/15/15.

El contexto maximo no se declara explicitamente en la model card; la longitud de contexto corresponde a la de `distilbert-base-uncased` (512 tokens), aunque el autor recomienda truncar a `max_length=256` en inferencia por lotes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilado de BERT) |
| Parametros totales | 66.957.317 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; 512 tokens por arquitectura `distilbert-base-uncased` (el autor usa `max_length=256` en el ejemplo de inferencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

Datos adicionales del repositorio: tamano del repo 0.5 GB, creado el 2026-03-28, actualizado el 2026-12-28. Pipeline: `text-classification`. Tarea: `news-classification`. Dataset declarado: `custom`.

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder de 6 capas con 66,9 M de parametros, inicializado desde `distilbert-base-uncased` y fine-tuneado para clasificacion con 5 clases. Se anade una cabeza de clasificacion sobre el token [CLS] (convencion estandar de BERT/DistilBERT). No hay informacion sobre numero de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF o DPO.

El entrenamiento se realizo sobre 1.015 articulos de noticias al estilo Daily Mirror, divididos en tres particiones estratificadas: 70 % entrenamiento, 15 % validacion y 15 % test (153 articulos). La seleccion del checkpoint se baso en F1 ponderado sobre validacion; las metricas finales se reportan sobre el conjunto de test. El autor describe un experimento de ablacion en el que se entreno una variante sin eliminacion de palabras frecuentes (publicada como `Senujide/news_classifier_model`), que obtuvo peor rendimiento en ejemplos no vistos escritos a mano (15/20 frente a 16/20, y 8/10 frente a 9/10), clasificando erroneamente los cuatro ejemplos de Political Gossip como World News. La conclusion del autor es que retener palabras frecuentes transversales (`president`, `party`, `government`) anade ruido en lugar de senal discriminativa.

La innovacion tecnica principal no es arquitectonica, sino de preprocesamiento: el modelo exige aplicar antes de la inferencia la misma pipeline de limpieza utilizada en entrenamiento, incluyendo la eliminacion de las 10 palabras mas frecuentes (archivo `common_words.json`) y las 100 mas raras (`rare_words.json`), ambos adjuntos al repositorio. Sin este paso, las predicciones siguen produciendose pero no son fiables y los niveles de confianza no coinciden con la evaluacion reportada.

## Capacidades

- Clasificacion de texto en ingles en 5 categorias cerradas: Business, Opinion, Political gossip, Sports, World news.
- Generacion de puntuaciones de confianza (probabilidad softmax de la clase predicha, entre 0 y 1).
- Inferencia por lotes con `transformers` (`batch_size=16`, `truncation=True`, `max_length=256` en el ejemplo del autor).
- Integracion con ficheros Excel/CSV mediante `pandas` para clasificar columnas completas de articulos.
- Disponibilidad de un demo web Streamlit para clasificacion interactiva y por lotes.
- No soporta tool calling ni function calling.
- No es un modelo generativo: no produce texto, razonamiento explicito ni codigo.
- No tiene capacidades multimodales, de vision ni de audio.
- No es un modelo de agentes ni de razonamiento multi-paso.
- Multilingue: no; solo ingles.

## Casos de uso

- Clasificacion de portales de noticias por seccion: el modelo puede asignar automaticamente cada articulo entrante a una de las cinco categorias cerradas, con una accuracy reportada del 90,2 % en su dominio de entrenamiento. Es adecuado para medios con secciones cercanas a esas cinco etiquetas y textos en estilo tabloide britanico.

- Etiquetado de archivos historicos de prensa: procesando un CSV o Excel con una columna `content`, el pipeline del autor clasifica lotes de 16 articulos y exporta `predicted_class` y `confidence`, lo que permite enriquecer corpus historicos con metadatos de seccion de forma semi-automatica.

- Filtrado previo en pipelines de agregacion de noticias: usar el modelo como primera capa para separar Sports y World news del resto antes de enviar los articulos a fases mas costosas (resumen, analisis de sesgos, indexacion). La inferencia sobre DistilBERT es lo bastante ligera para ejecutarse en CPU.

- Monitorizacion de medios y clipping de prensa: clasificar menciones de una organizacion o figura publica segun aparezcan en Business, Opinion, Political gossip, Sports o World news, detectando picos de cobertura por seccion a lo largo del tiempo.

- Deteccion de opinion y sesgo editorial en textos de opinion: la categoria Opinion, aunque es la mas debil (F1 0,80), permite separar articulos de opinion de noticias factuales en un corpus de prensa, siempre que el texto comparta el registro del Daily Mirror.

- Construccion de conjuntos de datos etiquetados para entrenar clasificadores mayores: usar las predicciones con alta confianza como pseudoetiquetas para ampliar el dataset de entrenamiento de un modelo posterior, aprovechando que la accuracy del 90,2 % supera claramente la linea base TF-IDF + regresion logistica (86,9 %).

- Demo educativa o prototipo de clasificacion de noticias: el espacio Streamlit publicado permite a desarrolladores e investigadores probar el pipeline de preprocesamiento y la clasificacion sin escribir codigo, util como referencia de como estructurar un flujo NLTK + DistilBERT.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test retenido (153 articulos):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9020 |
| Precision ponderada | 0,9024 |
| Recall ponderado | 0,9020 |
| F1 ponderado | 0,9013 |
| F1 macro | 0,9016 |

Resultados por clase:

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| Business | 0,9355 | 0,9355 | 0,9355 | 31 |
| Opinion | 0,8276 | 0,7742 | 0,8000 | 31 |
| Political gossip | 0,9394 | 0,9688 | 0,9538 | 32 |
| Sports | 0,9600 | 0,8889 | 0,9231 | 27 |
| World news | 0,8571 | 0,9375 | 0,8955 | 32 |

Comparacion con la linea base declarada por el autor:

| Modelo | Accuracy | F1 ponderado |
|---|---|---|
| Senujide/news_classifier (DistilBERT fine-tuneado) | 0,9020 | 0,9013 |
| TF-IDF + regresion logistica | 0,8693 | 0,8706 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 66,9 M de parametros (unos 268 MB en fp32), por lo que ocupa menos de 0,5 GB en GPU incluso sin cuantizacion; el repositorio completo pesa 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; no requiere A100, H100 ni similares. Una RTX 4090, RTX 3090 o incluso una GTX 1660 ejecutan la inferencia sin cuello de botella.
- Cabe holgadamente en consumer GPU y tambien en CPU: al ser un modelo de 66,9 M de parametros, la inferencia en CPU con `transformers` es viable para lotes pequenos.
- Opciones de despliegue: `transformers` pipeline (metodo documentado por el autor); tambien compatible con ONNX Runtime, vLLM (soporte de encoders, aunque con menor beneficio en modelos tan pequenos), TensorFlow Serving/TGI si se exporta, y Ollama solo si se convierte a GGUF mediante herramientas externas (no se distribuye GGUF oficial).
- Latencia y throughput estimados: no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Accuracy en su dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Senujide/news_classifier | 66,9 M | 512 (arquitectura); uso a 256 | Clasificacion de noticias en 5 clases | 90,2 % (test propio, 153 articulos) | Apache 2.0 | Hugging Face Hub |
| Senujide/news_classifier_model (ablacion) | 66,9 M (estimado) | 512 (arquitectura) | Igual | Peor: 15/20 en ejemplos a mano | Apache 2.0 | Hugging Face Hub |
| TF-IDF + regresion logistica (linea base) | No aplica | No aplica | Igual | 86,93 % (test propio) | No disponible | No publicado como modelo |
| `distilbert-base-uncased` (base) | 66,9 M | 512 | Modelo base de lenguaje (encoder) | No aplica a esta tarea | Apache 2.0 | Hugging Face Hub |

No se dispone de comparacion con clasificadores de noticias de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos demograficos o ideologicos explicitos; el modelo hereda los del `distilbert-base-uncased` y los del corpus Daily Mirror utilizado, por lo que refleja el sesgo editorial de un tabloide britanico.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si en el de clasificacion erronea con confianza alta. El autor advierte que las puntuaciones de confianza son probabilidades softmax sin calibracion explicita: una prediccion con alta confianza no garantiza acierto.
- Dependencia critica del preprocesamiento: si no se aplica exactamente la pipeline de limpieza descrita (minusculas, eliminacion de puntuacion, stopwords NLTK, `common_words.json`, `rare_words.json`, tokenizacion y lematizacion POS-aware), las predicciones no son fiables y las confianzas no coinciden con la evaluacion reportada.
- Limitacion de dominio: entrenado con 1.015 articulos de estilo Daily Mirror en cinco categorias; no es de proposito general y no se ha evaluado en fuentes de noticias arbitrarias ni en categorias nuevas.
- Limitacion estadistica: el test set de 153 articulos implica un intervalo de confianza aproximado del 95 % de mas o menos 5 puntos porcentuales sobre la accuracy del 90,2 %.
- Clase mas debil: Opinion (F1 0,80), con solapamiento lexico con Political Gossip y World News.
- Limitacion de idioma: solo ingles; no soporta textos en otros idiomas ni mezcla de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y con la inclusion del aviso de licencia; no hay clausulas adicionales documentadas en la informacion disponible.
- Caveat para produccion: conviene verificar el comportamiento en el corpus destino antes de desplegar, dado el intervalo de confianza amplio y la ausencia de datos sobre rendimiento en fuentes externas.

## Enlaces

- Hugging Face: https://huggingface.co/Senujide/news_classifier
- Variante de ablacion: https://huggingface.co/Senujide/news_classifier_model
- Demo web Streamlit: https://huggingface.co/spaces/Senujide/daily-mirror-news-analyze
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased

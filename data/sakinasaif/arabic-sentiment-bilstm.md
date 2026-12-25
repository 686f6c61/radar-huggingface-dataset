# SakinaSaif/Arabic-Sentiment-BiLSTM

## Resumen

Arabic-Sentiment-BiLSTM es un clasificador de sentimiento para texto en arabe desarrollado por SakinaSaif y publicado en Hugging Face. El modelo resuelve una tarea concreta de procesamiento de lenguaje natural: asignar a una resena o texto en arabe una de tres etiquetas (positivo, negativo o mixto) junto con una puntuacion de confianza. Se apoya en una red neuronal recurrente Bidirectional LSTM sobre embeddings estaticos preentrenados de fastText, lo que lo convierte en un modelo ligero y de bajo coste computacional frente a los LLM generativos actuales.

El modelo se entrena sobre una version limpia de `akhooli/ar_reviews_100k_3` (99.971 muestras tras el filtrado, repartidas en 79.976 de entrenamiento, 9.997 de validacion y 9.998 de prueba). Su relevancia actual radica en que cubre un nicho poco atendido —analisis de sentimiento en arabe con la clase "mixto"— con un artefacto de solo 0,4 GB, desplegable en CPU y facil de integrar en pipelines de Keras. El contexto maximo de entrada es de 218 tokens, con un vocabulario de 20.000 unidades y embeddings de 300 dimensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bidirectional LSTM sobre embeddings fastText (Keras Sequential) |
| Parametros totales | No disponible (red pequena; ~6 M de pesos en embeddings mas ~40 k en capas recurrentes y densas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 218 tokens (max_len) |
| Tipos de cuantizacion | No disponible (formato nativo `.keras`; sin cuantizaciones publicadas) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | Otra (`other`; condiciones no detalladas en la model card) |
| Formato de pesos | `.keras` (Keras 3 / TensorFlow), mas `tokenizer.json`, `config.json` y `preprocess.py` |
| Tamano del repositorio | 0,4 GB |
| Vocabulario | 20.000 tokens |
| Dimension de embedding | 300 |
| Clases de salida | Positive, Negative, Mixed (softmax de 3 unidades) |
| Libreria | Keras |
| Pipeline | text-classification |
| Descargas | 221 |
| Likes | 2 |

## Arquitectura y entrenamiento

El modelo es una red secuencial de Keras con la siguiente topologia: capa de embedding de 300 dimensiones inicializada con vectores fastText para 20.000 tokens, `SpatialDropout1D` con tasa 0,3, capa `Bidirectional LSTM` de 32 unidades en cada direccion, `Dropout` de 0,4, capa densa de 32 unidades con activacion ReLU, `Dropout` de 0,4 y capa de salida de 3 unidades con softmax. Se entrena sobre el dataset `SakinaSaif/Arabic-Sentiment-Reviews-Cleaned`, derivado de `akhooli/ar_reviews_100k_3`.

El entrenamiento usa el optimizador Adam con tasa de aprendizaje 0,0001, tamano de lote 128, hasta 20 epocas, perdida `SparseCategoricalCrossentropy` y regularizacion L2 en las capas densas. Se aplican EarlyStopping, ReduceLROnPlateau y ModelCheckpoint. El preprocesado, incluido en `preprocess.py`, elimina etiquetas HTML y URLs, retira diacriticos, reduce letras repetidas, separa puntuacion y emojis de las palabras, elimina duplicados y unifica la longitud mediante padding o truncado. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa; el modelo es un clasificador puro, no generativo.

## Capacidades

- Clasificacion de sentimiento en texto en arabe en tres clases: positivo, negativo y mixto.
- Devuelve la etiqueta predicha junto con una probabilidad de confianza (softmax).
- Procesa entradas de hasta 218 tokens tras el preprocesado.
- Incluye una funcion de limpieza (`preprocess_text`) que normaliza texto arabe: elimina marcado, diacriticos, duplicados y separa puntuacion.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- Sin soporte de tool calling, function calling ni uso como agente.
- Sin capacidades de vision ni audio.
- Multilingue limitado al arabe (`ar`); no soporta otros idiomas.

## Casos de uso

- Analisis de resenas de productos en arabe: el modelo asigna a cada opinion una etiqueta y una probabilidad, lo que permite calcular puntuaciones de satisfaccion agregadas por producto o categoria. Es adecuado por su coste bajo y su entonamiento a resenas.
- Monitorizacion de redes sociales y comentarios: clasificar en lotes los comentarios arabes para detectar tendencias negativas o mejoras en los terminos mixtos, con la clase "mixto" permitiendo aislar mensajes ambiguos para revision humana.
- Enrutado de tickets de soporte: usar la etiqueta negativa y su probabilidad como senal de priorizacion de incidencias en un centro de ayuda arabigo, integrando el modelo en un pipeline de Keras o como microservicio.
- Analisis de encuestas abiertas con NPS: convertir respuestas libres en arabe en indicadores positivos, negativos y mixtos para reportes automaticos.
- Filtrado previo para moderacion de contenido: detectar resenas con sentimiento fuertemente negativo que merezcan una revision manual adicional.
- Investigacion de PLN en arabe: punto de partida reproducible con pipeline de preprocesado, tokenizador y evaluacion publicada, util para comparar tecnicas sobre `ar_reviews_100k_3`.
- Clasificacion en entornos con recursos limitados: al ser ligero y compatible con Keras, puede ejecutarse en CPU o en GPU de gama baja sin necesidad de LLM.

## Benchmarks y rendimiento

Las metricas publicadas en la model card son de evaluacion sobre el conjunto de prueba y validacion del propio dataset de entrenamiento:

| Conjunto / metrica | Valor |
|---|---|
| Validacion (accuracy) | 68,41 % |
| Test (accuracy) | 68,64 % |
| Test (loss) | 0,7328 |
| Macro precision | 68 % |
| Macro recall | 69 % |
| Macro F1 | 68 % |

Desglose por clase:

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| Mixed | 0,62 | 0,55 | 0,58 |
| Negative | 0,72 | 0,76 | 0,74 |
| Positive | 0,71 | 0,76 | 0,73 |

No se han publicado comparativas con modelos externos (BERT arabigo, AraBERT, XLM-R u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia muy ligera: el repositorio ocupa 0,4 GB, mayormente por los embeddings fastText; en memoria de ejecucion ocupa mucho menos.
- Cabe holgadamente en cualquier GPU de consumo (incluso integradas) y funciona en CPU sin problemas de latencia.
- No se han publicado mediciones de latencia ni throughput.
- Recomendada para ejecucion en CPU por lotes con Keras/TensorFlow; el modo servidor (TGI, vLLM, llama.cpp, Ollama) no esta soportado porque el formato es `.keras` y la carga requiere `keras.models.load_model` y `preprocess.py`.
- Para despliegue en produccion se recomienda exponer un servicio HTTP propio que cargue el modelo una sola vez y preprocese cada peticion con `preprocess_text`.

## Comparativa con modelos similares

No se ha publicado informacion comparativa en la fuente; se ofrecen referencias generales de la categoria:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arabic-Sentiment-BiLSTM | BiLSTM + fastText | No disponible | 218 tokens | Other (conditions unspecified) | Hugging Face, Keras |
| AraBERT (referencia) | Transformer encoder | ~110 M (base) | 512 tokens | MIT/Apache-like (verificar) | Hugging Face |
| XLM-R (referencia) | Transformer encoder | ~278 M (base) | 512 tokens | MIT (verificar) | Hugging Face |
| Otros clasificadores arabe con fastText (referencia) | BoW / promedio de embeddings | No disponible | variable | variable | Hugging Face |

Nota: las filas de AraBERT y XLM-R se incluyen como alternativas reconocidas pero no se validan sus datos contra la fuente de este documento.

## Limitaciones y advertencias

- Rendimiento limitado: accuracy de 68,64 % en test con F1 macro de 68 %; sensiblemente por debajo de los transformers tipo AraBERT.
- Clase "Mixed" claramente mas debil (F1 = 0,58, recall 0,55), con tendencia a subdetectarla.
- Sesgos por dominio: el dataset proviene de resenas arabe de 100K, por lo que la distribucion de lenguaje es propia de resenas; el propio autor advierte que el rendimiento puede variar segun dialecto y dominio.
- Riesgo de sobreajuste al dataset de entrenamiento y de invalidacion en lenguas o registros distintos del arabe estandarizado no revisado.
- Restricciones de licencia: la licencia se declara como `other` sin terminos explicitos en la model card; verificar antes de uso comercial.
- No es un LLM: no mantiene contexto conversacional, no genera texto y no dispone de ventana larga; se limita a clasificar hasta 218 tokens tras el preprocesado.
- Preprocesado obligatorio: las predicciones dependen de aplicar `preprocess_text` de forma consistente; usos directos sin preprocesado pueden degradar el resultado y desalinear el vocabulario.
- No se han publicado cuantizaciones ni variantes ONNX; el despliegue en motores tipo TGI/llama.cpp no es compatible de forma directa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SakinaSaif/Arabic-Sentiment-BiLSTM
- Dataset: https://huggingface.co/datasets/SakinaSaif/Arabic-Sentiment-Reviews-Cleaned
- Dataset original: https://huggingface.co/datasets/akhooli/ar_reviews_100k_3
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SakinaSaif/Arabic-Sentiment-2-App
- Perfil del autor: https://huggingface.co/SakinaSaif

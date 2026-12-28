# SakinaSaif/Arabic-Sentiment-BiLSTM

## Resumen
Arabic-Sentiment-BiLSTM es un clasificador de sentimiento en texto arabe desarrollado por SakinaSaif (Sakina Abdullah Abdulrahman Saif) y publicado en Hugging Face. Resuelve una tarea concreta de procesamiento de lenguaje natural: asignar a una resena en arabe una de tres clases de polaridad (positiva, negativa o mixta) con una puntuacion de confianza.

Tecnicamente no es un modelo de lenguaje generativo, sino una red neuronal recurrente de tipo BiLSTM entrenada desde cero sobre embeddings preentrenados de fastText de 300 dimensiones, con un vocabulario de 20.000 tokens y una longitud maxima de 218 tokens por entrada. El repositorio ocupa 0,4 GB y se distribuye en formato nativo de Keras (`.keras`), acompanado de los ficheros de tokenizacion y preprocesado necesarios para la inferencia.

Su relevancia actual es acotada pero practica: ofrece un clasificador ligero, desplegable en CPU y facil de integrar en aplicaciones de analisis de opiniones en arabe, con metricas publicadas de forma transparente (68,64 % de exactitud en test) y un pipeline de preprocesado reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM (red recurrente bidireccional) con capa de embedding fastText |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 218 tokens (max_len de entrada) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo Keras; no se documentan versiones cuantizadas) |
| Idiomas soportados | arabe (ar) |
| Licencia | other |
| Formato de pesos | Keras (`.keras`), con `tokenizer.json`, `config.json` y `preprocess.py` |

Detalle de la arquitectura declarado por el autor:

| Componente | Valor |
|---|---|
| Tamano de vocabulario | 20.000 |
| Longitud maxima | 218 tokens |
| Capa de embedding (fastText) | 300 dimensiones |
| SpatialDropout1D | 0,3 |
| Bidirectional LSTM | 32 unidades por direccion |
| Dropout | 0,4 |
| Capa densa | 32 unidades (ReLU) |
| Dropout | 0,4 |
| Capa de salida | 3 unidades (softmax) |

## Arquitectura y entrenamiento
El modelo es una red secuencial de Keras que combina una capa de embedding inicializada con vectores preentrenados de fastText (300 dimensiones) con una capa `SpatialDropout1D` de 0,3, una capa `Bidirectional LSTM` de 32 unidades por direccion, dos bloques `Dropout` de 0,4 intercalados con una capa densa de 32 unidades con activacion ReLU y una capa final softmax de 3 clases. No emplea mecanismos de atencion ni arquitecturas transformer; la memoria a largo plazo recae en el estado recurrente de la LSTM.

El entrenamiento se realizo sobre la version limpia de `akhooli/ar_reviews_100k_3`, publicada como `SakinaSaif/Arabic-Sentiment-Reviews-Cleaned`: 99.999 muestras originales, 99.971 tras el filtrado, divididas en 79.976 de entrenamiento, 9.997 de validacion y 9.998 de test. El preprocesado incluye eliminacion de HTML y URLs, retirada de diacriticos, reduccion de caracteres repetidos, separacion de puntuacion y emojis, deduplicacion, tokenizacion y padding o truncado a 218 tokens. Se optimizo con Adam a una tasa de aprendizaje de 0,0001, tamano de lote 128, hasta 20 epocas, funcion de perdida `Sparse Categorical Crossentropy`, regularizacion L2 y callbacks de `EarlyStopping`, `ReduceLROnPlateau` y `ModelCheckpoint`. No se documenta el uso de RLHF ni de ajuste por preferencias, algo esperable en un clasificador de este tipo.

## Capacidades
- Clasificacion de sentimiento en texto arabe en tres clases: positiva, negativa y mixta.
- Devuelve la clase predicha junto con la puntuacion de confianza (probabilidad maxima de la capa softmax).
- Procesamiento de entradas de hasta 218 tokens, adecuado para resenas y comentarios breves.
- Incluye una funcion de limpieza de texto (`preprocess_text`) que debe aplicarse antes de la inferencia.
- Inferencia ligera compatible con CPU mediante Keras/TensorFlow.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni capacidad de agentes.
- No dispone de modo thinking ni de etiquetas think.
- Capacidad multilingue: limitada exclusivamente al arabe.

## Casos de uso
- Analisis de resenas de comercio electronico: clasificar automaticamente resenas de productos en arabe como positivas, negativas o mixtas para alimentar cuadros de mando de satisfaccion; el modelo esta entrenado precisamente sobre resenas, con un 0,74 de F1 en la clase negativa.
- Monitorizacion de reputacion en redes sociales: procesar comentarios y menciones en arabe para detectar volumen y polaridad de quejas, aplicando el preprocesado incluido para limpiar emojis, enlaces y diacriticos habituales en este tipo de texto.
- Enrutado de tickets de soporte: usar la clase y la confianza como senal para priorizar incidencias negativas hacia agentes humanos, aprovechando la latencia baja de un modelo recurrente pequeno en CPU.
- Clasificacion por lotes de encuestas abiertas: procesar respuestas de texto libre en arabe por lotes con la API de Keras, sin necesidad de GPU, para analisis de experiencias de usuario o estudios de mercado.
- Filtrado de resenas en plataformas de contenidos: marcar resenas negativas o mixtas para revision manual antes de su publicacion, usando el umbral de confianza de la softmax como criterio de derivacion.
- Prototipado y docencia: el repositorio incluye el cuaderno de Colab con el pipeline completo (limpieza, tokenizacion, entrenamiento y evaluacion), lo que lo hace util como referencia reproducible para tareas de clasificacion de texto en arabe.
- Senal auxiliar en sistemas mayores: combinar la polaridad predicha como caracteristica adicional en un pipeline de recomendacion o de analisis de calidad, donde no se requiere generacion de texto sino una etiqueta rapida.

## Benchmarks y rendimiento
Metricas declaradas por el autor sobre el conjunto de test:

| Metrica | Resultado |
|---|---|
| Exactitud en validacion | 68,41 % |
| Exactitud en test | 68,64 % |
| Perdida en test | 0,7328 |
| Macro precision | 68 % |
| Macro recall | 69 % |
| Macro F1 | 68 % |

Desglose por clase (test):

| Clase | Precision | Recall | F1 |
|---|---|---|---|
| Mixta (Mixed) | 0,62 | 0,55 | 0,58 |
| Negativa (Negative) | 0,72 | 0,76 | 0,74 |
| Positiva (Positive) | 0,71 | 0,76 | 0,73 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware
- El modelo es muy pequeno en numero de unidades (BiLSTM de 32 por direccion, densas de 32) y funciona sin problemas en CPU; no se publican estimaciones de VRAM, pero el grueso del peso corresponde a la matriz de embedding de 20.000 x 300.
- GPU recomendadas: no disponible (no se documentan requisitos especificos); cualquier GPU consumer, como una RTX 3060 o RTX 4090, es sobradamente suficiente para inferencia por lotes.
- Cabe en cualquier GPU consumer y practicamente en cualquier entorno de CPU moderna.
- Opciones de despliegue: Keras/TensorFlow nativo (unica via documentada), carga mediante `keras.models.load_model` con los ficheros `sentiment_model.keras`, `tokenizer.json`, `config.json` y `preprocess.py`. No se ha publicado integracion con vLLM, llama.cpp, Ollama ni TGI, y no existe una version GGUF.
- Latencia y throughput: no disponible en la documentacion; por tamano del modelo, la inferencia por peticion en CPU es del orden de milisegundos.
- Descarga del repositorio: `hf download SakinaSaif/Arabic-Sentiment-BiLSTM --local-dir Arabic-Sentiment-BiLSTM` (0,4 GB).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| SakinaSaif/Arabic-Sentiment-BiLSTM | BiLSTM + fastText | no disponible | 218 tokens | other | Exactitud 68,64 % en test; macro F1 68 % | Hugging Face (keras) |
| Modelos basados en transformer arabe ajustados para clasificacion (p. ej. variantes de AraBERT) | Transformer encoder | no disponible en esta busqueda | no disponible | no disponible | no disponible | no disponible |
| Otros clasificadores de sentimiento arabe en Hugging Face | various | no disponible | no disponible | various | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos verificados de modelos comparables; la comparativa se limita a senalar que el modelo aqui descrito es una alternativa recurrente ligera frente a los enfoques basados en transformers, que no se han documentado en esta ficha.

## Limitaciones y advertencias
- La clase mixta es claramente la peor clasificada: F1 de 0,58 frente a 0,74 y 0,73 en negativa y positiva, algo que el propio autor reconoce.
- La exactitud global (68,64 %) deja margen para error: aproximadamente una de cada tres predicciones en test es incorrecta.
- El rendimiento puede variar segun el dialecto arabe y el dominio del texto; el entrenamiento se hizo sobre resenas de dominio concreto, no sobre texto general.
- El idioma soportado es exclusivamente el arabe; no esta documentado ningun comportamiento en otros idiomas.
- La licencia figura como "other" sin detalle de terminos: antes de un uso comercial o de redistribucion es necesario revisar las condiciones reales del repositorio y del dataset original.
- El modelo no es un generador: no puede dar explicaciones ni resumir; solo emite etiqueta y confianza, por lo que no debe usarse en tareas de razonamiento o generacion.
- El pipeline depende obligatoriamente de `preprocess_text` y del `word_index` del tokenizer incluido; usar otra tokenizacion cambia el resultado.
- El identificador de paquete FIRMA es `keras`, con dependencias de TensorFlow y una estructura JSON personalizada en `tokenizer.json`, lo que dificulta la integracion con ecosistemas estandar de inferencia (ONNX, GGUF, vLLM).
- No se documenta el calculo de los parametros totales ni se ofrecen versiones cuantizadas, por lo que la estimacion de coste de despliegue debe medirse en cada entorno.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SakinaSaif/Arabic-Sentiment-BiLSTM
- Dataset util itz ado: https://huggingface.co/datasets/SakinaSaif/Arabic-Sentiment-Reviews-Cleaned
- Dataset original: https://huggingface.co/datasets/akhooli/ar_reviews_100k_3
- Demo (Space): https://huggingface.co/spaces/SakinaSaif/Arabic-Sentiment-2-App
- Cuaderno de Colab: https://huggingface.co/SakinaSaif/Arabic-Sentiment-BiLSTM/blob/main/Arabic-Sentiment-BiLSTM.ipynb

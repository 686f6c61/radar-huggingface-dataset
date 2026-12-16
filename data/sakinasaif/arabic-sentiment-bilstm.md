# SakinaSaif/Arabic-Sentiment-BiLSTM

## Resumen

Arabic-Sentiment-BiLSTM es un clasificador de sentimiento en arabe desarrollado por Sakina Saif y publicado en Hugging Face. Se trata de un modelo de deep learning construido con Keras que combina embeddings preentrenados de fastText (300 dimensiones) con una capa Bidirectional LSTM de 16 unidades y una cabeza densa que produce tres clases: positivo, negativo y mixto. El modelo esta disenado para analisis de sentimiento en resenas y textos en arabe, un idioma con recursos limitados en el ecosistema de PLN.

El modelo se entrena sobre el dataset `akhooli/ar_reviews_100k_3`, con casi 100.000 muestras divididas en entrenamiento, validacion y test. Su arquitectura es ligera (vocabulario de 20.000 tokens, longitud maxima de secuencia de 218) y el repositorio ocupa 0,3 GB, lo que lo hace adecuado para despliegues con recursos modestos. Es relevante como ejemplo de pipeline completo de PLN en arabe con preprocesado especifico del idioma y como alternativa de bajo coste frente a modelos transformer multilingues mucho mas grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM (Keras) con embeddings fastText preentrenados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 218 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | no disponible (formato nativo Keras) |
| Idiomas soportados | arabe (ar) |
| Licencia | other |
| Formato de pesos | Keras (`.keras`), tokenizer en JSON, config en JSON y script de preprocesado en Python |

## Arquitectura y entrenamiento

La red tiene la siguiente estructura: capa de embedding fastText de 300 dimensiones con vocabulario de 20.000 tokens, SpatialDropout1D con tasa 0,35, una capa Bidirectional LSTM de 16 unidades, Dropout de 0,5, capa Dense de 32 unidades con activacion ReLU, otro Dropout de 0,5 y capa de salida de 3 unidades con Softmax. El entrenamiento usa el optimizador Adam con tasa de aprendizaje 0,0003, batch size de 128, hasta 20 epocas, funcion de perdida Sparse Categorical Crossentropy, regularizacion L2 y callbacks EarlyStopping, ReduceLROnPlateau y ModelCheckpoint.

El dataset de partida tenia 99.999 muestras; tras limpieza quedaron 99.971, repartidas en 79.976 de entrenamiento, 9.997 de validacion y 9.998 de test. El preprocesado incluye eliminacion de HTML y URL, retirada de diacriticos arabes, reduccion de caracteres repetidos, separacion de puntuacion y emojis, eliminacion de duplicados, tokenizacion y padding/truncation. No se menciona uso de RLHF, DPO ni tecnicas de ajuste por preferencias.

## Capacidades

- Clasificacion de texto en tres clases de sentimiento: positivo (إيجابي), negativo (سلبي) y mixto (مختلط).
- Analisis de sentimiento sobre resenas y textos en arabe.
- Preprocesado integrado especifico para arabe (diacriticos, caracteres repetidos, emojis, HTML/URL).
- No soporta generacion de texto, tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades de vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al arabe; no se documenta soporte para otros idiomas.

## Casos de uso

- Analisis de resenas de productos en comercio electronico: el modelo clasifica resenas en arabe en positivo, negativo o mixto, permitiendo agregar puntuaciones de satisfaccion por producto o vendedor con un coste computacional bajo.
- Monitorizacion de redes sociales: procesar menciones y comentarios en arabe para detectar quejas o sentimiento negativo y priorizar respuestas de atencion al cliente.
- Encuestas de satisfaccion abiertas: clasificar respuestas de texto libre en arabe para obtener metricas cuantitativas de satisfaccion sin revision manual.
- Filtrado de contenido en plataformas: detectar comentarios negativos o problematicos en foros y secciones de comentarios en arabe.
- Analisis de opinion sobre marcas: agregar el sentimiento de miles de resenas para construir paneles de seguimiento de reputacion.
- Etiquetado asistido de datos: usar el modelo como preetiquetador para acelerar la anotacion de nuevos corpus en arabe, con revision humana posterior.
- Clasificacion de tickets de soporte: enrutar automaticamente incidencias segun el tono del mensaje del usuario en arabe.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test:

| Metrica | Valor |
|---|---:|
| Precision de validacion | 65,82 % |
| Precision de test | 65,81 % |
| Perdida de test | 0,7558 |
| Precision macro | 65 % |
| Recall macro | 66 % |
| F1 macro | 65 % |

Informe de clasificacion por clase:

| Clase | Precision | Recall | F1 |
|---|---:|---:|---:|
| Mixed | 0,61 | 0,46 | 0,53 |
| Negative | 0,67 | 0,76 | 0,71 |
| Positive | 0,68 | 0,75 | 0,72 |

No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo es muy pequeno (BiLSTM de 16 unidades y embeddings de 300 dimensiones con vocabulario de 20.000 tokens).
- GPU recomendadas: cualquier GPU consumer es suficiente; no requiere A100 ni H100. Funciona en CPU con latencias aceptables para lotes pequenos.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, incluso GPUs integradas) y en CPU.
- Opciones de despliegue: TensorFlow/Keras nativo, TensorFlow Serving, o exportacion a ONNX para inferencia optimizada. No hay soporte directo documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arabic-Sentiment-BiLSTM | BiLSTM + fastText | no disponible | 218 tokens | other | Hugging Face |
| MARBERT (sentiment) | Transformer BERT | ~163 M | 512 tokens | MIT/Apache (segun variante) | Hugging Face |
| AraBERT (sentiment) | Transformer BERT | ~136 M | 512 tokens | Apache 2.0 | Hugging Face |
| CAMeLBERT (sentiment) | Transformer BERT | ~110 M | 512 tokens | MIT | Hugging Face |

Los modelos transformer preentrenados en arabe (AraBERT, MARBERT, CAMeLBERT) suelen obtener precisiones superiores en tareas de sentimiento, pero requieren mas recursos y tienen arquitecturas mas complejas. El BiLSTM de Sakina Saif es mas ligero y facil de desplegar en entornos con restricciones de memoria, a costa de un rendimiento menor (en torno al 65 % de precision).

## Limitaciones y advertencias

- Dificultad para identificar sentimiento mixto: F1 de 0,53 en la clase Mixed, con recall de 0,46.
- El rendimiento puede variar entre dialectos arabes y dominios; el modelo se entrena sobre un dataset concreto de resenas.
- Precision global moderada (65,81 % en test), insuficiente para aplicaciones donde se requiera alta fiabilidad sin revision humana.
- Licencia "other": no se especifican los terminos exactos, por lo que es necesario revisar las condiciones antes de uso comercial.
- Modelo no generativo: no soporta conversacion, razonamiento, tool calling ni otras capacidades de los LLM.
- Longitud maxima de secuencia de 218 tokens: textos mas largos se truncan, lo que puede perder informacion relevante.
- No hay informacion sobre sesgos especificos ni sobre el equilibrio de clases del dataset de entrenamiento.
- En produccion conviene combinar con revision humana o con un modelo transformer mas grande cuando la precision sea critica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SakinaSaif/Arabic-Sentiment-BiLSTM
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/SakinaSaif/arabic1-sentment-app
- Dataset: https://huggingface.co/datasets/akhooli/ar_reviews_100k_3

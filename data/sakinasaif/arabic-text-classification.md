# SakinaSaif/arabic-text-classification

## Resumen

`SakinaSaif/arabic-text-classification` es un clasificador de sentimiento para resenas de empresas en arabe desarrollado por SakinaSaif. No es una red neuronal: se trata de un pipeline clasico de scikit-learn que combina un `TfidfVectorizer` con un `MultinomialNB` (Naive Bayes multinomial) entrenado sobre 30.400 resenas limpias y evaluado sobre 7.601 resenas reservadas. El artefacto completo ocupa 865 KB en un unico fichero `Arabic_Sentiment_Model.joblib`.

El modelo resuelve la clasificacion de resenas en tres etiquetas (`إيجابي` positiva, `سلبي` negativa y `محايد` neutral), aunque en la practica solo discrimina correctamente entre positiva y negativa: no predijo la clase neutral ni una sola vez en el conjunto de test. Es relevante como linea base ligera y desplegable en CPU para analisis de opiniones en arabe, y como ejemplo de preprocesado especifico para arabe (normalizacion de alef/yaa/taa marbuta, lematizacion con CAMeL Tools y correccion ortografica).

Su vocabulario es de 11.653 palabras individuales (unigramas) y requiere aplicar la funcion `clean_review` del proyecto antes de inferir, ya que se entreno exclusivamente sobre texto ya limpiado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TfidfVectorizer + MultinomialNB (Naive Bayes multinomial) con ajustes por defecto |
| Parametros totales | No disponible (modelo no neuronal; vocabulario de 11.653 unigramas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (bolsa de palabras sin ventana de contexto; el vectorizador procesa el documento completo) |
| Tipos de cuantizacion | No disponible (artefacto joblib de 865 KB) |
| Idiomas soportados | Arabe (`ar`), con mezcla de arabe estandar moderno y dialecto en los datos de entrenamiento |
| Licencia | No disponible |
| Formato de pesos | `Arabic_Sentiment_Model.joblib` (serializacion joblib de scikit-learn 1.9.1) |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal probabilistico clasico, no una arquitectura de deep learning. El pipeline aplica `TfidfVectorizer` con configuracion por defecto (unigramas, 11.653 terminos) y alimenta las representaciones TF-IDF a un `MultinomialNB`. Al ser Naive Bayes, asume independencia condicional entre terminos y no captura orden, sintaxis ni negacion compuesta.

Los datos provienen de `SakinaSaif/Arabic-Text-Classification_dataset_clean`, version limpiada del dataset Arabic Company Reviews de Fahd Seddik (40.046 resenas originales). Tras eliminar resenas vacias, duplicadas y faltantes quedaron 38.001, divididas 80/20 con estratificacion de clases (`random_state=42`): 30.400 de entrenamiento y 7.601 de test. El preprocesado (`clean_review`) elimina HTML, enlaces, correos, diacriticos, digitos y puntuacion; convierte emojis en descripciones en arabe; traduce una lista corta de palabras en ingles y descarta el resto; corrige ortografia con `pyspellchecker`; elimina stop words conservando negaciones como `لا` y `ليس`; y lematiza con CAMeL Tools unificando variantes de alef, yaa y taa marbuta. No consta uso de RLHF, DPO ni ajuste fino adicional.

## Capacidades

- Clasificacion binaria efectiva de sentimiento (positiva frente a negativa) en resenas de empresas en arabe.
- Clasificacion en tres etiquetas nominales (`إيجابي`, `سلبي`, `محايد`), con la advertencia de que la clase neutral no se predice.
- Manejo de texto mixto arabe-ingles tras el preprocesado y de emojis convertidos a texto arabe.
- Soporte de negaciones simples como tokens preservados durante el filtrado de stop words, aunque no de negacion a nivel de frase.
- Inferencia muy ligera en CPU con scikit-learn 1.9.1.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Analisis de opiniones de clientes en paneles de control: clasificar en lote resenas de empresas en arabe y agregar proporciones de positivas y negativas por producto o periodo, aprovechando la baja huella de 865 KB para ejecutarlo en cualquier servidor.
- Moderacion y enrutado de tickets: separar resenas negativas para escalarlas a soporte y positivas para marketing, siempre que el texto pase por `clean_review` antes de la prediccion.
- Clasificacion de resenas a gran escala en entornos sin GPU: procesar cientos de miles de documentos por lotes con el pipeline de scikit-learn y CAMeL Tools disponible en el entorno.
- Linea base de evaluacion para proyectos de NLP en arabe: comparar modelos neuronales o transformers arabes frente a accuracy 0,823 / macro F1 0,556 en el mismo split de 7.601 resenas.
- Prototipado academico y de investigacion: ejemplos de preprocesado para arabe con normalizacion de letras, lematizacion y correccion ortografica, reproducibles desde el notebook del autor.
- Demo interactiva via la Space del autor (`SakinaSaif/classficationapp`), útil para validar rapidamente el comportamiento del modelo con nuevas resenas antes de integrarlo en un backend.
- Clasificacion de encuestas y resenas de un unico dominio empresarial similar al de entrenamiento (alrededor del 80 % de los datos originales son de la empresa `talbat`).

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados por terceros), sobre un 20 % reservado del dataset limpio (7.601 resenas):

| Metrica | Valor |
|---|---|
| Accuracy | 0,8232 |
| Macro F1 | 0,5565 |

Desglose por clase publicado en la model card (mismo split de 7.601 resenas):

| Clase | Precision | Recall | F1 | Resenas |
|---|---:|---:|---:|---:|
| `إيجابي` (positiva) | 0,85 | 0,89 | 0,87 | 4.481 |
| `سلبي` (negativa) | 0,78 | 0,82 | 0,80 | 2.749 |
| `محايد` (neutral) | 0,00 | 0,00 | 0,00 | 371 |
| Media macro | 0,54 | 0,57 | 0,56 | 7.601 |
| Media ponderada | 0,78 | 0,82 | 0,80 | 7.601 |

Nota del autor: al eliminar duplicados antes del preprocesado, aproximadamente el 14 % de los textos de test limpios tambien aparecen en entrenamiento; excluyendolos, la accuracy baja a 0,811 y el macro F1 a 0,55.

## Requisitos de hardware

- VRAM para inferencia: 0 GB; el modelo es CPU-only (artefacto joblib de 865 KB mas las dependencias de Python).
- GPU: no requiere ni aprovecha GPU; alternativas irrelevantes para este modelo.
- Ejecutable en cualquier portatil o contenedor de bajo perfil, incluidos entornos sin GPU y Raspberry Pi, con Python y scikit-learn 1.9.1.
- Despliegue: directamente con `scikit-learn` + `joblib` en un script o API Python; tambien via Hugging Face Space (`SakinaSaif/classficationapp`). No aplican vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje con pesos neuronales.
- Dependencias de preprocesado: `camel-tools==1.6.0`, `pyspellchecker`, `nltk`, `emoji`, `huggingface_hub` y `gradio` para la demo.
- Latencia y throughput: no disponibles de forma medida; por tratarse de TF-IDF + Naive Bayes con 11.653 terminos, la inferencia es de milisegundos por documento en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `SakinaSaif/arabic-text-classification` | TF-IDF + MultinomialNB (scikit-learn) | No disponible (vocabulario de 11.653 unigramas) | Bolsa de palabras | Accuracy 0,823 / macro F1 0,556 en su split | No disponible | Hugging Face (joblib) |
| Clasificadores tipo AraBERT / CAMeLBERT (familia BERT arabe) | Transformer encoder | No disponible en esta ficha | Limitado (tipico 512 tokens) | No disponible en esta ficha | No disponible en esta ficha | Requiere verificacion aparte |
| Alternativas neuronales ligeras para arabe (p. ej. char-CNN, distilBERT arabe) | Red neuronal | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |

No se han publicado comparativas directas frente a modelos de la misma tarea en la informacion disponible; la comparacion anterior es meramente estructural y los modelos de las filas 2 y 3 se listan como referencia de categoria sin datos verificados en esta ficha.

## Limitaciones y advertencias

- Clase neutral sin capacidad: el modelo no predijo `محايد` en ninguna de las 371 resenas neutrales del test; debe tratarse como clasificador binario positivo/negativo.
- Negacion mal capturada: al trabajar con unigramas, frases como `الخدمة ليست جيدة` ("el servicio no es bueno") se clasifican como positivas.
- Sesgo de dominio: alrededor del 80 % de las resenas originales son de una unica empresa (`talbat`), por lo que el rendimiento sera inferior en noticias, redes sociales u otros sectores.
- Dialectos: la lematizacion se basa en arabe estandar moderno, por lo que palabras dialectales pueden reducirse de forma incorrecta.
- Ruido en las etiquetas: parte de las etiquetas del dataset no coinciden con el texto de la resena.
- Dependencia estricta del preprocesado: si no se aplica `clean_review`, las predicciones se degradan; la funcion solo se distribuye dentro del notebook de entrenamiento y de la Space del autor.
- Fuga parcial de datos: aproximadamente el 14 % de los textos de test limpios aparecen en entrenamiento al eliminar duplicados antes del preprocesado; excluyendolos, la accuracy cae a 0,811.
- Licencia no declarada: no disponible, lo que impide confirmar los terminos de uso comercial en produccion.
- Carga de joblib: los ficheros joblib pueden ejecutar codigo al cargarse; solo debe cargarse desde fuentes de confianza.
- Versionado fragil: el modelo depende de `scikit-learn==1.9.1`; versiones distintas pueden romper la deserializacion.
- Riesgo de alucinacion: no aplica, es un clasificador con salida etiquetada, no un modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SakinaSaif/arabic-text-classification
- Space de demo: https://huggingface.co/spaces/SakinaSaif/classficationapp
- Dataset: https://huggingface.co/datasets/SakinaSaif/Arabic-Text-Classification_dataset_clean
- Dataset original (Kaggle, Arabic Company Reviews de Fahd Seddik): https://www.kaggle.com/datasets/fahdseddik/arabic-company-reviews
- Notebook de entrenamiento: `Arabic-Text-Classification.ipynb` (incluido en el repositorio del modelo)

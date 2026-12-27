# SakinaSaif/arabic-text-classification

## Resumen

`SakinaSaif/arabic-text-classification` es un clasificador de sentimiento para resenas de empresas en arabe, publicado por SakinaSaif. No se trata de una red neuronal ni de un modelo de lenguaje: es un `Pipeline` de scikit-learn compuesto por un `TfidfVectorizer` y un clasificador `MultinomialNB` (Naive Bayes multinomial) entrenado con ajustes por defecto. El artefacto pesa 865 KB (`Arabic_Sentiment_Model.joblib`) y maneja un vocabulario de 11.653 palabras.

El problema que resuelve es acotado y concreto: etiquetar texto arabe en tres clases (`إيجابي`, `سلبي`, `محايد`, es decir, positivo, negativo y neutro). Sobre una particion de test de 7.601 resenas alcanza una exactitud del 82,32 % y un macro F1 del 55,65 %, si bien la clase neutra presenta F1 de 0,00: en la practica funciona como un clasificador binario positivo/negativo.

Su relevancia es metodologica y de referencia: demuestra el coste minimo (menos de 1 MB de pesos, inferencia en CPU) de una linea base de PLN arabe con TF-IDF, y sirve como punto de comparacion frente a clasificadores neuronales o modelos generativos. Requiere la misma funcion de preprocesado `clean_review` que se uso en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: `TfidfVectorizer` + `MultinomialNB` (ajustes por defecto) |
| Parametros totales | No aplica (modelo estadistico clasico, no neuronal); vocabulario de 11.653 terminos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de bolsa de palabras sin ventana de contexto) |
| Tipos de cuantizacion | No aplica; serializado en joblib (865 KB) |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | No disponible |
| Formato de pesos | joblib (`Arabic_Sentiment_Model.joblib`) |
| Libreria | scikit-learn 1.9.1 |
| Pipeline HF | `text-classification` |
| Etiquetas de salida | `إيجابي`, `سلبي`, `محايد` |
| Tamano del repositorio | 0.0 GB (artefacto de 865 KB) |

## Arquitectura y entrenamiento

La arquitectura es un `Pipeline` clasico de dos etapas: vectorizacion TF-IDF del texto preprocesado seguida de un clasificador `MultinomialNB` con hiperparametros por defecto. No hay capa de atencion, embeddings ni decodificacion autorregresiva; la prediccion es el argmax de la probabilidad posterior sobre las tres clases.

El entrenamiento se realizo sobre el dataset `SakinaSaif/Arabic-Text-Classification_dataset_clean`, version limpia de "Arabic Company Reviews" de Fahd Seddik (Kaggle). Originalmente 40.046 resenas; tras eliminar nulos, duplicados y textos vacios quedaron 38.001, repartidas 80/20 con estratificacion de clases (`random_state=42`): 30.400 para entrenamiento y 7.601 para test.

El preprocesado (`clean_review`) elimina etiquetas HTML, URLs, correos electronicos, diacriticos, numeros y puntuacion; convierte emojis a descripcion arabe; traduce una lista corta de palabras inglesas frecuentes y descarta el resto del texto no arabe; corrige ortografia con `pyspellchecker`; elimina stopwords conservando negaciones (`لا`, `ليس`); y lematiza con CAMeL Tools unificando formas de alef, ya y ta marbuta. Como observacion del propio autor, tras el preprocesado un 14 % de los textos de test limpios aparecen tambien en entrenamiento; sin ese solapamiento la exactitud baja a 0,811 y el macro F1 a 0,55.

## Capacidades

- Clasificacion de sentimiento en arabe en tres categorias: positivo, negativo y neutro (aunque la neutra no se predice de forma efectiva).
- Procesamiento de texto arabe tras normalizacion morfologica y ortografica mediante CAMeL Tools.
- Inferencia en CPU con coste computacional minimo (modelo de 865 KB).
- Distingue razonablemente bien resenas positivas y negativas: F1 de 0,87 en positivo y 0,80 en negativo.
- No soporta tool calling ni function calling.
- No soporta agentes, razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidad generativa: solo devuelve la etiqueta de clase.
- No soporta vision ni audio.

## Casos de uso

- Analisis de resenas de empresas o comercios en arabe: dado un corpus de resenas, aplicar `clean_review` y obtener la etiqueta positivo/negativo para calcular un indice de satisfaccion; el modelo cabe en cualquier entorno de CPU.
- Monitorizacion de opinion en portales de quejas: clasificacion por lotes de resenas nuevas para separar las negativas y priorizar su gestion por atencion al cliente, con la ventaja de que el coste por documento es minimo.
- Prototipado rapido de un clasificador de sentimiento en un cuaderno: sirve como linea base (techo de 82,3 % de exactitud) contra la que medir modelos neuronales o basados en transformers antes de invertir en ellos.
- Filtrado de comentarios en aplicaciones de marketplace: descartar o marcar comentarios negativos en una cola de moderacion, aceptando el riesgo conocido de falsos positivos en frases con negacion.
- Trabajo academico comparativo sobre PLN arabe: el pipeline reproducible (dataset limpio, funcion de limpieza, particion 80/20 con `random_state=42` y metricas por clase) permite replicar con exactitud un experimento de referencia TF-IDF + Naive Bayes.
- Extraccion de senal en informes trimestrales: clasificar resenas recopiladas de un sector concreto para obtener una metrica simple de polaridad, siempre que el dominio se parezca al de los datos de entrenamiento.
- Demo interactiva en un Space de Hugging Face: el autor publica `SakinaSaif/classficationapp`, que expone la funcion `clean_review` y el pipeline en una interfaz Gradio para pruebas manuales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la particion de test de 7.601 resenas del dataset `SakinaSaif/Arabic-Text-Classification_dataset_clean` (no verificados por terceros, `verified: false`):

| Metrica | Valor |
|---|---|
| Accuracy | 0,8232 |
| Macro F1 | 0,5565 |
| Weighted F1 | 0,80 |

Desglose por clase:

| Clase | Precision | Recall | F1 | Resenas |
|---|---:|---:|---:|---:|
| `إيجابي` | 0,85 | 0,89 | 0,87 | 4.481 |
| `سلبي` | 0,78 | 0,82 | 0,80 | 2.749 |
| `محايد` | 0,00 | 0,00 | 0,00 | 371 |
| Macro | 0,54 | 0,57 | 0,56 | 7.601 |
| Weighted | 0,78 | 0,82 | 0,80 | 7.601 |

Nota del autor: al eliminar duplicados antes de la limpieza, un 14 % de los textos de test limpios reaparecen en entrenamiento; sin ese solapamiento la exactitud es 0,811 y el macro F1 0,55. No hay otros benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un pipeline TF-IDF + Naive Bayes de 865 KB; no necesita GPU y funciona en cualquier maquina, incluso en entornos muy limitados.
- VRAM: 0 GB; no se requiere memoria de GPU.
- GPU recomendadas: no aplica, ninguna.
- Tamano en disco: 865 KB para el joblib, mas las dependencias de Python (scikit-learn 1.9.1, joblib, camel-tools 1.6.0, pyspellchecker, nltk, emoji, gradio) y los datos linguisticos que descarga CAMeL Tools en la primera ejecucion.
- Despliegue: carga directa con joblib; el autor ofrece un Space de Gradio (`SakinaSaif/classficationapp`). No aplica vLLM, llama.cpp, Ollama ni TGI, que son runtimes para modelos neuronales.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo (vectorizacion dispersa y un producto matricial sobre 11.653 terminos) cabe esperar latencias de microsegundos por documento, pero es una estimacion, no un dato publicado.
- Requisito funcional critico: hay que aplicar exactamente la misma funcion `clean_review` antes de predecir; sin ella los resultados no son validos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|---|
| `SakinaSaif/arabic-text-classification` | TF-IDF + MultinomialNB (scikit-learn) | 865 KB, vocabulario de 11.653 terminos | No disponible (bolsa de palabras) | Arabe | No disponible | Accuracy 0,8232; Macro F1 0,5565 (test propio) |
| Clasificador Naive Bayes binario entrenado sobre el mismo corpus | TF-IDF + NB | No disponible | No disponible | Arabe | No disponible | Accuracy 0,811 sin solapamiento de duplicados (dato del autor) |
| Modelos de transformadores arabes preentrenados (p. ej. familia MARBERT, AraBERT) | Transformer codificador | No disponible en la informacion | No disponible | Arabe | No disponible | No disponible |
| Modelos generativos multilingues con instrucciones | Decoder MoE o denso | No disponible en la informacion | No disponible | Multilingue | No disponible | No disponible |

La comparacion cuantitativa con modelos neuronales no esta disponible en la informacion proporcionada; no se han listado cifras de benchmarks de alternativas.

## Limitaciones y advertencias

- Clase neutra no detectada: el modelo no predijo la clase `محايد` en ninguna resena de test (F1 de 0,00); la clase representa en torno al 5 % de los datos. En produccion debe tratarse como un clasificador binario positivo/negativo.
- Negacion: al operar sobre palabras aisladas con TF-IDF, puede fallar en frases negativas; el autor cita el ejemplo de "الخدمة ليست جيدة" (el servicio no es bueno), clasificado como positivo.
- Sesgo de dominio: cerca del 80 % de las resenas originales proceden de una sola empresa (`talbat`), de modo que el rendimiento se degrada en otros dominios como noticias o redes sociales.
- Dialectos: la lematizacion se basa en datos de arabe estandar moderno y puede equivocarse con palabras dialectales.
- Ruido en las etiquetas: algunas etiquetas del dataset no coinciden con el contenido de la resena.
- Solapamiento train/test: un 14 % de los textos de test limpios aparecen en entrenamiento tras eliminar duplicados, lo que infla ligeramente las metricas publicadas (exactitud 0,823 frente a 0,811 sin solapamiento).
- Licencia no disponible: no consta termino de licencia, por lo que el uso comercial no esta autorizado de forma explicita y requiere contactar con el autor.
- Riesgo de seguridad al cargar pesos: los archivos joblib pueden ejecutar codigo al deserializarse; deben cargarse solo desde fuentes fiables.
- Dependencia de version: requiere scikit-learn 1.9.1 para garantizar compatibilidad del pipeline serializado; ademas, la primera ejecucion descarga datos linguisticos de CAMeL Tools, lo que exige conectividad.
- Desempeno metrico: el macro F1 de 0,56 y la precision de 0,78 en la clase negativa implican una tasa de error apreciable si se usa para decisiones sensibles; debe calibrarse y validarse por clase en el dominio objetivo.
- Idiomas: solo arabe; el texto en otros idiomas se descarta o degrada durante el preprocesado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SakinaSaif/arabic-text-classification
- Space de demostracion: https://huggingface.co/spaces/SakinaSaif/classficationapp
- Dataset de entrenamiento: https://huggingface.co/datasets/SakinaSaif/Arabic-Text-Classification_dataset_clean
- Dataset original (Kaggle, Fahd Seddik): https://www.kaggle.com/datasets/fahdseddik/arabic-company-reviews
- Cuaderno de entrenamiento: `Arabic-Text-Classification.ipynb` (dentro del repositorio del modelo)

# qmmughal/urdu-topic-classifier

## Resumen

`urdu-topic-classifier` es un clasificador de texto en urdu desarrollado por el usuario de Hugging Face `qmmughal`. Clasifica articulos en diez temas: politica, deportes, religion, historia, geografia y lugares, ciencia y tecnologia, artes y literatura, salud y medicina, economia y empresa, y entretenimiento. No es una red neuronal: es un pipeline clasico de scikit-learn que combina normalizacion ortografica del urdu, TF-IDF de palabras y de caracteres, y una SVM lineal con calibracion sigmoide.

El modelo se entrena sobre `urdu-topic-wiki`, un conjunto derivado de la Wikipedia en urdu con 13.412 articulos de entrenamiento y validacion y 1.491 de test. En la particion de test declara una accuracy de 94,70% y un macro F1 de 94,69%, con la clase Historia como la mas debil (F1 89,73%). Su interes practico es que ofrece una linea base ligera, rapida y sin GPU para tareas de enrutado y clasificacion tematica de contenido en urdu, un idioma con menos recursos que el ingles o el castellano.

El repositorio ocupa 0,2 GB, se distribuye con licencia CC BY-SA 4.0 (heredada de Wikipedia) y se carga con skops, lo que exige registrar los tipos personalizados del pipeline como confiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: normalizador de urdu + TF-IDF de palabras (1-2 gramos, hasta 300.000 features) y de caracteres (char_wb 2-5 gramos, hasta 400.000 features) + LinearSVC (C=0.5) dentro de CalibratedClassifierCV (metodo sigmoid, cv=5) |
| Parametros totales | no disponible (modelo lineal; el numero de parametros equivale a los pesos del SVM, no se publica) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo basado en bolsas de n-gramos, sin ventana de contexto definida; admite documentos de longitud arbitraria, el costo crece con el numero de terminos) |
| Tipos de cuantizacion | no disponible (no se aplican cuantizaciones tipo GGUF/INT8; el modelo es de precision de coma flotante de scikit-learn) |
| Idiomas soportados | urdu (`ur`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `model.skops` (serializacion de skops de scikit-learn) + `topic_pipeline.py` con los tipos personalizados |

## Arquitectura y entrenamiento

El pipeline aplica primero un `UrduNormalizer` que realiza normalizacion NFC, mapea letras arabes a sus equivalentes en urdu (ك a ک, ي y ى a ی, ه a ہ, ة y ۃ a ہ), elimina diacriticos y tatweel, sustituye el zero-width non-joiner por un espacio y colapsa espacios en blanco. Despues extrae dos vistas TF-IDF sublineales: una de palabras con n-gramos de 1 a 2 (min_df 2, hasta 300.000 features) y otra de caracteres con char_wb de 2 a 5 gramos (min_df 3, hasta 400.000 features). Sobre esa representacion se entrena un `LinearSVC` con C=0.5 envuelto en `CalibratedClassifierCV` con metodo sigmoide y validacion cruzada de 5 pliegues, de modo que `predict_proba` devuelve confianzas utilizables.

La seleccion de configuracion se hizo comparando varias combinaciones de features y clasificadores sobre la particion de validacion, donde la combinacion de TF-IDF de palabras y caracteres con LinearSVC (C=0.5) alcanzo un 95,03% de accuracy. El modelo final se reajusto sobre train + validacion (13.412 articulos) y se evaluo una unica vez en el test reservado. La entrada recomendada es el titulo y el texto unidos como `title + " ۔ " + text`, aunque solo el texto obtiene una accuracy de test de 94,77%. Fue entrenado con scikit-learn 1.10.0 y skops 0.16.0. Las etiquetas del conjunto de datos se derivaron automaticamente de las categorias de Wikipedia.

## Capacidades

- Clasificacion de texto en urdu en diez categorias tematicas fijas: politica, deportes, religion, historia, geografia y lugares, ciencia y tecnologia, artes y literatura, salud y medicina, economia y empresa y entretenimiento.
- Salida de probabilidades calibradas por clase mediante `predict_proba`, util para umbralizar casos de baja confianza.
- Clasificacion de documentos largos (articulos completos) sin limite de contexto fijo.
- Normalizacion robusta de variantes ortograficas del urdu (letras arabes, diacriticos, tatweel y ZWNJ).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No es multilingue: solo esta entrenado en urdu; el castellano o el ingles no estan soportados.

## Casos de uso

- Enrutado de articulos en un CMS o portal de noticias en urdu: el modelo asigna cada pieza a una de las diez secciones editoriales con probabilidad asociada, lo que permite automatizar la taxonomia y derivar a revision humana solo los casos con confianza baja.
- Etiquetado previo de corpus para investigacion en PLN en urdu: clasificar lotes de texto no etiquetado como paso de preanotacion antes de una revision manual o de entrenar un modelo supervisado mayor.
- Organizacion de archivos y bases documentales: ingerir articulos de Wikipedia en urdu extraidos por scraping y agruparlos por tema para construir indices de busqueda o colecciones tematicas.
- Filtrado tematico en sistemas de recomendacion: seleccionar o descartar contenido de ciertos temas (por ejemplo, deportes o entretenimiento) antes de mostrar recomendaciones.
- Moderacion y analisis de contenido de referencia: clasificar grandes volumenes de texto en buses y contar la distribucion tematica por fuente o fecha para estudios de medios.
- Linea base en experimentos de investigacion: comparar arquitecturas neuronales o modelos multilingues preentrenados contra este clasificador ligero con las mismas particiones y metricas (accuracy y macro F1).
- Monitorizacion de foros y secciones de comentarios en urdu: clasificar mensajes largos por tematica principal para generar paneles de distribucion tematica, siempre que el texto se parezca al registro enciclopedico.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy (test, 1.491 articulos) | 94,70% |
| Macro F1 | 94,69% |
| Weighted F1 | 94,70% |
| Accuracy en validacion (seleccion previa) | 95,03% |

Desglose por clase en la particion de test:

| Tema | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| Deportes | 98,68 | 100,00 | 99,34 | 150 |
| Entretenimiento | 98,03 | 99,33 | 98,68 | 150 |
| Economia y empresa | 99,32 | 96,67 | 97,97 | 150 |
| Politica | 96,60 | 94,67 | 95,62 | 150 |
| Salud y medicina | 93,71 | 95,04 | 94,37 | 141 |
| Ciencia y tecnologia | 95,24 | 93,33 | 94,28 | 150 |
| Geografia y lugares | 91,14 | 96,00 | 93,51 | 150 |
| Artes y literatura | 92,62 | 92,00 | 92,31 | 150 |
| Religion | 89,68 | 92,67 | 91,15 | 150 |
| Historia | 92,25 | 87,33 | 89,73 | 150 |

La mayor confusion se produce entre Historia y Geografia (8 articulos de historia predichos como geografia) y entre Religion y Artes y literatura. No hay otros benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU; el modelo es un SVM lineal con vectores TF-IDF dispersos y se ejecuta en cualquier maquina contemporanea.
- VRAM estimada: 0 GB en GPU (no hay aceleracion GPU nativa en scikit-learn para este pipeline).
- RAM estimada: unos 0,2 GB para cargar el modelo serializado, mas el espacio de las matrices TF-IDF (hasta 700.000 features potentiales por dimension); para lotes grandes conviene procesar por bloques.
- GPU recomendadas: no aplica; no hay version optimizada para A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: no es relevante, el cuello de botella es CPU.
- Opciones de despliegue: carga directa con `skops.io.load` en un script de Python, empaquetado en una API propia (FastAPI, Flask) o dentro de un contenedor; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo lineal, los tiempos por documento son del orden de milisegundos o menos segun el tamano del texto y el hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|---|
| `qmmughal/urdu-topic-classifier` | Pipeline TF-IDF + SVM lineal | no disponible (modelo lineal) | no definido | urdu | CC BY-SA 4.0 | Accuracy 94,70%, macro F1 94,69% en urdu-topic-wiki test |
| Modelos multilingues basados en transformers (p. ej. ca. 300M a 7B) | Transformer preentrenado con ajuste fino | segun el modelo | 512 a 128k tokens segun el modelo | cienes | variable | no disponible en la informacion proporcionada |
| Clasificadores especificos de urdu por tema (SVM, regresion logistica) | Modelos clasicos | no disponible | no definido | urdu | variable | no disponible en la informacion proporcionada |

No se dispone de cifras concretas de alternativas en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Entrenado con articulos enciclopedicos de Wikipedia en urdu; noticias, titulares, redes sociales y lenguaje conversacional tienen otra distribucion y longitud, por lo que la precision sera inferior a la reportada.
- Siempre devuelve una de las diez etiquetas, aunque el texto no encaje en ninguna; es obligatorio revisar las probabilidades calibradas para descartar entradas de baja confianza.
- Solo clasificacion con una unica etiqueta: textos con varios temas reciben una sola categoria principal.
- Las etiquetas del conjunto de datos se derivaron automaticamente de categorias de Wikipedia; existe ruido de etiquetado heredado.
- Historia es la clase mas debil (F1 89,73%) y se confunde con Geografia; Religion y Artes y literatura tambien presentan confusion.
- CC BY-SA 4.0 es una licencia de comparticion bajo condiciones: el uso comercial esta permitido, pero se exige atribucion a la Wikipedia en urdu y a sus contribuyentes, y las obras derivadas deben distribuirse bajo la misma licencia.
- La carga con skops exige declarar como confiables `sklearn.calibration._CalibratedClassifier`, `sklearn.calibration._SigmoidCalibration`, `topic_pipeline.TfidfFeatures` y `topic_pipeline.UrduNormalizer`, y descargar `topic_pipeline.py` junto al modelo.
- No tiene modelo descriptivo de atributos, no genera texto y no tiene ventana de contexto con gestion de atencion: los textos muy largos pueden diluir la senal de los terminos discriminativos.
- No hay verificacion externa de las metricas: las cifras las declara el autor y estan marcadas como `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qmmughal/urdu-topic-classifier
- Demo en Hugging Face Space: https://huggingface.co/spaces/qmmughal/urdu-topic-classifier
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/qmmughal/urdu-topic-wiki
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Ficheros del repo: `model.skops`, `topic_pipeline.py`, `test_metrics.json` (incluye matriz de confusion)

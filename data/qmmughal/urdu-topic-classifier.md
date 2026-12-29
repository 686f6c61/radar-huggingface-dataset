# qmmughal/urdu-topic-classifier

## Resumen

`urdu-topic-classifier` es un clasificador supervisado de texto en urdu desarrollado por el usuario de Hugging Face qmmughal, dentro de su colección Urdu Open NLP Suite. No es un modelo generativo ni una red neuronal profunda: se trata de un pipeline clásico de scikit-learn que combina normalización lingüística del urdu, extracción de características TF-IDF a nivel de palabra y de carácter, y un SVM lineal con calibración sigmoide para producir probabilidades. Clasifica un texto en una de diez categorías temáticas: política, deportes, religión, historia, geografía y lugares, ciencia y tecnología, arte y literatura, salud y medicina, economía y negocios, y entretenimiento.

El problema que resuelve es concreto: etiquetar de forma automática artículos enciclopédicos en urdu, un idioma con menos herramientas NLP disponibles que el inglés. El modelo se entrenó sobre un corpus derivado de Wikipedia en urdu (qmmughal/urdu-topic-wiki) y alcanza un 94,70 % de accuracy y un 94,69 % de macro-F1 en un conjunto de test congelado de 1.491 artículos. Su relevancia actual radica en que ofrece una línea base ligera, reproducible y de entrenamiento rápido (13.412 artículos, CPU suficiente) frente a alternativas basadas en transformers multilingües, con un tamaño de repositorio de solo 0,2 GB y sin necesidad de GPU.

El modelo está pensado para textos de una sola etiqueta en urdu estándar y con un registro enciclopédico. Es adecuado para experimentos y prototipos de clasificación temática en urdu; no está diseñado para redes sociales, noticias breves o conversación, donde la precisión cae por el cambio de registro y longitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline lineal de scikit-learn: normalizador de urdu + TF-IDF combinado (palabra y carácter) + LinearSVC calibrado con CalibratedClassifierCV (sigmoide, cv=5) |
| Parametros totales | No aplica (modelo clásico de features + SVM lineal; no hay pesos neuronales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el vectorizador TF-IDF trabaja sobre n-gramas de palabra (1–2) y de carácter (char_wb 2–5) con vocabulario hasta 300.000 y 400.000 features respectivamente |
| Tipos de cuantizacion | No disponible (no aplica a modelos sklearn/skops) |
| Idiomas soportados | Urdu (ur) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | skops (`model.skops`) + `topic_pipeline.py` con clases personalizadas |

## Arquitectura y entrenamiento

El pipeline consta de tres etapas encadenadas. Primero, `UrduNormalizer` aplica normalización Unicode NFC, mapea letras árabes a sus equivalentes urdu (ك→ک, ي/ى→ی, ه→ہ, ة/ۃ→ہ), elimina diacríticos y tatweel, sustituye el no-joiner de anchura cero por espacio y colapsa los espacios en blanco. Segundo, `TfidfFeatures(kind="both")` calcula dos matrices TF-IDF sublineales: una de palabras en n-gramas 1–2 (min_df 2, hasta 300.000 features) y otra de caracteres en gramas char_wb 2–5 (min_df 3, hasta 400.000 features), concatenándolas. Tercero, un `CalibratedClassifierCV(LinearSVC(C=0.5), method="sigmoid", cv=5)` produce predicciones con `predict_proba` utilizable como puntuación de confianza.

El autor evaluó varias combinaciones de features y clasificadores sobre el split de validación; la mejor fue TF-IDF de palabra y carácter con LinearSVC (C=0.5), con un 95,03 % de accuracy en validación. El modelo final se entrenó sobre train + validación (13.412 artículos) y se evaluó una sola vez sobre el split de test (1.491 artículos). El corpus de entrenamiento son artículos de Wikipedia en urdu, y las etiquetas se derivaron automáticamente de las categorías de Wikipedia, lo que introduce algo de ruido en el entrenamiento. El entrenamiento se realizó con scikit-learn 1.10.0 y skops 0.16.0. La entrada esperada es `título + " ۔ " + texto`, o solo el texto; usar solo el texto arroja un accuracy de test de 94,77 %, prácticamente equivalente.

## Capacidades

- Clasificación de texto en urdu en diez temas: política, deportes, religión, historia, geografía y lugares, ciencia y tecnología, arte y literatura, salud y medicina, economía y negocios, y entretenimiento.
- Salida probabilística calibrada (probabilidades por clase) gracias a la calibración sigmoide.
- Preprocesamiento robusto de errores tipográficos y variantes del urdu (normalización de letras árabes, eliminación de diacríticos y tatweel).
- Funcionamiento en CPU sin GPU, con latencia baja por ser un modelo lineal disperso.
- Etiquetado de una sola etiqueta por documento (multiclase, single-label).
- Integración directa con el ecosistema Python (scikit-learn, skops, huggingface_hub).
- Sin capacidades de visión, audio, generación de texto, razonamiento multi-paso, tool calling ni agentes.

## Casos de uso

- Enriquecimiento de un corpus de Wikipedia en urdu: clasificar artículos nuevos o no etiquetados por tema para construir un índice navegable o alimentar un buscador temático, usando el modelo sobre el campo de texto del artículo.
- Curaduría y limpieza de datasets de urdu: preetiquetar grandes volúmenes de texto enciclopédico con etiquetas aproximadas antes de revisión humana, reduciendo el coste de anotación manual con una precisión superior al 94 % en test.
- Construcción de un clasificador de contenidos para un portal o repositorio de documentos en urdu: filtrar y ordenar documentos por temática (por ejemplo, distinguir salud de ciencia y tecnología) en un pipeline en CPU.
- Prototipado rápido de un sistema de recomendación temática en urdu: usar la probabilidad top-k del modelo para sugerir categorías afines a un documento dado.
- Análisis de sesgos temáticos en fuentes hindúes o paquistaníes: comparar la distribución de temas clasificados entre distintas colecciones de artículos y detectar sobrerrepresentación de categorías.
- Línea base para investigación en NLP en urdu: punto de comparación reproducible frente a modelos transformer multilingües, con métricas detalladas por clase en `test_metrics.json` y una demo pública en Hugging Face Spaces.
- Filtrado previo en un sistema de gestión documental: detectar el tema dominante de documentos en urdu antes de pasar los relevantes a un modelo generativo o a un revisor humano.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados).

| Metrica | Valor | Dataset / split |
|---|---|---|
| Accuracy | 94,70 % (0.9470) | Urdu Topic Wiki, test (1.491 artículos) |
| Macro F1 | 94,69 % (0.9469) | Urdu Topic Wiki, test |
| Weighted F1 | 94,70 % | Urdu Topic Wiki, test |
| Accuracy (validación) | 95,03 % | Urdu Topic Wiki, validación |

Resultados por clase en el split de test:

| Tema | Precisión | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| Deportes | 98,68 | 100,00 | 99,34 | 150 |
| Entretenimiento | 98,03 | 99,33 | 98,68 | 150 |
| Economía y negocios | 99,32 | 96,67 | 97,97 | 150 |
| Política | 96,60 | 94,67 | 95,62 | 150 |
| Salud y medicina | 93,71 | 95,04 | 94,37 | 141 |
| Ciencia y tecnología | 95,24 | 93,33 | 94,28 | 150 |
| Geografía y lugares | 91,14 | 96,00 | 93,51 | 150 |
| Arte y literatura | 92,62 | 92,00 | 92,31 | 150 |
| Religión | 89,68 | 92,67 | 91,15 | 150 |
| Historia | 92,25 | 87,33 | 89,73 | 150 |

La mayor fuente de confusión es entre Historia y Geografía (8 artículos de Historia predichos como Geografía) y, en menor medida, entre Religión y Arte y literatura.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (el modelo no usa GPU; es un pipeline lineal disperso sobre CPU).
- GPU recomendadas: ninguna en particular; funciona en cualquier CPU moderna. Si se usa GPU no aporta ventaja significativa.
- Cabida en GPU de consumo: sí, en cualquiera; de hecho no requiere GPU.
- RAM aproximada: el repositorio pesa unos 0,2 GB y las matrices TF-IDF pueden ocupar varios cientos de MB en memoria según el vocabulario y el tamaño del lote.
- Opciones de despliegue: carga directa con skops + scikit-learn en un servicio Python, integración con Hugging Face Hub vía `hf_hub_download`, o despliegue en Hugging Face Spaces (existe una demo pública). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles cifrados en la documentación; por ser un modelo lineal disperso, la inferencia por documento es del orden de milisegundos en una CPU convencional.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qmmughal/urdu-topic-classifier | TF-IDF + LinearSVC calibrado | No aplica | N/A (n-gramas) | 94,70 % accuracy en test | CC BY-SA 4.0 | Hugging Face + Space |
| Modelos transformer multilingües (p. ej. mBERT, XLM-R fine-tuned) | Transformer preentrenado | Cientos de millones | Hasta 512 tokens (típico) | No disponible en esta ficha | Variable (MIT, Apache, etc.) | Hugging Face |
| Otras alternativas de clasificación en urdu | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Nota: no se dispone de cifras de rendimiento publicadas para las alternativas en esta categoría dentro de la información proporcionada; la comparación debe hacerse con cautela y probando en el mismo conjunto de test.

## Limitaciones y advertencias

- Entrenado sobre artículos enciclopédicos de Wikipedia en urdu; noticias, titulares, redes sociales y conversación usan un registro y longitud distintos, por lo que la precisión será previsiblemente inferior en esos dominios.
- Siempre asigna una de las diez clases, incluso cuando el texto no encaja en ninguna; es imprescindible consultar la puntuación de confianza antes de usar la predicción en producción.
- Modelo single-label: textos que cubren varios temas reciben una única etiqueta dominante, lo que puede perder información.
- Las etiquetas de entrenamiento se derivaron automáticamente de categorías de Wikipedia, por lo que arrastra algo de ruido de etiquetado.
- Historia es la clase más débil (F1 89,73 %), confundida frecuentemente con Geografía; Religión (F1 91,15 %) también muestra precisión baja (89,68 %).
- Licencia CC BY-SA 4.0: el uso comercial es posible, pero con obligaciones de atribución (crédito a Wikipedia en urdu y a sus contribuyentes) y de compartir igual (ShareAlike) de las obras derivadas; conviene revisar implicaciones si se integra en productos propietarios.
- Dependencia de código personalizado: la carga requiere `topic_pipeline.py` y declarar explícitamente las clases confiables en `sio.load`, lo que añade fricción operativa frente a un formato estándar de transformers.
- Solo soporta urdu; no hay garantías de rendimiento con transliteraciones latinas o dialectos no documentados en el corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qmmughal/urdu-topic-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/qmmughal/urdu-topic-wiki
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/qmmughal/urdu-topic-classifier
- Colección Urdu Open NLP Suite: https://huggingface.co/collections/qmmughal/urdu-open-nlp-suite-6b29fd1ddb19b86952673e0f
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/

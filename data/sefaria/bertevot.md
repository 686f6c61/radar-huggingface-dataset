# Sefaria/BeRTevot

## Resumen

BeRTevot es un modelo de extracción de características (feature-extraction) especializado en la desambiguación de abreviaturas hebreas y arameas (roshei tevot) en contexto. Lo desarrolla Sefaria, la organización sin ánimo de lucro responsable de la biblioteca digital de textos judíos del mismo nombre, y se distribuye como un ajuste fino del modelo BEREL 3.0 de Dicta. El modelo no genera texto: recibe una abreviatura y un contexto, y clasifica cuál de las lecturas candidatas que le ofrece el léxico de Sefaria es la correcta, devolviendo una distribución de probabilidad sobre las clases de sentido (senses).

El problema que resuelve es concreto y difícil: en el corpus rabínico, abreviaturas como ר"ש o palabras truncadas como אחרי' pueden expandirse a decenas de lecturas distintas según el contexto, y la resolución correcta depende del libro, del autor y de la frase. BeRTevot aborda esto con una arquitectura siamesa sobre BEREL 3.0 (BERT hebreo) que compara la representación contextualizada de la abreviatura con embeddings precalculados de cada lectura posible, combinando similitud coseno, un prior de frecuencia y, opcionalmente, tablas específicas por libro.

La relevancia actual es práctica: el repositorio no contiene solo los pesos, sino un paquete completo de inferencia (léxico, embeddings de lecturas, clases de sentido, código de detección y generación de candidatos) que permite desplegar el sistema en CPU. El modelo tiene 183.754.752 parámetros y una ventana de 512 tokens, y está pensado como componente de un pipeline de procesamiento de textos judíos, no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (siamesa), ajuste fino de dicta-il/BEREL_3.0, con span pooling y logit_scale |
| Parámetros totales | 183.754.752 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (200 palabras de contexto a cada lado de la abreviatura) |
| Tipos de cuantización | no disponible (pesos en safetensors; embeddings de lecturas en fp16) |
| Idiomas soportados | hebreo (he), arameo (arc) |
| Licencia | no disponible |
| Formato de pesos | safetensors (modelo), npy fp16 (embeddings de lecturas), JSON (léxico, sentidos, tablas) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de BEREL 3.0, un BERT para hebreo de Dicta, adaptado a una tarea de ranking. La arquitectura es siamesa: la abreviatura, envuelta en marcadores `<abbr>` añadidos y con 200 palabras de contexto a cada lado, se codifica con el transformer y se compara mediante similitud coseno con embeddings precalculados de cada lectura candidata del léxico. La salida final combina esa similitud con un prior de frecuencia (`train_counts.json`, que registra cuántos ejemplos de entrenamiento etiqueta cada lectura) y, si se proporciona el libro, con un boost de tabla específica por obra. El modelo incluye un parámetro `logit_scale` y pooling de span.

El entrenamiento se realizó sobre ejemplos etiquetados por lectura, con un vocabulario de finalización de 211.077 palabras para palabras truncadas (palabras vistas cinco o más veces en 4,9 millones de tokens de texto de la biblioteca). Las tablas por libro se construyeron a partir de pasajes cuyas lecturas coincidieron dos lectores LLM independientes, no de anotación humana gold, y actúan estrictamente como prior. La validación reportada por el autor sobre 250 filas de validación de sentido mayoritario da un 95,6% de top-1 con la tokenización correcta frente a un 85,2% con `AutoTokenizer` bajo transformers 5.21, con peso de prior cero. Con leave-one-out sobre 49 libros, el modelo solo alcanza un 89,9% de top-1 y alrededor del 95% con las tablas.

Una innovación técnica destacable es el tratamiento de la tokenización: el tokenizador de BEREL define su propio pre-tokenizador que mantiene enteras abreviaturas como תנ"ך y ר"ש, y el código del repositorio carga el tokenizador directamente desde `tokenizer.json` mediante `load_tokenizer`, porque `AutoTokenizer` de transformers 5 ignora ese pre-tokenizador y pierde unos 10 puntos de top-1.

## Capacidades

- Desambiguación de abreviaturas hebreas y arameas (roshei tevot) en contexto, devolviendo las clases de sentido ordenadas por probabilidad.
- Expansión de palabras truncadas (por ejemplo, לכתחי') eligiendo entre las 8 palabras más frecuentes que comienzan por sus letras, por lectura de prefijo.
- Detección de tokens que parecen abreviaturas, con hasta cuatro letras de prefijo adjuntas (כ puede preceder a ב o ש, como en כבזוה"ק o כשהקב"ה).
- Interpretación de numerales (י"ד como ארבעה עשר) y de referencias como סק"X como סעיף קטן X.
- Lecturas de cita (סקי"א), excluidas para numerales desnudos o tokens terminados en geresh.
- Descarte de nombres de letras, vocales y nombres divinos escritos con gershayim (אל"ף, קמ"ץ, הוי"ה).
- Soporte opcional de tablas por libro: 494 obras cubiertas, con cinco familias de tablas compartidas (Rashi sobre el Talmud, Tosafot, Rishonim sobre el Talmud con 159 volúmenes, comentarios a la Mishná con 185 volúmenes y Malbim con 44 volúmenes).
- Inferencia en CPU, ya que los candidatos se embeben por adelantado.
- No soporta generación de texto, tool calling, agentes ni visión: es un modelo de ranking de lecturas.

## Casos de uso

- Indexación y búsqueda en la biblioteca de Sefaria: expandir las abreviaturas de un pasaje antes de indexarlo permite que una búsqueda por la forma expandida (por ejemplo, "רשב"ל" como "רבי שמעון בן לקיש") encuentre el texto, usando el contexto de 200 palabras a cada lado para desambiguar.
- Enriquecimiento de corpus rabínicos para investigación: procesar un tratado completo y anotar cada abreviatura con su lectura más probable y su distribución de sentidos, lo que facilita análisis estadísticos de terminología.
- Traducción asistida de textos judíos: el pipeline puede preexpandir abreviaturas antes de pasar el texto a un traductor automático, reduciendo errores en términos como ר"ש, que cambia de sentido según el libro.
- Construcción de glosarios y diccionarios contextuales: generar, para cada obra, la lista de lecturas que realmente usa en sus abreviaturas, aprovechando las tablas por libro y el campo `book_tables.json`.
- Control de calidad de ediciones digitales: detectar abreviaturas mal transcritas o ambiguas comparando el `top_cosine` con el umbral, ya que un valor bajo sugiere que el token no es una abreviatura (palabra entrecomillada, nombre propio).
- Resolución de referencias legales: interpretar סק"X como סעיף קטן X y numerales como י"ד en textos de halajá, integrable en pipelines de extracción de citas normativas.
- Análisis de autoría y estilo: comparar las distribuciones de lecturas elegidas entre autores o ediciones para estudiar convenciones de abreviación.

## Benchmarks y rendimiento

Los datos de rendimiento proporcionados por el autor son los siguientes:

| Evaluación | Resultado |
|---|---|
| Top-1 en 250 filas de validación de sentido mayoritario, tokenización correcta (transformers 5.21, prior 0) | 95,6% |
| Top-1 en las mismas filas con `AutoTokenizer` bajo transformers 5.21 | 85,2% |
| Top-1 leave-one-out sobre 49 libros, solo modelo | 89,9% |
| Top-1 leave-one-out sobre 49 libros, con tablas | ~95% |
| Rishonim sobre el Talmud (159 volúmenes, leave-one-volume-out) | 93,6% → 96,1% |
| Comentarios a la Mishná (185 volúmenes) | 91,0% → 96,6% |
| Malbim (44 volúmenes) | 87,8% → 90,2% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo que es coherente con la naturaleza del modelo, que no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 183,7 millones de parámetros, los pesos en fp32 ocupan aproximadamente 0,7 GB y en fp16 unos 0,37 GB, a lo que se suman los embeddings de lecturas en fp16 (360 MB para el vocabulario de finalización).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor indica que la CPU es válida porque los candidatos se embeben por adelantado. Una RTX 4090 o una A100 no aportan ventaja significativa frente a una GPU de gama media.
- Cabe en cualquier GPU consumer, incluidas GTX 1060 de 6 GB o superiores, y en CPU.
- Opciones de despliegue: el paquete incluye su propio código de inferencia (`roshei_tevot/predict.py`) que requiere torch, transformers, tokenizers y numpy; el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y endpoints de Hugging Face, aunque la información no detalla la configuración.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sefaria/BeRTevot | 183,7 M | 512 tokens | Ranking de lecturas de abreviaturas hebreas/arameas | no disponible | Hugging Face |
| dicta-il/BEREL_3.0 | no disponible | no disponible | Modelo base BERT hebreo para feature-extraction | no disponible | Hugging Face |
| Modelos LLM generalistas (p. ej. familia Llama, Qwen) | miles de millones | decenas de miles de tokens | Generación y razonamiento multilingüe | variables | Hugging Face |

La comparación directa con LLM generalistas no es del todo justa: BeRTevot resuelve una tarea acotada con un modelo pequeño y determinista, mientras que un LLM podría expandir abreviaturas mediante prompting, con mayor coste, latencia y riesgo de alucinación. La información disponible no permite comparar con otros modelos especializados en desambiguación de abreviaturas hebreas.

## Limitaciones y advertencias

- El modelo solo clasifica las lecturas que se le ofrecen; no genera expansiones fuera del léxico, las tablas o el vocabulario de finalización incluidos.
- El softmax siempre suma 1, por lo que una abreviatura inexistente puede recibir una distribución aparentemente segura; el autor recomienda usar `top_cosine` como señal de que el token no es una abreviatura.
- Las tablas por libro se construyeron a partir de acuerdo entre dos lectores LLM, no de anotación humana gold, y actúan solo como prior; sin indicar el libro, no se aplican.
- Bajo transformers 5, `AutoTokenizer` rompe la tokenización de abreviaturas y pierde unos 10 puntos de top-1; es obligatorio usar `load_tokenizer`.
- El contexto está limitado a 512 tokens, con 200 palabras a cada lado de la abreviatura; abreviaturas cuya desambiguación dependa de información más lejana pueden resolverse mal.
- El modelo está restringido a hebreo y arameo; no cubre otros idiomas ni tareas generativas.
- La licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial; conviene consultar el repositorio antes de integrarlo en producción.
- Riesgo de sesgo hacia lecturas frecuentes en el corpus de Sefaria, dado el prior de frecuencia derivado de 4,9 millones de tokens de la biblioteca.
- No se han publicado evaluaciones de sesgo, robustez ante texto ruidoso ni comportamiento fuera del dominio rabínico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sefaria/BeRTevot
- Modelo base BEREL 3.0: https://huggingface.co/dicta-il/BEREL_3.0
- Sefaria: https://www.sefaria.org/
- Biblioteca de textos de Sefaria: https://www.sefaria.org/texts/Tanakh
- Sefaria en Wikipedia: https://en.wikipedia.org/wiki/Sefaria
- Sefaria en hebreo: https://www.sefaria.org.il/translations/en?set-language-cookie

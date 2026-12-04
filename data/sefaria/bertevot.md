# Sefaria/BeRTevot

## Resumen

BeRTevot es un modelo de extracción de características (feature-extraction) desarrollado por Sefaria, la organización sin ánimo de lucro responsable de la biblioteca digital de textos judíos. El modelo resuelve un problema muy concreto dentro del procesamiento del hebreo y el arameo rabínicos: desambiguar abreviaturas (roshei tevot, como ר"ש) y palabras truncadas (como אחרי') en función del contexto en el que aparecen, eligiendo entre las lecturas que un lexicón de referencia ofrece para cada forma. No genera texto libre: actúa como un ranker siamés que puntúa candidatos predefinidos.

Técnicamente es un fine-tuning de dicta-il/BEREL_3.0, un BERT de 183,7 millones de parámetros, adaptado con pooling sobre el span marcado y un parámetro `logit_scale` para producir embeddings de contexto y de lectura comparables por similitud coseno. Su relevancia actual radica en que ataca un cuello de botella clásico de la digitalización de textos rabínicos: la misma abreviatura puede tener decenas de expansiones distintas según el tratado, el comentarista o la época.

El repositorio no contiene solo pesos, sino una release completa: lexicón, embeddings por lectura, clases de sentido, tablas por libro y código de inferencia, empaquetados conjuntamente para que no puedan emparejarse versiones incompatibles. Soporta hebreo (`he`) y arameo (`arc`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), fine-tuning siamés de BEREL 3.0 con span pooling y `logit_scale` |
| Parámetros totales | 183.754.752 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (200 palabras de contexto a cada lado de la abreviatura) |
| Tipos de cuantización | no disponible (pesos en safetensors; embeddings de lectura en fp16) |
| Idiomas soportados | he (hebreo), arc (arameo) |
| Licencia | no disponible |
| Formato de pesos | safetensors (modelo), npy fp16 (embeddings de lectura), JSON (lexicón, sentidos, tablas) |

## Arquitectura y entrenamiento

El modelo parte de BEREL 3.0, un encoder BERT de 183,7 millones de parámetros entrenado para hebreo. Sefaria lo fine-tunea en configuración siamesa: el contexto (la abreviatura envuelta en marcadores `<abbr>` más 200 palabras a cada lado, hasta 512 tokens) se codifica y se resume mediante media sobre el span marcado; cada lectura candidata tiene un embedding precalculado. La puntuación final combina similitud coseno escalada (`logit_scale * cosine`) con un prior de frecuencia derivado de `train_counts.json`: `log(1 + count)` ponderado por `prior_weight` (0,5 por defecto). El resultado se normaliza con softmax sobre el conjunto de candidatos ofrecidos.

El pipeline de inferencia no es opcional y forma parte del diseño: detección de tokens con aspecto de abreviatura (hasta cuatro letras prefijas, con reglas especiales para כ ante ב o ש), descarte de nombres divinos y vocálicos escritos con gershayim, generación de candidatos desde el lexicón (lecturas literales, numerales, `סעיף קטן X` para `סק"X`, las 8 palabras más frecuentes para truncamientos), codificación y puntuación. Las tablas por libro son un prior opcional: cinco familias (Rashi sobre el Talmud, Tosafot, Rishonim sobre el Talmud con 159 volúmenes, comentarios a la Mishná con 185 volúmenes y Malbim con 44) cubren 494 obras y elevan el top-1 mediante leave-one-out de 89,9% a aproximadamente 95% en el conjunto evaluado. Un detalle crítico de compatibilidad: con transformers 5, `AutoTokenizer` ignora el pre-tokenizador propio de BEREL y fragmenta las abreviaturas, perdiendo unos 10 puntos de top-1 (95,6% frente a 85,2% en 250 filas de validación); debe usarse `roshei_tevot.encoding.load_tokenizer`.

## Capacidades

- Desambiguación contextual de abreviaturas hebreas y arameas (roshei tevot) contra un lexicón de Sefaria.
- Expansión de palabras truncadas eligiendo entre las 8 palabras más frecuentes de la biblioteca que comparten prefijo.
- Interpretación de numerales escritos con geresh o gershayim (por ejemplo י"ד como "catorce").
- Resolución de referencias del tipo `סק"X` como "סעיף קטן X".
- Agrupación de lecturas equivalentes en clases de sentido (por ejemplo איכא דאמרי / אית דאמרין).
- Puntuación con probabilidad agregada por respuesta, reparto entre variantes ortográficas, frecuencia y coseno bruto (`top_cosine`).
- Detección de falsos positivos: un `top_cosine` bajo señala que el token probablemente no es una abreviatura.
- Ajuste opcional por libro mediante tablas específicas, incluyendo títulos propios de un autor.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre.

## Casos de uso

- Digitalización de corpus rabínicos: al procesar ediciones de Talmud, Mishná o comentarios, el modelo expande automáticamente las abreviaturas de cada pasaje antes de indexarlo, usando la tabla del libro correspondiente para elevar la precisión.
- Enriquecimiento de la biblioteca de Sefaria: generar enlaces entre el texto fuente y las entradas del lexicón de roshei tevot, facilitando la navegación y la búsqueda de lecturas alternativas.
- Búsqueda de texto completo: normalizar abreviaturas a su forma expandida permite que una consulta escrita con la forma completa recupere pasajes que usan la abreviatura, y viceversa.
- Análisis filológico y académico: estudiar la distribución de lecturas de una misma abreviatura por autor, época o tratado, aprovechando el reparto de probabilidad entre variantes ortográficas.
- Corrección de transcripciones OCR: marcar tokens sospechosos mediante `top_cosine` bajo y proponer la lectura más probable para revisión humana.
- Construcción de glosarios anotados: usar la salida estructurada (`senses`, `readings`, `freq`, `label`) para generar anotaciones de referencia que alimenten otros modelos o recursos lingüísticos.
- Desambiguación en pipelines de traducción asistida: resolver la abreviatura antes de pasarla a un sistema de traducción, evitando que el traductor la trate como cadena opaca.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las evaluaciones internas del autor sobre desambiguación de abreviaturas:

| Evaluación | Resultado |
|---|---|
| Top-1 en validación (250 filas, mayoría de sentido, tokenización correcta, prior 0) | 95,6% |
| Top-1 con `AutoTokenizer` de transformers 5.21 (misma muestra) | 85,2% |
| Leave-one-out sobre 49 libros, solo modelo | 89,9% top-1 |
| Leave-one-out sobre 49 libros, con tablas por libro | ~95% top-1 |
| Rishonim sobre el Talmud (159 volúmenes), leave-one-volume-out | 93,6% → 96,1% con tablas |
| Comentarios a la Mishná (185 volúmenes) | 91,0% → 96,6% con tablas |
| Malbim (44 volúmenes) | 87,8% → 90,2% con tablas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, y no proceden para un modelo de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp32 para los 183,7 millones de parámetros del encoder; los embeddings de lectura (135 MB en fp16) se cargan en CPU.
- El autor indica explícitamente que CPU es suficiente, ya que los candidatos se embeben por adelantado y solo se codifica el contexto en tiempo de inferencia.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) acelera el encoder; A100 o H100 no aportan ventaja significativa para este tamaño.
- Cabe holgadamente en GPU consumer, e incluso en entornos sin GPU.
- Opciones de despliegue: el paquete incluye su propio código (`roshei_tevot.predict.RosheiTevot`) sobre PyTorch y transformers; el tag `text-embeddings-inference` sugiere compatibilidad con TEI, aunque la integración específica del pipeline de candidatos requiere el código incluido.
- Latencia y throughput: no disponibles en la información proporcionada; la carga de lexicón y embeddings es el coste dominante al arrancar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sefaria/BeRTevot | 183,7 M | 512 tokens | Desambiguación de abreviaturas hebreas/arameas | no disponible | Hugging Face |
| dicta-il/BEREL_3.0 | no disponible en la información | no disponible | Encoder hebreo general (base de BeRTevot) | no disponible | Hugging Face |
| Otros modelos de desambiguación de abreviaturas rabínicas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo rankea lecturas que se le ofrecen; no puede proponer una expansión ausente del lexicón, salvo que una tabla por libro la inyecte.
- Las tablas por libro se construyeron a partir de pasajes donde dos lectores LLM independientes coincidieron, no sobre oro humano; deben tratarse como prior, no como verdad.
- El softmax siempre suma 1, por lo que una abreviatura inexistente puede recibir una lectura con alta probabilidad; hay que vigilar `top_cosine` para detectar falsos positivos.
- El uso de `AutoTokenizer` con transformers 5 degrada el rendimiento en unos 10 puntos de top-1; es obligatorio usar `load_tokenizer`.
- El contexto se limita a 512 tokens y 200 palabras por lado; abreviaturas cuya desambiguación dependa de información más lejana pueden resolverse mal.
- Solo cubre hebreo y arameo; no es multilingüe ni genera texto.
- La licencia no está disponible en la información, por lo que el uso comercial requiere verificación previa con el autor.
- Riesgo de sesgo hacia las lecturas más frecuentes en la biblioteca de Sefaria, mitigado pero no eliminado por el prior y las tablas.
- No se han publicado evaluaciones independientes; las cifras proceden del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sefaria/BeRTevot
- Modelo base BEREL 3.0: https://huggingface.co/dicta-il/BEREL_3.0
- Sefaria: https://www.sefaria.org/
- Biblioteca de textos de Sefaria: https://www.sefaria.org/texts/Tanakh
- Sefaria en Wikipedia: https://en.wikipedia.org/wiki/Sefaria

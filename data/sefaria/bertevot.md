# Sefaria/BeRTevot

## Resumen

BeRTevot es un modelo de extracción de características (feature-extraction) desarrollado por Sefaria para resolver un problema muy concreto del procesamiento de textos judíos clásicos: desambiguar abreviaturas hebreas y arameas (roshei tevot, como ר"ש) y palabras truncadas (como אחרי') según el contexto en el que aparecen. No es un modelo generativo, sino un clasificador que, dada una abreviatura y su contexto, ordena las lecturas posibles que el léxico de Sefaria recoge para ella. El modelo se construye como un fine-tuning siamés de dicta-il/BEREL_3.0, un BERT hebreo, y cuenta con 183.754.752 parámetros.

La relevancia del modelo es doble. Por un lado, ataca un problema de larga cola en la digitalización de textos rabínicos: una misma abreviatura puede tener decenas de lecturas distintas y solo el contexto permite decidir cuál es la correcta. Por otro, el repositorio no es solo un conjunto de pesos: incluye el léxico completo, los embeddings por lectura, las clases de sentido, las tablas por libro y el código de inferencia, todo empaquetado en un único build para evitar desajustes entre componentes. El modelo se distribuye bajo licencia no disponible en la información proporcionada y soporta hebreo y arameo.

La versión publicada es la v8 (6 de diciembre de 2026) y está pensada para ejecutarse en CPU, ya que los candidatos se embeben por adelantado. Esto la hace adecuada para integrarse en pipelines de procesamiento de bibliotecas digitales sin necesidad de GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (siamese, fine-tune de dicta-il/BEREL_3.0) |
| Parámetros totales | 183.754.752 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (200 palabras de contexto a cada lado de la abreviatura) |
| Tipos de cuantización | no disponible (pesos safetensors; embeddings de lectura en fp16) |
| Idiomas soportados | he (hebreo), arc (arameo) |
| Licencia | no disponible |
| Formato de pesos | safetensors, npy (embeddings), json (léxico y tablas) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning siamés de BEREL 3.0, un encoder BERT para hebreo. La arquitectura siamesa implica que el modelo compara la representación de la abreviatura en contexto con las representaciones de cada lectura candidata, y produce un ranking de sentidos. El modelo incorpora un parámetro `logit_scale` y pooling por span para agregar la representación de la abreviatura. La inferencia se realiza envolviendo el token en marcadores `<abbr>` y codificando 200 palabras de contexto a cada lado, con un máximo de 512 tokens.

El repositorio incluye el léxico de readings (con frecuencias de biblioteca), un embedding fp16 por lectura (incluyendo 211.077 palabras a las que puede completarse una palabra truncada, 360 MB), las clases de sentido (que agrupan lecturas que son variantes ortográficas de una misma respuesta) y `train_counts.json`, que actúa como prior de frecuencia por clave. Además, se incluyen tablas opcionales por libro construidas a partir de pasajes en los que dos lectores LLM independientes coincidieron en la lectura (no gold humano), que actúan estrictamente como prior y solo se aplican si se pasa el título del libro. Las tablas cubren 494 obras y cinco familias (Rashi sobre el Talmud, Tosafot, Rishonim sobre el Talmud, comentarios a la Mishná y Malbim), con mejoras de top-1 medidas mediante leave-one-out: del 89,9% del modelo solo a aproximadamente el 95% con tablas.

Una innovación destacable es la gestión explícita del tokenizador: BEREL define su propio pre-tokenizer que mantiene unidas abreviaturas como תנ"ך y ר"ש. Transformers 5 ignora esa definición con `AutoTokenizer`, lo que cuesta unos 10 puntos de top-1 (95,6% con la tokenización correcta frente a 85,2% con `AutoTokenizer` en transformers 5.21, con peso de prior 0). Por eso el repositorio incluye `load_tokenizer` y advierte de no usar `AutoTokenizer.from_pretrained` con transformers 5.

## Capacidades

- Desambiguación contextual de abreviaturas hebreas y arameas (roshei tevot): ordena las lecturas posibles según el contexto.
- Expansión de palabras truncadas: ofrece las 8 palabras más frecuentes que comienzan por las letras de la palabra truncada, por cada lectura de prefijo, a partir de un vocabulario de completado de 211.077 palabras.
- Interpretación de numerales: convierte numerales hebreos (י"ד) en su lectura textual (ארבעה עשר), también detrás de prefijos y con numerales de una letra con geresh (בג').
- Detección de abreviaturas con letras de prefijo adjuntas (hasta cuatro; כ puede preceder a ב o ש, como en כבזוה"ק, כשהקב"ה, וכבש"ס).
- Exclusión de nombres de letras, vocales y nombres divinos escritos con gershayim (אל"ף, וי"ו, יודי"ן, קמ"ץ, ציר"י, הוי"ה), que el modelo leía con p~1.
- Lecturas de cita (סקי"א) para tokens que no son numerales desnudos ni terminan en geresh.
- Puntuación de confianza: devuelve `top_cosine` (coseno máximo bruto antes de prior y book boost) para detectar tokens que no son abreviaturas.
- Soporte de tablas por libro opcionales para mejorar el ranking cuando se conoce la obra.
- No soporta tool calling, function calling, agentes ni generación de texto: es un modelo de feature-extraction/clasificación.

## Casos de uso

- Digitalización de bibliotecas rabínicas: expandir automáticamente las abreviaturas de un corpus de Talmud, Mishná o comentarios antes de indexarlo o publicarlo, usando el contexto de 200 palabras a cada lado para resolver ambigüedades.
- Enriquecimiento de metadatos en Sefaria y proyectos similares: generar anotaciones de lectura por abreviatura que permitan enlazar el texto con las entradas del léxico y con las obras citadas.
- Búsqueda y recuperación de textos: normalizar abreviaturas y palabras truncadas a su forma completa para que las consultas de los usuarios encuentren coincidencias que de otro modo se perderían.
- Traducción asistida de textos judíos: proporcionar al traductor la lectura más probable de cada abreviatura con su glosa en inglés y su probabilidad, reduciendo el trabajo manual de consulta del léxico.
- Análisis filológico y académico: estudiar la distribución de lecturas de una abreviatura a lo largo de una obra o de un autor, usando las tablas por libro y las frecuencias del léxico.
- Procesamiento por lotes en CPU: al embeber los candidatos por adelantado, el modelo puede ejecutarse en CPU sobre grandes volúmenes de texto sin GPU, integrándose en pipelines de preprocesamiento nocturno.
- Control de calidad de ediciones digitales: detectar tokens que el modelo marca con `top_cosine` bajo (posibles falsos positivos, palabras entrecomilladas o nombres) para revisión humana.

## Benchmarks y rendimiento

Los datos de rendimiento disponibles en la información proporcionada son métricas internas de validación, no benchmarks estándar:

| Métrica | Resultado |
|---|---|
| Top-1 con tokenización correcta (250 filas de validación de sentido mayoritario, peso de prior 0) | 95,6% |
| Top-1 con `AutoTokenizer` bajo transformers 5.21 (misma muestra) | 85,2% |
| Top-1 leave-one-out sobre 49 libros (modelo solo) | 89,9% |
| Top-1 leave-one-out sobre 49 libros (con tablas) | ~95% |
| Rishonim sobre el Talmud (159 volúmenes, leave-one-volume-out) | 93,6% -> 96,1% |
| Comentarios a la Mishná (185 volúmenes) | 91,0% -> 96,6% |
| Malbim (44 volúmenes) | 87,8% -> 90,2% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 183,7 M de parámetros, los pesos en fp32 ocupan aproximadamente 0,7 GB, y el repositorio completo pesa 6,5 GB (incluye léxico, embeddings y tablas).
- GPU recomendadas: no disponibles; el modelo está diseñado para ejecutarse en CPU, ya que los candidatos se embeben por adelantado.
- Cabe en GPU de consumo: sí, cualquier GPU con al menos 1-2 GB de VRAM libre debería poder cargar los pesos, aunque no se especifica.
- Opciones de despliegue: el repositorio incluye su propio código de inferencia (`roshei_tevot/predict.py`) que requiere torch, transformers, tokenizers y numpy. La model card menciona compatibilidad con text-embeddings-inference y endpoints, pero el flujo principal es el código propio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo base, dicta-il/BEREL_3.0, es el punto de partida, pero no se han facilitado sus especificaciones ni las de alternativas como DictaBERT u otros modelos hebreos. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- El modelo solo ordena las lecturas que se le ofrecen; no genera lecturas nuevas fuera del léxico. Si el léxico no tiene lectura para un token, `senses` queda vacío.
- Las tablas por libro se construyeron a partir de coincidencias entre dos lectores LLM independientes, no de gold humano, y actúan estrictamente como prior; sin pasar el libro, no se aplican.
- El uso de `AutoTokenizer` con transformers 5 degrada el rendimiento en unos 10 puntos de top-1; es obligatorio usar `load_tokenizer` del repositorio.
- El modelo está limitado a hebreo y arameo; no soporta otros idiomas.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si el uso comercial está permitido.
- Riesgo de falsos positivos en la detección de abreviaturas: la softmax siempre suma 1 y oculta la incertidumbre; se recomienda revisar `top_cosine` bajo para detectar tokens que no son abreviaturas.
- El contexto máximo es de 512 tokens (200 palabras a cada lado); abreviaturas cuya desambiguación dependa de contexto más lejano pueden resolverse mal.
- No es un modelo generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sefaria/BeRTevot
- Modelo base: https://huggingface.co/dicta-il/BEREL_3.0
- Sefaria: https://www.sefaria.org/
- Sefaria en Wikipedia: https://en.wikipedia.org/wiki/Sefaria
- Textos judíos en francés (Sefaria): https://www.sefaria.org/translations/fr
- Textos judíos en inglés (Sefaria): https://www.sefaria.org.il/translations/en

# Sefaria/BeRTevot

## Resumen

BeRTevot es un modelo de extraccion de caracteristicas basado en BERT, desarrollado por Sefaria (la biblioteca digital de textos judios) y afinado a partir de dicta-il/BEREL_3.0. Su tarea concreta es desambiguar abreviaturas hebreas y arameas (roshei tevot, como ר"ש, o palabras truncadas como אחרי') en funcion del contexto: en lugar de expandirlas de forma mecanica, el modelo puntua y ordena las clases de sentido que el lexico de Sefaria asocia a cada abreviatura, eligiendo la lectura mas probable.

El modelo se distribuye como una release completa, no solo como pesos: incluye el checkpoint siames (model.safetensors, config.json, tokenizer), un indice lexico con embeddings por lectura (index/lexicon.json y index/embeddings.npy, con 211.077 palabras de completado para truncamientos), clases de sentido (senses.json), un prior de frecuencia (train_counts.json), tablas opcionales por libro (book_tables.json) y el codigo de inferencia en roshei_tevot/. El conjunto pesa 7,6 GB en el repositorio.

Es relevante porque ataca un problema muy especifico y dificil del procesamiento de texto rabinico: la expansion contextual de abreviaturas, que afecta a la recuperacion, la traduccion y el analisis de la literatura judia. Con 183.754.752 parametros y un contexto de 512 tokens (200 palabras a cada lado de la abreviatura), esta disenado para ejecutarse en CPU y para integrarse en pipelines de Sefaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, modelo siames con span pooling y logit_scale) |
| Parametros totales | 183.754.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (200 palabras de contexto a cada lado de la abreviatura) |
| Tipos de cuantizacion | no disponible (embeddings del lexico en fp16) |
| Idiomas soportados | he (hebreo), arc (arameo) |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors), tokenizer.json, config.json |

## Arquitectura y entrenamiento

El modelo es un fine-tune de dicta-il/BEREL_3.0, un encoder BERT para hebreo, adaptado como modelo siames: codifica la abreviatura envuelta en marcadores `<abbr>` junto con su contexto y la compara mediante similitud coseno con los embeddings precalculados de cada lectura candidata del lexico. La puntuacion final combina la similitud con el prior de frecuencia por lectura (train_counts.json) y, opcionalmente, un boost por libro (book_tables.json). El checkpoint incluye logit_scale y span pooling, y la inferencia no requiere incrustar candidatos en tiempo real: los candidatos se embeben por adelantado.

El entrenamiento se apoya en el lexico de roshei tevot de Sefaria y en conteos por lectura; las tablas por libro se construyeron a partir de pasajes en los que dos lectores LLM independientes coincidieron en la lectura (no es oro humano) y actuan estrictamente como prior. El autor reporta que, con el modelo solo, el top-1 es del 89,9% en validacion leave-one-out sobre 49 libros, y que con las tablas sube a alrededor del 95%. En cinco familias de tablas (Rashi sobre el Talmud, Tosafot, Rishonim sobre el Talmud con 159 volumenes, comentarios a la Mishna con 185 volumenes y Malbim con 44 volumenes) se reportan mejoras de 93,6% a 96,1%, de 91,0% a 96,6% y de 87,8% a 90,2%, respectivamente. Las tablas cubren 494 obras.

Un detalle tecnico critico: el tokenizador de BEREL define su propio pre-tokenizer que mantiene enteras abreviaturas como תנ"ך y ר"ש. Con transformers 5, `AutoTokenizer` lo ignora y pierde unos 10 puntos de top-1 (95,6% con la tokenizacion correcta frente a 85,2% con `AutoTokenizer` bajo transformers 5.21, con peso de prior 0); por eso la release incluye `roshei_tevot.encoding.load_tokenizer`.

## Capacidades

- Desambiguacion contextual de abreviaturas hebreas y arameas (roshei tevot) mediante ranking de clases de sentido.
- Expansion de palabras truncadas: genera hasta 8 palabras frecuentes que completan las letras de la abreviatura, a partir de un vocabulario de 211.077 palabras.
- Deteccion de tokens con apariencia de abreviatura, incluidas letras de prefijo (hasta cuatro; כ puede preceder a ב o ש, como en כבזוה"ק o כשהקב"ה), y descarte de nombres divinos, vocales y nombres de letras escritos con gershayim.
- Interpretacion de numerales con geresh/gershayim (י"ד -> ארבעה עשר, tambien con prefijo y numerales de una letra como בג').
- Generacion de lecturas de cita (por ejemplo סק"X -> סעיף קטן X) y de lecturas de tipo numero.
- Puntuacion con probabilidad por clase de sentido, reparto entre grafias de una misma respuesta, frecuencia y coseno; expone `top_cosine` como senal de si el token es realmente una abreviatura.
- Soporte opcional de tablas por libro: inyeccion de lecturas propias del libro (`table_inject`) y boost (`table_boost`: 5,0 para tabla propia, 6,0 para la familia Rashi/Tosafot/Rishonim, 4,0 para comentarios a la Mishna y Malbim).
- No es un modelo generativo: no hace tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Expansion de abreviaturas en la biblioteca de Sefaria: al renderizar o indexar textos rabinicos, el modelo sustituye cada roshei tevot por su lectura mas probable en contexto, mejorando la legibilidad y la busqueda full-text sobre el corpus.
- Recuperacion de informacion y busqueda semantica: al normalizar abreviaturas antes de indexar, las consultas y los documentos coinciden en la forma expandida; el lexico con frecuencias por biblioteca permite priorizar lecturas frecuentes en cada obra.
- Traduccion automatica de textos judios: la expansion previa de abreviaturas evita que un traductor reciba tokens opacos como ר"ש o בפ"ב, reduciendo errores de traduccion en nombres de tratados, autoridades y referencias.
- Edicion y anotacion asistida: el campo `senses` con probabilidades y `top_cosine` permite a un editor humano revisar solo los casos de baja confianza, en lugar de revisar todas las abreviaturas.
- Analisis de citas y referencias legales: la deteccion de lecturas de cita (סק"א -> סעיף קטן א) y de numerales facilita extraer referencias estructuradas de textos de halaja.
- Procesamiento de comentarios por libro: pasando el titulo en ingles de la obra (`rt.expand(text, book="Mishnah Berurah")`) se activan las tablas propias del libro, utiles para proyectos que digitalizan ediciones concretas con abreviaturas idiosincrasicas.
- Limpieza de corpus para entrenamiento: al expandir abreviaturas de forma consistente se reduce la dispersion de vocabulario en corpus de hebreo rabinico usados para entrenar otros modelos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de validacion interna del autor, no benchmarks estandar:

| Evaluacion | Resultado |
|---|---|
| Top-1, modelo solo, leave-one-out sobre 49 libros | 89,9% |
| Top-1, modelo + tablas por libro | ~95% |
| Rashi sobre el Talmud (leave-one-volume-out) | 93,6% -> 96,1% |
| Comentarios a la Mishna (leave-one-volume-out) | 91,0% -> 96,6% |
| Malbim (leave-one-volume-out) | 87,8% -> 90,2% |
| Top-1 en 250 filas de validacion de sentido mayoritario, tokenizacion correcta | 95,6% |
| Top-1 con `AutoTokenizer` bajo transformers 5.21 (peso de prior 0) | 85,2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint tiene 183,7 millones de parametros (aproximadamente 0,7 GB en fp32 o 0,37 GB en fp16); el autor indica que la CPU es suficiente porque los candidatos se embeben por adelantado.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo RTX 3060 o superior) es mas que suficiente, y una GPU no es necesaria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre; tambien en CPU.
- Almacenamiento: el repositorio completo ocupa 7,6 GB, de los cuales 360 MB corresponden a los embeddings fp16 del lexico (211.077 palabras de completado) y 2 MB a train_counts.json.
- Opciones de despliegue: libreria transformers (con `load_tokenizer`, no `AutoTokenizer` bajo transformers 5), codigo propio en `roshei_tevot/predict.py`; el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y endpoints de Hugging Face, aunque no se detallan configuraciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos equivalentes en la informacion proporcionada. El unico punto de referencia es el modelo base:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sefaria/BeRTevot | 183.754.752 | 512 tokens | Ranking de lecturas de abreviaturas (siames) | no disponible | Hugging Face |
| dicta-il/BEREL_3.0 | no disponible | no disponible | Encoder BERT para hebreo (feature extraction) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo solo ordena las lecturas que se le ofrecen: si el lexico no contiene la lectura correcta, no puede recuperarla, salvo que se aporte una tabla de libro con `table_inject`.
- La softmax siempre suma 1 y oculta los casos en que el token no es una abreviatura; hay que usar `top_cosine` como control de confianza.
- Las tablas por libro se construyeron con acuerdo entre dos lectores LLM independientes, no con oro humano; son un prior y pueden contener errores.
- El uso de `AutoTokenizer` con transformers 5 degrada el rendimiento unos 10 puntos de top-1; es obligatorio usar `load_tokenizer`.
- El modelo no es generativo: no produce texto libre, no hace tool calling ni razonamiento multi-paso.
- Solo cubre hebreo y arameo (he, arc); no hay soporte multilingue.
- La licencia no esta indicada en la informacion disponible, por lo que no se puede confirmar si el uso comercial esta permitido.
- Los datos de rendimiento provienen de validacion interna del autor, no de benchmarks independientes ni de evaluacion humana.
- El contexto util se limita a 200 palabras a cada lado de la abreviatura y a 512 tokens en total.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sefaria/BeRTevot
- Modelo base: https://huggingface.co/dicta-il/BEREL_3.0
- Sefaria (biblioteca digital): https://www.sefaria.org/
- Sefaria en Wikipedia: https://en.wikipedia.org/wiki/Sefaria

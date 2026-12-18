# Sefaria/BeRTevot

## Resumen

BeRTevot es un modelo de tipo siamés (siamese) para desambiguar abreviaturas hebreas y arameas (roshei tevot, como ר"ש, o palabras truncadas, como אחרי') en funcion del contexto en el que aparecen. Lo desarrolla Sefaria, la biblioteca digital de textos judios, y se construye como un ajuste fino (fine-tuning) del modelo BEREL 3.0 de Dicta. Su tarea no es generar texto, sino puntuar y ordenar las posibles lecturas (clases de sentido) que el lexico de abreviaturas de Sefaria ofrece para un token concreto.

El modelo tiene 183.754.752 parametros y una arquitectura BERT base con pooling de spans y un parametro de escala de logits. La relevancia actual radica en que el repositorio no contiene solo los pesos: incluye el lexico completo, los embeddings por lectura, las clases de sentido, tablas por libro opcionales y el codigo de inferencia, de modo que todo el pipeline de expansion de abreviaturas se puede ejecutar de forma reproducible sobre textos de la biblioteca de Sefaria.

El modelo esta orientado a investigacion y procesamiento de corpus en hebreo y arameo, con soporte de contextos de 200 palabras a cada lado del token y un vocabulario de finalizacion de palabras truncadas de 211.077 entradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (siamesa, con pooling de spans y `logit_scale`), ajuste fino de dicta-il/BEREL_3.0 |
| Parametros totales | 183.754.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 200 palabras a cada lado del token (ventana de codificacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; metadatos indican fp16 en embeddings de lecturas) |
| Idiomas soportados | he (hebreo), arc (arameo) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), tokenizer.json, index/embeddings.npy |

## Arquitectura y entrenamiento

BeRTevot es un modelo siamés basado en BEREL 3.0 (BERT para hebreo y arameo). El token que se quiere desambiguar se envuelve con marcadores `<abbr>` y se codifica junto con 200 palabras de contexto a cada lado; la representacion resultante se compara por similitud coseno contra los embeddings precalculados de cada lectura candidata. La puntuacion final combina esa similitud con un prior de frecuencia (derivado de `train_counts.json`) y, opcionalmente, con un boost por libro (`table_boost`).

El repositorio incluye un pipeline completo alrededor del modelo: deteccion de tokens que parecen abreviaturas (con prefijos adjuntos de hasta cuatro letras, y exclusion de nombres divinos, vocales y nombres de letras escritos con gershayim), generacion de candidatos desde el lexico (incluyendo lecturas numericas, `סעיף קטן X` para `סק"X`, y finalizacion de palabras truncadas a partir de un vocabulario de 211.077 palabras vistas al menos 5 veces en 4,9 millones de tokens), y codificacion con el tokenizador propio de BEREL. El modelo se entreno con ejemplos etiquetados por lectura; los metadatos no detallan el numero total de tokens de entrenamiento ni si hubo RLHF o DPO. Las tablas por libro (494 obras) se construyeron a partir de pasajes en los que dos lectores LLM independientes coincidieron, no de anotacion humana gold, y se aplican solo si se indica el libro.

## Capacidades

- Desambiguacion contextual de abreviaturas hebreas y arameas (roshei tevot) eligiendo entre clases de sentido del lexico de Sefaria.
- Expansion de palabras truncadas mediante un vocabulario de finalizacion de 211.077 palabras.
- Interpretacion de numerales escritos con gershayim (por ejemplo, י"ד -> ארבעה עשר) y de referencias como סק"X -> סעיף קטן X.
- Deteccion de tokens que no son abreviaturas mediante la senal `top_cosine`.
- Soporte opcional de tablas por libro para mejorar la precision en obras concretas (Rashi, Tosafot, Rishonim, comentarios de Mishnah, Malbim).
- Capacidades multilingues limitadas a hebreo y arameo.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Expansion de abreviaturas en corpus de Sefaria: procesar pasajes de Talmud, Mishnah o comentarios para sustituir abreviaturas por su lectura mas probable en contexto, usando el pipeline `RosheiTevot.expand`.
- Indexacion y busqueda de textos judios: normalizar abreviaturas antes de indexar para que las busquedas encuentren coincidencias entre formas abreviadas y desarrolladas.
- Edicion y anotacion de textos: generar sugerencias de expansion con probabilidad y etiqueta inglesa para que editores humanos revisen, aprovechando la salida estructurada por sentido.
- Deteccion de falsos positivos: usar `top_cosine` bajo para identificar tokens que parecen abreviaturas pero son palabras entrecomilladas o nombres propios, evitando expansiones erroneas.
- Procesamiento de palabras truncadas en manuscritos o ediciones digitales: completar formas como לכתחי' con las 8 palabras mas frecuentes compatibles con el prefijo.
- Analisis de variantes por obra: aplicar tablas por libro (por ejemplo, Mishnah Berurah o Rashi) para capturar convenciones de abreviatura propias de cada obra en estudios filologicos.
- Construccion de datasets de entrenamiento para otros modelos: usar las salidas de BeRTevot como etiquetas debiles para expandir abreviaturas en grandes volumenes de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento presentes en la model card son internos del pipeline: en 250 filas de validacion de sentido mayoritario, 95,6 % de top-1 con la tokenizacion correcta frente a 85,2 % con `AutoTokenizer` bajo transformers 5.21 (peso de prior 0); en validacion leave-one-out sobre 49 libros, 89,9 % de top-1 solo con el modelo y alrededor del 95 % con las tablas por libro; y mejoras por familia (Rishonim on the Talmud 93,6 % -> 96,1 %, comentarios de Mishnah 91,0 % -> 96,6 %, Malbim 87,8 % -> 90,2 %).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del modelo (183,7 M de parametros) ocupan aproximadamente 0,37 GB en fp32 o 0,18 GB en fp16; el repositorio completo ocupa 8,0 GB, principalmente por `index/embeddings.npy` (360 MB) y el resto de artefactos.
- GPU recomendadas: no se requieren GPU; la model card indica que CPU es suficiente porque los candidatos se embeben de antemano.
- Cabe en cualquier GPU consumer (incluso integradas) y en CPU.
- Opciones de despliegue: inferencia via el codigo incluido (`roshei_tevot.predict.RosheiTevot`) con torch, transformers, tokenizers y numpy; el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI, aunque el pipeline principal es el script propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sefaria/BeRTevot | 183,7 M | 200 palabras por lado | Desambiguacion de abreviaturas hebreas/arameas | no disponible | Hugging Face |
| dicta-il/BEREL_3.0 | no disponible | no disponible | Representaciones BERT para hebreo | no disponible | Hugging Face |
| Modelos BERT multilingues (por ejemplo, mBERT) | ~178 M | 512 tokens | Representaciones generales | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a estas alternativas en la informacion proporcionada. BeRTevot es un ajuste fino especializado de BEREL 3.0, por lo que su comparacion natural es con el modelo base y con enfoques basados en LLM generativos para expansion de abreviaturas, para los que no hay cifras disponibles.

## Limitaciones y advertencias

- El modelo solo ordena las lecturas que se le ofrecen; si el lexico no contiene la lectura correcta, no puede encontrarla (salvo con tablas por libro que la inyecten).
- Las tablas por libro se construyeron con acuerdo entre dos LLM, no con anotacion humana gold, y actuan solo como prior; sin indicar el libro no tienen efecto.
- Riesgo de alucinacion bajo en sentido generativo (no genera texto), pero riesgo de expansion erronea cuando el softmax reparte probabilidad entre candidatos incorrectos; se recomienda revisar `top_cosine` para detectar tokens que no son abreviaturas.
- Limitacion de idioma: solo hebreo y arameo; no cubre otros idiomas ni variantes modernas no presentes en el lexico.
- La tokenizacion es critica: usar `AutoTokenizer` con transformers 5 degrada el top-1 en unos 10 puntos; hay que usar `load_tokenizer` del repositorio.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El repositorio es un release completo de 8,0 GB; desplegar solo los pesos sin el lexico, embeddings y codigo produce resultados incorrectos.
- Los metadatos de creacion y actualizacion indican fechas de 2026; verificar la vigencia de los artefactos antes de integrarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sefaria/BeRTevot
- Modelo base: https://huggingface.co/dicta-il/BEREL_3.0
- Sefaria: https://www.sefaria.org/
- Sefaria en frances: https://www.sefaria.org/translations/fr
- Sefaria Kehot: https://kehot.sefaria.org/
- Sefaria Voices: https://voices.sefaria.org/
- Sefaria para desarrolladores: https://developers.sefaria.org/

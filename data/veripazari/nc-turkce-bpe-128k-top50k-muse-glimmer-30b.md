# veripazari/nc-turkce-bpe-128k-top50k-muse-glimmer-30b

## Resumen

`nc-turkce-bpe-128k-top50k-muse-glimmer-30b` es un tokenizer para turco e ingles publicado por el usuario `veripazari` en Hugging Face, que archiva y redistribuye un trabajo original del desarrollador `nesicn`. No es un modelo de lenguaje: es un tokenizer de tipo byte-level BPE que extiende el vocabulario del tokenizer del modelo Muse-Glimmer-30B con 50.000 tokens nuevos seleccionados del vocabulario turco NC-128k, entrenado desde cero sobre un corpus en turco.

El objetivo es mejorar la eficiencia de tokenizacion del turco, un idioma aglutinante y con morfologia compleja que los tokenizers entrenados predominantemente en ingles fragmentan en exceso. Segun la model card, sobre el mismo texto en turco se consigue una reduccion del 27,6 % en numero de tokens (de 275,4 a 198,1 tokens por cada 1.000 caracteres) y una mejora sustancial en la segmentacion morfologica (F1 de frontera de morfema de 36,20 a 57,24), con un coste minimo en ingles (+2,9 % de tokens) y codigo (+1,0 %).

El tokenizer mantiene el tamano de vocabulario original (202.048 entradas) y los mismos IDs de tokens especiales: los 50.000 tokens nuevos ocupan los IDs de los 50.000 tokens de mayor ID del tokenizer original, que se descartan. Esta es una advertencia critica: el tokenizer no es directamente usable con los pesos originales de Muse-Glimmer-30B sin inicializar y entrenar los embeddings de los nuevos tokens. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer byte-level BPE (no es un modelo de lenguaje) |
| Parametros totales | no disponible (no aplica: tokenizer) |
| Parametros activos | no disponible (no aplica: tokenizer) |
| Longitud de contexto | no disponible (no aplica: tokenizer) |
| Tipos de cuantizacion | no disponible (no aplica: tokenizer) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (cargable con `transformers` como `TokenizersBackend`); no incluye pesos de modelo |

Datos adicionales del tokenizer:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 202.048 (identico al original de Muse-Glimmer-30B) |
| Tokens nuevos anadidos | 50.000 (49.995 tokens NC + 5 piezas puente) |
| Tokens NC-128k ya presentes en el original | 26.056 (no entran en el presupuesto) |
| Reglas de merge NC-128k incorporadas | 76.213 |
| Longitud media de los tokens nuevos | 7,4 caracteres (97,2 % de 4 caracteres o mas) |
| Tokens especiales | IDs sin cambios respecto al original |
| Normalizador, pre-tokenizador, decoder, plantilla de chat | Identicos al tokenizer de destino |

## Arquitectura y entrenamiento

El tokenizer parte del vocabulario de Muse-Glimmer-30B y le anade 50.000 tokens seleccionados del vocabulario NC-128k, un BPE byte-level entrenado desde cero sobre un corpus turco. El criterio de seleccion fue la frecuencia de uso de los tokens NC-128k de al menos 4 caracteres (sin contar el espacio inicial de palabra) en el corpus de entrenamiento de NC-128k; los textos de test no se usaron en ninguna fase de la seleccion. Ademas de cada token seleccionado se incorporaron sus ancestros BPE, necesarios para poder reconstruir el token a partir de sus piezas; por eso 1.383 de los tokens anadidos son piezas intermedias de menos de 4 caracteres.

Se probo un segundo metodo (partir del tokenizer con todo NC-128k anadido y podar los tokens menos usados) y el 94,8 % de los tokens anadidos coincidia con el primer metodo. La eleccion entre ambos estaba fijada de antemano por una regla: si la diferencia de recuento de tokens en una porcion del corpus no usada en la seleccion era inferior al umbral del 0,1 %, se elegia el metodo mas simple. La diferencia fue de -0,0005 %, por debajo del umbral, y se opto por la seleccion por frecuencia. Existe una variante con 60.000 tokens (`nc-turkce-bpe-128k-top60k-muse-glimmer-30b`).

El tokenizer es sin perdidas: en todos los textos de prueba se cumple `decode(encode(x)) == x` y no se genera el token `<unk>`. La model card incluye un fichero `merged-to-original-token-ids.json` que mapea cada ID del nuevo tokenizer a los IDs de tokens del tokenizer original (para los tokens nuevos, a sus piezas originales), utilizable para inicializar embeddings.

## Capacidades

- Tokenizacion y detokenizacion sin perdidas de texto en turco e ingles.
- Reduccion del numero de tokens en turco: -27,6 % sobre el mismo texto (275,4 a 198,1 tokens por 1.000 caracteres).
- Mejora de la segmentacion morfologica del turco: F1 de frontera de morfema de 36,20 a 57,24.
- Conservacion del rendimiento en ingles (+2,9 % de tokens) y en codigo (+1,0 %), con perdida menor que la variante que anade todo NC-128k (+4,9 % y +2,6 % respectivamente).
- Compatibilidad con la API de `transformers` (`AutoTokenizer`), cargable como `TokenizersBackend` con `transformers` 5.22.2.
- Conservacion del normalizador, pre-tokenizador, decoder y plantilla de chat del tokenizer de destino.
- No incluye capacidades de generacion, razonamiento, vision ni tool calling: es exclusivamente un tokenizer.

## Casos de uso

- Adaptacion de Muse-Glimmer-30B al turco: usar este tokenizer como base para el ajuste fino del modelo con un vocabulario mas eficiente en turco, inicializando los embeddings de los 50.000 tokens nuevos a partir de `merged-to-original-token-ids.json` y entrenandolos.
- Reduccion de costes de inferencia en turco: al necesitar un 27,6 % menos de tokens para el mismo texto, se reduce proporcionalmente el coste por token y se libera espacio efectivo de la ventana de contexto para contenido en turco.
- Preentrenamiento o ajuste fino de modelos turcos desde cero o desde un checkpoint base: el tokenizer ofrece una segmentacion morfologica mas fiel (F1 57,24 frente a 36,20), lo que puede beneficiar tareas sensibles a la morfologia como etiquetado, analisis o traduccion.
- Procesamiento de corpus turcos de gran volumen: la reduccion de tokens disminuye el almacenamiento y el tiempo de preprocesado en pipelines de datos.
- Investigacion en tokenizacion multilingue: sirve como caso de estudio de extension de vocabulario con presupuesto fijo y criterio de seleccion por frecuencia, comparable con la variante de 60.000 tokens y con la que anade todo NC-128k.
- Evaluacion de impacto de la tokenizacion en tareas downstream: permite comparar, con el mismo modelo y los mismos datos, el efecto de un vocabulario mas turco sobre metricas de calidad y velocidad.

## Benchmarks y rendimiento

La model card no publica benchmarks de modelos (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento son metricas del propio tokenizer:

| Metrica | Muse-Glimmer-30B (original) | Este tokenizer | NC-128k completo |
|---|---|---|---|
| Tokens en turco (por 1.000 caracteres) | 275,4 | 198,1 (-27,6 %) | no disponible |
| F1 de frontera de morfema (turco) | 36,20 | 57,24 | no disponible |
| Tokens en ingles (variacion relativa) | referencia | +2,9 % | +4,9 % |
| Tokens en codigo (variacion relativa) | referencia | +1,0 % | +2,6 % |
| Perdida en round-trip (`decode(encode(x)) == x`) | si | si | si |
| Generacion de `<unk>` | no | no | no |

Ejemplos de segmentacion comparada (segun la model card):

| Palabra | Este tokenizer | Muse-Glimmer-30B | NC-128k |
|---|---|---|---|
| Ankara'da | `Ankara · 'd · a` | `Ankara · 'd · a` | `Ankara · 'da` |
| Türkiye'deki | `Türkiye · 'd · eki` | `Türkiye · 'd · eki` | `Türkiye · 'deki` |
| evlerimizden | `ev · lerimizden` | `ev · ler · imiz · den` | `ev · lerimizden` |
| öğretmenlerimize | `öğretmen · lerimize` | `öğretmen · ler · imize` | `öğretmen · lerimize` |
| Cumhurbaşkanlığı | `Cumhurbaşkanlığı` | `Cumhur · baş · kan · lığı` | `Cumhurbaşkanlığı` |
| gerçekleştirilmiştir | `gerçekleştirilmiştir` | `gerçekleştir · il · miştir` | `gerçekleştirilmiştir` |

## Requisitos de hardware

- No aplica VRAM para inferencia de modelo: el repositorio solo contiene el tokenizer (tamano del repo 0,0 GB).
- El uso del tokenizer es puramente CPU y consume memoria despreciable; puede ejecutarse en cualquier maquina con Python y `transformers`.
- Para usar el tokenizer con los pesos de Muse-Glimmer-30B es necesario entrenar los embeddings de los 50.000 tokens nuevos, lo que requiere el hardware propio del modelo de 30.000 millones de parametros (GPU de alta gama tipo A100/H100 para ajuste, o GPUs consumer con cuantizacion para inferencia una vez adaptado).
- Opciones de despliegue del tokenizer: `transformers` (`AutoTokenizer`), y por extension cualquier servidor que use tokenizers de Hugging Face (vLLM, TGI, llama.cpp con conversion previa del vocabulario, Ollama).
- Latencia y throughput: no disponibles; dependen del modelo con el que se combine, no del tokenizer.

## Comparativa con modelos similares

| Tokenizer | Base | Tokens anadidos | Vocabulario | Turco (tokens/1.000 car.) | Ingles | Licencia |
|---|---|---|---|---|---|---|
| Este (top50k) | Muse-Glimmer-30B | 50.000 | 202.048 | 198,1 (-27,6 %) | +2,9 % | Apache 2.0 |
| NC-128k top60k | Muse-Glimmer-30B | 60.000 | no disponible | no disponible | no disponible | Apache 2.0 |
| NC-128k completo | Muse-Glimmer-30B | 100.567 | no disponible | no disponible | +4,9 % | Apache 2.0 |
| Muse-Glimmer-30B | — | 0 | 202.048 | 275,4 (referencia) | referencia | no disponible |
| NC-128k | — | — | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni tiene pesos; no puede usarse por si solo para tareas de IA.
- No debe usarse directamente con los pesos originales de Muse-Glimmer-30B: los tokens nuevos ocupan IDs de tokens descartados, cuyos embeddings pertenecen a otros tokens. Sin inicializar y entrenar los embeddings nuevos, el modelo no funcionara correctamente con este tokenizer.
- Requiere un paso de adaptacion (inicializacion de embeddings mediante `merged-to-original-token-ids.json` y entrenamiento) antes de cualquier uso en produccion.
- El rendimiento en ingles y codigo empeora ligeramente (+2,9 % y +1,0 % de tokens), por lo que no es adecuado si el uso principal es en esos idiomas.
- Solo cubre turco e ingles; no hay datos sobre otros idiomas.
- No hay resultados de benchmarks de calidad downstream publicados; las metricas disponibles son exclusivamente de tokenizacion.
- Es una redistribucion archivada por `veripazari` del trabajo original de `nesicn`; conviene verificar que la version archivada coincide con la original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.
- Fecha de creacion en los metadatos: 2026-12-11 (dato tal cual aparece en Hugging Face).

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/veripazari/nc-turkce-bpe-128k-top50k-muse-glimmer-30b
- Repositorio original: https://huggingface.co/nesicn/nc-turkce-bpe-128k-top50k-muse-glimmer-30b
- Variante con 60.000 tokens: https://huggingface.co/nesicn/nc-turkce-bpe-128k-top60k-muse-glimmer-30b
- Vocabulario NC-128k: https://huggingface.co/nesicn/nc-turkce-bpe-128k
- Modelo de referencia Muse-Glimmer-30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Plataforma VeriPazari: https://veripazari.com.tr

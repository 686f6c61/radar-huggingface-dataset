# nesicn/nc-turkce-bpe-128k-muse-glimmer-30b

## Resumen

`nesicn/nc-turkce-bpe-128k-muse-glimmer-30b` no es un modelo de lenguaje, sino un **tokenizer** publicado en Hugging Face que extiende el vocabulario del tokenizer de Muse-Glimmer-30B con el léxico turco de NC-128k, un BPE a nivel de byte entrenado desde cero sobre turco. El objetivo es reducir el coste en tokens del turco sin cambiar el tamano del vocabulario ni los IDs de los tokens especiales del modelo original: se mantienen 202.048 entradas y se sustituyen los 100.567 tokens de mayor ID de Muse-Glimmer-30B por otros tantos tokens de NC-128k.

La relevancia practica esta en la eficiencia: sobre el mismo texto turco se pasa de 275,4 a 189,4 tokens por cada 1.000 caracteres (−30,8 %), y la F1 de fronteras morfologicas sube de 36,20 a 57,32. El precio es un ligero empeoramiento en ingles (+4,9 % de tokens) y en codigo (+2,6 %). El tokenizer es lossless (`decode(encode(x)) == x` en todos los textos de prueba) y no genera `<unk>`.

Es importante subrayar que **no debe usarse directamente con los pesos originales de Muse-Glimmer-30B**: los tokens nuevos ocupan IDs que en el modelo original corresponden a tokens descartados, cuyas embeddings no han sido entrenadas para el nuevo lexico. El autor proporciona `merged-to-original-token-ids.json` para mapear cada ID a sus piezas originales y facilitar la inicializacion y el reentrenamiento de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE a nivel de byte (byte-level BPE) con normalizador, pre-tokenizador y decoder heredados de Muse-Glimmer-30B |
| Parametros totales | no disponible (no es un modelo de lenguaje; es un tokenizer) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo con el que se empareje) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json`, ficheros de tokenizer de `transformers`, `merged-to-original-token-ids.json` |
| Tamano de vocabulario | 202.048 tokens (identico al original) |
| Tokens sustituidos | 100.567 (los de mayor ID del tokenizer original) |
| Libreria | `transformers` (probado con 5.22.2) |

## Arquitectura y entrenamiento

El tokenizer combina dos vocabularios. Por un lado, el de Muse-Glimmer-30B, que aporta el normalizador, el pre-tokenizador, el decoder, la plantilla y la plantilla de chat. Por otro, el de NC-128k, un byte-level BPE entrenado desde cero sobre turco (128.000 entradas). La fusion se realizo con `bpe-tokenizer-editor` 0.2.0 mediante `BPETokenizerEditor(hedef).merge_from(nc, max_vocab_size=202048)`, fijando como limite el tamano del vocabulario del tokenizer destino.

El proceso de construccion convirtio el `tokenizer.json` de NC al formato textual que espera la herramienta (token de byte a texto, espacio a `▁`, byte suelto a `<0xXX>`), descartando 163 tokens de NC que eran fragmentos UTF-8 incompletos y no podian convertirse a texto. Las reglas de merge de NC se colocan por delante de las del tokenizer original. Se preservan los tokens de un solo caracter, los de forma `<…>` o `[…]`, los especiales del vocabulario, los ya presentes en NC y los fragmentos UTF-8 incompletos de los caracteres base de NC; el resto se rellena por orden de ID y se descartan los de ID mas alto. No hay entrenamiento de modelo ni RLHF: es un artefacto puramente lexico.

## Capacidades

- Tokenizacion y detokenizacion lossless en turco, ingles y codigo: `decode(encode(x)) == x` en todos los textos de prueba, sin `<unk>`.
- Reduccion del numero de tokens en turco: de 275,4 a 189,4 tokens por 1.000 caracteres (−30,8 %).
- Mejora de la segmentacion morfologica del turco: F1 de fronteras de 36,20 a 57,32 sobre `turkish-nlp-suite/turkish-morph-analysis` (variante `cekimli`, 163.112 palabras).
- Preservacion de tokens completos de palabras turcas frecuentes (`Cumhurbaşkanlığı`, `gerçekleştirilmiştir`, `öğretmen · lerimize`) frente a la fragmentacion agresiva del original.
- Compatibilidad de IDs con Muse-Glimmer-30B: mismos IDs de tokens especiales y mismo tamano de vocabulario, lo que permite reutilizar `config.json` y plantillas de chat.
- Mapeo de IDs a piezas originales mediante `merged-to-original-token-ids.json`, util para inicializar embeddings nuevas a partir de las originales.
- No incluye capacidades de generacion, razonamiento, tool calling, agentes, vision ni audio: es exclusivamente un componente de tokenizacion.

## Casos de uso

- **Adaptacion de Muse-Glimmer-30B al turco**: sustituir el tokenizer original por este y reentrenar o inicializar las embeddings de los 100.567 IDs nuevos usando `merged-to-original-token-ids.json`, reduciendo aproximadamente un 31 % el numero de tokens por documento turco y, con ello, el coste de inferencia y de preentrenamiento continuado.
- **Reduccion de coste en APIs de inferencia**: en aplicaciones con mucho texto turco (resumen, clasificacion, extraccion), un 30,8 % menos de tokens se traduce directamente en menos tokens facturados y menor latencia por peticion en proveedores que cobran por token.
- **Aumento efectivo de la ventana de contexto para turco**: al comprimir el texto un 30,8 %, caben aproximadamente un 44 % mas caracteres turcos en la misma ventana de tokens del modelo subyacente, util para analisis de documentos legales o contractuales largos.
- **Procesamiento de lenguaje juridico y administrativo**: el corpus de evaluacion incluye Resmî Gazete; la mejora en fronteras morfologicas (F1 57,32) favorece tareas de normalizacion, busqueda y extraccion de entidades sobre texto oficial turco con sufijacion compleja.
- **Analisis de redes sociales y foros turcos**: con Ekşi Sözlük y prensa en el conjunto de evaluacion, el tokenizer maneja mejor el turco coloquial y las palabras derivadas, lo que ayuda en clasificacion de sentimiento y moderacion de contenido.
- **Pipelines de busqueda y recuperacion (RAG) en turco**: al reducir tokens y mejorar la segmentacion, los indices invertidos y los embeddings de fragmentos quedan mas limpios y el coste de indexacion baja en la misma proporcion.
- **Investigacion en tokenizacion multilingue**: sirve como caso reproducible de extension de vocabulario con preservacion de IDs, util para estudiar el equilibrio entre eficiencia en un idioma y regresion en otros (aqui +4,9 % en ingles y +2,6 % en codigo).

## Benchmarks y rendimiento

Datos de evaluacion del tokenizer publicados por el autor (no son benchmarks de modelo):

| Tokenizer | Vocabulario | TR tok/1.000 ↓ | TR fertility ↓ | F1 morfologia ↑ | EN tok/1.000 ↓ | Codigo tok/1.000 ↓ | EN segmentado como el original ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Muse-Glimmer-30B (original) | 202.048 | 275,4 | 2,131 | 36,20 | 224,3 | 293,3 | 100 % |
| Este tokenizer | 202.048 | 189,4 | 1,464 | 57,32 | 235,4 | 300,9 | 92,5 % |
| NC-128k | 128.000 | 184,8 | 1,429 | 57,28 | 268,1 | 349,0 | no disponible |
| Arcus (Magibu) | 245.353 | 204,7 | 1,583 | 46,08 | 225,1 | 293,8 | 97,6 % |

Metodologia: turco sobre 2.128 documentos y 2,37 M de caracteres, con cuatro dominios equiponderados (Resmî Gazete, Vikipedi, prensa y Ekşi Sözlük), todos de 2026; ingles sobre `Salesforce/wikitext` (`wikitext-103-raw-v1`, test, commit `b08601e0`); codigo sobre `openai/openai_humaneval` (test, prompt + `canonical_solution`, commit `7dce6050`); morfologia sobre `turkish-nlp-suite/turkish-morph-analysis` (`cekimli`, 163.112 palabras, commit `ebfe5f56`). La comparacion con Arcus debe matizarse porque su vocabulario es mayor (245.353 frente a 202.048).

## Requisitos de hardware

- El tokenizer en si no requiere GPU: es un artefacto de CPU con un `tokenizer.json` de pocos megabytes, aunque el tamano del repo figura como 0.0 GB en Hugging Face.
- El coste de hardware lo determina el modelo con el que se empareje (Muse-Glimmer-30B, 30.000 millones de parametros segun su denominacion); no se dispone de datos de VRAM especificos en la informacion proporcionada.
- Para el reentrenamiento de las embeddings nuevas de los 100.567 IDs, se necesita cargar el modelo completo en memoria y ejecutar un paso de adaptacion; el requisito exacto depende de la precision y del framework, y no esta disponible.
- Despliegue del tokenizer: cualquier runtime compatible con `transformers` (`AutoTokenizer`), o conversion a otros formatos si el runtime lo permite; no se documentan opciones para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | Este tokenizer | Muse-Glimmer-30B (original) | NC-128k | Arcus (Magibu) |
|---|---|---|---|---|
| Tipo | Tokenizer extendido | Tokenizer de modelo | Tokenizer BPE turco | Tokenizer extendido |
| Vocabulario | 202.048 | 202.048 | 128.000 | 245.353 |
| TR tok/1.000 | 189,4 | 275,4 | 184,8 | 204,7 |
| F1 morfologia | 57,32 | 36,20 | 57,28 | 46,08 |
| EN tok/1.000 | 235,4 | 224,3 | 268,1 | 225,1 |
| Codigo tok/1.000 | 300,9 | 293,3 | 349,0 | 293,8 |
| Compatibilidad de IDs con Muse-Glimmer-30B | Si (especiales y tamano) | Si | No | No |
| Licencia | Apache 2.0 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **No usable directamente con los pesos originales**: los tokens nuevos ocupan IDs de tokens descartados; sin inicializar y entrenar sus embeddings, el modelo producira salidas incorrectas con este tokenizer.
- **Regresion en ingles y codigo**: +4,9 % de tokens en ingles y +2,6 % en codigo; solo el 92,5 % de los segmentos ingleses se dividen igual que en el tokenizer original, lo que puede degradar el rendimiento en tareas predominantemente inglesas o de programacion.
- **Cobertura limitada a dos idiomas**: solo turco e ingles; no hay garantias para otros idiomas.
- **Perdida de 163 tokens de NC**: fragmentos UTF-8 incompletos que no pudieron convertirse a texto y quedaron fuera de la fusion.
- **Sesgos del corpus**: la evaluacion usa cuatro dominios concretos (Resmî Gazete, Vikipedi, prensa, Ekşi Sözlük) de 2026; el comportamiento en registros distintos (tecnico, cientifico, dialectal) no esta medido.
- **Sin datos de rendimiento de modelo**: no hay benchmarks de tareas downstream (MMLU, HumanEval, GSM8K) con este tokenizer, solo metricas intrinsecas de tokenizacion.
- **Licencia Apache 2.0**: permite uso comercial, pero las licencias de Muse-Glimmer-30B y NC-128k no se detallan en la informacion disponible y deben verificarse por separado antes de un despliegue en produccion.
- **Madurez**: repositorio con 0 descargas y 0 likes en el momento de la consulta; conviene validar la reproducibilidad de las metricas antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/nesicn/nc-turkce-bpe-128k-muse-glimmer-30b
- Tokenizer NC-128k: https://huggingface.co/nesicn/nc-turkce-bpe-128k
- Modelo Muse-Glimmer-30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Herramienta de fusion: https://github.com/malibayram/bpe-tokenizer-editor
- Tokenizer Arcus (Magibu): https://huggingface.co/magibu/Arcus

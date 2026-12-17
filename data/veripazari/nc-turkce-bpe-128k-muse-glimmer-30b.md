# veripazari/nc-turkce-bpe-128k-muse-glimmer-30b

## Resumen

`nc-turkce-bpe-128k-muse-glimmer-30b` es un tokenizer de byte-level BPE para turco e ingles, publicado por el usuario de Hugging Face `veripazari` y desarrollado originalmente por `nesicn`. No es un modelo de lenguaje, sino una extension del vocabulario del tokenizer de Muse-Glimmer-30B: se sustituyen los 100.567 tokens de mayor ID del tokenizer original por 100.567 tokens procedentes del vocabulario turco NC-128k, manteniendo intactos el tamano del vocabulario (202.048), los IDs de tokens especiales y el resto de IDs.

La relevancia practica reside en la eficiencia de tokenizacion para turco: sobre el mismo corpus, reduce el numero de tokens un 30,8% (de 275,4 a 189,4 tokens por 1.000 caracteres) y sube el F1 de fronteras morfologicas de 36,20 a 57,32, con un coste moderado en ingles (+4,9% tokens) y codigo (+2,6%). Es una pieza util para proyectos que quieran adaptar un modelo de 30B al turco sin rehacer el vocabulario desde cero.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye pesos: solo el tokenizer y un fichero de mapeo de IDs (`merged-to-original-token-ids.json`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer byte-level BPE (no es un modelo de pesos) |
| Parametros totales | no disponible (no aplica; repositorio de tokenizer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo al que se acople) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizer) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` y `config.json`; sin safetensors ni GGUF |

Datos adicionales del tokenizer: vocabulario de 202.048 tokens, 100.567 tokens NC insertados en los IDs de los 100.567 tokens de mayor ID del original, normalizador, pre-tokenizacion, decoder y plantilla de chat identicos a los del tokenizer de Muse-Glimmer-30B.

## Arquitectura y entrenamiento

Se trata de un tokenizer byte-level BPE construido mediante fusion de vocabularios. El proceso parte del `tokenizer.json` de NC-128k (un BPE entrenado desde cero sobre turco), que se convierte al formato de texto que espera la herramienta de fusion (token de byte a texto, espacio a `▁`, byte individual a `<0xXX>`). Se descartaron 163 tokens de NC que eran fragmentos UTF-8 incompletos y no podian convertirse a texto.

La fusion se realizo con `bpe-tokenizer-editor` 0.2.0 mediante `BPETokenizerEditor(objetivo).merge_from(nc, max_vocab_size=202048)`. Las reglas de merge de NC se anteponen a las del tokenizer objetivo. No se descartan tokens de un solo caracter, tokens con forma `<...>` o `[...]`, tokens especiales del vocabulario, tokens ya presentes en NC ni los fragmentos UTF-8 incompletos de caracteres base de NC. El resto se rellena por orden de ID y se eliminan los de mayor ID. El resultado es sin perdidas: en todas las pruebas `decode(encode(x)) == x` y no se genera `<unk>`.

No hay entrenamiento de pesos ni ajuste fino asociado: el repositorio solo contiene el tokenizer. El autor advierte explicitamente de que los nuevos tokens no tienen embeddings entrenados y de que no debe usarse con los pesos originales de Muse-Glimmer-30B sin inicializar y entrenar esos embeddings; el fichero `merged-to-original-token-ids.json` mapea cada ID a su correspondencia en el tokenizer original para facilitar esa inicializacion.

## Capacidades

- Tokenizacion y detokenizacion sin perdidas de texto en turco e ingles con byte-level BPE.
- Reduccion del numero de tokens en turco: 189,4 tokens por 1.000 caracteres frente a 275,4 del tokenizer original (−30,8%).
- Mejora de la segmentacion morfologica en turco: F1 de fronteras morfologicas de 57,32 frente a 36,20.
- Segmentacion de palabras turcas complejas en menos piezas (por ejemplo, `Cumhurbaşkanlığı` y `gerçekleştirilmiştir` pasan a ser un unico token, y `evlerimizden` se divide en `ev · lerimizden`).
- Compatibilidad con `transformers` 5.22.2, que carga el repositorio como `TokenizersBackend` junto con el `config.json` del modelo; ambos producen los mismos tokens que `tokenizer.json`.
- Conservacion de los IDs de tokens especiales y de la plantilla de chat del tokenizer objetivo.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un componente de tokenizacion, no un modelo generativo.

## Casos de uso

- Adaptacion de Muse-Glimmer-30B al turco: inicializar los embeddings de los 100.567 tokens nuevos usando `merged-to-original-token-ids.json` (cada ID nuevo se mapea a los IDs originales que lo componen) y continuar el preentrenamiento o hacer ajuste fino; el ahorro del 30,8% en tokens reduce coste de entrenamiento e inferencia en turco.
- Reduccion de coste de inferencia en produccion para texto turco: al necesitar menos tokens por caracter, se acorta la secuencia efectiva y baja el coste por peticion en APIs de generacion, clasificacion o resumen en turco.
- Sistemas de recuperacion y busqueda (RAG) en turco: la mejor segmentacion morfologica (F1 57,32) y la menor fertilidad (1,464 frente a 2,131) mejoran la calidad de los embeddings y la coincidencia de terminos en indices invertidos.
- Analisis morfologico y procesamiento linguistico turco: el tokenizer preserva mejor los limites de sufijos (`'d · a`, `lerimize`), lo que facilita tareas de lematizacion, etiquetado morfologico y normalizacion de texto.
- Clasificacion de documentos turcos con limite de contexto: al reducir un 30,8% los tokens, caben mas documentos en una ventana fija, util en resumen de noticias, actas oficiales (Resmide Gazete) o contenido de foros.
- Evaluacion comparativa de tokenizers: sirve como referencia reproducible para medir fertilidad, F1 morfologico y coste en ingles y codigo frente a NC-128k y Arcus en pipelines de investigacion.
- Despliegue en entornos con `transformers`: integracion directa mediante `AutoTokenizer.from_pretrained` sin cambios en el codigo de inferencia, siempre que el modelo asociado tenga los embeddings de los tokens nuevos entrenados.

## Benchmarks y rendimiento

Datos de tokenizacion publicados por el autor (turco: 2.128 documentos, 2,37 M de caracteres, cuatro dominios con igual peso; ingles: `Salesforce/wikitext` wikitext-103-raw-v1 test; codigo: `openai/openai_humaneval` test; morfologia: `turkish-nlp-suite/turkish-morph-analysis` `cekimli`, 163.112 palabras):

| Tokenizer | Vocabulario | TR tok/1.000 | TR fertility | Morfologia F1 | EN tok/1.000 | Codigo tok/1.000 | EN igual que original |
|---|---:|---:|---:|---:|---:|---:|---:|
| Muse-Glimmer-30B (original) | 202.048 | 275,4 | 2,131 | 36,20 | 224,3 | 293,3 | 100% |
| Este tokenizer | 202.048 | 189,4 | 1,464 | 57,32 | 235,4 | 300,9 | 92,5% |
| NC-128k | 128.000 | 184,8 | 1,429 | 57,28 | 268,1 | 349,0 | no disponible |
| Arcus (Magibu) | 245.353 | 204,7 | 1,583 | 46,08 | 225,1 | 293,8 | 97,6% |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el repositorio no contiene pesos de modelo.

## Requisitos de hardware

- No aplica VRAM de inferencia de modelo: el repositorio solo contiene el tokenizer (tamano de repo 0,0 GB) y su carga en memoria es minima (del orden de megabytes para `tokenizer.json`).
- No requiere GPU para tokenizar; la tokenizacion se ejecuta en CPU.
- La VRAM necesaria vendra determinada por el modelo de lenguaje al que se acople el tokenizer (Muse-Glimmer-30B u otro), no por este repositorio.
- Opciones de despliegue: `transformers` (probado con 5.22.2, carga como `TokenizersBackend`), y cualquier framework que consuma `tokenizer.json` (por ejemplo, servidores de inferencia compatibles con Hugging Face).
- Latencia y throughput del tokenizer: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | TR tok/1.000 | TR fertility | Morfologia F1 | EN tok/1.000 | Codigo tok/1.000 | Licencia |
|---|---:|---:|---:|---:|---:|---:|---|
| Este tokenizer | 202.048 | 189,4 | 1,464 | 57,32 | 235,4 | 300,9 | Apache 2.0 |
| Muse-Glimmer-30B | 202.048 | 275,4 | 2,131 | 36,20 | 224,3 | 293,3 | no disponible |
| NC-128k | 128.000 | 184,8 | 1,429 | 57,28 | 268,1 | 349,0 | no disponible |
| Arcus (Magibu) | 245.353 | 204,7 | 1,583 | 46,08 | 225,1 | 293,8 | no disponible |

Frente a Muse-Glimmer-30B, este tokenizer mejora claramente en turco a cambio de un ligero empeoramiento en ingles y codigo. Frente a NC-128k, mantiene un rendimiento en turco casi identico pero con un vocabulario mas grande (202.048 frente a 128.000) que protege mejor el ingles y el codigo. Frente a Arcus, es mejor en turco y morfologia, con un vocabulario mas pequeno.

## Limitaciones y advertencias

- No debe usarse directamente con los pesos originales de Muse-Glimmer-30B: los tokens nuevos ocupan IDs cuyos embeddings pertenecen a tokens descartados; sin inicializar y entrenar esos embeddings el modelo no funciona correctamente con este tokenizer.
- El fichero `merged-to-original-token-ids.json` es necesario para la inicializacion de embeddings; su uso incorrecto degrada la calidad.
- Empeora la tokenizacion en ingles (+4,9% tokens) y en codigo (+2,6%); el 92,5% de los fragmentos de pre-tokenizacion en ingles se mantienen iguales que en el original.
- El vocabulario esta orientado a turco e ingles; no hay datos de soporte para otros idiomas.
- Riesgo de alucinacion no aplica al tokenizer en si, pero si al modelo al que se acople; la calidad final dependera del entrenamiento de los embeddings nuevos.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- El autor original es `nesicn`; `veripazari` solo ha traducido y archivado la documentacion al turco, por lo que la trazabilidad de cambios debe verificarse en el repositorio original.
- Licencia Apache 2.0 permite uso comercial, pero la licencia de Muse-Glimmer-30B no esta disponible en la informacion proporcionada y debe comprobarse antes de desplegar el modelo combinado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/nc-turkce-bpe-128k-muse-glimmer-30b
- Repositorio original del tokenizer: https://huggingface.co/nesicn/nc-turkce-bpe-128k-muse-glimmer-30b
- Tokenizer NC-128k: https://huggingface.co/nesicn/nc-turkce-bpe-128k
- Modelo Muse-Glimmer-30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Tokenizer Arcus (Magibu): https://huggingface.co/magibu/Arcus
- Herramienta de fusion: https://github.com/malibayram/bpe-tokenizer-editor
- Plataforma VeriPazari: https://veripazari.com.tr

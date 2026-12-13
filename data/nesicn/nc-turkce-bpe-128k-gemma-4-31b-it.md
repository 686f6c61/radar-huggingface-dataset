# nesicn/nc-turkce-bpe-128k-gemma-4-31b-it

## Resumen

El repositorio `nesicn/nc-turkce-bpe-128k-gemma-4-31b-it` no contiene un modelo de lenguaje, sino un tokenizer publicado por el usuario nesicn. Se trata del tokenizer de gemma-4-31B-it de Google, modificado para incorporar el vocabulario turco de NC-128k, un BPE a nivel de byte entrenado desde cero sobre turco. El objetivo es reducir el coste de tokenizacion del turco sin alterar el tamano del vocabulario ni los identificadores de los tokens especiales del modelo original.

La operacion clave es un reemplazo: los 99.613 tokens de mayor ID del tokenizer de gemma-4-31B-it se sustituyen por otros tantos tokens del vocabulario NC, de modo que el vocabulario sigue teniendo 262.144 entradas y los IDs de los tokens restantes no cambian. La model card reporta una reduccion del 37,8 % en el numero de tokens para turco (de 296,9 a 183,3 tokens por cada 1.000 caracteres) y una mejora del F1 de frontera morfologica de 33,31 a 57,37, con un coste minimo en ingles (+0,1 %) y una mejora del 7,4 % en codigo.

Es relevante ahora para equipos que trabajan con gemma-4-31B-it en turco y quieren abaratar la inferencia y ampliar la ventana efectiva sin cambiar de modelo base. La advertencia principal de la model card es que los nuevos tokens carecen de embeddings entrenados, por lo que el tokenizer no es utilizable directamente con los pesos originales del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer BPE a nivel de byte (byte-level BPE) derivado de gemma-4-31B-it |
| Parametros totales | no disponible (no es un modelo de pesos; el repo mide 0,0 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base gemma-4-31B-it, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizer) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` y ficheros de tokenizer para `transformers`; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El tokenizer parte de la normalizacion, el pre-split, el decoder y la plantilla de chat de gemma-4-31B-it, que se mantienen identicos. El vocabulario turco proviene de NC-128k, un BPE a nivel de byte entrenado desde cero sobre turco con 128.000 entradas. La fusion se realizo con la herramienta `bpe-tokenizer-editor` 0.2.0 mediante `BPETokenizerEditor(hedef).merge_from(nc, max_vocab_size=262144)`, fijando como limite el propio tamano del tokenizer destino.

En el proceso, el `tokenizer.json` de NC se convirtio al formato de texto que espera la herramienta (token de byte a texto, espacio a `▁`, byte suelto a `<0xXX>`) para evitar una doble codificacion de los tokens a nivel de byte. Se descartaron 163 tokens de NC que eran fragmentos UTF-8 incompletos y no podian convertirse a texto. Las reglas de fusion de NC se colocan antes que las del tokenizer destino. No se descartan tokens de un solo caracter, tokens con forma `<...>` o `[...]`, tokens especiales del vocabulario ni tokens ya presentes en NC; el resto se rellena por orden de ID y se eliminan los de ID mas alto. El resultado se valido con ida y vuelta completa (`decode(encode(x)) == x`) en todos los textos de prueba, sin generar `<unk>`, y con equivalencia exacta entre `tokenizer.json` y la carga via `transformers` (GemmaTokenizer).

## Capacidades

- Tokenizacion y detokenizacion sin perdida de texto en turco, ingles y codigo.
- Reduccion del numero de tokens en turco: 296,9 a 183,3 tokens por 1.000 caracteres (−37,8 %).
- Mejora de la segmentacion morfologica del turco: F1 de frontera de 33,31 a 57,37.
- Mantenimiento del rendimiento en ingles (+0,1 % de tokens) y mejora en codigo (−7,4 %).
- Conservacion del tamano de vocabulario (262.144) y de los IDs de tokens especiales del modelo base.
- Compatibilidad con la plantilla de chat y el decoder de gemma-4-31B-it.
- Fichero `merged-to-original-token-ids.json` que mapea cada ID al token o tokens originales, util para inicializar embeddings.
- No incluye capacidades de generacion, razonamiento, vision ni tool calling: es exclusivamente un tokenizer.

## Casos de uso

- Adaptacion de gemma-4-31B-it al turco: inicializar los embeddings de los 99.613 tokens nuevos a partir de `merged-to-original-token-ids.json` y continuar el preentrenamiento o el ajuste supervisado para obtener un modelo base con mejor coste por caracter en turco.
- Reduccion de coste de inferencia en produccion: al procesar un 37,8 % menos de tokens en turco, se reduce proporcionalmente el coste por peticion y la latencia en pipelines que ya sirven gemma-4-31B-it a usuarios turcos.
- Ampliacion efectiva de la ventana de contexto: con menos tokens por documento, caben mas caracteres de turco en la misma longitud de contexto del modelo base, util para resumen de documentos legales o periodisticos.
- Analisis morfologico y lingüistico: la mejora del F1 de frontera morfologica (33,31 a 57,37) facilita tareas de segmentacion de sufijos y prefijos en turco dentro de pipelines de NLP.
- Preprocesado de corpus mixtos turco-ingles-codigo: el tokenizer mantiene el rendimiento en ingles y mejora en codigo, por lo que sirve para corpus tecnicos bilingues sin penalizacion apreciable.
- Investigacion sobre extension de vocabularios: el repositorio documenta el procedimiento completo de fusion y validacion, y puede replicarse para otros idiomas o modelos base.
- Evaluacion comparativa de tokenizers: las metricas publicadas (tokens por 1.000 caracteres, fertility, F1 morfologico) permiten contrastar con NC-128k y Altus en experimentos controlados.

## Benchmarks y rendimiento

| Tokenizer | Vocabulario | TR tok/1.000 ↓ | TR fertility ↓ | Morfologia F1 ↑ | EN tok/1.000 ↓ | Codigo tok/1.000 ↓ |
|---|---:|---:|---:|---:|---:|---:|
| gemma-4-31B-it (original) | 262.144 | 296,9 | 2,298 | 33,31 | 227,3 | 334,0 |
| Este tokenizer | 262.144 | 183,3 | 1,417 | 57,37 | 227,6 | 309,3 |
| NC-128k | 128.000 | 184,8 | 1,429 | 57,28 | 268,1 | 349,0 |
| Altus (Magibu) | 262.144 | 217,8 | 1,685 | 46,17 | 233,7 | 336,4 |

Metodologia declarada: turco sobre 2.128 documentos y 2,37 M de caracteres, con cuatro dominios equiponderados (Resmi Gazete, Vikipedi, noticias y Eksi Sozluk), todos de 2026; ingles sobre `Salesforce/wikitext` (`wikitext-103-raw-v1`, test, commit `b08601e0`); codigo sobre `openai/openai_humaneval` (test, prompt + canonical_solution, commit `7dce6050`); morfologia sobre `turkish-nlp-suite/turkish-morph-analysis` (`cekimli`, 163.112 palabras, commit `ebfe5f56`). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) porque el repositorio no contiene un modelo de pesos.

## Requisitos de hardware

- No aplica VRAM para el tokenizer en si: el repositorio ocupa 0,0 GB y solo contiene ficheros de tokenizacion.
- Para usar el tokenizer con el modelo base gemma-4-31B-it se requiere el hardware de dicho modelo, no declarado en la model card.
- Cabe en cualquier GPU consumer para la fase de tokenizacion; la inferencia del modelo base depende de su tamano y cuantizacion, no de este repositorio.
- Opciones de despliegue del tokenizer: `transformers` (probado con la version 5.22.2, que lo carga como GemmaTokenizer con o sin el `config.json` del modelo), y los formatos estandar de tokenizer que consumen servidores de inferencia.
- Latencia y throughput del tokenizer: no disponibles de forma explicita; la reduccion de tokens en turco (−37,8 %) implica menos pasos de decodificacion y menor coste por caracter en el modelo base.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | TR tok/1.000 ↓ | Morfologia F1 ↑ | EN tok/1.000 ↓ | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Este tokenizer | 262.144 | 183,3 | 57,37 | 227,6 | Apache 2.0 | Hugging Face |
| gemma-4-31B-it (original) | 262.144 | 296,9 | 33,31 | 227,3 | no disponible en la informacion | Hugging Face (google) |
| NC-128k | 128.000 | 184,8 | 57,28 | 268,1 | no disponible en la informacion | Hugging Face (nesicn) |
| Altus (Magibu) | 262.144 | 217,8 | 46,17 | 233,7 | no disponible en la informacion | Hugging Face (magibu) |

Frente a NC-128k, este tokenizer iguala el rendimiento en turco pero mejora claramente en ingles (227,6 frente a 268,1 tokens por 1.000 caracteres) y en codigo (309,3 frente a 349,0). Frente a Altus, mejora el turco y la morfologia con un vocabulario del mismo tamano. La ventaja frente al original es la reduccion de tokens en turco, a costa de requerir el reentrenamiento de los embeddings nuevos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni vision. Solo tokeniza.
- Los 99.613 tokens nuevos ocupan los IDs de los tokens eliminados y no tienen embeddings entrenados; usar el tokenizer con los pesos originales de gemma-4-31B-it produce resultados incorrectos hasta inicializar y entrenar esos embeddings.
- La inicializacion debe apoyarse en `merged-to-original-token-ids.json`, que mapea cada ID a su token o tokens originales.
- El soporte de idiomas declarado se limita a turco e ingles; el comportamiento en otros idiomas no se ha medido.
- La evaluacion se realizo sobre corpus de 2026 y cuatro dominios concretos; el rendimiento puede variar en otros registros o dominios del turco.
- No se han publicado evaluaciones de tareas downstream (calidad de generacion, MMLU, HumanEval) con el modelo reentrenado.
- La licencia del tokenizer es Apache 2.0, pero la del modelo base gemma-4-31B-it no se detalla en la informacion disponible; conviene verificar las condiciones de uso comercial del modelo base antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nesicn/nc-turkce-bpe-128k-gemma-4-31b-it
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Vocabulario turco NC-128k: https://huggingface.co/nesicn/nc-turkce-bpe-128k
- Tokenizer Altus (Magibu): https://huggingface.co/magibu/Altus
- Herramienta de fusion: https://github.com/malibayram/bpe-tokenizer-editor

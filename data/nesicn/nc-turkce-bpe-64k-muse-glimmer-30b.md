# nesicn/nc-turkce-bpe-64k-muse-glimmer-30b

## Resumen

`nesicn/nc-turkce-bpe-64k-muse-glimmer-30b` es un tokenizer publicado en Hugging Face, no un modelo de lenguaje con pesos entrenados. Consiste en el tokenizer de Muse-Glimmer-30B (un modelo de 30.000 millones de parámetros del que no se aportan más datos) extendido con el vocabulario turco de NC-64k, un BPE byte-level entrenado desde cero sobre turco. El autor es `nesicn` y el repositorio se distribuye bajo licencia Apache 2.0.

El problema que aborda es la ineficiencia de los tokenizers multilingües genéricos sobre turco, una lengua aglutinante en la que la segmentación morfológica importa mucho. Según la model card, el tokenizer reduce el consumo de tokens en turco un 27,5 % (de 275,4 a 198,4 tokens por cada 1.000 caracteres) y eleva el F1 de frontera morfológica de 36,20 a 57,20, a costa de un 3,1 % más de tokens en inglés y un 1,0 % más en código.

Es relevante ahora porque demuestra una técnica de sustitución de vocabulario a tamaño constante: los 47.863 tokens turcos nuevos ocupan los ID de los 47.863 tokens de mayor ID del tokenizer original, de modo que el tamaño de vocabulario (202.048) y los ID de tokens especiales no cambian. La contrapartida, advertida explícitamente por el autor, es que los pesos originales de Muse-Glimmer-30B no sirven directamente con este tokenizer: las nuevas entradas no tienen embedding entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer byte-level BPE (no es un modelo neuronal) |
| Parametros totales | no disponible (el tokenizer no tiene parametros; el modelo asociado Muse-Glimmer-30B tiene 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo Muse-Glimmer-30B, no del tokenizer) |
| Tipos de cuantizacion | no aplica (tokenizer); el modelo asociado admitiria cuantizaciones estandar, no documentadas aqui |
| Idiomas soportados | Turco (tr) e ingles (en); el codigo se evalua como dominio aparte |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json`, ficheros de tokenizer de `transformers` y `merged-to-original-token-ids.json` |

## Arquitectura y entrenamiento

El componente es un tokenizer byte-level BPE con vocabulario de 202.048 entradas, normalizador, pre-tokenizador, decoder y chat template idénticos a los de Muse-Glimmer-30B. La extensión se construyó con `bpe-tokenizer-editor` 0.2.0 mediante `BPETokenizerEditor(hedef).merge_from(nc, max_vocab_size=202048)`: las reglas de merge de NC-64k se anteponen a las del tokenizer destino y se conservan los tokens de un solo carácter, los de forma `<…>`/`[…]`, los especiales, los ya presentes en el destino y los fragmentos UTF-8 incompletos. Los 47.863 tokens restantes se colocan en orden de ID y desplazan a los 47.863 tokens de mayor ID del original. De los tokens de NC-64k se descartaron 73 por ser fragmentos UTF-8 incompletos.

No hay entrenamiento de pesos ni RLHF: el trabajo es puramente de vocabulario. La model card es explícita en que los nuevos tokens carecen de embeddings entrenados y que el fichero `merged-to-original-token-ids.json` mapea cada ID a sus tokens originales (o a las piezas originales, para los nuevos), de utilidad para inicializar embeddings antes de un fine-tuning. La validación reportada incluye round-trip del 100 % y cero `<unk>` en todos los textos de prueba, y verificación de que `transformers` 5.22.2 y `tokenizer.json` producen los mismos ID, tanto en carga aislada como junto al `config.json` del modelo.

## Capacidades

- Tokenizacion de texto turco e ingles con segmentacion morfologica mejorada en turco.
- Codificacion sin perdida: `decode(encode(x)) == x` en todos los textos de prueba y sin generar `<unk>`.
- Compatibilidad directa con la API `AutoTokenizer` de `transformers` y con el backend de tokenizers del modelo destino.
- Conservacion del chat template, normalizador, pre-tokenizador y decoder originales de Muse-Glimmer-30B.
- Mapeo de cada ID nuevo a sus piezas originales mediante `merged-to-original-token-ids.json`, para inicializar embeddings.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente: es exclusivamente un tokenizer.

## Casos de uso

- Adaptacion de Muse-Glimmer-30B al turco con presupuesto de contexto fijo: al reducir un 27,5 % los tokens por caracter, cabe aproximadamente un 38 % mas de texto turco en la misma ventana de contexto, sin cambiar el tamano del vocabulario ni los ID especiales.
- Fine-tuning de un modelo turco sobre base Muse-Glimmer-30B: se inicializan los embeddings de los 47.863 tokens nuevos a partir de `merged-to-original-token-ids.json` y se continua el entrenamiento, reduciendo coste de inferencia por documento.
- Preprocesado de corpus turcos de gran volumen (prensa, boletines oficiales, Wikipedia): menos tokens por documento implica menos coste de entrenamiento y de serving para el mismo corpus.
- Sistemas de recuperacion y busqueda lexica en turco: la mejor frontera morfologica (F1 57,20 frente a 36,20) favorece la coincidencia de raices y sufijos en indices invertidos y en modelos de ranking.
- Evaluacion comparativa de tokenizers para turco: sirve como referencia reproducible frente a NC-64k y Arcus con los mismos conjuntos de prueba documentados.
- Analisis morfologico y etiquetado linguistico: la segmentacion mas cercana a morfemas (por ejemplo `ev · lerimizden` frente a `ev · ler · imiz · den`) simplifica tareas de analisis de sufijos.
- Despliegue en pipelines de `transformers` existentes: al mantener el contrato de `AutoTokenizer` y los ID especiales, se sustituye el tokenizer sin reescribir el codigo de carga.

## Benchmarks y rendimiento

Datos de la model card (turco: 2.128 documentos, 2,37 M caracteres, cuatro dominios equitativos de 2026; ingles: `wikitext-103-raw-v1` test; codigo: `openai_humaneval` test, prompt + `canonical_solution`; morfologia: `turkish-nlp-suite/turkish-morph-analysis`, `cekimli`, 163.112 palabras).

| Tokenizer | Vocabulario | TR tok/1.000 ↓ | TR fertility ↓ | F1 morfologia ↑ | EN tok/1.000 ↓ | Codigo tok/1.000 ↓ | EN segmentado como el original ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| Muse-Glimmer-30B (original) | 202.048 | 275,4 | 2,131 | 36,20 | 224,3 | 293,3 | 100 % |
| Este tokenizer | 202.048 | 198,4 | 1,535 | 57,20 | 231,2 | 296,1 | 94,8 % |
| NC-64k | 64.000 | 196,9 | 1,522 | 57,10 | 308,6 | 377,3 | no disponible |
| Arcus (Magibu) | 245.353 | 204,7 | 1,583 | 46,08 | 225,1 | 293,8 | 97,6 % |

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el repositorio no contiene pesos.

## Requisitos de hardware

- El tokenizer en si no requiere GPU: es CPU-only y su huella en disco es practicamente nula (el repositorio figura con 0,0 GB).
- Para usarlo con Muse-Glimmer-30B en inferencia se necesita el hardware del modelo de 30B; no se documentan requisitos concretos en la informacion disponible.
- GPU recomendadas para el modelo asociado: no disponible en la informacion proporcionada.
- Despliegue: `transformers` (probado con la version 5.22.2) mediante `AutoTokenizer`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el unico dato de eficiencia es la reduccion de tokens (−27,5 % en turco, +3,1 % en ingles, +1,0 % en codigo).

## Comparativa con modelos similares

| Tokenizer | Tipo | Vocabulario | TR tok/1.000 | F1 morfologia | EN tok/1.000 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Este tokenizer | BPE byte-level extendido | 202.048 | 198,4 | 57,20 | 231,2 | Apache 2.0 | Hugging Face |
| NC-64k | BPE byte-level desde cero | 64.000 | 196,9 | 57,10 | 308,6 | no disponible | Hugging Face |
| Arcus (Magibu) | BPE con vocabulario turco | 245.353 | 204,7 | 46,08 | 225,1 | no disponible | Hugging Face |
| Tokenizer original de Muse-Glimmer-30B | BPE byte-level | 202.048 | 275,4 | 36,20 | 224,3 | no disponible | Hugging Face |

La comparacion con Arcus debe matizarse: su vocabulario es un 21 % mayor (245.353 frente a 202.048), lo que favorece su tasa de tokens. NC-64k logra cifras de turco casi identicas con un vocabulario tres veces menor, pero penaliza gravemente el ingles (308,6 tok/1.000) y el codigo (377,3).

## Limitaciones y advertencias

- No es un modelo: no genera texto ni tiene pesos. Cualquier uso como modelo de lenguaje es un error de categoria.
- Los pesos originales de Muse-Glimmer-30B no funcionan con este tokenizer: los nuevos tokens ocupan ID cuyo embedding pertenece a tokens descartados. Es obligatorio inicializar y entrenar esos embeddings antes de usar el modelo.
- Regresion en ingles (+3,1 % de tokens) y en codigo (+1,0 %), y perdida de coincidencia de segmentacion en ingles: solo el 94,8 % de los fragmentos se segmenta como en el original.
- 73 tokens de NC-64k quedaron fuera por ser fragmentos UTF-8 incompletos, de modo que la cobertura del vocabulario turco no es total.
- La evaluacion turca se limita a cuatro dominios y 2,37 M caracteres; no hay validacion en otros registros (tecnico, juridico especializado, dialectos).
- No hay datos de sesgo, alucinacion ni comportamiento en produccion, porque el artefacto no genera texto.
- La licencia Apache 2.0 cubre el tokenizer, pero no aclara la del modelo Muse-Glimmer-30B subyacente, que es la que condiciona el uso comercial del sistema completo.
- Dependencia de `transformers` 5.22.2 para la verificacion reportada; versiones anteriores pueden comportarse de forma distinta al cargar el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/nesicn/nc-turkce-bpe-64k-muse-glimmer-30b
- Tokenizer NC-64k: https://huggingface.co/nesicn/nc-turkce-bpe-64k
- Modelo Muse-Glimmer-30B: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Tokenizer Arcus (Magibu): https://huggingface.co/magibu/Arcus
- Herramienta `bpe-tokenizer-editor`: https://github.com/malibayram/bpe-tokenizer-editor
- Dataset `turkish-nlp-suite/turkish-morph-analysis`: https://huggingface.co/datasets/turkish-nlp-suite/turkish-morph-analysis
- Dataset `Salesforce/wikitext`: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset `openai/openai_humaneval`: https://huggingface.co/datasets/openai/openai_humaneval

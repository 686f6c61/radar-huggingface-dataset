# skundu42/akshara-unigram-256k

## Resumen

`akshara-unigram-256k` es un tokenizador multilingue pan-indico desarrollado por skundu42, empaquetado como `PreTrainedTokenizerFast` nativo de Hugging Face. No es un modelo de lenguaje: es un componente de tokenizacion de 256.000 tokens disenado para cubrir las 22 lenguas programadas de la India mas el ingles, con enfasis en escrituras no latinas (devanagari, bengali, gujarati, gurmukhi, odia, dravidicas, perso-arabicas, Meitei Mayek y Ol Chiki).

El tokenizador emplea un algoritmo hibrido Akṣara-ByteLevel con Unigram Language Model entrenado mediante Expectation-Maximization bayesiano sobre un pool candidato de 420.000 entradas, podado hasta 256.000 (2000 × 128, alineado con Tensor Core para `lm_head`). La propuesta central es reducir la "fertilidad" (tokens por palabra) en lenguas indicas, donde los tokenizadores genericos de BPE disparan el coste computacional y degradan el rendimiento en tareas multilingues.

Su relevancia practica radica en los numeros: fertilidad media de 1,784 en FLORES-200 indico frente a 3,514 de `o200k_base`, 7,788 de Qwen3 y 8,139 de Llama 3. Ademas garantiza un round-trip byte a byte del 100% con `normalizer=None`, evitando la mutacion de codepoints devanagari precompuestos con nukta que afecta a otros tokenizadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador hibrido Aksara-ByteLevel con Unigram Language Model (HF `models.Unigram`) |
| Parametros totales | No aplica (tokenizador, no modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | 22 lenguas programadas de la India + ingles (en, hi, mr, ne, sa, kok, mai, doi, brx, bn, as, mni, gu, pa, or, ta, te, kn, ml, ur, ks, sd, sat) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` / `tokenizer_config.json` (formato nativo de `transformers`); plugin para `tiktoken` via `akshara-indic` en PyPI |

Datos adicionales del tokenizador:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 256.000 tokens (2000 × 128, alineado a Tensor Core) |
| Tokens especiales reservados | 256 (BOS/EOS/PAD/UNK, chat, razonamiento, tool-call, FIM, multimodal y slots de expansion) |
| Pool candidato previo al podado | 420.000 |
| Normalizacion | `normalizer=None` (NFC estricto en el corpus, sin reescritura en inferencia) |
| Round-trip lossless | 100,00% (19/19 pruebas de tortura indicas) |
| Tasa de byte-fallback | 0,0363% |

## Arquitectura y entrenamiento

El tokenizador combina un esquema de segmentacion por aksaras (unidades ortograficas de las escrituras indicas) con un modelo de lenguaje Unigram entrenado por EM bayesiano. El objetivo declarado es eliminar el "scaffold tax" de BPE, es decir, la fragmentacion excesiva de caracteres indicos que BPE produce al no modelar la estructura silabica de estas escrituras. El pool inicial de 420.000 candidatos se poda hasta 256.000 tokens, un tamano que el autor alinea con bloques de 128 para el `lm_head` en GPUs con Tensor Cores.

El corpus de entrenamiento se compone de `ai4bharat/sangraha`, `ai4bharat/IndicCorpV2`, `HuggingFaceFW/fineweb-2`, `HuggingFaceFW/fineweb-edu`, `bigcode/the-stack-smol-xl`, `bigcode/commitpackft`, `wikimedia/wikipedia`, `allenai/MADLAD-400` y Google Dakshina. El pipeline de limpieza incluye normalizacion NFC estricta, filtrado de mojibake de KrutiDev y Shree-Lipi, deduplicacion aproximada por SimHash y descontaminacion de 8-gramas en dos pasadas (intra e inter-idioma), con 0 solapamientos verificados sobre 131.396 documentos frente a FLORES-200 y shards de evaluacion reservados.

La innovacion tecnica diferencial es el seeding UTF-8 por caracteres completos combinado con `normalizer=None`, que preserva los codepoints devanagari precompuestos con nukta (`U+0958..U+095F`) en el round-trip. Segun el autor, Qwen2.5 y Qwen3 aplican normalizacion NFC en `tokenizer.json` que muta esos codepoints, lo que explica el fallo de round-trip reportado para Qwen3 (18/19 pruebas).

## Capacidades

- Segmentacion de texto en las 22 lenguas programadas de la India mas ingles, con cobertura de escrituras devanagari, bengali-asamesa, gujarati, gurmukhi, odia, dravidicas (tamil, telugu, kannada, malayo), perso-arabicas (urdu, kashmiri, sindhi), Meitei Mayek y Ol Chiki.
- Manejo de code-mixing indo-ingles y texto romanizado.
- Tokenizacion de digitos (`\p{N}`), JSON, YAML y codigo fuente, gracias a la inclusion de `the-stack-smol-xl` y `commitpackft` en el corpus.
- 256 tokens especiales reservados para chat, razonamiento, tool calling, FIM (fill-in-the-middle) y multimodalidad, lo que permite reutilizarlo en modelos que necesiten esas plantillas.
- Round-trip byte a byte sin perdida, incluidos codepoints precompuestos con nukta.
- Compatibilidad con `tiktoken` mediante el paquete `akshara-indic` de PyPI, ademas de la API nativa de `transformers`.
- No es un modelo de generacion: no tiene capacidades de razonamiento, vision ni generacion de texto por si mismo.

## Casos de uso

- Entrenamiento de modelos de lenguaje pan-indicos desde cero: usar el tokenizador como base para un LLM que cubra las 22 lenguas programadas, reduciendo la fertilidad a 1,784 en FLORES-200 indico frente a 3,514 de `o200k_base`, lo que se traduce en secuencias mas cortas y menor coste de atencion por documento.
- Adaptacion de modelos existentes a lenguas indicas: sustituir el tokenizador original de un modelo base por `akshara-unigram-256k` y reentrenar el `lm_head` (256.000 entradas, multiplo de 128), aprovechando la alineacion a Tensor Cores y la cobertura de escrituras minoritarias como Ol Chiki o Meitei Mayek.
- Pipelines de traduccion automatica indico-ingles: la fertilidad de 1,33× respecto al ingles en FLORES-200 reduce la expansion de tokens en el lado indico, lo que abarata la inferencia y mejora el ajuste dentro de ventanas de contexto fijas.
- Procesamiento de documentos legales y administrativos en hindi, marathi, tamil o bengali: el round-trip del 100% con `normalizer=None` garantiza que los identificadores, nombres propios y terminos tecnicos se preserven sin mutacion de codepoints, algo critico en extraccion de entidades y busqueda exacta.
- Tokenizacion de codigo y datos estructurados en entornos multilingues: la inclusion de JSON, YAML y codigo fuente en el corpus permite usar el mismo tokenizador en agentes que alternan texto indico con llamadas a herramientas y payloads JSON.
- Investigacion en tokenizacion multilingue: el repositorio de GitHub incluye ablaciones y benchmarks reproducibles, y el paquete de PyPI expone utilidades Python para comparar fertilidad, tasa de byte-fallback y round-trip frente a otros tokenizadores.
- Preprocesamiento para modelos de retrieval y embeddings indicos: la segmentacion por aksaras reduce la fragmentacion de palabras en lenguas dravidicas (fertilidad 1,943) frente a BPE generico, lo que mejora la calidad de representaciones a nivel de palabra.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre FLORES-200 y un conjunto reservado de 22 lenguas:

| Tokenizador | Vocab | FLORES indico (fertilidad) | Paridad con EN | Fert. all-24 | Fert. dravidica | EN (FLORES) | Byte-fallback % | Round-trip |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `skundu42/akshara-256k` | 256.000 | 1,746 | 1,30× | 1,705 | 1,908 | 1,254 | 0,0207% | 100,0% |
| `skundu42/akshara-unigram-256k` | 256.000 | 1,784 | 1,33× | 1,725 | 1,943 | 1,254 | 0,0363% | 100,0% |
| `skundu42/akshara-128k` | 128.000 | 1,922 | 1,36× | 1,876 | 2,139 | 1,321 | 0,0331% | 100,0% |
| `skundu42/akshara-unigram-128k` | 128.000 | 1,930 | 1,37× | 1,877 | 2,139 | 1,311 | 0,0401% | 100,0% |
| `sarvamai/sarvam-105b` | 262.144 | 2,232 | 1,68× | 2,308 | 2,593 | 1,238 | 0,4784% | 100,0% |
| `google/gemma-3` | 262.145 | 2,734 | 2,08× | 3,041 | 2,920 | 1,238 | 3,5298% | 100,0% |
| `tiktoken` `o200k_base` | 200.019 | 3,514 | 2,74× | 3,831 | 3,134 | 1,227 | 9,7284% | 100,0% |
| `sarvamai/sarvam-1` | 68.096 | 4,086 | 2,89× | 4,350 | 2,616 | 1,435 | 21,5891% | 100,0% |
| `mistralai` Tekken | 131.072 | 4,648 | 3,44× | 4,750 | 3,981 | 1,271 | 0,0047% | 100,0% |
| `Qwen/Qwen3` | 151.669 | 7,788 | 5,60× | 7,661 | 11,243 | 1,261 | 34,5014% | 18/19 |
| `meta-llama/Meta-Llama-3` | 128.256 | 8,139 | 5,88× | 7,578 | 13,565 | 1,241 | 33,4961% | 100,0% |

Nota del autor: Qwen2.5/Qwen3 aplican normalizacion NFC en `tokenizer.json`, lo que muta codepoints devanagari precompuestos con nukta (`U+0958..U+095F`) en el round-trip; Akshara evita ese problema con `normalizer=None` y seeding UTF-8 por caracteres completos.

## Requisitos de hardware

- No aplica VRAM de inferencia de modelo: es un tokenizador, no una red neuronal.
- Memoria en RAM para cargar el `tokenizer.json`: el repositorio ocupa 0,0 GB segun Hugging Face, por lo que la huella es de decenas de MB; el tamano exacto del fichero no esta disponible.
- Cualquier CPU o GPU sirve para ejecutar la tokenizacion; no requiere acelerador.
- Despliegue: nativo en `transformers` (`AutoTokenizer.from_pretrained`) y como plugin de `tiktoken` mediante `pip install akshara-indic`.
- Latencia y throughput: no disponibles. La tokenizacion con `models.Unigram` es sensiblemente mas lenta que BPE en `tiktoken`; el autor no publica cifras de velocidad.
- Alineacion a Tensor Core: el vocabulario de 256.000 tokens (2000 × 128) esta pensado para el `lm_head` de GPUs con Tensor Cores (A100, H100, RTX 4090), no para el tokenizador en si.

## Comparativa con modelos similares

| Tokenizador | Vocab | Licencia | FLORES indico | Byte-fallback | Round-trip | Disponibilidad |
|---|---:|---|---:|---:|---:|---|
| `akshara-unigram-256k` | 256.000 | Apache-2.0 | 1,784 | 0,0363% | 100,0% | HF + PyPI + GitHub |
| `akshara-256k` (BPE) | 256.000 | Apache-2.0 | 1,746 | 0,0207% | 100,0% | HF + PyPI + GitHub |
| `sarvamai/sarvam-105b` | 262.144 | No disponible | 2,232 | 0,4784% | 100,0% | HF |
| `google/gemma-3` | 262.145 | Gemma Terms | 2,734 | 3,5298% | 100,0% | HF |
| `tiktoken` `o200k_base` | 200.019 | MIT | 3,514 | 9,7284% | 100,0% | OpenAI |
| `Qwen/Qwen3` | 151.669 | Apache-2.0 | 7,788 | 34,5014% | 18/19 | HF |
| `Meta-Llama-3` | 128.256 | Llama 3 Community | 8,139 | 33,4961% | 100,0% | HF |

La variante BPE `akshara-256k` obtiene mejor fertilidad y menor byte-fallback que la variante Unigram, a costa de un algoritmo distinto; la Unigram se ofrece como alternativa con la misma licencia y tamano de vocabulario.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo: no genera texto, no razona y no tiene capacidades de vision o audio. Cualquier expectativa de "modelo" es erronea.
- Los benchmarks publicados son del propio autor y no han sido replicados de forma independiente; las cifras de comparativa deben tomarse con cautela.
- La fertilidad en lenguas dravidicas (1,943) sigue siendo superior a la de las lenguas indo-arias, aunque muy inferior a la de tokenizadores genericos.
- El round-trip del 100% con `normalizer=None` implica que el tokenizador no aplica normalizacion Unicode; si el pipeline de entrada recibe texto no NFC, la responsabilidad de normalizar recae en el usuario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- La licencia Apache-2.0 del codigo y del empaquetado no cubre automaticamente los corpus de entrenamiento: `sangraha` (CC-BY-4.0), `IndicCorpV2` (CC0-1.0), `fineweb-2` y `fineweb-edu` (ODC-BY), `commitpackft` (MIT), `wikipedia` (CC-BY-SA-3.0) y Google Dakshina (CC-BY-SA-4.0) tienen sus propios terminos de atribucion que deben respetarse.
- La cobertura de caracteres fuera de las escrituras listadas (por ejemplo, chino, arabe estandar fuera de perso-arabico indico, cirilico) recae en el byte-fallback, con el coste de fertilidad correspondiente.
- El plugin de `tiktoken` (`akshara-indic`) es codigo de terceros en PyPI; conviene auditar su mantenimiento antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skundu42/akshara-unigram-256k
- Repositorio GitHub (codigo, ablaciones y benchmarks reproducibles): https://github.com/skundu42/akshara
- Paquete PyPI (plugin `tiktoken` y utilidades Python): `pip install akshara-indic`
- Variante BPE 256k: https://huggingface.co/skundu42/akshara-256k
- Variante Unigram 128k: https://huggingface.co/skundu42/akshara-unigram-128k
- Variante BPE 128k: https://huggingface.co/skundu42/akshara-128k

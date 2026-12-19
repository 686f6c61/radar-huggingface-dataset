# skundu42/akshara-unigram-128k

## Resumen

`skundu42/akshara-unigram-128k` es un tokenizador multilingue pan-indic de 128.000 tokens desarrollado por el usuario skundu42, empaquetado como `PreTrainedTokenizerFast` nativo de Hugging Face. No es un modelo de lenguaje, sino el componente de tokenizacion que se usaria junto a un LLM para cubrir las 22 lenguas programadas de la India mas el ingles. Su propuesta tecnica es un algoritmo hibrido Akṣara-ByteLevel con Unigram LM entrenado por EM bayesiano (Kudo, 2018) y poda por perdida marginal con Viterbi, en lugar del BPE clasico.

El objetivo es reducir la "fertilidad" (tokens por palabra) en lenguas indicas, donde los tokenizadores generalistas como `o200k_base` de tiktoken o los de Llama 3 y Qwen3 disparan el consumo de tokens y la tasa de fallback a bytes crudos. Segun la model card, consigue una fertilidad media de 1,930 en FLORES-200 indico (1,37x respecto al ingles) y un 0,0401 % de fallback a bytes, con round-trip sin perdidas del 100 %. La relevancia actual esta en la eficiencia de coste y contexto para despliegues en hindi, marathi, tamil, telugu, kannada, malayalam, urdu y otras lenguas del subcontinente.

El repositorio se publico en diciembre de 2026 con licencia Apache-2.0, sin descargas ni likes registrados en el momento de la consulta, y con un tamano de repositorio de 0,0 GB en la metadata de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador hibrido Aksara-ByteLevel con Unigram LM (EM bayesiano + poda Viterbi), implementado como `models.Unigram` nativo de Hugging Face |
| Parametros totales | No aplica (tokenizador, no modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo al que se acople) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | 22 lenguas programadas de la India + ingles: hindi, marathi, nepali, sanscrito, konkani, maithili, dogri, bodo, sindhi (devanagari y arabe), bengali, assamese, manipuri (bengali y Meitei Mayek), gujarati, punjabi, odia, tamil, telugu, kannada, malayalam, urdu, kashmiri, santali (Ol Chiki), mas latin para ingles, code-mix romanizado, digitos y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | Tokenizer de Hugging Face (`tokenizer.json` / `PreTrainedTokenizerFast`); plugin compatible con `tiktoken` via `akshara-indic` |
| Vocabulario | 128.000 tokens (1000 x 128, alineado con Tensor Cores para `lm_head`) |
| Tokens especiales reservados | 256 (BOS/EOS/PAD/UNK, chat, razonamiento, tool-call, FIM, multimodal y slots de expansion) |
| Normalizacion | `normalizer=None`; entrenado sobre corpus estrictamente NFC |

## Arquitectura y entrenamiento

El tokenizador usa un pre-tokenizador Byte-Level con limites de escritura (script-boundary) especificos para escrituras indicas (devanagari, bengali-assames, gujarati, gurmukhi, odia, dravidicas, perso-arabe, Meitei Mayek, Ol Chiki) y un modelo de lenguaje unario (Unigram LM) entrenado con expectacion-maximizacion bayesiana segun Kudo (2018). Sobre ese vocabulario se aplica una poda por perdida marginal mediante Viterbi para eliminar tokens intermedios muertos que aparecen en esquemas BPE clasicos. El vocabulario final de 128.000 entradas esta dimensionado como multiplo de 128 para alinear el `lm_head` con Tensor Cores.

El corpus de entrenamiento se compila de `ai4bharat/sangraha` (CC-BY-4.0), `ai4bharat/IndicCorpV2` (CC0-1.0), `HuggingFaceFW/fineweb-2` y `fineweb-edu` (ODC-BY), `bigcode/the-stack-smol-xl`, `bigcode/commitpackft` (MIT), `allenai/MADLAD-400` (ODC-BY), `wikimedia/wikipedia` (CC-BY-SA-3.0) y Google Dakshina (CC-BY-SA-4.0). El autor declara limpieza estricta NFC, filtrado de mojibake KrutiDev/Shree-Lipi, deduplicacion aproximada por SimHash y descontaminacion de 8-gramas en dos pasadas (intra e inter-idioma) con 0 solapamientos sobre 131.396 documentos comprobados frente a FLORES-200 y particiones de evaluacion reservadas.

Una innovacion destacada es el round-trip bit-exacto del 100 %: a diferencia de Qwen2.5/Qwen3, que incorporan normalizacion NFC en `tokenizer.json` y mutan puntos de codigo devanagari precompuestos con nukta (`U+0958..U+095F`), este tokenizador usa `normalizer=None` y siembra de UTF-8 por caracteres completos, preservando tanto NFC como nukta precompuestos.

## Capacidades

- Tokenizacion y detokenizacion sin perdidas (round-trip del 100 % en 19 pruebas de tortura indicas).
- Cobertura de las 22 lenguas programadas de la India mas ingles, incluyendo escrituras de bajo recurso como Ol Chiki (santali) y Meitei Mayek (manipuri).
- Manejo de code-mix romanizado indico-ingles, digitos (`\p{N}`), JSON/YAML y codigo fuente.
- Reserva de 256 tokens especiales para chat, razonamiento, tool-calling, FIM (fill-in-the-middle) y multimodal, lo que facilita su integracion en pipelines de LLM.
- Compatibilidad con la libreria `transformers` (`AutoTokenizer`) y con `tiktoken` mediante el paquete `akshara-indic`.
- Baja tasa de fallback a bytes crudos (0,0401 %), lo que reduce la aparicion de tokens `UNK` o secuencias de bytes fragmentadas.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni vision por si mismo; esas capacidades dependen del LLM al que se acople.

## Casos de uso

- Entrenamiento de LLM pan-indicos: usar el tokenizador como capa de entrada para modelos que deban cubrir hindi, tamil, telugu, kannada, malayalam, bengali y urdu con una fertilidad de 1,930 en FLORES-200 indico, reduciendo el coste de contexto frente a tokenizadores generalistas.
- Reduccion de coste en APIs multilingues: al pasar de una fertilidad de 3,514 (o200k_base) a 1,930, un mismo texto indico consume aproximadamente la mitad de tokens, lo que se traduce directamente en menos coste por peticion y mayor contexto efectivo.
- Fine-tuning de modelos existentes en lenguas de bajos recursos: el vocabulario de 128.000 entradas y la siembra UTF-8 completa permiten adaptar modelos base a escrituras como Ol Chiki o Meitei Mayek sin fragmentar caracteres.
- Pipelines de traduccion automatica indico-ingles: la paridad de 1,37x respecto al ingles en FLORES-200 facilita alinear longitudes de secuencia entre origen y destino en entrenamiento y en inferencia.
- Procesamiento de documentos legales y administrativos en India: el round-trip del 100 % y la ausencia de normalizacion NFC destructiva evitan la mutacion de codepoints devanagari con nukta, critico en textos oficiales.
- Generacion de codigo con comentarios en lenguas indicas: la cobertura de code-mix romanizado, JSON/YAML y tokens FIM permite usar el tokenizador en asistentes de programacion que reciben instrucciones en hindi o marathi.
- Investigacion en tokenizacion: el codigo y las ablaciones estan publicados en GitHub, lo que permite reproducir los benchmarks de fertilidad y comparar el enfoque Unigram EM frente a BPE.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, medidos sobre FLORES-200 y un conjunto reservado de 22 lenguas. La fertilidad se mide como tokens por palabra; menor es mejor.

| Tokenizador | Vocab | Fertilidad FLORES indico | Paridad FLORES EN | Fertilidad 24 lenguas reservadas | Fertilidad dravidica | EN (FLORES) | Fallback a bytes % | Round-trip |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `skundu42/akshara-256k` | 256.000 | 1,746 | 1,30x | 1,705 | 1,908 | 1,254 | 0,0207 % | 100,0 % |
| `skundu42/akshara-unigram-256k` | 256.000 | 1,784 | 1,33x | 1,725 | 1,943 | 1,254 | 0,0363 % | 100,0 % |
| `skundu42/akshara-128k` | 128.000 | 1,922 | 1,36x | 1,876 | 2,139 | 1,321 | 0,0331 % | 100,0 % |
| `skundu42/akshara-unigram-128k` | 128.000 | 1,930 | 1,37x | 1,877 | 2,139 | 1,311 | 0,0401 % | 100,0 % |
| `sarvamai/sarvam-105b` | 262.144 | 2,232 | 1,68x | 2,308 | 2,593 | 1,238 | 0,4784 % | 100,0 % |
| `google/gemma-3` | 262.145 | 2,734 | 2,08x | 3,041 | 2,920 | 1,238 | 3,5298 % | 100,0 % |
| `tiktoken` `o200k_base` | 200.019 | 3,514 | 2,74x | 3,831 | 3,134 | 1,227 | 9,7284 % | 100,0 % |
| `sarvamai/sarvam-1` | 68.096 | 4,086 | 2,89x | 4,350 | 2,616 | 1,435 | 21,5891 % | 100,0 % |
| `mistralai` Tekken | 131.072 | 4,648 | 3,44x | 4,750 | 3,981 | 1,271 | 0,0047 % | 100,0 % |
| `Qwen/Qwen3` | 151.669 | 7,788 | 5,60x | 7,661 | 11,243 | 1,261 | 34,5014 % | 18/19 |
| `meta-llama/Meta-Llama-3` | 128.256 | 8,139 | 5,88x | 7,578 | 13,565 | 1,241 | 33,4961 % | 100,0 % |

Datos adicionales declarados para el modelo de esta ficha: fertilidad dravidica de 2,139, kannada 1,972, marathi 1,659, punjabi 1,381 y santali 1,818. En Qwen3, el round-trip falla en 1 de 19 pruebas de tortura por la normalizacion NFC que muta los codepoints `U+0958..U+095F`.

## Requisitos de hardware

- No aplica VRAM de inferencia de modelo: es un tokenizador, no una red neuronal. El coste computacional es de CPU y memoria RAM.
- El vocabulario de 128.000 tokens implica una matriz de embeddings de tamano `128.000 x d_model` en el LLM al que se acople; con `d_model = 4096` son aproximadamente 524 millones de parametros solo en embeddings, lo que condiciona la VRAM del modelo completo, no del tokenizador.
- GPU recomendadas: no aplica al tokenizador; la eleccion de GPU depende del LLM que lo use (A100, H100, RTX 4090, etc.).
- Cabe en cualquier maquina con CPU y unos pocos cientos de MB de RAM para cargar el `tokenizer.json`.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), `tiktoken` via `pip install akshara-indic`, y cualquier servidor de inferencia que acepte tokenizadores de Hugging Face (vLLM, TGI, llama.cpp con conversion previa si el modelo subyacente lo permite).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocab | Fertilidad FLORES indico | Paridad EN | Fallback a bytes % | Round-trip | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| `skundu42/akshara-unigram-128k` | 128.000 | 1,930 | 1,37x | 0,0401 % | 100,0 % | Apache-2.0 | Hugging Face, GitHub, PyPI |
| `skundu42/akshara-128k` | 128.000 | 1,922 | 1,36x | 0,0331 % | 100,0 % | Apache-2.0 | Hugging Face |
| `sarvamai/sarvam-105b` | 262.144 | 2,232 | 1,68x | 0,4784 % | 100,0 % | No disponible | Hugging Face |
| `google/gemma-3` | 262.145 | 2,734 | 2,08x | 3,5298 % | 100,0 % | No disponible | Hugging Face |
| `tiktoken` `o200k_base` | 200.019 | 3,514 | 2,74x | 9,7284 % | 100,0 % | MIT (tiktoken) | PyPI |
| `meta-llama/Meta-Llama-3` | 128.256 | 8,139 | 5,88x | 33,4961 % | 100,0 % | Licencia Llama 3 | Hugging Face |

Frente a `akshara-128k` (variante BPE del mismo autor), `akshara-unigram-128k` pierde ligeramente en fertilidad (1,930 frente a 1,922) y en fallback (0,0401 % frente a 0,0331 %), pero comparte vocabulario y round-trip. Frente a tokenizadores generalistas como `o200k_base` o Llama 3, la mejora en fertilidad indico es de aproximadamente 1,8x a 4,2x.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, razonamiento, codigo ni vision. Cualquier evaluacion de capacidades debe hacerse sobre el LLM al que se acople.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB en la metadata; conviene verificar la integridad de los ficheros antes de usarlo en produccion.
- Los benchmarks son autoinformados por el autor en la model card; no se han verificado de forma independiente en la informacion disponible.
- La licencia Apache-2.0 cubre el codigo y el empaquetado del tokenizador, pero los corpus de entrenamiento tienen licencias propias (CC-BY-4.0, CC0-1.0, ODC-BY, MIT, CC-BY-SA-3.0, CC-BY-SA-4.0) que deben respetarse en atribucion.
- El vocabulario de 128.000 tokens es menor que el de `akshara-256k` (256.000), por lo que la fertilidad en lenguas dravidicas es peor (2,139 frente a 1,908).
- La cobertura se limita a las 22 lenguas programadas de la India mas ingles; no hay datos de rendimiento en otras lenguas.
- El uso de `normalizer=None` preserva el round-trip, pero implica que el pipeline debe garantizar coherencia Unicode (NFC) aguas arriba si el modelo subyacente asume texto normalizado.
- No se publican datos de latencia, throughput ni consumo de memoria en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/skundu42/akshara-unigram-128k
- Repositorio GitHub (codigo, ablaciones y benchmarks reproducibles): https://github.com/skundu42/akshara
- Paquete PyPI (`tiktoken` plugin y utilidades Python): `pip install akshara-indic`
- Referencia del algoritmo: Kudo (2018), Subword Regularization / Unigram LM con EM bayesiano y poda Viterbi (citado en la model card)

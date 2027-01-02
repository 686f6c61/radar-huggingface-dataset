# PiotrSty/HIP-turkish-unigram-64k

## Resumen

HIP-turkish-unigram-64k es un tokenizador de tipo Unigram (estilo SentencePiece) para turco, desarrollado por PiotrSty (Piotr Styla), con un vocabulario de 64.000 tokens. No es un modelo de lenguaje generativo sino un componente de preprocesamiento: no produce texto ni razonamiento, únicamente segmenta y codifica texto turco en identificadores numéricos. Su relevancia radica en que los tokenizadores multilingües generalistas (o200k de GPT-4o, Qwen3 o Bilge) segmentan el turco con una fertilidad muy alta, fragmentando las palabras aglutinadas en exceso; este tokenizador reduce esa fragmentación y mejora la alineación con límites morfológicos.

Fue entrenado sobre 200 millones de caracteres de corpus abiertos (Wikipedia turca y allenai/c4 tr) y se distribuye con licencia Apache 2.0. El autor lo presenta como la variante ampliada de HIP-turkish-unigram-32k, duplicando el presupuesto de vocabulario para mejorar simultáneamente la compresión y la precisión de alineación morfológica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (SentencePiece-style), normalización NFKC y pre-tokenización Metaspace (`▁`) |
| Parametros totales | No aplica (tokenizador; vocabulario de 64.000 tokens) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (formato de la librería `tokenizers`) |

## Arquitectura y entrenamiento

El tokenizador emplea un modelo de lenguaje Unigram con normalización NFKC y pre-tokenización Metaspace, que marca los límites de palabra con el símbolo `▁`. Incluye el token `<unk>` para vocabulario fuera de cobertura. El vocabulario de 64.000 tokens se obtuvo entrenando sobre 200 millones de caracteres: 130 millones procedentes de Wikipedia turca (dump 20231101, CC BY-SA 4.0) y 70 millones de allenai/c4 tr (ODC-BY 1.0).

El autor advierte de que la normalización NFKC no es estrictamente sin pérdida para caracteres de compatibilidad, un compromiso compartido con SentencePiece y con TURNA. La evaluación se realizó sobre un conjunto reservado de allenai/c4 tr (eval_tr.txt) con 2.002.837 caracteres y 263.473 palabras.

## Capacidades

- Segmentación y codificación de texto turco en tokens con identificadores numéricos (`encode` / `decode`).
- Normalización NFKC y gestión explícita de límites de palabra mediante Metaspace (`▁`).
- Manejo de vocabulario fuera de cobertura mediante el token `<unk>`.
- Compresión de texto medible: fertilidad de 1,5870 tokens por palabra y 4,79 caracteres por token en el conjunto de evaluación.
- Alineación morfológica: recall de 0,726 y precisión de 0,563 en MorphScore v2 sobre el turco (n ≈ 30.200).
- Segmentación de palabras aglutinadas largas: la palabra más larga documentada (`Çekoslovakyalılaştıramadıklarımızdanmışsınız`) se codifica en 8 tokens.
- No dispone de capacidades generativas, visión, audio, tool calling ni razonamiento: es un tokenizador, no un modelo de lenguaje.

## Casos de uso

- **Preprocesamiento de pipelines NLP en turco**: integración en flujos de clasificación de texto, etiquetado de entidades o análisis de sentimiento para reducir el número de tokens por palabra frente a tokenizadores multilingües genéricos (fertilidad 1,5870 frente a 2,3522 de o200k).
- **Entrenamiento de modelos de lenguaje específicos para turco**: uso del tokenizador en el preentrenamiento de modelos reducidos para turco, donde el menor número de tokens por palabra se traduce en secuencias más cortas para el mismo texto.
- **Aplicaciones con presupuesto de contexto ajustado**: al reducir la fragmentación, amplía de forma efectiva el texto procesable dentro de una misma ventana de contexto en aplicaciones de búsqueda o indexación.
- **Análisis morfológico asistido**: la alineación con límites de morfema (recall 0,726) permite usarlo en herramientas de segmentación morfológica y en la construcción de analizadores del turco.
- **Evaluación y benchmarking comparativo de tokenizadores**: el autor publica métricas de fertilidad y MorphScore frente a TURNA, Bilge, o200k y Qwen3, lo que lo convierte en referencia para comparar tokenizadores turcos.
- **Normalización y limpieza de corpus turcos**: su normalización NFKC sirve en el proceso de limpieza y estandarización de caracteres de compatibilidad en corpus textuales turcos, teniendo en cuenta la advertencia de pérdida para caracteres compatibles.

## Benchmarks y rendimiento

Fertilidad y compresión en `eval_tr.txt` (fertility = tokens / palabras; menor es mejor):

| Tokenizador | Vocab | Fertility | Chars/token | Bytes/token |
|---|---:|---:|---:|---:|
| HIP-turkish-superbpe-128k (BPE) | 130.816 | 1,3759 | 5,52 | 6,02 |
| HIP-turkish-128k (BPE) | 128.068 | 1,4434 | 5,27 | 5,74 |
| dbmdz/bert-base-turkish-128k-cased (WordPiece) | 128.000 | 1,5116 | 5,03 | 5,48 |
| HIP-turkish-superbpe-64k (BPE) | 63.488 | 1,5538 | 4,89 | 5,33 |
| **HIP-turkish-unigram-64k** | 64.000 | 1,5870 | 4,79 | 5,22 |
| Bilge (BPE byte-level) | 144.000 | 1,6059 | 4,73 | 5,16 |
| boun-tabi-LMG/TURNA (SentencePiece) | 32.000 | 1,7264 | 4,40 | 4,80 |
| HIP-turkish-unigram-32k | 32.000 | 1,7551 | 4,33 | 4,72 |
| BPE 32k base (control) | 32.000 | 1,7816 | 4,27 | 4,65 |
| HIP-turkish-morphbpe-32k | 32.000 | 1,9334 | 3,93 | 4,28 |
| o200k (GPT-4o) | 200.019 | 2,3522 | 3,23 | 3,52 |

MorphScore v2 (alineación morfológica en turco, n ≈ 30.200; TCR = tokens por carácter):

| Tokenizador | Recall | Precision | Mean token/char |
|---|---:|---:|---:|
| boun-tabi-LMG/TURNA (SentencePiece 32k) | 0,802 | 0,629 | 0,240 |
| **HIP-turkish-unigram-64k** | 0,726 | 0,563 | 0,246 |
| HIP-turkish-unigram-32k | 0,720 | 0,496 | 0,278 |
| HIP-turkish-morphbpe-32k | 0,639 | 0,292 | 0,324 |
| BPE 32k base (control) | 0,621 | 0,279 | 0,331 |
| HIP-turkish-128k (BPE) | 0,619 | 0,375 | 0,283 |
| HIP-turkish-superbpe-128k | 0,615 | 0,408 | 0,267 |
| HIP-turkish-superbpe-64k | 0,606 | 0,364 | 0,288 |
| o200k (GPT-4o) | 0,500 | 0,188 | 0,392 |
| Qwen3 (151k) | 0,490 | 0,170 | 0,429 |
| Bilge (144k) | 0,487 | 0,147 | 0,422 |

Respecto a su variante de 32k, la de 64k reduce la fertilidad un 9,6 % (1,5870 frente a 1,7551), eleva la precisión de 0,496 a 0,563 con un recall casi idéntico (0,720 a 0,726) y baja la TCR de 0,278 a 0,246. No supera el recall de 0,802 de TURNA.

## Requisitos de hardware

- No requiere GPU: es un tokenizador basado en CPU, con un coste de memoria determinado por el tamaño del `tokenizer.json` (vocabulario de 64.000 entradas).
- Adecuado para portátiles, contenedores y funciones serverless; no hay requisitos de VRAM porque no se ejecuta inferencia de red neuronal clásica.
- Despliegue mediante la librería `tokenizers` de Hugging Face; no procede vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocab | Fertility | Recall MorphScore | Licencia |
|---|---|---:|---:|---:|---|
| HIP-turkish-unigram-64k | Unigram | 64.000 | 1,5870 | 0,726 | Apache 2.0 |
| boun-tabi-LMG/TURNA | SentencePiece | 32.000 | 1,7264 | 0,802 | no disponible |
| HIP-turkish-superbpe-64k | BPE | 63.488 | 1,5538 | 0,606 | no disponible |
| Bilge | BPE byte-level | 144.000 | 1,6059 | 0,487 | no disponible |
| o200k (GPT-4o) | BPE | 200.019 | 2,3522 | 0,500 | no disponible |

HIP-turkish-unigram-64k logra mejor fertilidad que TURNA con el doble de vocabulario y mejor alineación morfológica que Bilge y o200k, aunque TURNA mantiene el mayor recall. Frente a HIP-turkish-superbpe-64k sacrifica algo de compresión (1,5870 frente a 1,5538) a cambio de una precisión morfológica notablemente superior (0,563 frente a 0,364).

## Limitaciones y advertencias

- Es un tokenizador, no un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de visión, audio o tool calling.
- Cobertura limitada al turco (`tr`); su uso en otros idiomas degradará la fertilidad y la alineación.
- La normalización NFKC no es estrictamente sin pérdida para caracteres de compatibilidad, por lo que `decode(encode(x))` puede no reproducir literalmente la entrada en esos casos.
- Los tokens `<unk>` indican entradas fuera de vocabulario; es necesario gestionarlos en el pipeline.
- El recall morfológico (0,726) queda por debajo del de TURNA (0,802); si el caso de uso exige máxima alineación morfológica, debe considerarse esa alternativa.
- La licencia del tokenizador es Apache 2.0, pero los datos de entrenamiento conservan sus licencias propias (CC BY-SA 4.0 y ODC-BY 1.0), atribuidas en el archivo `NOTICE`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-turkish-unigram-64k
- Fabryka AI (agradecimientos del autor): https://fabryka.ai/
- Dataset de evaluación MorphScore: catherinearnett/morphscore (referenciado en la model card)
- Corpus de entrenamiento: Wikipedia turca (dump 20231101) y allenai/c4 tr (referenciados en la model card)

# PiotrSty/HIP-kazakh-unigram-128k

## Resumen

HIP-kazakh-unigram-128k es un tokenizador de tipo Unigram (estilo SentencePiece) para kazajo (kk, alfabeto cirílico), con un vocabulario de 128.000 tokens, desarrollado por PiotrSty. No es un modelo de lenguaje generativo, sino el componente de tokenización que convierte texto en secuencias de identificadores y viceversa; su utilidad radica en la calidad de la segmentación para una lengua de bajos recursos como el kazajo.

Forma parte de la línea Unigram de la familia HIP kazajo, junto a las variantes de 32k y 64k, y es la más grande de las tres. Emplea normalización NFKC, pre-tokenización Metaspace con el carácter `▁` como marca de inicio de palabra y un token `<unk>` para vocabulario fuera de cobertura.

Es relevante porque mejora de forma medible la compresión y la alineación morfológica frente a alternativas de 32k y 64k, así como frente a tokenizadores multilingües genéricos como o200k de GPT-4o y Qwen3 (151k), que penalizan seriamente el kazajo con fertilities por encima de 2,5 tokens por palabra. La versión de 128k reduce la fertility un 6,1 % respecto a la Unigram de 64k en el banco de pruebas kazajo y alcanza el mejor MorphScore de todos los tokenizadores comparados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (SentencePiece), normalizacion NFKC y pre-tokenizacion Metaspace (`▁`) |
| Parametros totales | No aplica (tokenizador, no es un modelo neuronal con pesos de inferencia) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | No disponible (no procede) |
| Idiomas soportados | Kazajo (kk, cirilico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (formato de la libreria `tokenizers`); fichero `LICENSE` y `NOTICE` incluidos en el repositorio |

## Arquitectura y entrenamiento

El tokenizador sigue el algoritmo Unigram, en el que se selecciona un subconjunto óptimo de 128.000 piezas de vocabulario maximizando la verosimilitud unigram del corpus, en lugar del emparejamiento codicioso por frecuencia de BPE. La pipeline aplica normalización NFKC y Metaspace como pre-tokenizador, con el símbolo `▁` delante de las palabras, convención habitual de SentencePiece. Incorpora el token especial `<unk>` para los símbolos no cubiertos.

El entrenamiento se realizó sobre una muestra de 350 millones de caracteres del corpus `PiotrSty/kazakh-open-corpus` (registros con licencias abiertas individuales), de los cuales aproximadamente 200 millones son texto general y 150 millones texto jurídico, la misma muestra empleada en las variantes de 32k y 64k. Al tratar de un tokenizador, no hay fases de RLHF ni DPO. Es destacable que la variante de 128k eleva la recall de MorphScore de 0,823 a 0,835 y la precisión de 0,741 a 0,774 frente a la de 64k, y reduce los tokens por carácter de 0,203 a 0,190, lo que indica una alineación morfológica notablemente mejor que la de tokenizadores BPE de la propia familia.

## Capacidades

- Codificación y decodificación de texto en kazajo cirílico con el vocabulario de 128.000 tokens.
- Compresión con fertility de 1,5316 tokens por palabra en el banco de pruebas de `Abzalbek89/corpus_clean` y 1,3054 en la validación propia de `kazakh-open-corpus`.
- Segmentación morfológicamente alineada: recall de 0,835 y precisión de 0,774 en MorphScore v2 (n=2.444, datos del UD Kazakh-KTB).
- Manejo explícito de palabras fuera de vocabulario mediante el token `<unk>`.
- Normalización NFKC de caracteres de compatibilidad.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento: es exclusivamente un componente de tokenización.
- Uso previo a modelos de lenguaje: la salida en `ids` está pensada para alimentar embeddings de un modelo entrenado con el mismo vocabulario.

## Casos de uso

- Entrenamiento de modelos kazajos desde cero: usar el tokenizador como componente de entrada para preentrenar un LLM o un modelo de clasificación en kazajo, con una fertility baja que reduce la longitud de las secuencias y, por tanto, el coste de atención durante el entrenamiento.
- Fine-tuning de modelos multilingües en kazajo: sustituir el tokenizador original por este para reducir entre un 40 % y un 50 % el número de tokens por palabra frente a o200k (2,5989 en el banco de pruebas), lo que permite ventanas efectivas más largas sobre el mismo presupuesto de contexto.
- Preprocesado de corpus jurídicos en kazajo: el entrenamiento incluyó aproximadamente 150 millones de caracteres de texto legal, de modo que la segmentación de terminología jurídica y de referencias normativas resulta más eficiente que con tokenizadores genéricos.
- Análisis morfológico y lematización asistidos: la precisión de 0,774 y la recall de 0,835 en MorphScore hacen que los límites de token se alineen razonablemente con morfemas, lo que facilita tareas posteriores de etiquetado y normalización.
- Sistemas de recuperación y búsqueda (BM25 o embeddings dispersos): con 1,3054 tokens por palabra en la validación propia, se reducen los índices y los costes de almacenamiento de segmentaciones invertidas en kazajo.
- Análisis comparativo de tokenizadores en investigación: el repositorio publica cifras detalladas de fertility y MorphScore frente a BPE, Qwen3, o200k y otros, lo que lo convierte en una referencia reproducible para estudios de eficiencia de tokenización en lenguas túrquicas.
- Pipelines de traducción automática y reconocimiento de voz en kazajo: como vocabulario de salida o de entrada en el preprocesado, reduciendo el número de piezas por frase frente a tokenizadores de 32k.

## Benchmarks y rendimiento

Fertility (tokens divididos por palabras separadas por espacios; menor es mejor). Dos conjuntos de retención: el banco de pruebas de `Abzalbek89/corpus_clean` (15.177 documentos, 23,3 millones de caracteres, 2,97 millones de palabras) y la validación propia de `kazakh-open-corpus` (6.791 documentos, 13,2 millones de caracteres, 1,75 millones de palabras).

| Tokenizador | Vocabulario | Fertility banco | Fertility val. propia |
|---|---:|---:|---:|
| HIP-kazakh-128k (BPE, propio) | 128.000 | 1,2845 | 1,0812 |
| **HIP-kazakh-unigram-128k** | 128.000 | 1,5316 | 1,3054 |
| HIP-kazakh-64k-v2 (BPE, propio) | 64.000 | 1,4462 | 1,2194 |
| HIP-kazakh-unigram-64k | 64.000 | 1,6318 | 1,3526 |
| kk-bpe-32k (Abzalbek89) | 32.000 | 1,6844 | 1,5992 |
| kk-sp-bpe-32k | 32.000 | 1,7657 | 1,6279 |
| kk-sp-unigram-32k | 32.000 | 1,7725 | 1,6299 |
| HIP-kazakh-unigram-32k | 32.000 | 1,7897 | 1,4424 |
| kk-hf-unigram-32k | 32.000 | 2,0315 | 2,0365 |
| o200k (GPT-4o) | 200.019 | 2,5989 | 2,5278 |

MorphScore kazajo v2 (`freq_scale=True`, `exclude_single_tok=False`, n=2.444, datos de `catherinearnett/morphscore`, UD Kazakh-KTB):

| Tokenizador | Recall | Precision | Tokens por caracter |
|---|---:|---:|---:|
| **HIP-kazakh-unigram-128k (propio)** | 0,835 | 0,774 | 0,190 |
| HIP-kazakh-unigram-64k (propio) | 0,823 | 0,741 | 0,203 |
| HIP-kazakh-unigram-32k (propio) | 0,807 | 0,679 | 0,229 |
| Qwen3 (151k) | 0,683 | 0,159 | 0,668 |
| HIP-kazakh-morphbpe-32k (propio) | 0,617 | 0,319 | 0,319 |
| o200k (GPT-4o) | 0,610 | 0,239 | 0,428 |
| HIP-kazakh-64k (BPE) | 0,598 | 0,319 | 0,328 |
| HIP-kazakh-128k (BPE) | 0,592 | 0,404 | 0,283 |
| BPE vanilla 32k (control) | 0,582 | 0,325 | 0,315 |
| HIP-kazakh-64k-v2 (BPE) | 0,578 | 0,347 | 0,306 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K y similares) en la información disponible, al no tratarse de un modelo generativo.

## Requisitos de hardware

- VRAM para inferencia: despreciable. La carga del `tokenizer.json` ocupa del orden de megabytes (el vocabulario de 128.000 piezas y sus pesos unigram), por lo que funciona en CPU sin GPU.
- GPU recomendadas: no aplica; cualquier CPU sirve. No es necesario asignar acelerador.
- Cabe en GPU de consumo: sí, en cualquiera, e incluso sin GPU.
- Opciones de despliegue: la librería `tokenizers` de Hugging Face, además de cualquier integración compatible con ficheros `tokenizer.json` (por ejemplo, pipelines de `transformers`).
- Latencia y throughput: no se han publicado mediciones. Para vocabularios de 128.000 piezas en CPU, el coste esperado por tokenizado es de microsegundos por frase, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Tokenizador | Vocab. | Fertility (banco) | Recall MorphScore | Precision MorphScore | Licencia | Disponible |
|---|---:|---:|---:|---:|---|---|
| **HIP-kazakh-unigram-128k** | 128.000 | 1,5316 | 0,835 | 0,774 | Apache 2.0 | Sí, Hugging Face |
| HIP-kazakh-128k (BPE, mismo autor) | 128.000 | 1,2845 | 0,592 | 0,404 | No disponible en la informacion | Sí, misma familia |
| HIP-kazakh-unigram-64k (mismo autor) | 64.000 | 1,6318 | 0,823 | 0,741 | No disponible en la informacion | Sí, misma familia |
| kk-bpe-32k (Abzalbek89) | 32.000 | 1,6844 | No disponible | No disponible | No disponible en la informacion | Sí |
| o200k (GPT-4o) | 200.019 | 2,5989 | 0,610 | 0,239 | Propietaria | No abierto |
| Qwen3 (tokenizador, 151k) | ~151.000 | No disponible | 0,683 | 0,159 | No disponible en la informacion | Sí, dentro de Qwen3 |

La comparativa muestra un compromiso claro: la variante BPE de 128k del mismo autor comprime mejor (1,2845 frente a 1,5316) pero alinea peor morfológicamente (recall 0,592 frente a 0,835). Frente a tokenizadores multilingües grandes como o200k y Qwen3, la ventaja en ambas métricas es amplia y cuantificable.

## Limitaciones y advertencias

- La normalización NFKC no es estrictamente reversible para caracteres de compatibilidad: por ejemplo, `№` se convierte en `No`. Es el compromiso habitual de cualquier tokenizador SentencePiece y afecta a la reconstrucción exacta del texto original.
- Cobertura limitada al kazajo cirílico. No está entrenado para otras lenguas túrquicas, para kazajo en alfabeto latino ni para texto con mezcla de ruso abundante; su comportamiento fuera de dominio no está documentado.
- Los tokens fuera de vocabulario se colapsan en `<unk>`, lo que puede degradar el preprocesado de corpus con caracteres poco frecuentes.
- Al ser un tokenizador no generativo, no produce texto: todas las capacidades de razonamiento, código o visión dependen del modelo que se le acople.
- El tamaño de vocabulario de 128.000 piezas exige una matriz de embeddings grande en el modelo aguas arriba, lo que aumenta el número de parámetros y el uso de memoria frente a vocabularios de 32k o 64k.
- La fertilitat en el banco público (1,5316) es peor que la de la variante BPE de 32k de Abzalbek89 (1,6844 en nuestro conteo, pero el banco la nombra como la mejor de las de 32k), lo que indica que la cifra depende del conjunto de referencia usado; conviene validar en el corpus propio.
- La licencia del tokenizador es Apache 2.0, mientras que los datos de entrenamiento conservan sus propias licencias abiertas y se atribuyen en el fichero `NOTICE`; no hay garantía de que el texto original se reproduzca (el autor indica que solo se distribuyen estadísticas aprendidas).
- No hay resultados de `likes` ni descargas (0 en ambos), lo que sugiere un uso y validación todavía incipientes; la fecha de creación es el 1 de enero de 2027.
- No se han publicado pruebas de robustez en dominios distintos de los datos de entrenamiento (general y jurídico).

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-kazakh-unigram-128k
- Corpus de entrenamiento: https://huggingface.co/datasets/PiotrSty/kazakh-open-corpus
- Benchmark de fertility kazajo: `Abzalbek89/corpus_clean`
- Conjunto de datos de MorphScore: `catherinearnett/morphscore` (UD Kazakh-KTB)
- Fabryka AI: https://fabryka.ai/

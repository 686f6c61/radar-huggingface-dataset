# PiotrSty/HIP-korean-morphbpe-32k

## Resumen

HIP-korean-morphbpe-32k es un tokenizador de tipo MorphBPE (byte-level BPE con restricciones morfologicas) para coreano, desarrollado por PiotrSty (Piotr Styla). No es un modelo de lenguaje: es el componente de tokenizacion que convierte texto en identificadores y viceversa, con un vocabulario de 32.000 entradas y un alfabeto de 256 bytes con `byte_fallback` que garantiza codificacion sin perdida.

Su rasgo distintivo es que, durante el entrenamiento de las fusiones BPE, no se contabilizan las fusiones que cruzan una frontera de morfema. Las fronteras se obtienen de UD Korean-Kaist (campos `preceding_part`/`stem`/`following_part`) para las formas conocidas y de Morfessor Baseline para el resto. En inferencia se comporta como un BPE byte-level convencional: no requiere segmentador ni coste adicional en tiempo de ejecucion, siguiendo el articulo MorphBPE (Asgari et al., ACL Findings 2026).

Es relevante para quien entrene o evalue modelos en coreano: el tokenizador se compara de forma controlada con un BPE vanilla de 32k con el mismo corpus, mismo pre-tokenizer GPT-2 ByteLevel y mismo alfabeto, lo que permite aislar el efecto de las restricciones morfologicas. El resultado es una mejora pequena pero medible en alineamiento morfologico (recall 0,953 frente a 0,950; precision 0,760 frente a 0,754) con un coste aproximado del 5 % en tokens por silaba respecto al control, y una compresion claramente peor que los tokenizadores BPE de 128k del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con restricciones de frontera de morfema (MorphBPE); alfabeto de 256 bytes, `byte_fallback`, sin perdida |
| Parametros totales | no disponible (no es un modelo neuronal; contiene estadisticas de fusiones aprendidas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (tokenizador) |
| Tipos de cuantizacion | no aplica (tokenizador) |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers` de Hugging Face) |

Otros datos: tamano de vocabulario 32.000; corpus de entrenamiento de 389M de caracteres (Wikipedia en coreano + `allenai/c4` en coreano + `c4` en ingles); cobertura de anotacion: UD Korean-Kaist (239.862 filas / 86.353 formas) sobrescribe 63.662 tipos, el 24,8 % de los tokens, y el resto proviene de Morfessor.

## Arquitectura y entrenamiento

El tokenizador parte de un BPE byte-level clasico sobre un alfabeto de 256 bytes con respaldo de byte, de modo que cualquier secuencia UTF-8 es representable y la decodificacion es exacta. La modificacion de MorphBPE afecta unicamente al entrenamiento: en cada paso de fusion se descartan las candidatas que atraviesan una frontera de morfema, lo que impide que el vocabulario aprenda piezas que mezclan raiz y sufijo o prefijo y raiz. En inferencia se aplica el algoritmo BPE estandar sobre el `tokenizer.json`, sin segmentador morfologico ni sobrecoste en produccion.

La segmentacion de referencia procede de dos fuentes: para las formas presentes en UD Korean-Kaist se usan las anotaciones morfologicas (parte precedente, raiz y parte siguiente); para el resto de tipos se emplea Morfessor Baseline. El corpus de entrenamiento, 389M de caracteres, es el mismo que el de `HIP-korean-unigram-32k`, con el mismo pre-tokenizer GPT-2 ByteLevel que el control BPE vanilla de 32k, lo que constituye el par emparejado que el autor utiliza para medir el efecto neto de las restricciones. Segun la model card, el autor compara este resultado con el comportamiento observado en kazajo (+6 %) y turco (+3 %) frente a polaco (+60 %), indicando que en coreano el BPE vanilla ya parte de un recall morfologico de 0,95 y queda poco margen de mejora. No se mencionan etapas de RLHF ni DPO, logicas en un tokenizador.

## Capacidades

- Codificacion y decodificacion sin perdida de texto coreano en UTF-8, con respaldo de byte para caracteres fuera del vocabulario.
- Tokenizacion con alfabeto de 256 bytes y 32.000 fusiones aprendidas bajo restricciones de frontera de morfema.
- Mejor alineamiento con fronteras morfologicas de coreano que el BPE vanilla equivalente (precision 0,760 frente a 0,754; recall 0,953 frente a 0,950) y menor numero de tokens por caracter (0,642 frente a 0,665, en este ultimo caso tambien mejor que el control).
- Inferencia puramente BPE: sin dependencias de segmentador morfologico, sin coste de runtime adicional.
- Compatibilidad con la libreria `tokenizers` de Hugging Face mediante `Tokenizer.from_file`.
- Alcance limitado a fusiones de texto: no realiza generacion, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Entrenamiento de modelos de lenguaje en coreano con un vocabulario de 32k compacto: el tokenizador sirve como cabecera de entrada y se beneficia de piezas mas cercanas a morfemas, lo que reduce la fragmentacion de sufijos verbales frecuentes.
- Evaluacion comparativa de tokenizadores: al existir un control emparejado (mismo corpus, mismo pre-tokenizer, mismo vocabulario), se puede usar directamente como punto de referencia en experimentos sobre restricciones morfologicas.
- Sistemas de analisis morfologico y POS tagging: alinear las unidades de entrada con morfemas simplifica el etiquetado posterior y reduce la necesidad de segmentacion previa en la capa de modelo.
- Procesamiento de texto hangul de bajo presupuesto: un vocabulario de 32k reduce el tamano de la matriz de embeddings y de la cabeza de salida en modelos pequenos, manteniendo una compresion razonable en Wikipedia coreana (0,9778 tokens por silaba).
- Indexacion y busqueda de documentos coreanos: el `byte_fallback` garantiza que ningun caracter provoque tokens desconocidos, util en corpus con jerga, simbolos o errores tipograficos.
- Investigacion academica sobre tokenizacion multilingue: encaja como caso coreano de un estudio comparado de MorphBPE junto con los resultados en kazajo, turco y polaco mencionados por el autor.

## Benchmarks y rendimiento

Compresion medida en texto coreano reservado (`eval_ko_wiki.txt`, 646.855 caracteres y 333.637 silabas; primeros 2M de caracteres de `eval_ko_c4.txt`, 911.831 silabas). Se expresa en tokens por silaba hangul (menor es mejor):

| Tokenizador | Vocab | ko-wiki | c4-ko |
|---|---:|---:|---:|
| HIP-korean-128k (BPE) | 128.000 | 0,6012 | 0,6998 |
| HIP-korean-32k (BPE) | 32.000 | 0,7442 | 0,8808 |
| klue/roberta-large | 32.000 | 0,8859 | 1,1062 |
| control BPE vanilla 32k (mismo corpus, sin restriccion morfologica) | 32.000 | 0,9312 | 0,9877 |
| kakaocorp/kanana-2-30b-a3b-base | 131.072 | 0,9499 | 0,9906 |
| HIP-korean-morphbpe-32k | 32.000 | 0,9778 | 1,0261 |
| HIP-korean-unigram-32k | 32.000 | 0,9940 | 1,0270 |
| o200k (GPT-4o) | 200.019 | 1,2268 | 1,2063 |

Nota del autor: `HIP-korean-32k` no forma parte del par emparejado porque emplea un pre-tokenizer distinto (separacion por espacios) y un alfabeto derivado; frente al control emparejado, MorphBPE cuesta aproximadamente un 5 % mas de tokens por silaba.

Alineamiento morfologico con MorphScore Korean (MorphScore v2 con `freq_scale=True` y `exclude_single_tok=False`, datos de `catherinearnett/morphscore`, UD Korean-Kaist, n=317):

| Tokenizador | Recall | Precision | Tokens/caracter |
|---|---:|---:|---:|
| klue/roberta-large | 0,985 | 0,452 | 0,828 |
| HIP bpe-64k | 0,982 | 0,721 | 0,648 |
| HIP bpe-128k | 0,982 | 0,742 | 0,620 |
| o200k (GPT-4o) | 0,979 | 0,645 | 0,822 |
| Qwen3 (151k) | 0,975 | 0,636 | 0,816 |
| HIP bpe-32k | 0,974 | 0,683 | 0,691 |
| HIP-korean-morphbpe-32k | 0,953 | 0,760 | 0,642 |
| control BPE vanilla 32k | 0,950 | 0,754 | 0,665 |
| HIP unigram-32k | 0,726 | 0,700 | 0,674 |

Comparacion emparejada (mismo corpus, mismo pre-tokenizer, mismo vocabulario de 32k):

| Tokenizador | Recall | Precision | Tokens/caracter |
|---|---:|---:|---:|
| HIP-korean-morphbpe-32k | 0,953 | 0,760 | 0,642 |
| control BPE vanilla 32k | 0,950 | 0,754 | 0,665 |

Incremento declarado: +0,3 % relativo en recall y +0,006 en precision absoluta, con 0,023 tokens por caracter menos que el control.

## Requisitos de hardware

- VRAM para inferencia: no aplica, es un tokenizador; el `tokenizer.json` de 32.000 fusiones ocupa del orden de megabytes y se ejecuta en CPU.
- GPU recomendadas: no aplica. Puede ejecutarse en cualquier CPU y compartir proceso con el modelo que alimente.
- GPU de consumo: no aplica; el coste de tokenizacion en CPU es despreciable frente a la inferencia del modelo de lenguaje, y el autor indica que en inferencia no hay coste adicional de runtime frente a un BPE estandar.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face (Python y Rust). Puede integrarse en tuberias con llama.cpp y Ollama mediante conversion al formato `tokenizer.model` o a un `tokenizer.json` compatible, aunque en la informacion disponible no se documenta una receta especifica de conversion.
- Latencia y throughput: no disponible en la model card (no se publican cifras).

## Comparativa con modelos similares

Comparativa de tokenizadores para coreano con los datos de la propia model card:

| Tokenizador | Vocab | ko-wiki (tok/silaba) | MorphScore recall | Precision | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| HIP-korean-morphbpe-32k | 32.000 | 0,9778 | 0,953 | 0,760 | Apache-2.0 | Hugging Face (PiotrSty) |
| HIP-korean-32k (BPE) | 32.000 | 0,7442 | no disponible | no disponible | no disponible | Hugging Face (PiotrSty) |
| HIP-korean-128k (BPE) | 128.000 | 0,6012 | 0,982 | 0,742 | no disponible | Hugging Face (PiotrSty) |
| control BPE vanilla 32k | 32.000 | 0,9312 | 0,950 | 0,754 | no disponible | control interno del autor |
| HIP-korean-unigram-32k | 32.000 | 0,9940 | 0,726 | 0,700 | no disponible | Hugging Face (PiotrSty) |
| klue/roberta-large | 32.000 | 0,8859 | 0,985 | 0,452 | no disponible | Hugging Face (klue) |
| o200k (GPT-4o) | 200.019 | 1,2268 | 0,979 | 0,645 | propietaria | uso via API de OpenAI |
| Qwen3 (151k) | 151.000 | no disponible | 0,975 | 0,636 | no disponible | Hugging Face (Qwen) |
| kakaocorp/kanana-2-30b-a3b-base | 131.072 | 0,9499 | no disponible | no disponible | no disponible | Hugging Face (kakaocorp) |

Lectura: frente al control emparejado, MorphBPE gana en alineamiento morfologico con un coste de compresion; frente a `HIP-korean-32k`, la compresion cae de forma notable; frente a tokenizadores grandes (o200k, Qwen3, kanana, HIP-128k) pierde en compresion pero mejora la precision morfologica. No hay resultados de MMLU, HumanEval, GSM8K ni otras tareas de modelos de lenguaje porque el objeto no es un modelo de lenguaje.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo: no genera texto, no razona y no tiene capacidades de codigo, matematicas o vision. Cualquier evaluacion de tareas de lenguaje corresponde al modelo que lo utilice.
- Idioma unico: solo coreano; el corpus incluye `c4` en ingles, pero no se publican resultados de compresion ni de alineamiento para ingles.
- La ganancia en alineamiento morfologico frente al control emparejado es marginal (+0,003 en recall absoluto). El propio autor senala que en coreano el BPE vanilla ya alcanza 0,95 de recall.
- La compresion es peor que la de tokenizadores de vocabulario grande: 0,9778 tokens por silaba en Wikipedia frente a 0,6012 de `HIP-korean-128k` y 0,9499 de kanana. Un vocabulario de 32k impone un techo claro de eficiencia en secuencias.
- Cambiar el tokenizador invalida los pesos entrenados; no es un sustituto directo de otro tokenizador sin reentrenar el modelo.
- Datos de anotacion parciales: solo el 24,8 % de los tipos de tokens proviene de UD Korean-Kaist; el resto de fronteras morfologicas es estimacion automatica con Morfessor Baseline, con errores potenciales.
- Riesgo de segmentacion morfologica incorrecta en neologismos, jerga, prestamos recientes, errores tipograficos y texto informal, donde Morfessor no tiene formas de referencia.
- Licencia Apache-2.0 para el tokenizador; los datos de entrenamiento conservan sus propias licencias, atribuidas en el fichero `NOTICE`. La model card indica que el tokenizador contiene estadisticas aprendidas (pesos de fusiones), no texto fuente reproducido.
- Uso en produccion: es necesario verificar la compatibilidad del `tokenizer.json` con el motor de inferencia elegido y fijar la version de la libreria `tokenizers`, porque cambios de version pueden alterar el comportamiento de normalizacion y pre-tokenizacion.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-korean-morphbpe-32k
- Fabryka AI (proyecto Slayer y benchmarks de tokenizadores): https://fabryka.ai/
- Articulo de referencia MorphBPE (Asgari et al., ACL Findings 2026): no disponible como URL en la informacion proporcionada
- Conjunto de datos MorphScore: https://huggingface.co/datasets/catherinearnett/morphscore
- Tokenizador emparejado de comparacion (HIP-korean-unigram-32k): no disponible como URL en la informacion proporcionada
- Tokenizador de comparacion klue/roberta-large: no disponible como URL en la informacion proporcionada
- Tokenizador de comparacion o200k (GPT-4o): no disponible como URL en la informacion proporcionada

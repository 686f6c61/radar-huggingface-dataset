# PiotrSty/HIP-turkish-unigram-32k

## Resumen

HIP-turkish-unigram-32k es un tokenizador de tipo Unigram (estilo SentencePiece) para turco con un vocabulario de 32.000 entradas, desarrollado por PiotrSty dentro de la familia de tokenizadores HIP. No es un modelo de lenguaje: es el componente de tokenizacion que convierte texto turco en secuencias de identificadores y viceversa. Su interes radica en que la mayoria de los tokenizadores turcos existentes de la familia HIP eran BPE a nivel de byte, que fragmentan los morfemas del turco (lengua aglutinante), y esta variante explora si la receta Unigram con normalizacion NFKC y pre-tokenizacion Metaspace mejora la alineacion morfologica.

Se entrena sobre 200 millones de caracteres de texto turco con licencias abiertas: Wikipedia turca del 1 de noviembre de 2023 (130 millones de caracteres, CC BY-SA 4.0) y allenai/c4 en turco (70 millones, ODC-BY 1.0). Con 32.000 entradas, su fertilitdad en turco retenido es de 1,7551 tokens por palabra, a un 1,7% de TURNA (32k, SentencePiece) y un 12% peor que el BPE de 128k de la misma familia. Su valor no es la compresion, sino la alineacion morfologica: eleva el recall de MorphScore de ~0,61 (BPE byte-level) a 0,720, acercandose al 0,802 de TURNA sin superarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (estilo SentencePiece), normalizacion NFKC y pre-tokenizacion Metaspace (`▁` como frontera de palabra) |
| Parametros totales | No aplica (tokenizador; vocabulario de 32.000 entradas) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (formato de la libreria `tokenizers` de Hugging Face) |

## Arquitectura y entrenamiento

El tokenizador sigue el paradigma Unigram con normalizacion NFKC y pre-tokenizacion Metaspace, en la que el caracter `▁` marca fronteras de palabra. El token `<unk>` gestiona el vocabulario fuera de lista (OOV). La receta replica la empleada por el autor en el tokenizador coreano HIP-korean-unigram-32k, con el objetivo de comprobar si la mejora de alineacion morfologica depende de la receta (Unigram + NFKC + Metaspace) y no del corpus.

El entrenamiento se realizo sobre 200 millones de caracteres de texto turco con licencias abiertas: 130 millones procedentes de la Wikipedia turca (volcado del 1 de noviembre de 2023, CC BY-SA 4.0) y 70 millones de allenai/c4 en turco (ODC-BY 1.0). No se aplico RLHF ni DPO, al tratarse de un tokenizador y no de un modelo generativo. El autor advierte de que NFKC no es estrictamente reversible para caracteres de compatibilidad, el mismo compromiso que asumen SentencePiece y TURNA.

## Capacidades

- Tokenizacion y detokenizacion de texto turco con un vocabulario de 32.000 entradas.
- Segmentacion en subpalabras orientada a morfologia: recall de fronteras de morfema de 0,720 en MorphScore v2 (frente a ~0,61 del BPE byte-level de la misma familia).
- Manejo de palabras turcas largas: la palabra mas larga documentada (`Çekoslovakyalılaştıramadıklarımızdanmışsınız`) se segmenta en 9 tokens, igual que Bilge y mejor que o200k (18 tokens).
- Gestion de OOV mediante `<unk>`.
- Compatibilidad con la libreria `tokenizers` de Hugging Face, cargando `tokenizer.json`.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, por ser un tokenizador.

## Casos de uso

- Integracion en modelos de lenguaje turcos propios: usar este tokenizador como capa de entrada y salida para modelos encoder o decoder entrenados desde cero con un presupuesto de vocabulario de 32.000 entradas, donde la alineacion morfologica importa mas que la compresion maxima.
- Analisis morfologico y etiquetado gramatical: las tasas de recall y precision de MorphScore (0,720 y 0,496) permiten que las herramientas de analisis de morfemas turcos reciban segmentaciones mas cercanas a las unidades morfologicas que con BPE a nivel de byte.
- Busqueda y recuperacion de informacion en turco: un tokenizador con 32k entradas y 4,33 caracteres por token equilibra el tamano del indice invertido y la capacidad de representar raices y sufijos turcos.
- Clasificacion de texto turco con modelos pequenos: el vocabulario de 32.000 entradas reduce el tamano de la matriz de embeddings frente a alternativas de 128k, lo que resulta util en modelos encoder de presupuesto reducido.
- Investigacion comparativa de tokenizadores: sirve como punto de control en estudios que aisen la receta Unigram frente a BPE o WordPiece sobre el mismo idioma y corpus.
- Ensenanza y analisis linguistico computacional del turco: permite inspeccionar como se fragmentan sufijos aglutinantes y palabras compuestas largas en un vocabulario fijo de 32k.

## Benchmarks y rendimiento

Fertilidad (tokens por palabra separada por espacios, menor es mejor) sobre `eval_tr.txt`: 2.002.837 caracteres y 263.473 palabras de la validacion de allenai/c4 en turco, excluida del entrenamiento.

| Tokenizador | Vocabulario | Fertilidad | Caracteres/token | Bytes/token |
|---|---:|---:|---:|---:|
| HIP-turkish-superbpe-128k (BPE) | 130.816 | 1,3759 | 5,52 | 6,02 |
| HIP-turkish-128k (BPE) | 128.068 | 1,4434 | 5,27 | 5,74 |
| dbmdz/bert-base-turkish-128k-cased (WordPiece 128k) | 128.000 | 1,5116 | 5,03 | 5,48 |
| HIP-turkish-superbpe-64k (BPE) | 63.488 | 1,5538 | 4,89 | 5,33 |
| Bilge (144k, BPE byte-level) | 144.000 | 1,6059 | 4,73 | 5,16 |
| boun-tabi-LMG/TURNA (SentencePiece 32k) | 32.000 | 1,7264 | 4,40 | 4,80 |
| HIP-turkish-unigram-32k | 32.000 | 1,7551 | 4,33 | 4,72 |
| o200k (GPT-4o) | 200.019 | 2,3522 | 3,23 | 3,52 |

MorphScore v2 (alineacion de fronteras de morfema en turco, n≈30.200, `freq_scale=True`, `exclude_single_tok=False`; datos de `catherinearnett/morphscore`; un TCR mas bajo indica menos tokens de oversegmentacion).

| Tokenizador | Recall ↑ | Precision ↑ | Tokens/caracter medio |
|---|---:|---:|---:|
| boun-tabi-LMG/TURNA (SentencePiece 32k) | 0,802 | 0,629 | 0,240 |
| HIP-turkish-unigram-32k | 0,720 | 0,496 | 0,278 |
| HIP-turkish-128k (BPE) | 0,619 | 0,375 | 0,283 |
| HIP-turkish-superbpe-128k | 0,615 | 0,408 | 0,267 |
| HIP-turkish-superbpe-64k | 0,606 | 0,364 | 0,288 |
| o200k (GPT-4o) | 0,500 | 0,188 | 0,392 |
| Qwen3 (151k) | 0,491 | 0,170 | 0,429 |
| Bilge (144k) | 0,487 | 0,147 | 0,422 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el artefacto es un tokenizador.

## Requisitos de hardware

- VRAM: no aplica; un tokenizador de 32.000 entradas ocupa del orden de unos pocos megabytes y la carga se realiza en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier equipo, incluidos portatiles sin GPU.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face (cargando `tokenizer.json`), con la posibilidad de integrarlo en pipelines de entrenamiento o inferencia con modelos propios.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Fertilidad (tr) | MorphScore recall | Licencia |
|---|---|---:|---:|---:|---|
| HIP-turkish-unigram-32k | Unigram (SentencePiece-style) | 32.000 | 1,7551 | 0,720 | Apache-2.0 |
| boun-tabi-LMG/TURNA | SentencePiece 32k | 32.000 | 1,7264 | 0,802 | No disponible en la informacion proporcionada |
| HIP-turkish-128k | BPE byte-level | 128.068 | 1,4434 | 0,619 | Apache-2.0 |
| Bilge | BPE byte-level | 144.000 | 1,6059 | 0,487 | No disponible en la informacion proporcionada |

A igualdad de presupuesto (32k), HIP-turkish-unigram-32k queda un 1,7% por encima de TURNA en fertilidad (1,7551 frente a 1,7264) y por debajo en recall de MorphScore (0,720 frente a 0,802), aunque supera con holgura al BPE byte-level de la propia familia HIP (0,619) y a Bilge (0,487) y o200k (0,500). Frente a los tokenizadores de 128k de la familia HIP, empeora la compresion entre un 12% y un 21% a cambio de una mejor alineacion morfologica.

## Limitaciones y advertencias

- La normalizacion NFKC no es estrictamente reversible para caracteres de compatibilidad, el mismo compromiso que SentencePiece y TURNA.
- En el presupuesto de 32k, la fertilitdad es un 12% peor que el BPE de 128k de la familia HIP, lo que implica secuencias mas largas en tokens y mayor coste computacional para el mismo texto.
- Precision de MorphScore de 0,496: la segmentacion puede dividir morfemas mas de lo deseable en un 50% de los casos evaluados (el recall es de 0,720).
- No supera a TURNA en alineacion morfologica; el autor lo indica explicitamente.
- Solo cubre turco: no esta disenado ni validado para otros idiomas, incluidos castellano o ingles.
- Licencia Apache-2.0 en el propio artefacto; los datos de entrenamiento conservan sus licencias (Wikipedia turca CC BY-SA 4.0, allenai/c4 turco ODC-BY 1.0) y la atribucion aparece en `NOTICE`. El tokenizador contiene estadisticas aprendidas, no texto fuente reproducido.
- Al ser un tokenizador, su rendimiento final en tareas de lenguaje depende del modelo con el que se empareje; no se publican resultados de tareas aguas abajo.
- Artefacto recien publicado (descargas y likes a 0 en la informacion registrada), sin validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-turkish-unigram-32k
- Fabryka AI: https://fabryka.ai/
- Tokenizador coreano de referencia de la misma receta: `HIP-korean-unigram-32k` (referenciado en la model card, sin URL directa proporcionada)
- Dataset de evaluacion MorphScore: `catherinearnett/morphscore` (referenciado en la model card, sin URL directa proporcionada)
- Dataset allenai/c4: referencia `allenai/c4` (sin URL directa proporcionada)

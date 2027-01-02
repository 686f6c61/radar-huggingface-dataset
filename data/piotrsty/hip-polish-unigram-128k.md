# PiotrSty/HIP-polish-unigram-128k

## Resumen

HIP-polish-unigram-128k es un tokenizador de tipo Unigram (estilo SentencePiece) para polaco, con un vocabulario de 128.000 piezas, desarrollado por PiotrSty (firma citada como Styla, Piotr) dentro de la familia HIP Polish. No es un modelo de lenguaje: es el componente de tokenizacion que convierte texto polaco en secuencias de identificadores y viceversa. Su objetivo es ofrecer una alineacion morfologica fiel al polaco, un idioma con flexión nominal y verbal muy rica, donde los tokenizadores genericos de tipo BPE fragmentan palabras de forma poco consistente.

Se entrena sobre 350 millones de caracteres procedentes de 11 fuentes polacas con licencias abiertas (discursos y transcripciones de comisiones del Sejm, paginas de discusion de Wikipedia, avisos de TED, Nonsa, decisiones de UZP y UOKiK, entre otras). Emplea normalizacion NFKC y pre-tokenizacion Metaspace con el marcador de frontera de palabra, y reserva el token de vocabulario desconocido para entradas fuera de vocabulario.

Su relevancia radica en que es la variante de 128.000 entradas de una linea centrada en calidad morfologica, y segun los datos del autor alcanza un recall de 0,828 y una precision de 0,721 en MorphScore Polish, practicamente al mismo nivel que el tokenizador nativo de allegro/plt5-base (0,862 y 0,723). La contrapartida explicita es la compresion: su fertilidad en Wikipedia polaca retenida es 1,6456 frente a 1,4354 de HIP-polish-superbpe-128k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (estilo SentencePiece), normalizacion NFKC y pre-tokenizacion Metaspace |
| Parametros totales | No aplica (no es un modelo neuronal); vocabulario de 128.000 piezas |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json (libreria `tokenizers` de Hugging Face); no se indica presencia de modelo SentencePiece `.model` |
| Token de OOV | `<unk>` |
| Datos de entrenamiento | 350 millones de caracteres, 11 fuentes polacas abiertas |
| Descargas / likes | 0 / 0 en el momento de la consulta |
| Fecha de creacion | 2027-01-01 |

## Arquitectura y entrenamiento

El componente es un modelo de lenguaje Unigram entrenado al estilo de SentencePiece: se parte de un vocabulario candidato amplio y se poda iterativamente para maximizar la verosimilitud del corpus bajo un modelo de probabilidad unaria sobre piezas. La normalizacion es NFKC y la pre-tokenizacion usa Metaspace, de modo que los espacios se representan con el caracter `▁` que marca el inicio de palabra. El corpus de entrenamiento son 350 millones de caracteres extraidos de 11 fuentes polacas con licencias abiertas, que incluyen discursos y transcripciones de comisiones del Sejm, paginas de discusion de Wikipedia, avisos de TED, Nonsa y resoluciones de UZP y UOKiK.

La innovacion tecnica que se persigue en esta linea no es la compresion sino la alineacion morfologica: frente a la linea SuperBPE del mismo autor, la familia Unigram obtiene mucha mejor correspondencia con la segmentacion morfologica real del polaco. Segun el autor, esta variante de 128k supera en recall y precision de MorphScore a la linea Unigram 128k anterior (HIP-BEAT y HIP-tokenizer-128k). Se declara ademas una advertencia de normalizacion: NFKC no es estrictamente sin perdida para caracteres de compatibilidad, el mismo compromiso que asumen los tokenizadores de SentencePiece y klue.

## Capacidades

- Tokenizacion y detokenizacion de texto polaco mediante `tokenizers` de Hugging Face.
- Vocabulario de 128.000 piezas; no disponible el detalle de piezas especiales mas alla del token `<unk>`.
- Alineacion morfologica fuerte en un idioma de morfologia flexiva: recall 0,828 y precision 0,721 en MorphScore Polish v2 (`freq_scale=True`, `exclude_single_tok=False`, n=10.916, datos de UD Polish-PDB).
- Compresion sobre Wikipedia polaca retenida: 1,6456 tokens por palabra, 4,49 caracteres por token y 4,74 bytes por token.
- No es un modelo de generacion: no hace razonamiento, codigo, matematicas ni vision, ni soporta tool calling ni agentes.
- No se declaran capacidades multilingues: la unica lengua indicada es el polaco.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Preprocesado de corpus polacos para entrenamiento de modelos: usar el tokenizador para convertir grandes volumentes de texto del Sejm, Wikipedia o decisiones administrativas a secuencias de identificadores consistentes antes de entrenar o ajustar un modelo de lenguaje en polaco.
- Investigacion en morfologia computacional: emplear la segmentacion en piezas para analizar afijos y terminaciones de flexion; el recall de 0,828 en MorphScore Polish lo hace util como tokenizador de referencia en estudios comparativos en polaco.
- Sistemas de recuperacion de informacion y busqueda en polaco: tokenizar consultas y documentos con un vocabulario de 128.000 piezas reduce el problema de OOV en terminologia juridica y administrativa propia de las fuentes UZP y UOKiK.
- Clasificacion y etiquetado de texto polaco: servir de capa de tokenizacion en pipelines de modelos encoder, donde la coherencia morfologica ayuda a que variantes flexionadas de una misma palabra compartan representacion.
- Evaluacion comparativa de tokenizadores: integrarlo como linea base frente a o200k, Qwen3, allegro/plt5-base y herbert en experimentos de fertilidad y alineacion morfologica sobre corpus polacos propios.
- Investigacion sobre sesgos de normalizacion: estudiar el impacto de NFKC sobre caracteres de compatibilidad en corpus polacos, sabiendo de antemano la limitacion declarada por el autor.

## Benchmarks y rendimiento

Fertilidad en Wikipedia polaca retenida (`eval_pl_wiki.txt`: 8.018.068 caracteres, 1.085.412 palabras de `wikimedia/wikipedia` 20231101.pl). Menos fertilidad es mejor.

| Tokenizador | Vocabulario | Fertilidad | Caracteres/token | Bytes/token |
|---|---:|---:|---:|---:|
| HIP-tokenizer (Unigram 256k) | 262.105 | 1,2622 | 5,85 | 6,19 |
| HIP-BEAT-256k (Unigram 256k) | 262.144 | 1,2760 | 5,79 | 6,12 |
| HIP-polish-superbpe-256k | 262.105 | 1,2891 | 5,73 | 6,06 |
| HIP-BEAT (Unigram 128k) | 131.072 | 1,3690 | 5,40 | 5,70 |
| HIP-tokenizer-128k (Unigram 128k) | 131.033 | 1,4010 | 5,27 | 5,57 |
| HIP-polish-superbpe-128k | 131.033 | 1,4354 | 5,15 | 5,44 |
| HIP-polish-unigram-128k | 128.000 | 1,6456 | 4,49 | 4,74 |
| allegro/plt5-base (SentencePiece 50k) | 50.000 | 1,6451 | 4,49 | 4,75 |
| HIP-polish-superbpe-64k | 63.982 | 1,6204 | 4,56 | 4,82 |
| HIP-polish-unigram-64k | 64.000 | 1,7865 | 4,14 | 4,37 |
| HIP-polish-superbpe-32k | 32.750 | 1,8410 | 4,01 | 4,24 |
| HIP-polish-unigram-32k | 32.000 | 2,0064 | 3,68 | 3,89 |
| o200k (GPT-4o) | 200.019 | 2,4190 | 3,05 | 3,23 |

MorphScore Polish v2 (`freq_scale=True`, `exclude_single_tok=False`, n=10.916, datos de `catherinearnett/morphscore`, UD Polish-PDB):

| Tokenizador | Recall | Precision | Media de tokens/caracter |
|---|---:|---:|---:|
| allegro/plt5-base | 0,862 | 0,723 | 0,246 |
| HIP-polish-unigram-128k | 0,828 | 0,721 | 0,227 |
| HIP-polish-unigram-64k | 0,803 | 0,677 | 0,260 |
| HIP-polish-unigram-32k | 0,763 | 0,594 | 0,311 |
| allegro/herbert-base-cased | 0,703 | 0,693 | 0,226 |
| Qwen3 (151k) | 0,360 | 0,146 | 0,415 |
| HIP-polish-superbpe-256k | 0,353 | 0,264 | 0,287 |
| HIP-polish-superbpe-128k | 0,310 | 0,195 | 0,314 |
| o200k (GPT-4o) | 0,300 | 0,136 | 0,384 |
| HIP-polish-superbpe-32k | 0,275 | 0,120 | 0,377 |
| HIP-tokenizer-256k | 0,274 | 0,231 | 0,276 |
| HIP-polish-superbpe-64k | 0,263 | 0,137 | 0,346 |
| HIP-BEAT-256k | 0,255 | 0,221 | 0,280 |
| HIP-polish-morphbpe-32k | 0,253 | 0,136 | 0,345 |
| HIP-BEAT-128k | 0,190 | 0,150 | 0,297 |
| HIP-tokenizer-128k | 0,186 | 0,145 | 0,302 |
| BPE vanilla 32k control (mismo corpus) | 0,158 | 0,118 | 0,340 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- No es un modelo de lenguaje, por lo que no requiere VRAM mas alla de la memoria del propio objeto tokenizador, que ocupa del orden de unos pocos megabytes a decenas de megabytes en RAM segun el fichero `tokenizer.json`.
- No requiere GPU: funciona en CPU en una maquina personal.
- Despliegue mediante la libreria `tokenizers` de Hugging Face, tal como muestra la model card. No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un tokenizador aislado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Fertilidad (wiki pl) | MorphScore recall / precision | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| HIP-polish-unigram-128k | 128.000 | 1,6456 | 0,828 / 0,721 | Apache 2.0 | Hugging Face (PiotrSty) |
| HIP-polish-superbpe-128k | 131.033 | 1,4354 | 0,310 / 0,195 | No indicada en esta ficha | Hugging Face (PiotrSty) |
| HIP-tokenizer-128k | 131.033 | 1,4010 | 0,186 / 0,145 | No indicada en esta ficha | Hugging Face (PiotrSty) |
| o200k (GPT-4o) | 200.019 | 2,4190 | 0,300 / 0,136 | Propietaria | No abierto |
| allegro/plt5-base | 50.000 | 1,6451 | 0,862 / 0,723 | No indicada en esta ficha | Hugging Face (allegro) |
| allegro/herbert-base-cased | No disponible | No disponible | 0,703 / 0,693 | No indicada en esta ficha | Hugging Face (allegro) |
| BPE vanilla 32k (mismo corpus) | 32.000 | No disponible | 0,158 / 0,118 | No disponible | Control del autor |

En resumen: frente a los tokenizadores genericos multilingues, la ventaja es clara en alineacion morfologica polaca; frente a los SuperBPE del mismo autor, la desventaja es de unos 15 % de peor fertilidad (1,6456 frente a 1,4354 a 128k); frente a `allegro/plt5-base`, el rendimiento morfologico es estadisticamente similar con una media de tokens por caracter ligeramente menor.

## Limitaciones y advertencias

- Compresion debil: a 128.000 piezas, la fertilidad (1,6456) es aproximadamente un 15 % peor que la de HIP-polish-superbpe-128k (1,4354); el autor lo reconoce de forma explicita como el punto debil de la linea.
- Normalizacion NFKC no estrictamente sin perdida para caracteres de compatibilidad, con el mismo compromiso que SentencePiece y los tokenizadores klue.
- Solo cubre polaco; no se documentan capacidades multilingues.
- Presencia de token `<unk>` para entradas fuera de vocabulario: conviene monitorizar los OOV en dominios muy alejados de las 11 fuentes de entrenamiento (por ejemplo, jerga tecnica o textos medievales).
- Licencia del tokenizador Apache 2.0, pero los datos de entrenamiento conservan sus propias licencias abiertas y se atribuyen en el fichero `NOTICE`; el autor aclara que el tokenizador contiene estadisticas aprendidas (pesos unigram), no texto fuente reproducido. Es necesario revisar el `LICENSE` y el `NOTICE` del repositorio antes de un uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de adopcion ni de validacion independiente.
- No se ofrecen pruebas de compatibilidad con formatos alternativos (por ejemplo, un fichero `.model` de SentencePiece); la model card solo documenta el uso con `tokenizer.json` y la libreria `tokenizers`.
- No hay datos de benchmarks de modelos de lenguaje ni evaluaciones aguas abajo (downstream) publicadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-polish-unigram-128k
- Fabryka AI (proyecto Slayer y benchmarks abiertos de tokenizadores): https://fabryka.ai/
- Dataset de evaluacion MorphScore: referencia `catherinearnett/morphscore` en Hugging Face
- Corpus de evaluacion: `wikimedia/wikipedia` (version 20231101.pl) en Hugging Face
- Repositorio de referencia del tokenizador polaco comparable: allegro/plt5-base y allegro/herbert-base-cased en Hugging Face
- Ficheros del repositorio: `tokenizer.json`, `LICENSE`, `NOTICE`

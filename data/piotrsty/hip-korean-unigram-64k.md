# PiotrSty/HIP-korean-unigram-64k

## Resumen

HIP-korean-unigram-64k es un tokenizador de tipo Unigram (estilo SentencePiece) para coreano, desarrollado por PiotrSty (Piotr Styla) dentro de la familia HIP de tokenizadores coreanos. No es un modelo de lenguaje: es un componente de preprocesamiento con vocabulario de 64.000 tokens que se distribuye en formato `tokenizer.json` y se carga con la libreria `tokenizers` de Hugging Face. Es la variante grande de la linea Unigram de la familia, el doble que HIP-korean-unigram-32k.

El tokenizador emplea normalizacion NFKC, que preserva las silabas Hangul intactas, y pre-tokenizacion Metaspace con el prefijo `▁` para marcar fronteras de palabra. Incluye el token `<unk>` para entradas fuera de vocabulario y fue entrenado sobre texto coreano con licencias abiertas. Su relevancia practica esta en la eficiencia de tokenizacion: segun las mediciones del autor sobre texto coreano reservado, 64k reduce un 12,4% los tokens por silaba Hangul frente a la variante Unigram de 32k en ko-wiki y un 14,5% en c4-ko.

Frente a alternativas ampliamente usadas como el tokenizador de klue/roberta-large, el de kanana-2-30b-a3b-base o el `o200k` de GPT-4o, HIP-korean-unigram-64k obtiene el mejor ratio de compresion en el conjunto ko-wiki de los comparados (0,8710 tokens por silaba). Su punto debil es el alineamiento morfologico: en MorphScore Korean queda por detras de la linea BPE del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (estilo SentencePiece), normalizacion NFKC y pre-tokenizacion Metaspace (`▁`) |
| Parametros totales | No aplica (tokenizador); vocabulario de 64.000 tokens |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers` de Hugging Face); no se indica distribucion en otros formatos como SentencePiece `.model` o GGUF |

## Arquitectura y entrenamiento

Se trata de un modelo de lenguaje Unigram, la misma receta que emplean klue y kanana segun la model card, entrenado con SentencePiece sobre texto coreano de licencias abiertas. El pipeline de normalizacion es NFKC y mantiene las silabas Hangul sin descomponer; la pre-tokenizacion usa Metaspace con el simbolo `▁` como marca de inicio de palabra. El vocabulario es de 64.000 entradas e incluye `<unk>` para tokens fuera de vocabulario.

No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del corpus ni si hubo procesos de ajuste tipo RLHF o DPO, algo que en un tokenizador no aplica. El autor indica que la duplicacion del vocabulario respecto a la variante de 32k mejora tanto la compresion como el alineamiento morfologico.

## Capacidades

- Tokenizacion y detokenizacion de texto coreano (Hangul y caracteres latinos presentes en el corpus), con normalizacion NFKC.
- Compresion de texto coreano medida en tokens por silaba Hangul sobre conjuntos reservados (ko-wiki y c4-ko).
- Segmentacion morfologicamente alineada medible con MorphScore v2 (recall, precision y tokens por caracter).
- Manejo de entradas fuera de vocabulario mediante el token `<unk>`.
- Uso como tokenizador base para modelos de lenguaje entrenados desde cero en coreano o para ajustar vocabularios de modelos ya existentes.
- Carga mediante la libreria `tokenizers` de Hugging Face con una linea de codigo (`Tokenizer.from_file`).
- No incluye capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, por ser un tokenizador y no un modelo de lenguaje.

## Casos de uso

- Entrenamiento de modelos de lenguaje coreanos desde cero: al ofrecer 0,8710 tokens por silaba en ko-wiki, reduce el numero de secuencias necesarias para cubrir el mismo volumen de texto frente a tokenizadores de 32k o al `o200k` de GPT-4o.
- Reduccion de coste de preentrenamiento y fine-tuning en coreano: cada token economizado en la tokenizacion se traduce directamente en longitud de secuencia y, por tanto, en FLOPs de entrenamiento.
- Adaptacion de vocabulario de modelos grandes: util como tokenizador objetivo al sustituir el vocabulario de un modelo existente por uno especializado en coreano, manteniendo un tamano manejable de 64k.
- Benchmarking de tokenizadores: junto con las variantes BPE y morphbpe de la misma familia, sirve para comparar recetas de tokenizacion sobre textos coreanos propios.
- Sistemas de busqueda y analisis de texto coreano: la segmentacion en silabas y la normalizacion NFKC facilitan la construccion de indices y la comparacion de documentos.
- Preprocesamiento en pipelines de clasificacion y etiquetado coreano: el menor numero de tokens por caracter reduce la longitud de las secuencias de entrada en modelos de encoder.
- Investigacion linguistica computacional: el tokenizador es un punto de partida para estudiar el impacto de la tokenizacion en tareas morfologicas del coreano, dado que el autor reporta resultados comparables en MorphScore v2.

## Benchmarks y rendimiento

Tokens por silaba Hangul (menor es mejor), medidos sobre texto coreano reservado: `eval_ko_wiki.txt` (646.855 caracteres, 333.637 silabas) y los primeros 2 millones de caracteres de `eval_ko_c4.txt` (911.831 silabas), con metodo identico para todos los tokenizadores.

| Tokenizador | Vocab | ko-wiki | c4-ko |
|---|---:|---:|---:|
| HIP-korean-128k (BPE) | 128.000 | 0,6012 | 0,6998 |
| HIP-korean-32k (BPE) | 32.000 | 0,7442 | 0,8808 |
| HIP-korean-unigram-64k | 64.000 | 0,8710 | 0,8787 |
| klue/roberta-large | 32.000 | 0,8859 | 1,1062 |
| kakaocorp/kanana-2-30b-a3b-base | 131.072 | 0,9499 | 0,9906 |
| HIP-korean-morphbpe-32k | 32.000 | 0,9778 | 1,0261 |
| HIP-korean-unigram-32k | 32.000 | 0,9944 | 1,0271 |
| o200k (GPT-4o) | 200.019 | 1,2268 | 1,2063 |

MorphScore Korean v2 (alineamiento morfologico, n=317, `freq_scale=True`, `exclude_single_tok=False`, datos de `catherinearnett/morphscore` con UD Korean-Kaist):

| Tokenizador | Recall | Precision | Tokens por caracter |
|---|---:|---:|---:|
| klue/roberta-large | 0,985 | 0,452 | 0,828 |
| HIP bpe-64k | 0,982 | 0,721 | 0,648 |
| HIP bpe-128k | 0,982 | 0,742 | 0,620 |
| o200k (GPT-4o) | 0,979 | 0,645 | 0,822 |
| Qwen3 (151k) | 0,975 | 0,636 | 0,816 |
| HIP bpe-32k | 0,974 | 0,683 | 0,691 |
| HIP morphbpe-32k | 0,953 | 0,760 | 0,642 |
| Control vanilla BPE 32k (mismo corpus) | 0,950 | 0,754 | 0,665 |
| HIP unigram-64k | 0,795 | 0,776 | 0,613 |
| HIP unigram-32k (quality) | 0,726 | 0,700 | 0,674 |

Segun el autor, la variante de 64k mejora un 12,4% la compresion en ko-wiki y un 14,5% en c4-ko respecto a la Unigram de 32k, supera a klue/roberta-large en ko-wiki (0,8710 frente a 0,8859), y eleva el recall de MorphScore de 0,726 a 0,795 y la precision de 0,700 a 0,776, con un descenso de tokens por caracter de 0,674 a 0,613. El autor advierte de que, en coreano, el BPE byte-level sigue muy por delante en MorphScore (0,97-0,98) y que la linea Unigram prioriza calidad y compresion, no el alineamiento.

## Requisitos de hardware

- Al ser un tokenizador de 64.000 entradas, el consumo de memoria es minimo: el archivo `tokenizer.json` ocupa unos pocos MB y puede cargarse en CPU.
- No requiere GPU. Funciona en cualquier maquina, incluidos entornos de portatil y contenedores sin acelerador.
- El cuello de botella en produccion no es el tokenizador en si, sino la libreria `tokenizers` de Hugging Face, que esta escrita en Rust y ofrece un rendimiento alto en CPU.
- Despliegue: se integra en cualquier stack que use `tokenizers`, `transformers`, vLLM, TGI o llama.cpp, siempre que el modelo acompanante acepte el vocabulario y la configuracion del tokenizador.
- No se publican datos de latencia o throughput en la informacion disponible; con 64.000 entradas, la latencia por documento depende del hardware y de la longitud del texto, no del tokenizador.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocab | ko-wiki (tokens/silaba) | MorphScore recall | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| HIP-korean-unigram-64k | Unigram | 64.000 | 0,8710 | 0,795 | Apache 2.0 | Hugging Face |
| HIP-korean-unigram-32k | Unigram | 32.000 | 0,9944 | 0,726 | No indicada en la informacion | Misma familia HIP |
| HIP-korean-32k (BPE) | BPE | 32.000 | 0,7442 | 0,974 | No indicada en la informacion | Misma familia HIP |
| HIP-korean-morphbpe-32k | MorphBPE | 32.000 | 0,9778 | 0,953 | No indicada en la informacion | Misma familia HIP |
| klue/roberta-large | BPE | 32.000 | 0,8859 | 0,985 | No indicada en la informacion | Hugging Face |
| kakaocorp/kanana-2-30b-a3b-base | (no detallado) | 131.072 | 0,9499 | No disponible | No indicada en la informacion | Hugging Face |
| o200k (GPT-4o) | BPE | 200.019 | 1,2268 | 0,979 | No aplica (propietario) | Propietario |

En la comparativa de compresion, HIP-korean-unigram-64k queda por detras de las variantes BPE de la misma familia (HIP-korean-32k y HIP-korean-128k) en ko-wiki, pero por delante de klue/roberta-large, kanana-2-30b-a3b-base y o200k en el conjunto ko-wiki, y empatado con HIP-korean-32k (BPE) en c4-ko (0,8787 frente a 0,8808). En MorphScore, la variante Unigram queda por detras de todas las alternativas BPE listadas en recall, aunque su precision (0,776) es la mas alta de la tabla en MorphScore, superando la de HIP morphbpe-32k (0,760).

## Limitaciones y advertencias

- Alineamiento morfologico inferior a las alternativas BPE: recall de 0,795 frente a 0,95-0,985 en las lineas BPE de la misma familia y en klue/roberta-large. Si la tarea depende de segmentacion morfologica fina, el autor recomienda las variantes BPE o morphBPE.
- Solo coreano: la model card declara `language: ko`. El comportamiento con texto en otros idiomas, especialmente con alfabetos no latinos, no esta documentado y previsiblemente empeora la compresion.
- Normalizacion NFKC: aunque preserva silabas Hangul, la normalizacion puede alterar caracteres equivalentes (por ejemplo, compatibilidad o formas precompuestas), lo que puede producir diferencias en sistemas que comparan cadenas literalmente.
- Cobertura fuera de vocabulario: el token `<unk>` absorbe entradas desconocidas; en dominios muy especializados (jerga, nombres propios, tecnicismos) el porcentaje de `<unk>` no esta cuantificado en la informacion disponible.
- Uso en produccion: al no ser un modelo de lenguaje, no genera ni razona. Solo es valido como componente de tokenizacion, y debe emparejarse con un modelo que comparta exactamente su vocabulario o con un proceso de adaptacion de embeddings.
- Licencia: Apache 2.0 para el tokenizador; los datos de entrenamiento conservan sus propias licencias, atribuidas en el archivo `NOTICE`. El autor senala que el tokenizador contiene estadisticas de aprendizaje (pesos Unigram) y no texto fuente reproducido.
- Reproducibilidad del benchmark: las cifras de compresion y MorphScore las publica el autor; no se indica una evaluacion independiente ni disponibilidad de scripts reproducibles en la informacion proporcionada.
- Popularidad baja: 0 descargas y 0 likes en el momento de la consulta; el proyecto es reciente (creado el 2027-01-01) y no tiene validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-korean-unigram-64k
- Fabryka AI (agradecimiento del autor): https://fabryka.ai/
- Dataset de MorphScore: https://huggingface.co/datasets/catherinearnett/morphscore
- Kernel o modelo de referencia klue/roberta-large (mencionado en la model card): https://huggingface.co/klue/roberta-large
- Modelo de referencia kakaocorp/kanana-2-30b-a3b-base (mencionado en la model card): https://huggingface.co/kakaocorp/kanana-2-30b-a3b-base

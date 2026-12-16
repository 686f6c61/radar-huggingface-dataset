# pakutoma/jasmine-conversion-model

## Resumen

Jasmine Conversion es un sistema de reranking estadístico para la conversión kana-kanji (KKC) de teclados de entrada japoneses (IME). Lo desarrolla pakutoma y se distribuye como el conjunto de tablas estadísticas y modelos LightGBM que utilizan sus IME Jasmine (Android) y JasmineMozc (Windows) para desambiguar las candidatas generadas por el lattice de Mozc.

El sistema no ejecuta ningún LLM neuronal en tiempo de inferencia: combina cuatro tablas estadísticas de alta densidad comprimidas (N-gramas de palabras, N-gramas de caracteres, N-gramas de palabras de contenido y un Word2Vec simétrico de un solo vector) con un modelo LightGBM entrenado con LambdaRank que reordena las candidatas del lattice de izquierda a derecha. Se construyó sobre el corpus japonés de FineWeb-2 y se ofrece en tres bandas de tamaño (1 GB, 5 GB y 10 GB), con 149 características de entrada en el modelo GBDT.

Su relevancia práctica radica en que alcanza una precisión comparable o superior a la de modelos neuronales de conversión de kana (zenz) con un consumo de recursos mucho menor, lo que permite integrarlo en dispositivos móviles y escritorios sin GPU. El repositorio de Hugging Face ocupa 16,6 GB e incluye además un diccionario extendido calibrado con costes sobre FineWeb-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema estadístico híbrido: tablas de N-gramas con compresión Elias-Fano y Canonical Huffman + GBDT LightGBM (LambdaRank) como reranker; incluye Word2Vec simétrico de 256 dimensiones |
| Parametros totales | No aplica en el sentido de un transformer; el modelo LightGBM tiene 149 características de entrada. Tamaño de artefactos: 0,992 GB (variante 1GB), 4,999 GB (5GB) y 9,968 GB (10GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el reranking opera sobre candidatas del lattice de Mozc, no sobre una ventana de contexto de tokens) |
| Tipos de cuantizacion | No aplica cuantización de pesos neuronales. Word2Vec en `256d svdp5_nf4` (variante 1GB) y `256d int8` (variantes 5GB y 10GB); contadores N-grama con `count_mode=log8` y LUT independiente por etapa |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tablas binarias propietarias (`vocab.fc`, `*.off.ef`, `*.child.ef`, `*.base.ef`, `*.id.pef`, `*.cnt`, `vec_in.nf4`, `vec_in.scale`, `vec_sym.weight`) + `model.txt` de LightGBM + `SHA256SUMS.txt` |

Detalle de variantes:

| Directorio | Tamaño total | N-gramas válidos | Word2Vec | Características `model.txt` |
|---|---:|---:|---|---:|
| `1GB/` | 0,992 GB (0,924 GiB) | 378 millones | `256d svdp5_nf4`, 900.000 palabras más frecuentes, 118,8 MB | 149 |
| `5GB/` | 4,999 GB (4,655 GiB) | 2.077 millones | `256d int8`, vocabulario completo de 1.441.386 palabras, 374,8 MB | 149 |
| `10GB/` | 9,968 GB (9,283 GiB) | 4.508 millones | `256d int8`, vocabulario completo de 1.441.386 palabras, 374,8 MB | 149 |

Diccionario extendido incluido en `dict/`:

| Fichero | Tamaño | Entradas | Notas |
|---|---:|---:|---|
| `dict/dictionary_jasmine_sudachi.txt` | 38,16 MB | 692.962 | Derivado de SudachiDict, deduplicado frente al diccionario estándar de Mozc |
| `dict/dictionary_jasmine_neologd.txt` | 17,26 MB | 277.549 | Derivado de la semilla upstream de mecab-ipadic-neologd |

## Arquitectura y entrenamiento

El sistema se compone de dos capas. La primera son cuatro tablas estadísticas de alta densidad construidas a partir del corpus japonés de FineWeb-2: N-gramas de palabras, N-gramas de caracteres, N-gramas de palabras de contenido y un Word2Vec simétrico de 256 dimensiones. La compresión emplea Front-Coding por bloques con permutación de 21 bits para el vocabulario y las estadísticas unigramas (`vocab.fc`), codificación Elias-Fano para las columnas de punteros (`*.off.ef`, `*.child.ef`, `*.base.ef`), Partitioned Elias-Fano por etapa (`*.id.pef`) con renumeración de identificadores de contexto y Huffman Canónico separado para los contadores (`*.cnt`, con `count_mode=log8` y LUT independiente por etapa). El Word2Vec se almacena en forma simétrica de un solo vector (`w2v_which=sym`), de modo que `vec_out = vec_in ⊙ vec_sym.sign` se reconstruye en tiempo de ejecución; la variante 1GB usa cuantización NF4 con SVD de 5 componentes para las 900.000 palabras más frecuentes, mientras que 5GB y 10GB usan `int8` sobre el vocabulario completo de 1.441.386 palabras.

La segunda capa es un modelo LightGBM entrenado con LambdaRank que reordena secuencialmente, de izquierda a derecha, las candidatas del lattice de Mozc. El modelo consume 149 características por candidata (procedentes de las tablas N-grama, del Word2Vec y de la información del lattice) y produce una puntuación de reordenación. No hay RLHF ni DPO: el ajuste es de ranking supervisado sobre datos del corpus. La asignación de lecturas (yomi) al corpus de entrenamiento se realizó con `pakutoma/jasmine-yomi-4b` (basado en `Qwen/Qwen3.5-4B`). El diccionario extendido de `dict/` se calibró en costes con el mismo corpus japonés de FineWeb-2 sobre SudachiDict y mecab-ipadic-neologd, en formato TSV de 5 columnas de Mozc (`yomi`, `lid`, `rid`, `cost`, `surface`).

## Capacidades

- Conversión kana-kanji (KKC) para IME japonés: reordena las candidatas del lattice de Mozc de izquierda a derecha.
- Reranking estadístico con N-gramas de palabras, caracteres y palabras de contenido, más similitud distribuida del Word2Vec simétrico.
- Modelo GBDT (LightGBM, LambdaRank) con 149 características de entrada.
- Funciona sin inferencia de LLM neuronal ni GPU: solo tablas estadísticas y GBDT.
- Tres perfiles de recursos (1 GB, 5 GB, 10 GB) para ajustar precisión y huella de disco.
- Diccionario extendido (SudachiDict y neologd) calibrado en costes para Mozc.
- Integración con los IME Jasmine (Android) y JasmineMozc (Windows).
- No dispone de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Teclado japonés en Android (Jasmine): el modelo se despliega en el dispositivo y sustituye o complementa el reranker estándar de Mozc; la variante 1GB (0,992 GB) es la más adecuada para móviles con almacenamiento limitado, y la 5GB para dispositivos de gama alta.
- Teclado japonés en Windows (JasmineMozc): se integra como reranker del lattice de Mozc en el escritorio; la variante 5GB o 10GB ofrece la mayor precisión (88,50 % Acc@1 en AJIMEE-Bench con 5GB y 10GB) sin requerir GPU.
- Reducción de errores en conversión de nombres propios y neologismos: el diccionario extendido de `dict/` (692.962 entradas de SudachiDict y 277.549 de neologd) más los N-gramas de palabras de contenido mejoran la desambiguación de términos fuera del diccionario estándar de Mozc.
- Sistemas embebidos y dispositivos sin GPU: al no requerir inferencia neuronal, el sistema puede ejecutarse en CPU y en hardware con poca memoria, a diferencia de los modelos zenz que necesitan cuantización Q5_K_M y un runtime de inferencia.
- Evaluación y reproducción de benchmarks de KKC: el sistema se puede evaluar con AJIMEE-Bench y Anthy `corpus.1` siguiendo las condiciones publicadas en el repositorio `pakutoma/jasmine-conversion`, útil para comparar rerankers estadísticos frente a neuronales.
- Investigación en compresión de tablas N-grama: las técnicas de codificación Elias-Fano, Partitioned Elias-Fano y Huffman Canónico con LUT por etapa pueden reutilizarse en otros sistemas de lenguaje estadístico de bajo consumo.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sin normalización y con CER micro en dos benchmarks externos:

| Modelo (tamaño) | AJIMEE-Bench (200) Acc@1 / CER | Anthy corpus.1 (1.745) Acc@1 / CER |
|---|---:|---:|
| Mozc sin reranker + diccionario extendido | 55,00 % / 4,99 % | 63,67 % / 5,69 % |
| `zenz-v3.2-small` (Q5_K_M, 70,4 MB) | 85,00 % / 1,77 % | 69,74 % / 4,52 % |
| `zenz-v2.5-medium` (Q5_K_M, 219,4 MB) | 87,00 % / 4,47 % | 69,80 % / 4,58 % |
| Jasmine `1GB` (0,992 GB) | 84,50 % / 1,60 % | 70,43 % / 4,35 % |
| Jasmine `5GB` (4,999 GB) | 88,50 % / 1,23 % | 71,06 % / 4,23 % |
| Jasmine `10GB` (9,968 GB) | 88,50 % / 1,18 % | 70,43 % / 4,33 % |

## Requisitos de hardware

- Almacenamiento en disco: 0,992 GB (variante 1GB), 4,999 GB (5GB) o 9,968 GB (10GB), más el diccionario extendido (38,16 MB + 17,26 MB) y los ficheros estándar de Mozc.
- VRAM: no requiere GPU; la inferencia es de CPU con tablas en memoria o mapeadas desde disco.
- RAM estimada: no disponible de forma explícita; depende de si las tablas se cargan completas o se mapean, y del tamaño de la variante seleccionada.
- GPU recomendadas: no aplica; no se usa aceleración por GPU.
- Cabe en hardware consumer y móvil: la variante 1GB está pensada para Android (Jasmine); la 5GB y 10GB para escritorio (JasmineMozc) o dispositivos con almacenamiento suficiente.
- Opciones de despliegue: IME Jasmine (Android, MIT) y JasmineMozc (Windows, BSD 3-Clause), ambos enlazados desde el repositorio `pakutoma/jasmine-conversion`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo neuronal.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | AJIMEE-Bench Acc@1 / CER | Anthy corpus.1 Acc@1 / CER | Licencia |
|---|---|---:|---:|---:|---|
| Jasmine Conversion 5GB | Reranker estadístico (N-gramas + LightGBM) | 4,999 GB | 88,50 % / 1,23 % | 71,06 % / 4,23 % | Apache 2.0 |
| Jasmine Conversion 1GB | Reranker estadístico (N-gramas + LightGBM) | 0,992 GB | 84,50 % / 1,60 % | 70,43 % / 4,35 % | Apache 2.0 |
| `zenz-v3.2-small` | LLM neuronal cuantizado Q5_K_M | 70,4 MB | 85,00 % / 1,77 % | 69,74 % / 4,52 % | No disponible en la información proporcionada |
| `zenz-v2.5-medium` | LLM neuronal cuantizado Q5_K_M | 219,4 MB | 87,00 % / 4,47 % | 69,80 % / 4,58 % | No disponible en la información proporcionada |

Comparación cualitativa: Jasmine Conversion 5GB supera en Acc@1 y CER a los dos modelos zenz en ambos benchmarks, a cambio de un tamaño en disco mucho mayor (4,999 GB frente a 70,4 MB y 219,4 MB) y de no requerir runtime de inferencia neuronal. La variante 1GB queda por debajo de `zenz-v2.5-medium` en AJIMEE-Bench Acc@1 (84,50 % frente a 87,00 %) pero con mejor CER (1,60 % frente a 4,47 %) y supera a `zenz-v3.2-small` en CER (1,60 % frente a 1,77 %).

## Limitaciones y advertencias

- Solo funciona en japonés (`ja`); no es un modelo multilingüe.
- Está diseñado específicamente como reranker del lattice de Mozc; no es un generador de texto ni un LLM, y no puede usarse para tareas generales de NLP.
- No requiere GPU, pero el tamaño en disco de las variantes 5GB y 10GB (4,999 GB y 9,968 GB) es elevado para dispositivos con almacenamiento limitado; la variante 1GB sacrifica precisión (84,50 % frente a 88,50 % en AJIMEE-Bench Acc@1).
- Los benchmarks publicados son de dos conjuntos concretos (AJIMEE-Bench y Anthy `corpus.1`); el rendimiento en dominios o estilos de texto no cubiertos por FineWeb-2 japonés puede diferir.
- El diccionario extendido no incluye el diccionario estándar de Mozc (`dictionary00..09.txt`) ni la matriz de conexión (`connection_single_column.txt`, `id.def`); es obligatorio usar la versión de `google/mozc` en el commit `183f4c761ca8b20e791ba32e1a73a67361480b7b` para que los costes calibrados sean coherentes.
- La licencia del repositorio es Apache 2.0, pero los datos de origen (FineWeb-2 con ODC-By 1.0 y Common Crawl Terms of Use, SudachiDict, UniDic, mecab-ipadic-neologd, Mozc) imponen obligaciones de atribución y avisos recogidos en `NOTICE`; conviene revisarlo antes de un uso comercial.
- El modelo de asignación de lecturas utilizado para construir el corpus de entrenamiento (`pakutoma/jasmine-yomi-4b`, basado en `Qwen/Qwen3.5-4B`) puede introducir errores de lectura que se propaguen a las estadísticas.
- No se documentan sesgos específicos ni tasas de alucinación, al no tratarse de un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/pakutoma/jasmine-conversion-model
- Repositorio de conversión: https://github.com/pakutoma/jasmine-conversion
- IME Jasmine (Android): https://github.com/pakutoma/jasmine
- IME JasmineMozc (Windows): https://github.com/pakutoma/jasmine-mozc
- Modelo de asignación de lecturas: https://huggingface.co/pakutoma/jasmine-yomi-4b
- Corpus FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Benchmark AJIMEE-Bench: https://github.com/azooKey/AJIMEE-Bench
- Corpus Anthy `corpus.1`: https://github.com/netsphere-labs/anthy/blob/master/corpus/corpus.1.txt
- SudachiDict: https://github.com/WorksApplications/SudachiDict
- UniDic: https://unidic.ninjal.ac.jp/
- mecab-ipadic-neologd: https://github.com/neologd/mecab-ipadic-neologd
- Mozc: https://github.com/google/mozc (commit de referencia `183f4c761ca8b20e791ba32e1a73a67361480b7b`)

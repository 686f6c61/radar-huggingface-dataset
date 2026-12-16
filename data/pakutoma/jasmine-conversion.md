# pakutoma/jasmine-conversion

## Resumen

Jasmine Conversion es un conjunto de tablas estadísticas de alta densidad y modelos LightGBM (LambdaRank) para el reranking de la conversión kana-kanji (KKC) en los IME japoneses Jasmine (Android) y JasmineMozc (Windows), desarrollados por pakutoma. No es un modelo neuronal generativo: en tiempo de inferencia no ejecuta ningún LLM, sino que combina tablas de n-gramas de palabras y caracteres, n-gramas de palabras de contenido y un Word2Vec comprimido en un solo vector simétrico, junto con un GBDT de 149 características que reordena las candidaturas de la retícula de Mozc de izquierda a derecha.

El repositorio se publica en tres variantes de tamaño (1 GB, 5 GB y 10 GB), construidas a partir del subconjunto japonés de FineWeb-2, con 378 millones, 2.077 millones y 4.508 millones de n-gramas válidos respectivamente. Incluye además un diccionario extendido (SudachiDict y mecab-ipadic-neologd recalibrados con costes sobre el corpus) en formato TSV de cinco columnas compatible con Mozc.

Su relevancia radica en que iguala o supera a modelos neuronales de reranking kana-kanji mucho más pequeños en parámetros (zenz-v3.2-small, zenz-v2.5-medium) en los benchmarks públicos AJIMEE-Bench y Anthy corpus.1, sin necesidad de GPU ni de inferencia neuronal, lo que permite desplegarlo en dispositivos móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tablas estadísticas comprimidas (n-gramas de palabras, caracteres y palabras de contenido + Word2Vec simétrico) con reranker LightGBM LambdaRank |
| Parametros totales | No disponible (no es un modelo neuronal; el reranker tiene 149 características de entrada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre retículas de candidaturas de Mozc, no sobre contexto de tokens) |
| Tipos de cuantizacion | Word2Vec en `256d svdp5_nf4` (variante 1 GB) y `256d int8` (variantes 5 GB y 10 GB); tablas con Front-Coding, Elias-Fano y Canonical Huffman |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tablas binarias propietarias (`vocab.fc`, `*.off.ef`, `*.child.ef`, `*.base.ef`, `*.id.pef`, `*.cnt`), `model.txt` (LightGBM), Word2Vec comprimido y diccionarios TSV de Mozc |

## Arquitectura y entrenamiento

El sistema no emplea un transformer ni una red neuronal profunda en inferencia. Consta de cuatro tablas estadísticas construidas sobre el corpus japonés de FineWeb-2: n-gramas de palabras, n-gramas de caracteres, n-gramas de palabras de contenido y un Word2Vec de 256 dimensiones almacenado en formato simétrico de un solo vector (`w2v_which=sym`), donde el vector de salida se reconstruye en tiempo de ejecución mediante `vec_out = vec_in ⊙ vec_sym.sign`. La compresión de las tablas usa Front-Coding por bloques con permutación de 21 bits para el vocabulario y unigramas, codificación Elias-Fano para las columnas de punteros, Partitioned Elias-Fano con renumeración de identificadores de contexto para los n-gramas, y Huffman canónico separado con LUT independiente por nivel (`count_mode=log8`) para los contadores.

El reranker es un modelo LightGBM entrenado con LambdaRank que puntúa las candidaturas de la retícula de Mozc secuencialmente de izquierda a derecha, con 149 características por candidatura. Los datos de lectura (yomi) del corpus se generaron con el modelo `pakutoma/jasmine-yomi-4b` (basado en Qwen/Qwen3.5-4B, licencia Apache 2.0). Las tres variantes difieren en el número de n-gramas (378 M, 2.077 M y 4.508 M) y en la cobertura del vocabulario Word2Vec: la variante de 1 GB cubre las 900.000 palabras más frecuentes con cuantización NF4, mientras que las de 5 GB y 10 GB cubren el vocabulario completo de 1.441.386 palabras en int8. El repositorio incluye además diccionarios extendidos recalibrados: `dictionary_jasmine_sudachi.txt` (692.962 entradas, 38,16 MB) y `dictionary_jasmine_neologd.txt` (277.549 entradas, 17,26 MB).

## Capacidades

- Conversión kana-kanji (KKC) estadística para IME en japonés, con reranking de candidaturas de Mozc.
- Funciona sin inferencia neuronal: solo requiere las tablas y el modelo LightGBM.
- Tres perfiles de tamaño para equilibrar precisión y huella en disco (1 GB, 5 GB, 10 GB).
- Diccionarios extendidos (SudachiDict y mecab-ipadic-neologd) recalibrados con costes sobre FineWeb-2 en japonés.
- Integración con Jasmine (Android) y JasmineMozc (Windows) mediante scripts de despliegue incluidos.
- No dispone de generación de texto libre, razonamiento general, tool calling, capacidades de agente, visión, audio ni modo de pensamiento: su alcance es exclusivamente la conversión de lectura a superficie en japonés.

## Casos de uso

- Teclado japonés en Android (Jasmine): el modelo se despliega en el dispositivo con la variante de 1 GB (0,992 GB) y rerankea las candidaturas de la retícula de Mozc en tiempo real sin consumo de GPU, algo crítico en móviles.
- IME de escritorio en Windows (JasmineMozc): con la variante de 5 GB se obtiene la mejor relación precisión/tamaño (88,50 % Acc@1 en AJIMEE-Bench) para equipos de sobremesa con espacio en disco suficiente.
- Servidores de conversión sin acelerador: al no requerir inferencia neuronal, puede ejecutarse en CPU en entornos con restricciones de hardware o sin GPU, sirviendo conversiones kana-kanji por lotes o en línea.
- Mejora de diccionarios Mozc existentes: los ficheros `dict/dictionary_jasmine_sudachi.txt` y `dict/dictionary_jasmine_neologd.txt` pueden incorporarse a una instalación de Mozc OSS para reducir errores de segmentación en términos técnicos y neologismos.
- Evaluación comparativa de rerankers KKC: el repositorio incluye resultados reproducibles sobre AJIMEE-Bench (200 preguntas) y Anthy corpus.1 (1.745 preguntas), útil como línea base para investigar métodos estadísticos frente a neuronales.
- Aplicaciones de escritura asistida en japonés: transcripción de lecturas a kanji en formularios, subtitulado o normalización de texto donde no se requiere generación libre sino conversión determinista y de baja latencia.
- Entornos con presupuesto de memoria muy ajustado: la variante de 1 GB con Word2Vec NF4 permite integrar el reranker en dispositivos con menos de 2 GB de almacenamiento disponible para el modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sin normalización y con CER micro:

| Modelo (tamaño) | AJIMEE-Bench (200) Acc@1 / CER | Anthy corpus.1 (1.745) Acc@1 / CER |
|---|---|---|
| Mozc base + diccionario extendido | 55,00 % / 4,99 % | 63,67 % / 5,69 % |
| zenz-v3.2-small (Q5_K_M, 70,4 MB) | 85,00 % / 1,77 % | 69,74 % / 4,52 % |
| zenz-v2.5-medium (Q5_K_M, 219,4 MB) | 87,00 % / 4,47 % | 69,80 % / 4,58 % |
| Jasmine 1GB (0,992 GB) | 84,50 % / 1,60 % | 70,43 % / 4,35 % |
| Jasmine 5GB (4,999 GB) | 88,50 % / 1,23 % | 71,06 % / 4,23 % |
| Jasmine 10GB (9,968 GB) | 88,50 % / 1,18 % | 70,43 % / 4,33 % |

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es CPU pura sobre tablas mapeadas en memoria y un modelo LightGBM.
- Almacenamiento: 0,992 GB (variante 1 GB), 4,999 GB (5 GB) o 9,968 GB (10 GB), más los diccionarios extendidos (38,16 MB + 17,26 MB) si se usan.
- Memoria RAM: no disponible de forma explícita; por el tamaño de las tablas se espera que el consumo sea del orden del tamaño de la variante cargada.
- GPU recomendadas: no aplica; no hay soporte GPU documentado.
- Compatibilidad con GPU de consumo: irrelevante, ya que no usa GPU.
- Opciones de despliegue: integración directa en Jasmine (Android) y JasmineMozc (Windows) mediante `tools/jasmine_conversion_push.sh`; descarga selectiva por variante con `huggingface_hub.snapshot_download` y `allow_patterns`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | AJIMEE-Bench Acc@1 / CER | Anthy corpus.1 Acc@1 / CER |
|---|---|---|---|---|---|
| Jasmine Conversion 1GB | Tablas estadísticas + LightGBM | 0,992 GB | Apache 2.0 | 84,50 % / 1,60 % | 70,43 % / 4,35 % |
| Jasmine Conversion 5GB | Tablas estadísticas + LightGBM | 4,999 GB | Apache 2.0 | 88,50 % / 1,23 % | 71,06 % / 4,23 % |
| Jasmine Conversion 10GB | Tablas estadísticas + LightGBM | 9,968 GB | Apache 2.0 | 88,50 % / 1,18 % | 70,43 % / 4,33 % |
| zenz-v3.2-small | LLM reranker KKC | 70,4 MB (Q5_K_M) | No disponible en la información | 85,00 % / 1,77 % | 69,74 % / 4,52 % |
| zenz-v2.5-medium | LLM reranker KKC | 219,4 MB (Q5_K_M) | No disponible en la información | 87,00 % / 4,47 % | 69,80 % / 4,58 % |
| Mozc base + diccionario extendido | Diccionario + costes | No disponible | BSD 3-Clause / Apache 2.0 (según componentes) | 55,00 % / 4,99 % | 63,67 % / 5,69 % |

La comparativa muestra que Jasmine 5GB supera a zenz-v2.5-medium en Acc@1 en AJIMEE-Bench (88,50 % frente a 87,00 %) y reduce el CER a menos de la tercera parte (1,23 % frente a 4,47 %), a costa de un tamaño entre 20 y 70 veces mayor. Frente a zenz-v3.2-small, Jasmine 1GB ya mejora el CER (1,60 % frente a 1,77 %) con un tamaño 14 veces superior.

## Limitaciones y advertencias

- Ámbito restringido: solo realiza conversión kana-kanji en japonés; no genera texto ni responde preguntas.
- Dependencia de Mozc: requiere el diccionario estándar y la matriz de conexión de Mozc OSS (no incluidos en el repositorio) para funcionar.
- Tamaño elevado: las variantes de 5 GB y 10 GB son poco prácticas en dispositivos móviles; la de 1 GB es la única claramente orientada a Android.
- Sesgos del corpus: las estadísticas se derivan de FineWeb-2 (Common Crawl), por lo que pueden infrarrepresentar dominios especializados o variedades del japonés poco presentes en la web.
- Riesgo de alucinación léxica: al ser un modelo estadístico, puede preferir secuencias frecuentes en el corpus aunque no sean la lectura correcta en contextos atípicos; el CER de aproximadamente 4,2-4,3 % en Anthy corpus.1 refleja este margen de error.
- Licencias de componentes: aunque el repositorio es Apache 2.0, los datos de FineWeb-2 están bajo ODC-By 1.0 y términos de Common Crawl, y los diccionarios derivados de SudachiDict, UniDic, mecab-ipadic-neologd y Mozc arrastran obligaciones de atribución recogidas en `NOTICE`.
- Sin datos de latencia ni de consumo de memoria en producción publicados; conviene medirlos antes de integrarlo en un IME con requisitos estrictos de respuesta.
- Repositorio recién creado (noviembre de 2026) con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario aún incipientes.

## Enlaces

- Hugging Face: https://huggingface.co/pakutoma/jasmine-conversion
- Repositorio del modelo: https://github.com/pakutoma/jasmine-conversion
- Jasmine (IME Android): https://github.com/pakutoma/jasmine
- JasmineMozc (IME Windows): https://github.com/pakutoma/jasmine-mozc
- Modelo de lectura: https://huggingface.co/pakutoma/jasmine-yomi-4b
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Benchmark AJIMEE-Bench: https://github.com/azooKey/AJIMEE-Bench
- Corpus Anthy corpus.1: https://github.com/netsphere-labs/anthy/blob/master/corpus/corpus.1.txt
- SudachiDict: https://github.com/WorksApplications/SudachiDict
- UniDic: https://unidic.ninjal.ac.jp/
- mecab-ipadic-neologd: https://github.com/neologd/mecab-ipadic-neologd
- Mozc: https://github.com/google/mozc (commit de referencia: 183f4c761ca8b20e791ba32e1a73a67361480b7b)
- Licencia ODC-By 1.0: https://opendatacommons.org/licenses/by/1-0/
- Términos de Common Crawl: https://commoncrawl.org/terms-of-use

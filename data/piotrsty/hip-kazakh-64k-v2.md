# PiotrSty/HIP-kazakh-64k-v2

## Resumen

HIP-kazakh-64k-v2 es un tokenizador BPE de nivel de byte (ByteLevel BPE) especializado en kazajo (kk, alfabeto cirílico) con un vocabulario de 64.000 tokens, desarrollado por PiotrSty y publicado bajo licencia Apache-2.0. No es un modelo de lenguaje, sino un componente de tokenización: convierte texto en secuencias de identificadores y viceversa, con la propiedad de ser reversible sin pérdida sobre cualquier secuencia UTF-8 válida.

La versión v2 es la sucesora mejorada de `PiotrSty/HIP-kazakh-64k` y se entrenó sobre una mezcla equilibrada de datos abiertos en kazajo (132.730.992 caracteres, 108.563 documentos). Según las mediciones del autor, supera al mejor tokenizador previo (`kk-bpe-32k`) en ambos conjuntos de prueba en kazajo, con reducciones de tokens del 13,85 % y del 25,60 %, y frente al tokenizador `o200k_base` de OpenAI las reducciones alcanzan el 44,3 % y el 50,0 %.

Es relevante porque la fertilidad (tokens por palabra) de un tokenizador condiciona directamente el coste de entrenamiento e inferencia, la longitud efectiva de contexto disponible y la calidad de los modelos en idiomas de recursos medios como el kazajo. Un tokenizador específico con menor fertilidad permite procesar más texto dentro de la misma ventana de contexto y reduce el gasto computacional por documento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ByteLevel BPE (tokenizador, no modelo de lenguaje) |
| Parametros totales | No aplica (64.000 entradas de vocabulario: 256 simbolos de byte + 63.744 merges) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el pre-tokenizador divide en fragmentos de hasta 16.384 caracteres mediante `(?m:.{1,16384})`) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | kk (kazajo), en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (formato de la libreria `tokenizers` de Hugging Face), mas `tokenizer_config.json` |

## Arquitectura y entrenamiento

El tokenizador usa ByteLevel BPE con un alfabeto inicial completo de 256 símbolos de byte (`initial_alphabet=ByteLevel.alphabet()`), `min_frequency=2`, sin normalizador y sin tokens especiales añadidos. El pre-tokenizador es idéntico al de v1: una división `(?m:.{1,16384})` seguida de ByteLevel con `add_prefix_space=False` y `use_regex=False`. Esta configuración es determinísticamente reversible sobre bytes UTF-8 en bruto.

El entrenamiento se realizó sobre 132.730.992 caracteres (108.563 documentos) procedentes de dos fuentes: `Abzalbek89/corpus_clean` (split de entrenamiento, 9 fragmentos parquet muestreados de forma uniforme, 50.067.005 caracteres, 32.152 documentos, Apache-2.0) y `PiotrSty/kazakh-open-corpus` (split de entrenamiento, muestreo estratificado sobre 50 fuentes con las fuentes legales limitadas a 10 millones de caracteres, 82.663.987 caracteres, 76.411 documentos, licencias abiertas por registro). Los splits de test y validación no se tocaron. El ajuste de BPE tardó 850 segundos en 12 núcleos de CPU.

La propiedad de ausencia de pérdida se verificó explícitamente: 0 símbolos de byte ausentes, 0 documentos con pérdida en todos los documentos de benchmark y 8 de 8 casos límite correctos (bytes NUL y de control, alfabeto cirílico kazajo, emoji, ZWJ, banderas, U+07FF, U+40000, U+100000, espacios en blanco y saltos de línea). El SHA-256 del archivo del tokenizador es `9f288acc929cb61bf338db2d448486651e5817b0e16dd526079328350e72c62f`.

## Capacidades

- Codificación y decodificación de texto kazajo (cirílico) y de cualquier texto UTF-8 sin pérdida de información.
- Tokenización reversible a nivel de byte: cualquier secuencia de bytes, incluidos bytes de control, NUL y puntos de código fuera del BMP, se reconstruye exactamente.
- Manejo de emoji, secuencias ZWJ y banderas sin documentos con pérdida.
- Cobertura de inglés como idioma secundario, con fertilidad peor que v1 pero mejor que `kk-bpe-32k`.
- Sin tokens especiales añadidos: el usuario debe definir sus propios tokens de control (BOS, EOS, PAD) si los necesita.
- No dispone de tool calling, razonamiento, visión, audio ni modo de pensamiento: es un componente de tokenización, no un modelo generativo.

## Casos de uso

- Entrenamiento de modelos de lenguaje en kazajo: usar el tokenizador como base para modelos desde cero o para adaptar modelos multilingües existentes, reduciendo entre un 13,85 % y un 25,60 % el número de tokens respecto a `kk-bpe-32k` y, por tanto, el coste de entrenamiento y el consumo de contexto.
- Ampliación de vocabulario en modelos multilingües: sustituir o fusionar el vocabulario kazajo de un modelo existente por el de HIP-kazakh-64k-v2 para mejorar la eficiencia en kazajo sin romper la cobertura de bytes UTF-8.
- Indexación y búsqueda documental en kazajo: al reducir tokens por documento, un índice vectorial o un motor de búsqueda léxica almacena menos unidades y puede cubrir más corpus dentro de los límites de contexto de un modelo de embeddings.
- Análisis de corpus y estadísticas lingüísticas: la propiedad de reversibilidad sin pérdida permite tokenizar y reconstruir textos legales, administrativos o periodísticos en kazajo sin corrupción de caracteres, algo crítico en pipelines de datos.
- Preprocesamiento de datasets para fine-tuning: integrar el tokenizador en un pipeline de Hugging Face `datasets` para preparar corpus kazajos con menor longitud media de secuencia, lo que permite lotes más grandes y menor uso de memoria.
- Evaluación comparativa de tokenizadores: usar los scripts incluidos (`benchmark.py`, `benchmark_results.json`) para reproducir las métricas de fertilidad, tokens por 1.000 bytes y bytes por token con intervalos de confianza bootstrap del 95 %.
- Sistemas de atención al cliente o clasificación de texto en kazajo: al reducir la longitud de las secuencias de entrada, se abarata la inferencia de cualquier modelo que use este tokenizador como capa de entrada.

## Benchmarks y rendimiento

Métricas: fertilidad = tokens / palabras separadas por espacios; tokens/1k bytes = 1000 × tokens / bytes UTF-8; bytes/token = bytes UTF-8 / tokens. Menor fertilidad y menor tokens/1k bytes son mejores; mayor bytes/token es mejor. Intervalos de confianza bootstrap del 95 % con 1.000 remuestreos y semilla fija.

Conjunto `PiotrSty/kazakh-open-corpus`, split `test` reservado (6.853 documentos, 24,99 MB, 1,88 M palabras):

| Tokenizador | Tokens | Fertilidad (IC 95 %) | Tokens/1k bytes | Bytes/token | Documentos con pérdida |
|---|---:|---:|---:|---:|---:|
| HIP-kazakh-64k-v2 | 2.410.130 | 1,2815 [1,2307; 1,3330] | 96,44 | 10,369 | 0 |
| kk-bpe-32k (mejor previo) | 3.239.397 | 1,7224 [1,6767; 1,7777] | 129,63 | 7,715 | 0 |
| o200k_base (GPT-4o/5) | 4.818.515 | 2,5621 [2,5132; 2,6085] | 192,81 | 5,186 | 0 |

Conjunto `Abzalbek89/corpus_clean`, validación (15.177 documentos, 42,14 MB, 2,97 M palabras):

| Tokenizador | Tokens | Fertilidad (IC 95 %) | Tokens/1k bytes | Bytes/token | Documentos con pérdida |
|---|---:|---:|---:|---:|---:|
| HIP-kazakh-64k-v2 | 4.291.448 | 1,4468 [1,4309; 1,4650] | 101,84 | 9,820 | 0 |
| kk-bpe-32k (mejor previo) | 4.981.192 | 1,6793 [1,6652; 1,6944] | 118,20 | 8,460 | 0 |
| o200k_base (GPT-4o/5) | 7.707.849 | 2,5986 [2,5833; 2,6143] | 182,91 | 5,467 | 0 |

Contexto en inglés, WikiText-103 raw test (2.891 líneas no vacías):

| Tokenizador | Tokens | Fertilidad en inglés (IC 95 %) | Tokens/1k bytes | Bytes/token |
|---|---:|---:|---:|---:|
| HIP-kazakh-64k-v2 | 424.557 | 1,7601 [1,7530; 1,7676] | 329,71 | 3,033 |
| kk-bpe-32k | 552.089 | 2,2888 [2,2813; 2,2974] | 428,76 | 2,332 |
| o200k_base | 287.070 | 1,1901 [1,1859; 1,1950] | 222,94 | 4,486 |

Reducciones declaradas frente a `kk-bpe-32k`: −13,85 % de tokens en la validación de `Abzalbek89/corpus_clean` (ratio 0,8615, IC 95 % 0,8577–0,8661) y −25,60 % en el test de `PiotrSty/kazakh-open-corpus` (ratio 0,7440, IC 95 % 0,7296–0,7580). Frente a `o200k_base`: −44,3 % en la validación y −50,0 % en el test. La fertilidad en inglés de v2 (1,7601) es peor que la de v1 (1,0911) pero mejor que la de `kk-bpe-32k`.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador se ejecuta en CPU y ocupa del orden de unos pocos megabytes en memoria (vocabulario de 64.000 entradas y tabla de merges).
- GPU recomendadas: no aplica; no requiere GPU. El entrenamiento del tokenizador se realizó en 12 núcleos de CPU en 850 segundos.
- Cabe en cualquier máquina, incluidos entornos sin acelerador.
- Opciones de despliegue: librería `tokenizers` de Hugging Face (`Tokenizer.from_file("tokenizer.json")`), y por interoperabilidad con el formato `tokenizer.json`, cargadores compatibles de Hugging Face Transformers.
- Latencia y throughput: no disponibles como cifras publicadas; al ser un BPE de nivel de byte en CPU, el coste por documento es bajo en comparación con la inferencia de un modelo de lenguaje.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Fertilidad kazajo (test `kazakh-open-corpus`) | Fertilidad inglés (WikiText-103) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| HIP-kazakh-64k-v2 | 64.000 | 1,2815 | 1,7601 | Apache-2.0 | Hugging Face |
| kk-bpe-32k (`Abzalbek89/kk-tokenizer-bpe-32k`) | 32.000 | 1,7224 | 2,2888 | no disponible en la información proporcionada | Hugging Face |
| o200k_base (OpenAI, GPT-4o/5) | 200.000 | 2,5621 | 1,1901 | no disponible en la información proporcionada | Uso mediante `tiktoken` |
| HIP-kazakh-64k (v1, `PiotrSty/HIP-kazakh-64k`) | 64.000 | no disponible | 1,0911 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un tokenizador, no un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de tool calling ni de agentes.
- La fertilidad en inglés de v2 (1,7601) es notablemente peor que la de v1 (1,0911) y que la de `o200k_base` (1,1901); si el caso de uso es mayoritariamente inglés, este tokenizador no es la opción adecuada.
- No incluye tokens especiales: es responsabilidad del usuario añadir BOS, EOS, PAD o tokens de chat, y hacerlo modifica el vocabulario y el SHA-256 documentado.
- El pre-tokenizador divide en fragmentos de hasta 16.384 caracteres; textos más largos se procesan en varios fragmentos, lo que puede afectar a la segmentación de secuencias muy largas.
- El modelo está orientado al kazajo en alfabeto cirílico; no se han publicado métricas para kazajo en alfabeto latino ni para otras lenguas túrquicas.
- La licencia Apache-2.0 permite uso comercial, pero las licencias de los datos de entrenamiento son por registro en el caso de `PiotrSty/kazakh-open-corpus`; conviene revisar las condiciones de las fuentes originales si se redistribuyen datos derivados.
- No se han publicado métricas de rendimiento de modelos de lenguaje entrenados con este tokenizador; las ganancias de fertilidad no garantizan por sí solas mejoras equivalentes en tareas posteriores.
- El repositorio no registra descargas ni "likes" en el momento de la consulta, por lo que la validación por parte de la comunidad es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PiotrSty/HIP-kazakh-64k-v2
- Versión anterior: https://huggingface.co/PiotrSty/HIP-kazakh-64k
- Corpus abierto en kazajo: https://huggingface.co/datasets/PiotrSty/kazakh-open-corpus
- Corpus de referencia: https://huggingface.co/datasets/Abzalbek89/corpus_clean
- Tokenizador base previo: https://huggingface.co/Abzalbek89/kk-tokenizer-bpe-32k
- WikiText-103: https://huggingface.co/datasets/Salesforce/wikitext
- Archivos del repositorio: `tokenizer.json`, `tokenizer_config.json`, `benchmark_report.md`, `benchmark_results.json`, `benchmark.py`, `train.py`, `LICENSE`

# PiotrSty/HIP-kazakh-morphbpe-32k

## Resumen
HIP-kazakh-morphbpe-32k es un tokenizador BPE a nivel de byte (byte-level BPE) de 32.000 entradas de vocabulario específico para kazajo (código de idioma `kk`), publicado por PiotrSty (Piotr Styla) bajo licencia Apache 2.0. Su particularidad es que aplica la técnica MorphBPE: durante el entrenamiento no se contabilizan las fusiones que cruzan una frontera de morfema, de modo que las unidades del vocabulario tienden a alinearse con los morfemas del kazajo. Es el contrapunto experimental de `HIP-kazakh-unigram-32k`, con el que el autor evalúa si las restricciones morfológicas en las fusiones mejoran la alineación morfológica frente a un BPE convencional.

El tokenizador es de uso directo en inferencia como un BPE byte-level estándar, sin segmentador adicional ni coste extra en tiempo de ejecución, tal como describe el artículo MorphBPE (Asgari et al., ACL Findings 2026). Se entrenó con 372 millones de caracteres procedentes del conjunto abierto `PiotrSty/kazakh-open-corpus`, el mismo utilizado para el tokenizador Unigram del autor. El vocabulario de 32.000 entradas y el alfabeto de 256 bytes con `byte_fallback` garantizan una codificación sin pérdidas.

Es relevante ahora porque documenta con cifras abiertas un compromiso poco analizado en tokenizadores de lenguas morfológicamente ricas y de bajos recursos: restringir las fusiones en fronteras de morfema mejora la recuperación morfológica (MorphScore recall de 0,582 a 0,617) a costa de empeorar la fertilidad (de 1,7782 a 1,8809 frente al control BPE de 32k con el mismo corpus).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con restricciones morfológicas (MorphBPE); alfabeto de 256 bytes con `byte_fallback`, lossless |
| Parametros totales | No aplica (tokenizador); 32.000 entradas de vocabulario |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; típicamente lo fija el modelo de lenguaje que lo use) |
| Tipos de cuantizacion | No aplica (tokenizador) |
| Idiomas soportados | Kazajo (`kk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (formato de la librería `tokenizers`) |

## Arquitectura y entrenamiento
El componente es un tokenizador byte-level BPE (256 bytes iniciales y `byte_fallback`) con un vocabulario de 32.000 entradas, entrenado sobre textos kazajos de licencia abierta. La variante MorphBPE modifica el proceso de fusión: durante el entrenamiento no computan las fusiones que atraviesan una frontera de morfema. Las fronteras se obtienen de la segmentación UD Kazakh-KTB (`preceding_part`/`stem`/`following_part`) para las formas conocidas y del segmentador Morfessor Baseline para el resto. La cobertura del corpus anotado con UD Kazakh-KTB es reducida (4.200 filas y 2.740 formas según MorphScore) y sobreescribe 4.812 tipos, un 15,5 % de los tokens; el resto proviene de Morfessor.

Los datos de entrenamiento son 372 millones de caracteres de `PiotrSty/kazakh-open-corpus`, la misma muestra usada para `HIP-kazakh-unigram-32k`. No hay información sobre software concreto de entrenamiento más allá de `tokenizers`, ni sobre número de iteraciones de fusión o criterios adicionales. En inferencia no se ejecuta ningún segmentador: se usa un BPE byte-level normal, lo que evita sobrecoste en producción.

## Capacidades
- Codificación y decodificación sin pérdidas de texto en kazajo (alfabeto cirílico kazajo más otros caracteres UTF-8 mediante `byte_fallback`).
- Manejo de caracteres fuera del vocabulario sin tokens de desconocido, gracias al alfabeto de 256 bytes.
- Segmentación sensible a la morfología durante el entrenamiento, sin segmentador en tiempo de ejecución.
- Integración directa con la librería `tokenizers` de Hugging Face (`Tokenizer.from_file`).
- No es un modelo generativo: no tiene capacidades de razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No soporta otros idiomas de forma declarada; marca `kk` como único idioma.
- No dispone de modo de razonamiento ni de funcionalidades especiales más allá del propio tokenizador.

## Casos de uso
- Preentrenamiento de modelos de lenguaje en kazajo: usar este tokenizador para tokenizar el corpus y evaluar si la alineación morfológica mejora frente a un BPE estándar, midiendo fertilidad en conjuntos de validación antes de un entrenamiento costoso.
- Sistemas de búsqueda y recuperación en kazajo: la división de palabras en unidades morfológicas facilita corpus con variantes flexionadas; se usaría como tokenizador del índice siempre que se priorice la robustez morfológica sobre la longitud de la secuencia.
- Evaluación comparativa de tokenizadores: el repositorio incluye tablas de fertilidad y MorphScore frente a `kk-bpe-32k`, `kk-sp-unigram-32k`, `o200k` y el control BPE de 32k, útil como referencia de ingeniería de vocabularios en lenguas de bajos recursos.
- Ajuste fino de modelos existentes en kazajo: si el pipeline admite sustituir el tokenizador, se puede emplear para reentrenar las capas de embeddings y comparar métricas de alineación morfológica.
- Procesamiento de texto de noticias y documentos administrativos kazajos: la decodificación sin pérdidas evita errores de reconstrucción de caracteres especiales en aplicaciones de extracción.
- Análisis lingüístico computacional: estudiar la correspondencia entre fronteras de morfema de UD Kazakh-KTB y las unidades generadas por el tokenizador, con métricas de recall y precisión del benchmark MorphScore.
- Investigación sobre MorphBPE en otras lenguas: este modelo sirve como caso reproducible de la metodología en una lengua sin recursos abundantes, con todas las cifras publicadas.

## Benchmarks y rendimiento

Fertilidad (tokens por palabra separada por espacios; menor es mejor) en dos conjuntos de validación:

| Tokenizador | Vocab | Fertility bench (`Abzalbek89/corpus_clean`, 23,3M chars, 2,97M pal.) | Fertility validación propia (13,2M chars, 1,75M pal.) |
|---|---:|---:|---:|
| HIP-kazakh-128k (BPE) | 128.000 | 1,2845 | 1,0812 |
| HIP-kazakh-64k-v2 (BPE) | 64.000 | 1,4462 | 1,2194 |
| kk-bpe-32k (Abzalbek89) | 32.000 | 1,6844 | 1,5992 |
| kk-sp-bpe-32k | 32.000 | 1,7657 | 1,6279 |
| kk-sp-unigram-32k | 32.000 | 1,7725 | 1,6299 |
| **HIP-kazakh-morphbpe-32k** | 32.000 | 1,8809 | 1,5656 |
| HIP-kazakh-unigram-32k | 32.000 | 1,8110 | 1,4754 |
| Control vanilla BPE 32k (mismo corpus, sin restricción morfológica) | 32.000 | 1,7782 | 1,4828 |
| kk-hf-unigram-32k | 32.000 | 2,0315 | 2,0365 |
| o200k (GPT-4o) | 200.019 | 2,5989 | 2,5278 |

MorphScore Kazakh (v2, `freq_scale=True`, `exclude_single_tok=False`, n=2.444, datos de `catherinearnett/morphscore`, UD Kazakh-KTB):

| Tokenizador | Recall ↑ | Precision ↑ | Tokens/carácter medio |
|---|---:|---:|---:|
| HIP unigram-32k | 0,807 | 0,679 | 0,229 |
| Qwen3 (151k) | 0,683 | 0,159 | 0,668 |
| **HIP-kazakh-morphbpe-32k** | 0,617 | 0,319 | 0,319 |
| o200k (GPT-4o) | 0,610 | 0,239 | 0,428 |
| HIP bpe-64k | 0,598 | 0,319 | 0,328 |
| HIP bpe-128k | 0,592 | 0,404 | 0,283 |
| Control vanilla BPE 32k (mismo corpus, sin restricción morfológica) | 0,582 | 0,325 | 0,315 |
| HIP bpe-64k-v2 | 0,578 | 0,347 | 0,306 |

Comparación con el control equiparado (mismo corpus, mismo pre-tokenizador, mismo vocabulario 32k):

| | Recall | Precision | Tokens/carácter |
|---|---:|---:|---:|
| **HIP-kazakh-morphbpe-32k** | **0,617** | 0,319 | 0,319 |
| Control vanilla BPE 32k | 0,582 | 0,325 | 0,315 |

Según la model card, MorphBPE eleva el recall de MorphScore de 0,582 a 0,617 (+6 % relativo) con el mismo corpus y vocabulario, con un coste de fertilidad de aproximadamente el 5,8 % (1,8809 frente a 1,7782) respecto al control BPE de 32k. La mejora es menor que en polaco (+60 %), atribuida a que UD Kazakh-KTB cubre solo el 15,5 % de los tokens y a que el propio control BPE ya alcanza 0,582 de recall. `HIP-kazakh-unigram-32k` sigue por delante en recall (0,807).

## Requisitos de hardware
- No es un modelo de lenguaje: no requiere VRAM ni GPU para su uso normal; basta CPU y memoria del orden de megabytes para el fichero `tokenizer.json`.
- La memoria necesaria para cargar el tokenizador es pequeña (el vocabulario es de 32.000 entradas), aunque no se ha publicado el tamaño exacto del fichero.
- Opciones de despliegue: librería `tokenizers` (recomendada por la model card), y, a título indicativo, entornos que integran `tokenizers` como Hugging Face Transformers; no se ha documentado uso específico con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput no disponibles en la información proporcionada; el manifiesto de la model card indica que la inferencia es un BPE byte-level estándar «sin segmentador ni coste extra en tiempo de ejecución».
- Compatible con CPU, GPU y entornos embebidos; no hay necesidades de hardware concretas publicadas.

## Comparativa con modelos similares

| Tokenizador | Vocab | Fertility bench | MorphScore recall | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| **HIP-kazakh-morphbpe-32k** | 32.000 | 1,8809 | 0,617 | Apache 2.0 | Hugging Face (`PiotrSty/HIP-kazakh-morphbpe-32k`) |
| HIP-kazakh-unigram-32k | 32.000 | 1,8110 | 0,807 | No disponible (mismo autor) | Hugging Face (según la model card, referencia interna) |
| Control vanilla BPE 32k (mismo corpus) | 32.000 | 1,7782 | 0,582 | No disponible | No disponible como repositorio; citado como control en la model card |
| kk-bpe-32k (Abzalbek89) | 32.000 | 1,6844 | No disponible | No disponible | Hugging Face, autor Abzalbek89 |
| o200k (GPT-4o) | 200.019 | 2,5989 | 0,610 | Propiedad de OpenAI (no publicada como Apache) | Disponible en tiktoken (OpenAI) |

Resumen de la comparativa: frente al control BPE de 32k, este tokenizador gana en recall morfológico (0,617 frente a 0,582) pero pierde en fertilidad (1,8809 frente a 1,7782). Frente a `kk-bpe-32k` de Abzalbek89, pierde claramente en fertilidad (1,8809 frente a 1,6844) y no hay datos de MorphScore para ese tokenizador. Frente a `o200k`, gana en fertilidad (1,8809 frente a 2,5989) con menos vocabulario, pero pierde en recall morfológico ligeramente (0,617 frente a 0,610) con precision mayor (0,319 frente a 0,239).

## Limitaciones y advertencias
- La fertilidad es peor que la del control BPE de 32k del mismo corpus (1,8809 frente a 1,7782, un 5,8 % más de tokens), lo que se traduce en secuencias más largas y mayor coste de contexto en el modelo de lenguaje que lo utilice.
- `HIP-kazakh-unigram-32k` supera a este tokenizador en fertilidad y en recall morfológico (0,807 frente a 0,617), por lo que MorphBPE no es la mejor opción del propio autor.
- La cobertura de la anotación UD Kazakh-KTB es baja: solo 4.200 filas, 2.740 formas y un 15,5 % de los tokens; el resto de las fronteras de morfema provienen de Morfessor Baseline, con la consiguiente imprecisión.
- El resultado experimental sobre MorphBPE es modesto (+6 % relativo en recall) y se ha medido con un único conjunto de evaluación (UD Kazakh-KTB, n=2.444); no hay validación cruzada publicada.
- Licencia Apache 2.0 para el tokenizador, pero los datos de entrenamiento conservan sus licencias propias, atribuidas en el fichero `NOTICE`; hay que verificar las del `kazakh-open-corpus` antes de un uso comercial.
- El tokenizador contiene estadísticas aprendidas (pesos de fusión) y no reproduce texto fuente, según la model card.
- Solo está documentado para kazajo (`kk`); su comportamiento en otros idiomas o en kazajo con alfabeto latino, mezclas de idiomas o código no ha sido evaluado.
- No se han publicado datos de latencia, throughput ni tamaño del fichero `tokenizer.json`.
- Descargas y likes son 0 en el momento de la consulta, y el repositorio se creó y actualizó el 1 de enero de 2027; no hay evidencia de mantenimiento posterior ni de adopción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/PiotrSty/HIP-kazakh-morphbpe-32k
- Fichero del tokenizador: https://huggingface.co/PiotrSty/HIP-kazakh-morphbpe-32k/tokenizer.json
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/PiotrSty/kazakh-open-corpus
- Tokenizador complementario citado: `HIP-kazakh-unigram-32k` (repositorio del mismo autor, referencia interna de la model card; URL no proporcionada)
- Conjunto de benchmark citado: `Abzalbek89/corpus_clean` (referencia interna de la model card; URL no proporcionada)
- Datos de MorphScore: `catherinearnett/morphscore` (referencia interna de la model card; URL no proporcionada)
- Fabryka AI: https://fabryka.ai/

# PiotrSty/HIP-kazakh-128k

## Resumen

HIP-kazakh-128k es un tokenizador ByteLevel BPE para kazajo (escritura cirílica) desarrollado por PiotrSty, con un vocabulario de 128.000 entradas y codificación sin pérdida sobre todos los bytes UTF-8. No es un modelo de lenguaje: es el componente de tokenización que se acopla a un modelo base para procesar texto en kazajo de forma más eficiente que los tokenizadores multilingües genéricos.

Su relevancia radica en la eficiencia medida sobre corpus kazajos reales: con un vocabulario de 128.000 tokens consume aproximadamente un 11 % menos de tokens que su versión anterior de 64.000 (HIP-kazakh-64k-v2), entre un 24 % y un 34 % menos que el tokenizador kk-bpe-32k, y cerca de la mitad que o200k_base (el tokenizador de la familia GPT-4o/5). Esto se traduce directamente en menor coste de inferencia, mayor velocidad y ventanas de contexto más aprovechables para contenido en kazajo.

El proyecto se publica bajo licencia Apache-2.0, con artefactos de entrenamiento y evaluación reproducibles (scripts `train.py` y `benchmark.py`, resultados en JSON y un informe con intervalos de confianza bootstrap). El repositorio pesa 0,0 GB según Hugging Face y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica (tokenizador) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (determinada por el modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | kk (kazajo, cirílico), en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (librería `tokenizers` de Hugging Face) |

Datos adicionales del tokenizador:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 128.000 (256 símbolos de byte + 127.744 merges) |
| Tokens especiales | 0 |
| Normalizador | Ninguno |
| Pre-tokenizador | Split `(?m:.{1,16384})` seguido de ByteLevel (`add_prefix_space=False`, `use_regex=False`) |
| `min_frequency` | 2 |
| Alfabeto inicial | `ByteLevel.alphabet()` completo (256 bytes) |
| SHA-256 del fichero | `638263064879fb3ac241ce5a2437a9eaecec8e8bc417e1bb6193da94a86140d4` |
| Datos de entrenamiento | 132.730.992 caracteres, 108.563 documentos |
| Tiempo de entrenamiento | 1.119,7 s en 12 núcleos CPU |

## Arquitectura y entrenamiento

El tokenizador emplea ByteLevel BPE con un vocabulario de 128.000 entradas: 256 símbolos de byte que cubren el alfabeto completo de bytes y 127.744 merges aprendidos. No usa normalizador ni tokens especiales, y el pre-tokenizador combina un split determinista de hasta 16.384 caracteres con ByteLevel, lo que garantiza reversibilidad exacta sobre bytes UTF-8 sin pérdida. El alfabeto inicial es `ByteLevel.alphabet()` completo, con `min_frequency=2`.

El entrenamiento se realizó sobre 132.730.992 caracteres (108.563 documentos) procedentes de dos fuentes abiertas: `Abzalbek89/corpus_clean` (split train, 9 shards parquet muestreados de forma uniforme, ~5,56 M de caracteres por shard, 50.067.005 caracteres, 32.152 documentos, Apache-2.0) y `PiotrSty/kazakh-open-corpus` (split train, estratificado sobre 50 fuentes, con fuentes legales limitadas a 10 M de caracteres, 82.663.987 caracteres, 76.411 documentos, licencias abiertas por registro). Los splits de test y validación no se tocaron. El procedimiento completo está documentado en `train.py` y se ejecutó en 1.119,7 s sobre 12 núcleos CPU.

## Capacidades

- Tokenización sin pérdida de texto kazajo en cirílico y de inglés, verificada con 0 documentos con pérdida en todos los corpus de benchmark y 8/8 casos límite (bytes NUL y de control, alfabeto cirílico kazajo, emoji, ZWJ, banderas, U+07FF, U+40000, U+100000, espacios en blanco y saltos de línea).
- Cobertura completa de los 256 símbolos de byte, lo que permite codificar y decodificar cualquier secuencia UTF-8 válida sin tokens de reemplazo.
- Eficiencia específica para kazajo: fertilitas de 1,1368 en el split de test de Kazakh Open Corpus y 1,2844 en la validación de `Abzalbek89/corpus_clean`.
- Rendimiento razonable en inglés (fertilidad 1,5735 en WikiText-103 raw test), aunque inferior a o200k_base en ese idioma.
- Integración directa con la librería `tokenizers` de Hugging Face mediante `Tokenizer.from_file("tokenizer.json")`.
- No dispone de tokens especiales predefinidos (BOS, EOS, PAD, máscaras de chat); el usuario debe añadirlos si el modelo base los requiere.
- No incluye plantilla de chat ni lógica de tool calling, agentes o razonamiento multi-paso: esas capacidades dependen exclusivamente del modelo de lenguaje al que se acople.

## Casos de uso

- Entrenamiento de modelos de lenguaje en kazajo: al reducir la fertilitad a 1,1368 frente a 2,5621 de o200k_base, un modelo con ventana de 4.096 tokens puede procesar aproximadamente el doble de texto kazajo por secuencia, lo que reduce el coste de preentrenamiento y mejora la cobertura efectiva del contexto.
- Fine-tuning de modelos base para tareas kazajas (clasificación, resumen, traducción): el menor número de tokens por palabra reduce la longitud de las secuencias de entrenamiento y, con ello, los requisitos de memoria y el tiempo de ajuste.
- Inferencia en producción con presupuesto de contexto ajustado: en aplicaciones de atención al cliente o procesamiento documental en kazajo, el tokenizador permite incluir más historial conversacional o más documentos fuente dentro de la misma ventana del modelo.
- Reducción de coste por token en APIs de terceros: si el modelo servido factura por token, usar este tokenizador en lugar de uno multilingüe genérico recorta el consumo entre un 24 % y un 56 % según la línea base (ratios 0,6600 frente a kk-bpe-32k y 0,4437 frente a o200k_base en el split de test).
- Procesamiento de corpus kazajos a gran escala: indexación, búsqueda y análisis de frecuencia sobre textos en cirílico se benefician de una tokenización más compacta y sin pérdida, con 11,688 bytes por token frente a 5,186 de o200k_base.
- Evaluación comparativa de tokenizadores: el repositorio incluye `benchmark.py` y `benchmark_results.json` con intervalos de confianza bootstrap (1.000 remuestreos, semilla fija), lo que permite reproducir y auditar las métricas frente a las líneas base fijadas por commit.
- Sistemas bilingües kazajo-inglés: el tokenizador mantiene un rendimiento aceptable en inglés (fertilidad 1,5735 en WikiText-103) además del kazajo, lo que lo hace utilizable en pipelines mixtos sin cambiar de tokenizador.

## Benchmarks y rendimiento

Corpus Kazakh Open Corpus, split `test` retenido (6.853 documentos, 24,99 MB, 1,88 M palabras):

| Tokenizador | Tokens | Fertilitad (IC 95 %) | Tokens/1k bytes | Bytes/token | Docs con pérdida |
|---|---:|---:|---:|---:|---:|
| HIP-kazakh-128k | 2.138.069 | 1,1368 [1,0864; 1,1882] | 85,56 | 11,688 | 0 |
| HIP-kazakh-64k-v2 | 2.410.130 | 1,2815 [1,2307; 1,3330] | 96,44 | 10,369 | 0 |
| kk-bpe-32k | 3.239.397 | 1,7224 [1,6767; 1,7777] | 129,63 | 7,715 | 0 |
| o200k_base | 4.818.515 | 2,5621 [2,5132; 2,6085] | 192,81 | 5,186 | 0 |

Ratios de tokens emparejados frente a HIP-kazakh-128k en los mismos documentos (menor es mejor):

| Par | Ratio (IC 95 %) |
|---|---:|
| HIP-kazakh-128k / HIP-kazakh-64k-v2 | 0,8871 [0,8820; 0,8918] |
| HIP-kazakh-128k / kk-bpe-32k | 0,6600 [0,6435; 0,6755] |
| HIP-kazakh-128k / o200k_base | 0,4437 [0,4288; 0,4584] |

Validación de la línea base previa `Abzalbek89/corpus_clean` (15.177 documentos, 42,14 MB, 2,97 M palabras):

| Tokenizador | Tokens | Fertilitad (IC 95 %) | Tokens/1k bytes | Bytes/token | Docs con pérdida |
|---|---:|---:|---:|---:|---:|
| HIP-kazakh-128k | 3.809.855 | 1,2844 [1,2689; 1,3024] | 90,41 | 11,061 | 0 |
| HIP-kazakh-64k-v2 | 4.291.448 | 1,4468 [1,4309; 1,4650] | 101,84 | 9,820 | 0 |
| kk-bpe-32k | 4.981.192 | 1,6793 [1,6652; 1,6944] | 118,20 | 8,460 | 0 |
| o200k_base | 7.707.849 | 2,5986 [2,5833; 2,6143] | 182,91 | 5,467 | 0 |

Ratios emparejados en esta validación:

| Par | Ratio (IC 95 %) |
|---|---:|
| HIP-kazakh-128k / HIP-kazakh-64k-v2 | 0,8878 [0,8855; 0,8901] |
| HIP-kazakh-128k / kk-bpe-32k | 0,7648 [0,7601; 0,7702] |
| HIP-kazakh-128k / o200k_base | 0,4943 [0,4892; 0,4997] |

Contexto en inglés, WikiText-103 raw test (2.891 líneas no vacías):

| Tokenizador | Tokens | Fertilitad en inglés (IC 95 %) | Tokens/1k bytes | Bytes/token |
|---|---:|---:|---:|---:|
| HIP-kazakh-128k | 379.542 | 1,5735 [1,5673; 1,5804] | 294,75 | 3,393 |
| HIP-kazakh-64k-v2 | 424.557 | 1,7601 [1,7530; 1,7676] | 329,71 | 3,033 |
| kk-bpe-32k | 552.089 | 2,2888 [2,2813; 2,2974] | 428,76 | 2,332 |
| o200k_base | 287.070 | 1,1901 [1,1859; 1,1950] | 222,94 | 4,486 |

Las métricas de las líneas base publicadas para kk-bpe-32k (fertilitad 1,6793; 4,6724 caracteres/token; 8,4599 bytes/token) y o200k_base (2,5986; 3,0196; 5,4672) se reproducen exactamente según la model card.

## Requisitos de hardware

- El artefacto es un fichero `tokenizer.json` de tamaño reducido (el repositorio completo ocupa 0,0 GB en Hugging Face), por lo que la tokenización en sí puede ejecutarse en CPU sin requisitos de VRAM.
- No requiere GPU para funcionar: la librería `tokenizers` se ejecuta en CPU y el entrenamiento del propio tokenizador se completó en 1.119,7 s sobre 12 núcleos CPU.
- La VRAM real depende del modelo de lenguaje al que se acople el tokenizador; como referencia, un vocabulario de 128.000 entradas implica matrices de embedding y de salida más grandes que las de un vocabulario de 32.000 o 64.000, lo que incrementa los requisitos de memoria del modelo base.
- No aplica despliegue con vLLM, llama.cpp, Ollama o TGI: esas herramientas sirven modelos de lenguaje, no tokenizadores aislados. La integración se realiza cargando `tokenizer.json` en el pipeline del modelo correspondiente.
- No se han publicado datos de latencia o throughput del tokenizador en la información disponible.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Fertilitad kazajo (test) | Bytes/token (kazajo) | Licencia |
|---|---:|---|---:|---:|---|
| HIP-kazakh-128k | 128.000 | kk, en | 1,1368 | 11,688 | Apache-2.0 |
| HIP-kazakh-64k-v2 | 64.000 | kk, en | 1,2815 | 10,369 | No disponible en la información proporcionada |
| kk-bpe-32k | 32.000 | kk | 1,7224 | 7,715 | No disponible en la información proporcionada |
| o200k_base | 200.000 | multilingüe | 2,5621 | 5,186 | No disponible en la información proporcionada |

En inglés (WikiText-103), o200k_base obtiene mejor fertilitad (1,1901) que HIP-kazakh-128k (1,5735), mientras que este último supera a HIP-kazakh-64k-v2 (1,7601) y a kk-bpe-32k (2,2888). La comparativa refleja el compromiso declarado por el autor: mayor vocabulario implica mayor eficiencia en kazajo a cambio de matrices de embedding y salida más grandes en el modelo que lo use.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de tool calling, agentes ni visión. Cualquier expectativa de ese tipo es incorrecta.
- El vocabulario de 128.000 entradas aumenta el tamaño de las matrices de embedding y de salida del modelo base, lo que encarece el entrenamiento y la inferencia en memoria; el propio autor lo describe como un compromiso de eficiencia, no como una mejora automática del modelo.
- En inglés el tokenizador es peor que o200k_base (fertilidad 1,5735 frente a 1,1901), por lo que en cargas de trabajo predominantemente inglesas no aporta ventaja.
- No incluye tokens especiales (BOS, EOS, PAD) ni plantilla de chat; si el modelo base los necesita, deben añadirse manualmente, con el riesgo de desalineación si no se documenta.
- El pre-tokenizador usa un split de hasta 16.384 caracteres: secuencias muy largas sin espacios pueden generar tokens de mayor longitud, lo que puede afectar a modelos con ventanas de atención muy cortas.
- La evaluación se limita a métricas de tokenización (fertilitad, tokens por 1k bytes, bytes por token) sobre dos corpus kazajos y WikiText-103; no hay evaluación del impacto en calidad de modelos entrenados con este tokenizador.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no existe evidencia comunitaria de uso en producción.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación del aviso de licencia; no se han identificado restricciones adicionales en la información disponible.
- No se dispone de información sobre sesgos del tokenizador ni sobre su comportamiento con variedades dialectales del kazajo o con texto mezclado kazajo-ruso.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/HIP-kazakh-128k
- Tokenizador previo (64k): https://huggingface.co/PiotrSty/HIP-kazakh-64k-v2
- Corpus abierto kazajo: https://huggingface.co/datasets/PiotrSty/kazakh-open-corpus
- Corpus de línea base: https://huggingface.co/datasets/Abzalbek89/corpus_clean
- Tokenizador de línea base kk-bpe-32k: https://huggingface.co/Abzalbek89/kk-tokenizer-bpe-32k
- WikiText-103 (Salesforce): https://huggingface.co/datasets/Salesforce/wikitext
- Ficheros de reproducibilidad citados en la model card: `benchmark.py`, `train.py`, `benchmark_results.json`, `benchmark_report.md` (disponibles en el repositorio de Hugging Face del modelo)

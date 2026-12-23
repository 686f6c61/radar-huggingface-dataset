# soumitrapy/tinystories_tokenizer

## Resumen

`soumitrapy/tinystories_tokenizer` no es un modelo de lenguaje, sino un tokenizador BPE (Byte-Pair Encoding) entrenado sobre el corpus TinyStories (`roneneldan/TinyStories`). Lo publica el usuario de Hugging Face soumitrapy como artefacto del primer trabajo de la asignatura CS336 (Stanford, "Language Modeling from Scratch"), con el código fuente disponible en un repositorio de GitHub propio.

El tokenizador tiene un vocabulario de 10 000 tokens (10K vocab), un único token especial `<|endoftext|>` y un patrón de pretokenización basado en expresiones regulares con soporte Unicode (`\p{L}+`, `\p{N}+`). Se distribuye en dos ficheros, `vocab.json` y `merges.txt`, y está pensado para entrenar modelos pequeños con ese vocabulario sobre el dataset TinyStories.

Su relevancia es acotada: sirve como componente reproducible para proyectos de aprendizaje de tokenizadores BPE desde cero y para entrenar modelos del tamaño de TinyStories, no como tokenizador de propósito general. No tiene descargas ni likes, no declara idiomas soportados y no incluye pesos ni arquitectura de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (byte-pair encoding) |
| Parametros totales | No aplica (no es un modelo neural) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible (entrenado sobre TinyStories en inglés) |
| Licencia | MIT |
| Formato de pesos | `vocab.json` y `merges.txt` |
| Tamano de vocabulario | 10 000 tokens (10K) |
| Token especial | `<|endoftext|>` |
| Patron de pretokenizacion | `'(?:[sdmt]\|ll\|ve\|re)\| ?\p{L}+\| ?\p{N}+\| ?[^\s\p{L}\p{N}]+\|\s+(?!\S)\|\s+` |
| Dataset de entrenamiento | `roneneldan/TinyStories` (TinyStoriesV2-GPT4-train.txt, TinyStoriesV2-GPT4-valid.txt) |

## Arquitectura y entrenamiento

El tokenizador se implementa en Python sobre un paquete propio (`cs336_basics.bpe`), con un entrenamiento BPE paralelizado por chunks (`num_chunks` de 4 a 12 según el script de la model card, `num_workers` de 4). La pretokenización usa una expresión regular inspirada en los tokenizadores BPE de GPT-2/GPT-4 que separa contracciones inglesas, palabras Unicode, números, signos de puntuación y espacios.

No hay red neuronal, por lo que no hay datos de parámetros, tokens de entrenamiento en el sentido de un LLM, ni RLHF o DPO. El corpus de entrenamiento es TinyStories V2 (generado con GPT-4) junto con el fichero de validación correspondiente. La model card muestra instrucciones para descargar los ficheros y entrenar con el comando `uv run python -m cs336_basics.bpe.train --input_path=... --num_workers=4 --num_chunks=12 --vocab_size=10000 --checkpoint_dir=checkpoints/tinystories_tokenizer`. La serialización resultante son `vocab.json` (mapa token→ID) y `merges.txt` (lista ordenada de fusiones).

## Capacidades

- Codificación y decodificación de texto a IDs de token y viceversa con un vocabulario de 10 000 tokens.
- Gestión del token especial `<|endoftext|>` para separar documentos.
- Pretokenización Unicode con regex que separa letras, números, signos de puntuación y espacios (según el patrón incluido en la model card).
- Caché de codificación configurable (`cache_size=2048`) en el ejemplo de uso.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, modo «thinking» ni multilingüismo más allá del soporte técnico de Unicode en la regex.

## Casos de uso

- Entrenamiento de modelos tipo TinyStories: usar el tokenizador para construir un modelo pequeño de juguete o de investigación con vocabulario de 10 000 tokens, ideal para experimentos docentes con corpus cuentos infantiles.
- Reproducción de trabajos académicos de CS336: permite reproducir exactamente el vocabulario y las fusiones del primer trabajo del curso para comparar resultados de entrenamiento de BPE frente a otras implementaciones.
- Estudio de la influencia del vocabulario: permite comparar un BPE de 10K tokens contra otros vocabularios (por ejemplo, 30K o 50K) y medir el impacto en la longitud de secuencia y en la perplejidad de un modelo pequeño.
- Preprocesado en pipelines de datos: tokenizar el dataset TinyStories de forma determinista antes del entrenamiento, con caché para acelerar el proceso en máquinas de varios núcleos.
- Comprobación de implementaciones des de cero: el par `vocab.json` + `merges.txt` sirve como referencia para validar la corrección de otras implementaciones de entrenamiento BPE (números de fusión, orden, vocab_size final).
- Análisis del tokenizador sobre texto Unicode: aprovechar la regex de pretokenización (`\p{L}`, `\p{N}`) para experimentar con la segmentación en idiomas no ingleses, aunque el vocabulario esté dominado por inglés.
- Prototipos de generación de cuentos: integrado con un modelo pequeño entrenado sobre TinyStories, permite generar cuentos infantiles cortos con un vocabulario muy reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: el tokenizador es CPU-only.
- El entrenamiento BPE paralelizado por chunks es sobre todo intensivo en CPU; el ejemplo usa `num_workers=4` y `num_chunks` entre 4 y 12.
- Para el entrenamiento de un modelo TinyStories a partir de este tokenizador, el requisito de VRAM dependerá del tamaño del modelo y no del tokenizador (convocab 10K y modelos de pocos millones de parámetros cabe en una RTX 4090 o incluso en una GPU consumer modesta).
- Despliegue: carga directa en Python con `BPETokenizer.from_file` (paquete `cs336_basics.bpe`). No hay integración declarada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|
| `soumitrapy/tinystories_tokenizer` | 10 000 tokens | MIT | HF + código GitHub CS336 |
| Tokenizadores de GPT-2 (`openai-community/gpt2`) | 50 257 tokens | MIT | HF |
| Tokenizadores de Llama | ~32 000–128 000 tokens | Licencia del modelo | HF |
| Tokenizador de TinyStories de referencia (usado en el paper) | no disponible en la información proporcionada | MIT (dataset) | no disponible |

Las alternativas de propósito general (GPT-2, Llama) tienen vocabularios mucho mayores y están orientados a uso de producción; este tokenizador destaca por su reproducibilidad en un entorno académico y por un vocabulario muy pequeño orientado a TinyStories.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no tiene parámetros ni ventana de contexto; solo es un tokenizador BPE.
- No se declaran idiomas soportados; el vocabulario se entrena sobre TinyStories, un corpus en inglés, por lo que la cobertura de caracteres Unicode presentes en otros idiomas será baja aunque la regex pretokenice con `\p{L}` y `\p{N}`.
- El vocabulario de 10 000 tokens es muy reducido: para textos generales o código, las secuencias serán más largas que con tokenizadores de 30K–100K tokens.
- La model card mezcla metadatos de dos datasets (`roneneldan/TinyStories` y `stanford-cs336/owt-sample`), lo que puede generar confusión sobre el corpus real usado en el entrenamiento.
- El número de descargas y likes es 0, no hay revisión de la comunidad ni resultados de evaluación publicados.
- Aunque la licencia es MIT, el uso en producción de un tokenizador con vocabulario de 10K entrenado sobre cuentos infantiles generados por GPT-4 no tiene justificación técnica fuera de ámbitos de investigación o docencia.

## Enlaces

- Hugging Face: https://huggingface.co/soumitrapy/tinystories_tokenizer
- Código fuente: https://github.com/soumitrapy/cs336_assignment1-basics/tree/dev
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Fichero de entrenamiento: https://huggingface.co/datasets/roneneldan/TinyStories/resolve/main/TinyStoriesV2-GPT4-train.txt
- Fichero de validación: https://huggingface.co/datasets/roneneldan/TinyStories/resolve/main/TinyStoriesV2-GPT4-valid.txt
- Vocab: https://huggingface.co/soumitrapy/tinystories_tokenizer/resolve/main/vocab.json
- Merges: https://huggingface.co/soumitrapy/tinystories_tokenizer/resolve/main/merges.txt

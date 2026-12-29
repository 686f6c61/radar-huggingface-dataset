# soumitrapy/tinystories_tokenizer

## Resumen

`tinystories_tokenizer` es un tokenizador BPE (Byte Pair Encoding) entrenado sobre el corpus TinyStoriesV2-GPT4, publicado por el usuario soumitrapy en Hugging Face. No es un modelo de lenguaje con pesos neuronales, sino un componente de preprocesamiento: un vocabulario de 10 000 tokens junto con su fichero de fusiones (`merges.txt`), generado como parte del ejercicio de la asignatura Stanford CS336 (Assignment 1: Basics).

El artefacto resuelve la necesidad de tokenizar texto infantil o de vocabulario restringido con un vocabulario compacto (10 000 entradas frente a los 50 000–128 000 habituales), lo que reduce el tamaño de la matriz de embeddings y acelera el entrenamiento de modelos pequeños sobre conjuntos como TinyStories. Su relevancia es principalmente educativa y de referencia: sirve como ejemplo reproducible de implementación de BPE desde cero, con código fuente disponible en GitHub y tiempos de entrenamiento medidos (~4 minutos de pretokenización y ~3 segundos de fusiones).

El entrenamiento se realizó con 4 workers y división del corpus en chunks (la configuración declarada en la model card indica 24 chunks, mientras que el comando de ejemplo usa 12), con un token especial único `<|endoftext|>` y un patrón de pretokenización regex basado en la expresión de GPT-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (no es un modelo neuronal) |
| Parametros totales | No aplica (vocabulario de 10 000 tokens) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que consuma el tokenizador) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (el corpus de entrenamiento es en inglés) |
| Licencia | MIT |
| Formato de pesos | JSON (`vocab.json`) y texto plano (`merges.txt`) |

## Arquitectura y entrenamiento

Se trata de un tokenizador BPE a nivel de subpalabras entrenado sobre `roneneldan/TinyStories` (concretamente el fichero `TinyStoriesV2-GPT4-train.txt`, de 2,1 GB aproximadamente en el dataset original). El vocabulario objetivo es de 10 000 tokens. La pretokenización emplea el patrón regex estándar de GPT-2: `'(?:[sdmt]|ll|ve|re)| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+`, lo que separa contracciones, palabras, números y puntuación antes de aplicar las fusiones.

El proceso declara un único token especial, `<|endoftext|>`, usado también como separador de documentos (`split_token`). Los tiempos reportados son de ~4 minutos de pretokenización y ~3 segundos de fase de fusiones, con 24 chunks y 4 workers según la cabecera de configuración de la model card. La implementación procede del paquete `cs336_basics` (clase `BPETokenizer`), con soporte de caché configurable (`cache_size=2048` en el ejemplo). La model card incluye además una cabecera de metadatos duplicada que menciona `stanford-cs336/owt-sample`, aunque el texto y el comando de entrenamiento solo referencian TinyStories.

## Capacidades

- Tokenización y detokenización de texto mediante BPE con vocabulario de 10 000 tokens.
- Manejo de un token especial (`<|endoftext|>`) para delimitar documentos o secuencias.
- Preprocesamiento con patrón regex tipo GPT-2, adecuado para texto en inglés con puntuación y contracciones.
- Soporte de caché de tokenización para acelerar codificaciones repetidas.
- Reproducibilidad completa: script de entrenamiento y código fuente públicos.
- No incluye generación de texto, razonamiento, visión, tool calling ni capacidades de agente: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos pequeños desde cero sobre TinyStories: el vocabulario de 10 000 tokens reduce el tamaño de la capa de embeddings y acelera la convergencia en juguetes de investigación.
- Reproducción de prácticas de la asignatura CS336: permite validar una implementación propia de BPE comparando tiempos (pretokenización frente a fusiones) con los reportados en la model card.
- Preprocesamiento de corpus infantiles o textos simples en inglés: el vocabulario compacto encaja con oraciones cortas y vocabulario limitado, evitando tokens fragmentados innecesariamente.
- Integración en pipelines de investigación sobre scaling laws: al disponer de un tokenizador de referencia con tamaño controlado, se pueden comparar curvas de pérdida entre vocabularios de distinto tamaño.
- Benchmark de implementaciones alternativas: sirve como línea base para comparar tokenizadores propios (Rust, C++, Python optimizado) en velocidad de codificación y número de tokens generados.
- Ejemplo didáctico de serialización de vocabularios: los ficheros `vocab.json` y `merges.txt` son un formato mínimamente dependiente que se puede cargar en servidores de tokenización propios sin framework de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el tokenizador es una estructura de diccionario en memoria de unos pocos cientos de kilobytes (10 000 entradas más lista de fusiones).
- GPU: no se requiere GPU ni para cargar ni para ejecutar el tokenizador; funciona en CPU.
- Cabe en cualquier máquina, incluidos portátiles de gama baja y entornos sin acelerador.
- Despliegue: uso mediante el paquete Python `cs336_basics` (`BPETokenizer.from_file`) con los ficheros `vocab.json` y `merges.txt`; no es compatible con vLLM, llama.cpp, TGI ni Ollama porque no contiene pesos de un modelo.
- Latencia y throughput: no disponibles; al ser un BPE en Python con caché, la velocidad depende de la implementación y del `cache_size`.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| `soumitrapy/tinystories_tokenizer` | 10 000 | TinyStoriesV2-GPT4 | MIT | Hugging Face |
| Tokenizador GPT-2 (`gpt2`) | 50 257 | WebText | MIT | Hugging Face Transformers |
| Tokenizador Llama 3 | 128 256 | Corpus multilingüe de Meta | Llama 3 Community License | Meta / Hugging Face |

La comparativa se limita a tokenizadores BPE de uso común porque no existen alternativas publicadas directamente equivalentes con vocabulario de 10 000 tokens entrenado sobre TinyStories en la información disponible.

## Limitaciones y advertencias

- No es un modelo generador: no puede producir texto, y usarlo como si fuera un LLM no tiene sentido.
- El corpus de entrenamiento es TinyStories (inglés infantil), por lo que la cobertura multilingüe es previsiblemente muy deficiente; el campo de idiomas figura como no disponible.
- El vocabulario de 10 000 tokens produce secuencias más largas que tokenizadores de 50 000+, lo que penaliza el contexto efectivo si se usa con modelos de ventana pequeña.
- La model card contiene metadatos contradictorios: una cabecera lista `stanford-cs336/owt-sample` y otra `roneneldan/TinyStories`, y la configuración declara 24 chunks mientras el comando de ejemplo usa 12. Conviene verificar qué corpus se usó realmente antes de usarlo en producción.
- La carga depende del paquete `cs336_basics` del autor, no de `tokenizers` de Hugging Face ni de `transformers`; integrarlo en pipelines estándar requiere adaptar la clase `BPETokenizer`.
- Licencia MIT: permite uso comercial, pero el dataset TinyStories debe verificarse por separado si se redistribuye texto.
- Riesgo de alucinación no aplica al tokenizador en sí, pero sí a cualquier modelo entrenado con él si se usa fuera de su dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/soumitrapy/tinystories_tokenizer
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Código fuente: https://github.com/soumitrapy/cs336_assignment1-basics/tree/dev
- Vocabulario: https://huggingface.co/soumitrapy/tinystories_tokenizer/resolve/main/vocab.json
- Fusiones: https://huggingface.co/soumitrapy/tinystories_tokenizer/resolve/main/merges.txt

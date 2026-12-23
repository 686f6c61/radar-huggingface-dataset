# soumitrapy/owt_tokenizer

## Resumen

`soumitrapy/owt_tokenizer` no es un modelo de lenguaje, sino un tokenizador BPE (Byte Pair Encoding) entrenado sobre el conjunto OpenWebText (`stanford-cs336/owt-sample`). Lo publica el usuario soumitrapy como artefacto del primer ejercicio del curso CS336 de Stanford, con código fuente asociado en un repositorio de GitHub.

El vocabulario configurado en el comando de entrenamiento es de 32.000 tokens, con un único token especial `<|endoftext|>`. No incluye pesos de red neuronal ni pipeline de inferencia; su propósito es convertir texto en secuencias de IDs para alimentar un modelo entrenado desde cero.

Su relevancia es educativa y de reproducibilidad: permite validar implementaciones propias de BPE (pretokenización con regex, merges, serialización a `vocab.json` y `merges.txt`) sobre un corpus real de web en inglés, sin depender de tokenizadores cerrados tipo SentencePiece o tiktoken. No hay información publicada sobre parámetros de modelo, contexto ni idiomas porque, como tokenizador, esos conceptos no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (Byte Pair Encoding) con pretokenizacion por regex |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible en la model card; el corpus de entrenamiento es OpenWebText, mayoritariamente ingles |
| Licencia | MIT |
| Formato de pesos | `vocab.json` y `merges.txt` (no hay safetensors ni GGUF) |

Datos adicionales de entrenamiento del tokenizador:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 32000 (segun el comando de entrenamiento; no se indica explicitamente en la model card, que solo muestran `num_chunks: 8` y `num_workers: 4`) |
| Tokens especiales | `["<|endoftext|>"]` |
| Split token | `<|endoftext|>` |
| Patron de pretokenizacion | `r"""'(?:[sdmt]|ll|ve|re)| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+"""` |
| Numero de chunks | 8 (en la seccion de settings); 64 en el comando de entrenamiento |
| Numero de workers | 4 |
| Tamano de cache en inferencia | configurable, ejemplo con `cache_size = 2048` |

## Arquitectura y entrenamiento

El artefacto corresponde a la implementacion de BPE del ejercicio 1 de CS336. El pipeline aplica una pretokenizacion mediante expresion regular (contracciones en ingles, secuencias de letras, secuencias de numeros, secuencias de simbolos no alfanumericos y espacios) antes de contar y aplicar merges. Esta aproximacion reproduce el comportamiento del tokenizador de GPT-2 salvo por la regex de splits, que excluye correctamente las secuencias de numeros como bloque (`\p{N}+`) y evita fusionar espacios con el token siguiente cuando corresponde.

El entrenamiento se ejecuta con `uv run python -m cs336_basics.bpe.train`, tomando `data/owt_train.txt`, con `vocab_size=32000`, `num_chunks` entre 8 y 64 segun la seccion consultada y `num_workers=4`. El resultado se serializa en `checkpoints/owt_tokenizer` como `vocab.json` y `merges.txt`. No hay información sobre normalizacion Unicode, version de `regex`, uso de cache en entrenamiento ni numero efectivo de documentos procesados del sample.

## Capacidades

- Codificacion y decodificacion de texto a secuencias de IDs mediante `vocab.json` y `merges.txt`.
- Gestion de un token especial (`<|endoftext|>`) tratado como split token y como token especial, util para separar documentos en corpus concatenados.
- Pretokenizacion con regex tipo GPT-2 extendida para manejar bloques de digitos y contracciones inglesas.
- Cache de merges configurable (`cache_size = 2048` en el ejemplo) para acelerar la codificacion en inferencia.
- Entrenamiento reproducible en paralelo por chunks (`num_chunks`, `num_workers`).
- No soporta tool calling, agentes, vision, audio ni razonamiento; no es un modelo generativo.
- Capacidades multilingues: no disponibles; el vocabulario se ha entrenado sobre OpenWebText, un corpus casi exclusivamente en ingles, por lo que la eficiencia en otros idiomas sera peor que la de tokenizadores multilingues.

## Casos de uso

- Reproducir el pipeline de entrenamiento de GPT-2 a nivel de tokenizacion: util para ejercicios de formacion donde se debe construir un tokenizador propio antes de entrenar un transformer pequeño con `vocab_size=32000` sobre el mismo corpus.
- Validacion de implementaciones de BPE: sirve como referencia para comparar merges, round-trip encode/decode y manejo de `<|endoftext|>` frente a implementaciones propias o a `tiktoken` con el vocabulario de GPT-2.
- Preprocesado de datasets de texto web en ingles: ideal para proyectos de investigacion academica que necesiten un tokenizador compacto y con licencia MIT sobre OpenWebText.
- Tokenizacion consistente en experimentos de scaling laws: al usar un vocabulario fijo de 32000 entrenado sobre el corpus objetivo, evita el sesgo que introduce reutilizar tokenizadores entrenados en otros dominios.
- Docencia y evaluacion: los archivos `vocab.json` y `merges.txt` permiten inspeccionar los merges aprendidos y estudiar como evoluciona el vocabulario con `vocab_size` distinto.
- Separacion de documentos en corpus concatenados: el tratamiento de `<|endoftext|>` como split token permite trocear un fichero de texto en documentos antes de codificar y reproducir la convencion de GPT-2.
- Pruebas unitarias de librerias de tokenizacion propias: el artefacto incluye un ejemplo de uso con `BPETokenizer.from_file(...)` que puede servir como fixture en tests de regresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (no requiere GPU para codificar/decodificar; usa CPU).
- GPU recomendadas: no aplica; el tokenizador es un componente de CPU y no ejecuta operaciones tensoriales.
- Encaje en GPU de consumo: irrelevante; no hay modelo neuronal asociado.
- Opciones de despliegue: solo libreria Python (`cs336_basics.bpe.tokenizer.BPETokenizer`). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI porque no existe un modelo de pesos que servir.
- Latencia y throughput: no disponibles; dependeran del tamaño del texto, del `cache_size` y de los `num_workers` del proceso que lo invoque. En el entrenamiento, la configuracion usa 8 chunks y 4 workers con un corpus sample de OpenWebText.

## Comparativa con modelos similares

| Aspecto | `soumitrapy/owt_tokenizer` | `gpt2` (tokenizador de OpenAI) | `EleutherAI/gpt-neo` (tokenizador) | `meta-llama/Llama-3` (tokenizador) |
|---|---|---|---|---|
| Tipo | BPE con regex tipo GPT-2 | BPE con regex GPT-2 | BPE con regex GPT-2 | BPE tipo SentencePiece |
| Tamano de vocabulario | 32000 | 50257 | 50257 | 128256 |
| Corpus de entrenamiento | `stanford-cs336/owt-sample` | web en ingles | Pile | multilingue |
| Licencia | MIT | MIT | Apache-2.0 (modelo); tokenizador segun repo | Llama 3 Community License |
| Idiomas | no disponible (dominio ingles) | ingles | mayoritariamente ingles | multilingue |
| Parametros del modelo | no aplica (solo tokenizador) | no aplica | no aplica | no aplica |
| Contexto | no aplica | no aplica | no aplica | no aplica |

El modelo mas cercano en tamaño de vocabulario es el de GPT-2 (50257) aunque la tokenizacion usa un regex de splits muy similar. El tokenizador de Llama-3 tiene un vocabulario 4x mayor y soporte multilingue, con licencia mas restrictiva y sin pipeline de entrenamiento abierto.

## Limitaciones y advertencias

- No hay evidencia de evaluacion de calidad de tokenizacion (por ejemplo, tasa de compresion o tokens por palabra sobre un conjunto de test).
- La model card mezcla valores distintos de `num_chunks` (8 en los settings, 64 en el comando), por lo que la configuracion exacta del artefacto publicado no es verificable.
- El corpus de entrenamiento (`owt-sample` de stanford-cs336) es un subconjunto de OpenWebText, con predominio de ingles y texto web ruidoso; el comportamiento fuera de ese dominio no esta documentado.
- No se especifica la normalizacion Unicode ni la version de la regex `\p{L}`/`\p{N}` usada, que pueden variar entre versiones de la libreria `regex`.
- La licencia MIT del repositorio no se acompana de un aviso explicito sobre el uso comercial; a nivel tecnico, el tokenizador es un artefacto derivado del corpus `owt-sample`, cuyo terminos de uso deben revisarse por separado.
- No existe modelo neuronal asociado; no debe presentarse en comparativas como «modelo» sino como componente de preprocesado.
- El ejemplo de uso depende del paquete `cs336_basics`, que no esta publicado en PyPI segun la informacion disponible; hay que instalarlo desde el repositorio de GitHub.
- Las capacidades se limitan al ingles en la practica; el soporte real para otros idiomas es no disponible y previsiblemente pobre.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/soumitrapy/owt_tokenizer
- Dataset: https://huggingface.co/datasets/stanford-cs336/owt-sample
- Codigo fuente: https://github.com/soumitrapy/cs336_assignment1-basics/tree/dev
- Referencia del curso CS336 (asignacion 1): https://stanford-cs336.github.io/spring2024/
- Modelo/ tokenizador de referencia GPT-2 para comparacion: https://huggingface.co/openai-community/gpt2

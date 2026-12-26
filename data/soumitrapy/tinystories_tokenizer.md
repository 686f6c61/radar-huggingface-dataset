# soumitrapy/tinystories_tokenizer

## Resumen

`soumitrapy/tinystories_tokenizer` es un tokenizador BPE (Byte Pair Encoding) entrenado desde cero sobre el corpus TinyStories (`roneneldan/TinyStories`), un conjunto de historias cortas sinteticas generadas por GPT-4 con vocabulario deliberadamente reducido. Lo publica el usuario `soumitrapy` como artefacto de la asignatura Stanford CS336 (Assignment 1: Basics), por lo que su proposito principal es educativo y de validacion de implementaciones propias de tokenizadores.

No es un modelo de lenguaje: no contiene pesos de red neuronal ni realiza generacion de texto. Se distribuye unicamente como los ficheros `vocab.json` y `merges.txt`, que deben cargarse con la clase `BPETokenizer` del repositorio `cs336_basics` del propio autor. El vocabulario es de 10.000 tokens, incluyendo un unico token especial `<|endoftext|>`.

Su interes practico es limitado fuera de contextos docentes o de investigacion sobre preprocesamiento: sirve como referencia de un pipeline BPE reproducible (pretokenizacion con regex tipo GPT-2, 12 chunks, 4 workers, unos 3-4 minutos de entrenamiento) y como tokenizador de juguete para experimentar con modelos pequenos sobre TinyStories. No hay pipeline declarado, idiomas declarados ni descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (Byte Pair Encoding) con pretokenizacion por regex; no es un modelo neuronal |
| Parametros totales | no disponible (no es un modelo de parametros) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (el corpus TinyStories es principalmente ingles) |
| Licencia | mit |
| Formato de pesos | `vocab.json` y `merges.txt` (formato BPE textual/JSON, no safetensors ni GGUF) |

Parametros adicionales del tokenizador:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 10.000 tokens |
| Tokens especiales | `<|endoftext|>` |
| Split token | `<|endoftext|>` |
| Patron de pretokenizacion | `'(?:[sdmt]|ll|ve|re)| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+` |
| Chunks de entrenamiento | 12 |
| Workers | 4 |
| Tiempo de entrenamiento | ~3-4 minutos |

## Arquitectura y entrenamiento

El artefacto es un tokenizador BPE implementado en Python dentro del paquete `cs336_basics` (modulo `cs336_basics.bpe.train`). El entrenamiento se ejecuta con `num_workers=4`, `num_chunks=12` y `vocab_size=10000` sobre el fichero `TinyStoriesV2-GPT4-train.txt`, con el patron de pretokenizacion de estilo GPT-2 indicado en la model card. El resultado son dos ficheros: `vocab.json` (mapa token-id) y `merges.txt` (lista ordenada de fusiones BPE).

No hay red neuronal, ni fases de RLHF/DPO, ni decodificacion especulativa. La unica innovacion tecnica respecto a una implementacion de referencia es el propio pipeline reproducible: entrenamiento paralelizado por chunks, cache de tokenizacion configurable (`cache_size=2048` en el ejemplo de uso) y un patron de pretokenizacion que separa contracciones, palabras, numeros, signos y espacios de forma consistente con los tokenizadores tipo GPT.

Nota: la model card muestra dos bloques de metadatos `datasets:` contradictorios; uno apunta a `roneneldan/TinyStories` y otro a `stanford-cs336/owt-sample`. El titulo y el comando de entrenamiento confirman que el corpus efectivamente usado es TinyStories.

## Capacidades

- Tokenizacion BPE de texto en ingles (vocabulario de 10.000 tokens) mediante `BPETokenizer.from_file`.
- Segmentacion determinista con pretokenizacion por regex compatible con el esquema de GPT-2.
- Gestion de un token especial de fin de documento (`<|endoftext|>`) usado tambien como separador de documentos.
- Cache de tokenizacion opcional (`cache_size`) para acelerar codificacion repetida.
- No realiza generacion de texto, razonamiento, codigo, matematicas ni vision: no dispone de pesos neuronales.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas de facto al ingles, idioma del corpus TinyStories.

## Casos de uso

- Docencia y practicas de NLP: sirve para validar una implementacion propia de BPE frente a una referencia funcional entrenada con los mismos hiperparametros, comparando `vocab.json` y `merges.txt` generados por el alumno.
- Entrenamiento de modelos pequenos sobre TinyStories: proporciona un tokenizador acorde al dominio y al tamano de vocabulario (10.000 tokens) para modelos de juguete de tipo transformer con presupuesto reducido.
- Pruebas unitarias de pipelines de preprocesamiento: al ser pequeno y rapido de cargar, es adecuado como fixture en tests de carga, cache y serializacion de tokenizadores.
- Experimentos de eficiencia de tokenizacion: permite medir longitud media de secuencia y numero de tokens por palabra sobre TinyStories frente a tokenizadores generalistas como GPT-2, para estudiar el impacto del vocabulario en el coste de entrenamiento.
- Reproduccion de resultados academicos: el comando exacto de entrenamiento documentado permite regenerar el artefacto bit a bit en entornos con `uv`, util para replicar experimentos de la asignatura CS336.
- Demos de laboratorio sobre procesamiento de lenguaje: integrar el tokenizador y un modelo diminuto permite montar ejemplos didacticos completos de tokenizacion, entrenamiento e inferencia sin dependencias de modelos preentrenados grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento documentado es el tiempo de entrenamiento del tokenizador: aproximadamente 3-4 minutos con 12 chunks y 4 workers.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador es CPU-only y su huella en memoria es de unos pocos MB (10.000 entradas en `vocab.json` y las fusiones de `merges.txt`).
- GPU recomendadas: no aplica. CPU estandar suficiente tanto para tokenizar como para entrenar (entrenamiento en ~3-4 minutos).
- Cabe en cualquier consumer GPU o incluso sin GPU: no requiere acelerador.
- Opciones de despliegue: carga mediante la clase `BPETokenizer` del repositorio `cs336_basics`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma publicada; el ejemplo de uso activa `cache_size=2048`, lo que indica que se espera reutilizacion de codificaciones en cargas repetidas.

## Comparativa con modelos similares

| Aspecto | tinystories_tokenizer | Tokenizador GPT-2 (vocab 50.257) | Tokenizador Llama 3 (vocab 128.256) |
|---|---|---|---|
| Tipo | BPE, 10.000 tokens | BPE, 50.257 tokens | BPE con tiktoken, 128.256 tokens |
| Corpus de entrenamiento | TinyStories | WebText | Corpus multilingue masivo |
| Licencia | MIT | MIT (artefacto GPT-2) | Licencia Llama |
| Formato | `vocab.json` + `merges.txt` | `vocab.json` + `merges.txt` | ficheros tiktoken |
| Uso previsto | Docencia / modelos de juguete | Uso general | Uso general en modelos Llama |
| Disponibilidad | Hugging Face, 0 descargas | Ampliamente distribuido | Ampliamente distribuido |
| Rendimiento comparado | no disponible | no disponible en la fuente | no disponible en la fuente |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas de razonamiento, codigo o matematicas.
- Vocabulario muy reducido (10.000 tokens): produce secuencias mas largas que tokenizadores generalistas y penaliza texto fuera de dominio.
- Entrenado sobre TinyStories, historias sinteticas en ingles generadas por GPT-4: sesgo hacia ese estilo narrativo simple; su comportamiento sobre texto tecnico, codigo o idiomas distintos del ingles no esta documentado.
- Idiomas soportados no declarados en Hugging Face; las etiquetas no incluyen `language`.
- Sin pipeline declarado en Hugging Face: no se puede cargar con `AutoTokenizer` de forma estandar.
- Licencia MIT: permite uso comercial sin restricciones, pero al tratarse de un artefacto de practicas academicas no hay garantias de mantenimiento ni soporte.
- Riesgo de alucinacion: no aplica directamente (no genera texto), pero si se combina con modelos pequenos entrenados sobre TinyStories, esos modelos heredan el domino limitado del tokenizador.
- La model card contiene metadatos incoherentes de `datasets:` (TinyStories y `stanford-cs336/owt-sample`), lo que conviene verificar antes de reproducir el entrenamiento.
- Repositorio con 0 descargas y creado en 2026-12-23: sin comunidad ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/soumitrapy/tinystories_tokenizer
- Codigo fuente: https://github.com/soumitrapy/cs336_assignment1-basics/tree/dev
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Ficheros directos:
  - https://huggingface.co/soumitrapy/tinystories_tokenizer/resolve/main/vocab.json
  - https://huggingface.co/soumitrapy/tinystories_tokenizer/resolve/main/merges.txt
- Dataset citado en metadatos: https://huggingface.co/datasets/stanford-cs336/owt-sample

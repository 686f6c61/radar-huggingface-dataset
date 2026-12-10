# ypsilon-lab/mlx-bpe

## Resumen

`mlx-bpe` es una librería de entrenamiento e inferencia de tokenizadores Byte-Level BPE implementada con kernels Metal personalizados para Apple Silicon, sobre el framework MLX. La desarrolla ypsilon-lab y se publica bajo licencia Apache 2.0. No es un modelo de lenguaje, sino una infraestructura de tokenización: entrena vocabularios BPE directamente en la GPU Metal de los chips Apple (M-series) y exporta el resultado con interoperabilidad bit a bit con los formatos `.tiktoken` de OpenAI y `tokenizer.json` de HuggingFace.

El problema que aborda es la falta de herramientas de entrenamiento BPE nativas para Apple Silicon: hasta ahora, entrenar un tokenizador implicaba usar la implementación Rust de HuggingFace `tokenizers` (compilada para CPU) o recurrir a `tiktoken`, que no incluye entrenador público. `mlx-bpe` ofrece un entrenador completo escrito en Python más Metal Shading Language, sin necesidad de toolchain C++/Rust, que exporta directamente a ambos ecosistemas.

La relevancia actual es doble: por un lado, permite entrenar tokenizadores personalizados en hardware Apple con calidad de compresión idéntica a la de la implementación Rust de referencia; por otro, el runtime de codificación resultante alcanza 78,65 MB/s (19,15M tokens/s) al cargarse desde `tiktoken`, y 41,75 MB/s (10,17M tokens/s) al cargarse desde `tokenizers`, con paridad exacta verificada. La librería se presenta como una pieza de infraestructura para pipelines de preprocesado de datos y entrenamiento de modelos en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Level BPE con 4 kernels Metal personalizados (count_pairs, extract_candidates, apply_merges, compact_words) |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo generativo) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (el tokenizador es agnostico al idioma; los benchmarks usan corpus multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; exporta `.tiktoken` y `tokenizer.json` |

## Arquitectura y entrenamiento

El entrenamiento BPE se descompone en cuatro kernels Metal: (1) `mlx_bpe_count_pairs`, que cuenta pares de tokens adyacentes mediante una tabla hash lock-free en GPU con CAS débil tolerante a colisiones espurias; (2) `mlx_bpe_extract_candidates`, que compacta candidatos por umbral en una sola pasada sin ordenación completa; (3) `mlx_bpe_apply_merges`, que aplica fusiones en paralelo por palabra con caché L1 y complejidad O(1) de izquierda a derecha; y (4) `mlx_bpe_compact_words`, que compacta periódicamente la tabla CSR de palabras eliminando las de longitud 1.

El empaquetado de pares usa tokens `uint16` y claves `uint32` con la fórmula `((a << 16) | b) + 1`, lo que soporta hasta 65.536 tokens de vocabulario total (65.520 IDs BPE más 16 tokens especiales) usando átomos nativos de 32 bits en Metal (`atomic_compare_exchange_weak_explicit` y `atomic_fetch_add_explicit`), sin colisión con el centinela `0` en bytes NUL. La estrategia de fusión combina un prefijo exacto secuencial (por defecto 512 fusiones, verificado bit a bit idéntico al BPE CPU de libro de texto) con un loteado disjunto de pares mutuamente excluyentes dentro del 96% del máximo global, matemáticamente garantizado como conmutativo con las fusiones secuenciales. El corpus de entrenamiento es aportado por el usuario; los benchmarks usan 26,22 MB multilingües con regex Unicode de Llama-3, normalización NFC y `min_frequency=2`.

## Capacidades

- Entrenamiento de tokenizadores BPE en GPU Metal de Apple Silicon, sin toolchain C++/Rust.
- Exportación a `.tiktoken` (formato OpenAI) y a `tokenizer.json` (HuggingFace) con interoperabilidad bit a bit.
- Carga de vocabularios existentes en formato `.tiktoken` (por ejemplo `o200k_base`) y en formato HuggingFace.
- Presets de regex de pre-tokenización: `llama3`, `cl100k`, `o200k`, `gpt2`, o regex personalizada.
- Normalización configurable (NFC o bytes UTF-8 crudos).
- Runtime de codificación nativo en Python más MLX con caché LRU caliente.
- API `encode_mlx` que devuelve tensores `mx.int32` directamente, sin conversión intermedia.
- Control fino del algoritmo: `exact_merges_prefix`, `max_batch_size`, `batch_count_ratio`, `min_frequency`.
- No incluye generación de texto, razonamiento, visión, tool calling ni capacidades de agente: es exclusivamente infraestructura de tokenización.

## Casos de uso

- Entrenamiento de tokenizadores de dominio en Mac: un equipo que prepara un corpus especializado (código, textos legales, documentación médica) puede entrenar un BPE de 32K o 48K vocabulario directamente en la GPU del Mac, sin depender de clústeres con GPU NVIDIA ni de compilar Rust.
- Preprocesado de datasets para entrenamiento de LLM: el tokenizador exportado a `.tiktoken` se carga en `tiktoken` con 78,65 MB/s y 19,15M tokens/s, suficiente para tokenizar corpus de varios GB en minutos en una sola máquina.
- Sustitución de `tiktoken` en pipelines existentes: al cargar el `.tiktoken` exportado, la paridad es exacta (100% en 400/400 documentos), por lo que se puede reemplazar el tokenizador de referencia sin recalcular datasets ya tokenizados.
- Integración con `mlx-lm`: el `tokenizer.json` exportado se carga en `tokenizers` a 41,75 MB/s (10,17M tokens/s) y es compatible con el ecosistema de entrenamiento e inferencia de MLX en Apple Silicon.
- Investigación sobre algoritmos BPE: el entrenador completo cabe en unas 150 líneas de Metal más Python, lo que permite modificar la política de fusión, el criterio de frecuencia o el esquema de batching sin recompilar dependencias nativas.
- Tokenización de baja latencia en aplicaciones locales: la API `encode_mlx` procesa lotes de 64 documentos de 2.590 tokens en 16,28 ms devolviendo tensores MLX listos para alimentar un modelo, útil en asistentes o herramientas locales que necesitan tokenizar en el mismo proceso que la inferencia.
- Generación de vocabularios multilingües: los benchmarks usan corpus multilingües con regex Llama-3 y normalización NFC, y la calidad de compresión (bytes/token y fertilidad) coincide con la referencia Rust hasta tres decimales.

## Benchmarks y rendimiento

Entrenamiento BPE (Apple M4 Pro, 48 GB de memoria unificada, MLX 0.32.5, corpus de 26,22 MB):

| Vocabulario | Fusión GPU `mlx-bpe` | Extremo a extremo | Velocidad | HF `tokenizers` (Rust CPU) | Calidad `mlx-bpe` (B/tok / Fert) | Calidad HF Rust (B/tok / Fert) |
|---:|---:|---:|---:|---:|---:|---:|
| 16.384 | 3,18 s | 3,83 s | 5.071 fusiones/s | 1,07 s | 3,987 / 1,640 | 3,987 / 1,640 |
| 32.768 | 4,42 s | 5,06 s | 7.356 fusiones/s | 1,38 s | 4,568 / 1,431 | 4,567 / 1,432 |
| 49.152 | 5,67 s | 6,31 s | 8.631 fusiones/s | 1,54 s | 4,948 / 1,321 | 4,949 / 1,321 |

Escalado a corpus de producción de 3,0 GB (1.499.875 fragmentos únicos, 13,31M tokens de byte iniciales): 48K vocabulario en 8,94 s de fusión GPU (5.469 fusiones/s); 64K vocabulario en 32,76 s (1.992 fusiones/s, con GPU compartida).

Codificación (400 documentos multilingües no vistos, 1,31 MB, ~319K–357K tokens):

| Backend | Formato | Throughput | Tokens/s | Paridad |
|---|---|---:|---:|---|
| `tiktoken` cargando `.tiktoken` de `mlx-bpe` | `.tiktoken` (Rust) | 78,65 MB/s | 19,15M tok/s | 100% exacta |
| `tiktoken` (`o200k_base`) | `.tiktoken` (Rust) | 75,01 MB/s | 20,50M tok/s | Referencia |
| HF `tokenizers` cargando JSON de `mlx-bpe` | `tokenizer.json` (Rust) | 41,75 MB/s | 10,17M tok/s | 100% exacta (400/400) |
| Runtime nativo `mlx-bpe` (LRU caliente) | Python + MLX | 12,80 MB/s | 3,12M tok/s | 100% exacta vs HF |
| `mlx-bpe` cargando `o200k_base.tiktoken` (LRU caliente) | `.tiktoken` (Python) | 9,95 MB/s | 2,72M tok/s | 100% exacta vs `tiktoken` (100/100) |
| `mlx-bpe` `encode_mlx` (64 docs, `[64, 2590]`) | Tensor MLX GPU | 16,28 ms | — | Tensores MLX directos |

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (M-series) con soporte Metal; los benchmarks se ejecutaron en un M4 Pro con 48 GB de memoria unificada.
- No requiere GPU NVIDIA ni CUDA; no funciona en x86 ni en GPUs discretas.
- Memoria: no se publican cifras de VRAM/memoria unificada mínima; el corpus de 3,0 GB con 13,31M tokens iniciales se procesó en un M4 Pro de 48 GB.
- Despliegue: instalación vía `pip install -e ".[interop]"`; runtime nativo en Python más MLX, o exportación a `tiktoken`/`tokenizers` para su uso en cualquier plataforma.
- Latencia: `encode_mlx` procesa un lote de 64 documentos de 2.590 tokens en 16,28 ms; el entrenamiento de 48K vocabulario sobre corpus de 26 MB tarda 6,31 s extremo a extremo.
- Throughput de codificación: hasta 19,15M tokens/s vía `tiktoken` y 10,17M tokens/s vía `tokenizers`.
- No se publican requisitos para GPU de datacenter (A100, H100) porque la librería no las soporta.

## Comparativa con modelos similares

| Herramienta | Tipo | Entrenamiento en GPU | Exportación `.tiktoken` | Exportación `tokenizer.json` | Licencia | Throughput de codificación |
|---|---|---|---|---|---|---|
| `mlx-bpe` | BPE en Metal/MLX | Sí (Apple Silicon) | Sí, paridad exacta | Sí, paridad exacta | Apache 2.0 | 78,65 MB/s (vía `tiktoken`) |
| HF `tokenizers` | BPE en Rust/CPU | Sí (CPU) | No nativo | Sí | Apache 2.0 | 41,75 MB/s (benchmark propio) |
| `tiktoken` | BPE en Rust | No (solo runtime) | Sí | No | MIT | 75,01 MB/s (`o200k_base`) |
| SentencePiece | BPE/unigram en C++ | Sí (CPU) | No | Conversión externa | Apache 2.0 | no disponible en la información |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de visión, audio ni tool calling.
- Solo funciona en Apple Silicon con Metal; no hay soporte para CUDA, ROCm ni CPU x86.
- En entrenamiento de pequeños a medianos, la implementación Rust de HuggingFace sigue siendo más rápida en CPU (1,07 s frente a 3,83 s para 16K vocabulario) porque el lanzamiento de kernels Metal domina el prefijo exacto de 512 pasos (~2,5 s).
- El vocabulario máximo está limitado a 65.536 tokens totales (65.520 IDs BPE más 16 especiales) por el empaquetado `uint16`/`uint32`.
- En el escalado a 64K vocabulario sobre 3,0 GB, el rendimiento cae a 1.992 fusiones/s cuando la GPU se comparte con otras tareas.
- La model card no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no aplican a un tokenizador; la calidad de compresión depende del corpus de entrenamiento aportado por el usuario.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con las obligaciones habituales de atribución y aviso de cambios.
- Proyecto con 0 descargas y 0 likes en HuggingFace en el momento de la consulta; madurez y soporte comunitario no verificables.
- No se publican resultados de benchmarks en la información disponible más allá de los recogidos en la model card.

## Enlaces

- HuggingFace: https://huggingface.co/ypsilon-lab/mlx-bpe
- Código de kernels: `src/mlx_bpe/kernels.py` (referenciado en la model card)
- Resultados de benchmarks: `benchmarks/results.json` (referenciado en la model card)
- Gráfico de benchmarks: `benchmarks/mlx_bpe_benchmarks.svg` (referenciado en la model card)
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios externos ni demos.

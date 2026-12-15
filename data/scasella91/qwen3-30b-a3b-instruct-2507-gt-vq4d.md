# scasella91/Qwen3-30B-A3B-Instruct-2507-GT-VQ4D

## Resumen

`scasella91/Qwen3-30B-A3B-Instruct-2507-GT-VQ4D` es una exportación cuantizada del modelo Qwen3-30B-A3B-Instruct-2507 (MoE de 30.5B parámetros totales y 3.3B activos) mediante un esquema propio de cuantización vectorial en retícula 4D denominado GT-VQ4D (codebook `s127_beta` con rotación por bloques `R128`). El resultado ocupa 8.404 GiB en disco, lo que equivale a 2.364 bits por peso y una reducción de 6.77× frente a los 56.873 GiB de la versión BF16 del modelo base.

El paquete incluye un runtime de inferencia nativo para Apple Silicon sobre MLX Metal y un servidor HTTP/SSE compatible con la API de OpenAI embebido en el propio repositorio. Su relevancia radica en que permite ejecutar un MoE de 30B con calidad cercana al BF16 (178/200 frente a 177/200 en una suite bloqueada de 200 ítems) en Macs de 16 GB de memoria unificada, un escenario donde la cuantización 4-bit estándar de MLX (16.0 GiB) no cabe.

El autor reporta 67.59 tok/s de decodificación a contexto 128 y 41.52 tok/s a contexto 4096 en un M4 Pro de 24 GB, con un pico de 9.001 GiB de memoria Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en transformer (familia Qwen3-MoE) |
| Parametros totales | 30.5B (heredados del modelo base Qwen3-30B-A3B-Instruct-2507) |
| Parametros activos | 3.3B (heredados del modelo base) |
| Longitud de contexto | No disponible explícitamente en la información; el runtime se ha probado hasta 4096 tokens |
| Tipos de cuantizacion | GT-VQ4D (cuantización vectorial en retícula 4D, 2.364 bpw efectivos, codebook `s127_beta`, rotación `R128`) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (50 shards, máximo 183.04 MiB por shard), librería MLX |

## Arquitectura y entrenamiento

El modelo es una exportación cuantizada del Qwen3-30B-A3B-Instruct-2507, un transformer con mezcla de expertos (MoE) de 30.5B parámetros totales y 3.3B activos. La cuantización GT-VQ4D sustituye la cuantización escalar uniforme por una cuantización vectorial sobre una retícula 4D con un codebook de tipo `s127_beta` y una rotación por bloques `R128` aplicada antes de cuantizar. El autor no detalla el proceso de entrenamiento del codebook ni si hubo ajuste fino posterior; el modelo base sí es un instruct fine-tune, pero no se especifican en la información disponible los datos de entrenamiento, el número de tokens ni si se empleó RLHF o DPO.

La innovación técnica principal es el runtime Metal fusionado que acompaña a los pesos, junto con un mecanismo de residencia paginada de expertos `Hot-36 + LRU-6` que reduce la memoria residente a 3.211 GiB (3.237 GiB activos en GPU) con 0/0 cambios de precisión en una comprobación de 32 ítems. El modelo se empaqueta en 50 shards de safetensors compatibles con Safari/OPFS.

## Capacidades

- Generación de texto conversacional en modo instruct.
- Razonamiento de múltiples pasos y matemáticas (evaluado en GSM8K dentro de la suite del autor).
- Generación de código (evaluado en MBPP con sandbox Python aislado).
- Conocimiento general y respuesta a preguntas (evaluado en MMLU y ARC).
- Tool calling / function calling en formato JSON (40/40 en la suite de herramientas del autor).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think: no confirmado explícitamente en la información disponible.
- Servidor HTTP/SSE compatible con OpenAI incluido en el repositorio para despliegue local.

## Casos de uso

- Asistente conversacional local en Mac de 16 GB: el modelo cabe en 8.4 GiB de disco y ronda 9 GiB de pico Metal, por lo que puede ejecutarse en equipos Apple Silicon con memoria unificada de 16 GB donde una cuantización 4-bit estándar (16.0 GiB) no entra. Adecuado para chat multi-turno con contexto de hasta 4K tokens.
- Generación de código en estación de trabajo: el modelo obtiene 29/40 en MBPP sanitizado y 40/40 en tool-JSON, por lo que puede integrarse en asistentes de código locales que invocan herramientas externas mediante function calling.
- Automatización de tareas con agentes: el soporte de tool calling en JSON y el razonamiento multi-paso permiten construir agentes que encadenan llamadas a APIs locales sin salir del equipo.
- Evaluación y prototipado de cuantizaciones: el repositorio incluye los receipts del shootout de 8 modelos con KL exacta frente al profesor, lo que lo convierte en una referencia reproducible para comparar esquemas de cuantización sub-3 bpw.
- Despliegue de un endpoint compatible con OpenAI en red local: el servidor HTTP/SSE embebido permite sustituir llamadas a la API de OpenAI por un endpoint local en aplicaciones existentes sin cambiar el cliente.
- Investigación sobre cuantización vectorial en retícula: el codebook `s127_beta`, la rotación `R128` y el mecanismo `Hot-36 + LRU-6` son piezas reutilizables para experimentos de compresión de MoE en hardware Apple.
- Razonamiento matemático de nivel escolar: con 56/60 en GSM8K, el modelo es adecuado para tutores o asistentes de resolución de problemas aritméticos en local.

## Benchmarks y rendimiento

Suite bloqueada de 200 ítems (5 dominios) y KL exacta frente al profesor (`16 × 512`, vocabulario 151.936), según los receipts del autor:

| Modelo | Disco (GiB) | Suite 200 | Precisión | Teacher KL | ARC | GSM8K | MBPP | MMLU | Tool |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GT-VQ4D (este repo) | 8.404 | 178/200 | 89.0% | 0.2202 | 31/32 | 56/60 | 29/40 | 22/28 | 40/40 |
| Unsloth UD-IQ1_S | 8.424 | 173/200 | 86.5% | 0.2882 | 31/32 | 58/60 | 26/40 | 18/28 | 40/40 |
| MLX uniform 2-bit | 8.895 | 33/200 | 16.5% | 2.5190 | 21/32 | 0/60 | 1/40 | 11/28 | 0/40 |
| EXL3 2.5bpw_H6 (CUDA) | 9.609 | 177/200 | 88.5% | 0.1127 | 31/32 | 55/60 | 31/40 | 20/28 | 40/40 |
| Unsloth UD-IQ2_XXS | 9.632 | 175/200 | 87.5% | 0.1444 | 31/32 | 57/60 | 27/40 | 20/28 | 40/40 |
| Unsloth UD-Q2_K_XL | 10.978 | 172/200 | 86.0% | 0.1104 | 31/32 | 57/60 | 26/40 | 18/28 | 40/40 |
| MLX uniform 3-bit | 12.448 | 170/200 | 85.0% | 0.4091 | 31/32 | 55/60 | 28/40 | 16/28 | 40/40 |
| BF16 profesor | 56.873 | 177/200 | 88.5% | 0.0000 | 31/32 | 58/60 | 29/40 | 19/28 | 40/40 |

Rendimiento en Apple M4 Pro de 24 GB (mediana de 3 ejecuciones, batch 1):

| Fase y contexto | tok/s | Metal activo (GiB) | Pico Metal (GiB) |
|---|---:|---:|---:|
| decode_128 | 67.59 | 8.428 | 8.582 |
| prefill_512 | 282.74 | 8.451 | 8.691 |
| prefill_2048 | 255.57 | 8.592 | 8.760 |
| decode_4096 | 41.52 | 8.802 | 9.001 |

Paridad H100: 17/20 en Mac frente a 17/20 en H100, con 0/0 flips emparejados y 85.0% de texto idéntico byte a byte.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8.43 GiB activos y 8.58 GiB de pico a contexto 128; 8.80 GiB activos y 9.00 GiB de pico a contexto 4096.
- GPU recomendadas: Apple Silicon (M4 Pro de 24 GB verificado por el autor); el autor indica que está dimensionado para Macs de 16 GB en contextos cortos y medios.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada de 16 GB o superior. No hay kernel CUDA/Triton fusionado en esta release.
- Opciones de despliegue: runtime MLX Metal propio incluido en el repositorio, con servidor HTTP/SSE compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 67.59 tok/s de decodificación a contexto 128 y 41.52 tok/s a contexto 4096 en M4 Pro de 24 GB; prefill de 282.74 tok/s para 512 tokens y 255.57 tok/s para 2048 tokens.
- Modo de residencia paginada de expertos `Hot-36 + LRU-6`: 3.211 GiB residentes y 3.237 GiB activos en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Suite 200 | Teacher KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GT-VQ4D (este repo) | 30.5B totales / 3.3B activos | no disponible (probado a 4096) | 178/200 | 0.2202 | Apache 2.0 | MLX Metal en Apple Silicon |
| Unsloth UD-IQ1_S | 30.5B / 3.3B | no disponible | 173/200 | 0.2882 | Apache 2.0 | GGUF, runtime llama.cpp |
| EXL3 2.5bpw_H6 | 30.5B / 3.3B | no disponible | 177/200 | 0.1127 | Apache 2.0 | CUDA, sin runtime Metal oficial |
| BF16 profesor | 30.5B / 3.3B | no disponible | 177/200 | 0.0000 | Apache 2.0 | safetensors, MLX/CUDA |

Frente a UD-IQ1_S, de tamaño casi idéntico (8.424 GiB), GT-VQ4D mejora la precisión en 5 ítems y reduce la KL un 23.6%. Frente a EXL3 2.5bpw_H6, este último logra aproximadamente la mitad de KL (0.1127 frente a 0.2202) pero ocupa 1.21 GiB más y carece de runtime Metal oficial.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; al derivar del Qwen3-30B-A3B-Instruct-2507, hereda los del modelo base.
- Riesgo de alucinación: no se han publicado métricas de fidelidad factual en la información disponible.
- Idiomas: la model card no declara lista de idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-30B-A3B-Instruct-2507.
- Runtime limitado: solo se incluye kernel Metal fusionado para Apple Silicon; no hay kernel CUDA/Triton en esta release.
- Formato propietario: GT-VQ4D no es un formato estándar de llama.cpp, vLLM ni Ollama, por lo que la portabilidad a otros runtimes requiere conversión o implementación del codebook.
- Contexto: el autor solo reporta pruebas hasta 4096 tokens; no se especifica la longitud máxima de contexto soportada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación externa independiente de los resultados reportados.
- Las métricas de benchmarks provienen de los receipts del propio autor; no se han verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/scasella91/Qwen3-30B-A3B-Instruct-2507-GT-VQ4D
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Receipts del shootout (referenciados en la model card): `receipts/shootout_report.json`
- Verificación en pesos reales (referenciada): `receipts/real_weights_mac.md`
- Benchmark Metal (referenciado): `receipts/metal_bench_synthetic.md`

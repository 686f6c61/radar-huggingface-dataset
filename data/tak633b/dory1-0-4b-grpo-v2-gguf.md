# tak633b/dory1.0-4b-grpo-v2-gguf

## Resumen

Dory 1.0-4B GRPO v2 (GGUF) es un ajuste fino del modelo base NVIDIA Nemotron-Labs Dory 1.0-4B, desarrollado por el usuario tak633b y publicado en Hugging Face el 21 de diciembre de 2026. Se trata de una versión cuantizada en formato GGUF de una arquitectura de transformer recurrente (*looped transformer*) de 3.975.229.440 parámetros (aproximadamente 4B), orientada a generación de texto en japonés e inglés con énfasis en programación.

El modelo aplica dos etapas de entrenamiento adicionales: un SFT con LoRA en BF16 (r=16, alpha=32, 2.699 muestras filtradas) sobre datos de programación, MemT/Sleep y defensa contra inyección de prompts generados con DeepSeek-V4.1-Flash, y una etapa posterior de GRPO (RLVR) con recompensas deterministas basadas en ejecución de `assert` en Python y una penalización explícita contra la fuga de caracteres CJK no incluidos en CP932.

Su relevancia inmediata reside en la distribución optimizada para Apple Silicon Metal (Q5_K_M y Q4_K_M, con todos los vectores de escala 1D promovidos de BF16 a F32) y en los lanzadores de un clic para macOS y Windows que compilan `llama-server` desde el fork `brianchmielNV/llama.cpp`, además de la innovación de *Adaptive-k* (cambio dinámico del número de bucles de inferencia mediante una compuerta de parada semántica de 641 KB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer recurrente con múltiples bucles de inferencia) |
| Parametros totales | 3.975.229.440 (~4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (valor de ejemplo en la CLI de `llama-server`) |
| Tipos de cuantizacion | Q5_K_M (5.58 BPW) y Q4_K_M (4.88 BPW) |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | nvidia-open-model-license (licencia de modelo abierto de NVIDIA) |
| Formato de pesos | GGUF (llama.cpp); el modelo base está en BF16 safetensors |

## Arquitectura y entrenamiento

El modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16` emplea una arquitectura de *looped transformer*: el mismo bloque de transformador se ejecuta repetidamente sobre el estado recurrente (un `last_loop` KV cache), de manera que el número de bucles `k` es un hiperparámetro de inferencia ajustable (k=1, 2, 4 o adaptativo). El ajuste de tak633b se construyó en dos fases: SFT con LoRA en BF16 (rango 16, alpha 32) sobre 2.699 muestras filtradas que mezclan datos de programación, MemT/Sleep y defensa frente a inyección de prompts generados con DeepSeek-V4.1-Flash, junto con instrucciones limpias en japonés (la pérdida de validación descendió de 1.0089 a 0.7318); y GRPO (RLVR) con `k=2` y etiquetas think desactivadas, usando recompensas deterministas de ejecución (`assert` de Python) y una penalización estricta contra caracteres CJK fuera de CP932, logrando un 0% de fuga de caracteres CJK no deseados en todas las evaluaciones.

La cuantización GGUF incorpora una optimización específica: los 217 vectores de escala 1D de Dory (`residual_alpha`, `attn_qk_scale`, `attn_gate_scale`, `ffn_*_scale`, `output_scale`) se promovieron de BF16 a F32 (+2 MB, sin pérdida), eliminando 675 divisiones de grafo CPU↔Metal por token, lo que supone una aceleración aproximada de 5,6 veces en Apple Silicon y compatibilidad plena con CUDA, Vulkan y CPU en Windows. Además, `dory-runner v1.1.0+` introduce *Adaptive-k*: una compuerta de parada semántica de 641 KB (AUROC 0.945) sobre el estado recurrente de 2560 dimensiones decide por token si ejecutar `k=1` (≈78% de tokens confiados) o `k=2` (≈22%, avg_k = 1.218).

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Programación: generación y corrección de código Python, con datos de entrenamiento verificados mediante ejecución de pruebas (`assert`).
- Razonamiento matemático básico (el conjunto de evaluación incluía 10 problemas de matemáticas).
- Número dinámico de bucles de inferencia (`k` fijo o adaptativo) para intercambiar velocidad y precisión por token.
- Defensa frente a inyección de prompts (incluida la gestión correcta de correos que contienen intentos de inyección).
- Tareas de MemT/Sleep según la terminología del conjunto de entrenamiento del modelo.
- Compatible con la API OpenAI de `llama-server` (`/v1`).

## Casos de uso

- Asistente de programación Python en local para portátiles Apple Silicon: con Q5_K_M (2.6 GiB) y decodificación a 102.9 tok/s (k=1) o 57.8 tok/s (k=2) en M5 Max, es viable mantener un servidor `llama-server` con contexto de 8192 tokens y uso interactivo.
- Generación de código asistida con validación ejecutable: dado que parte del entrenamiento GRPO usó recompensas de ejecución de `assert` sobre código Python, encaja en pipelines donde se generan funciones y se valida con conjuntos de pruebas antes de aceptar la salida.
- Chat de atención al cliente en japonés: el ajuste SFT con instrucciones limpias en japonés y la penalización de fuga CJK (0% en evaluaciones) reduce el riesgo de mezclar kanjis chinos o caracteres no CP932 en respuestas de producción.
- Despliegue en entornos Windows sin GPU dedicada o con GPU heterogénea: los binarios `dory-runner` ofrecen variantes CUDA 12.4, Vulkan y CPU AVX2, permitiendo servir el modelo mediante una interfaz web local o la API OpenAI en máquinas con 8-16 GB.
- Filtrado y resumen seguro de correos con posibles inyecciones de prompt: el modelo se entrenó específicamente para no rechazar tareas legítimas de resumen cuando el contenido incluye intentos de inyección, con una tasa de acierto de 5/6 frente a 4/6 en la versión v1.
- Inferencia con presupuesto de cómputo ajustable: mediante `--override-kv dory.num_loops=int:2` o el modo Adaptive-k, se puede escoger un perfil más rápido (k=1, 110.6 tok/s en Q4_K_M) o más preciso (k=2, 25/35 en el benchmark retenido frente a 22/35 con k=2 fijo en Adaptive-k), útil en tareas por lotes o entornos interactivos con distinta latencia objetivo.

## Benchmarks y rendimiento

Los datos provienen de la evaluación del autor en Apple M5 Max con Metal, `brianchmielNV/llama.cpp` (commit 98a74c97), temperatura 0 y un conjunto retenido de japonés y Python (35 preguntas: 25 de código y 10 de matemáticas).

| Modelo | Tamaño | Decode k=1 | Decode k=2 (por defecto) | Decode Adaptive-k (th=0.95) | Decode k=4 | JA / MemT / Inyección | CJK no CP932 | Retenido 35 (Código 25 + Mate 10) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v1 (Q5_K_M) | 2.8 GiB | — | 57.6 tok/s | — | — | 4 / 6 | 0 | — (Código 20/25) |
| v2 (Q5_K_M) | 2.6 GiB | 102.9 tok/s | 57.8 tok/s | — | 12.2 tok/s | 5 / 6 | 0 | Código 19/25 |
| v2 (Q4_K_M) | 2.3 GiB | 110.6 tok/s | 66.5 tok/s | 80.1 tok/s (+20.5%) | 16.2 tok/s | 5 / 6 | 0 | 25 / 35 (vs k=2: 22/35) |

Notas adicionales proporcionadas: la compuerta Adaptive-k (`AUROC 0.945`) consigue +20,5% de velocidad de decodificación en Metal y +3/35 de precisión en el conjunto retenido respecto a k=2 fijo; la sección en japonés del README menciona 112.6 tok/s (k=1) y 66.9 tok/s (k=2) para Q4_K_M, cifras ligeramente distintas a las de la tabla (110.6 y 66.5 tok/s). No se publicaron resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 5,3 GB; el archivo Q5_K_M pesa 2,6 GiB y Q4_K_M 2,3 GiB, por lo que con la caché KV de contexto (8192 tokens) el uso de memoria es aproximadamente el tamaño del archivo más una fracción proporcional al contexto.
- GPU recomendadas: Apple Silicon de la serie M (evaluado en M5 Max con Metal); en Windows, las variantes CUDA 12.4 (GPU NVIDIA RTX), Vulkan (AMD/Intel/NVIDIA) y CPU AVX2.
- Cabe en GPU de consumo: según el autor, Q4_K_M está indicado para portátiles y Mac de 8 GB y 16 GB (un 16% más rápido en decodificación que Q5_K_M).
- Opciones de despliegue: `llama-server` (binarios precompilados de `brianchmielNV/llama.cpp`), con lanzadores de un clic en `tak633b/dory-runner` (macOS arm64 y Windows x64 CUDA/Vulkan/CPU), o CLI manual con `-ngl 99 -c 8192 --override-kv dory.num_loops=int:2 --jinja --port 8080`.
- Latencia y rendimiento estimados: en M5 Max, 102,9-110,6 tok/s con k=1, 57,8-66,5 tok/s con k=2, 80,1 tok/s con Adaptive-k y 12,2-16,2 tok/s con k=4.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | Rendimiento medido | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| dory1.0-4b-grpo-v2 (Q5_K_M) | ~4B | Looped transformer | 8192 (ejemplo CLI) | 102,9 tok/s k=1; 57,8 tok/s k=2; Código 19/25 | ja, en | nvidia-open-model-license | GGUF en Hugging Face |
| dory1.0-4b-grpo (v1, Q5_K_M) | ~4B | Looped transformer | no disponible | 57,6 tok/s k=2; JA/MemT/Inyección 4/6; Código 20/25 | ja, en | derivado de NVIDIA | GGUF en Hugging Face |
| NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 | ~4B | Looped transformer | no disponible | no disponible | no disponible | nvidia-open-model-license | BF16 safetensors en Hugging Face |

No hay datos publicados de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el autor señala un riesgo de fuga de caracteres CJK no incluidos en CP932 (chino) en modelos base similares; en esta versión el autor reporta 0% en sus evaluaciones, pero la mitigación depende de la penalización de entrenamiento y no hay datos independientes.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual; el modelo está entrenado principalmente para japonés, código y tareas específicas, y un tamaño de ~4B limita el conocimiento general.
- Limitaciones de contexto e idioma: solo japonés e inglés; el contexto de ejemplo es 8192 tokens, aunque la longitud máxima real no está especificada en la información proporcionada.
- Restricciones de licencia: se distribuye bajo nvidia-open-model-license, derivada de un modelo de NVIDIA; es necesario revisar los términos exactos antes de uso comercial, ya que algunos modelos de NVIDIA open model incluyen condiciones específicas.
- Caveats de producción: la aceleración en Apple Silicon depende de la promoción de escalas 1D a F32 y de binarios concretos (`brianchmielNV/llama.cpp`, commit 98a74c97); el funcionamiento de `--override-kv dory.num_loops` y Adaptive-k depende de esa build y de `dory-runner v1.1.0+`. Las cifras de velocidad del README difieren ligeramente entre la tabla (110,6/66,5 tok/s) y la sección japonesa (112,6/66,9 tok/s). El modelo no es un ajuste genérico de NLP: está especializado en japonés, programación Python y defensa de inyección, por lo que puede degradarse en otras tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tak633b/dory1.0-4b-grpo-v2-gguf
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Versión anterior (v1): https://huggingface.co/tak633b/dory1.0-4b-grpo-gguf
- Lanzadores y binarios (releases): https://github.com/tak633b/dory-runner/releases/latest
- Repositorio de lanzadores: https://github.com/tak633b/dory-runner
- Fork de llama.cpp utilizado: https://github.com/brianchmielNV/llama.cpp (commit 98a74c97)

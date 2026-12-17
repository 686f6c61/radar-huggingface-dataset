# precisit/Qwen4-35B-A3B-MLX-Mixed-3.66bpw

## Resumen

Qwen4-35B-A3B-MLX-Mixed-3.66bpw es una cuantización mixta en formato MLX del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario precisit para su ejecución en Apple Silicon. El checkpoint original es un modelo MoE (mixture of experts) con torre de visión, y esta variante aplica una asignación de bits no uniforme (entre 2 y 8 bits por tensor) guiada por un análisis de sensibilidad KL-Fisher en BF16 completo, con el objetivo de reducir el error de cuantización frente a una cuantización uniforme de 4 bits.

La relevancia de esta ficha radica en que demuestra una técnica práctica de cuantización consciente de la sensibilidad: el "spine" computacional siempre activo (atención, expertos compartidos, `lm_head`, `hyper_connection`, `linear_attn`) recibe 5-8 bits, mientras que la tabla de embeddings n-grama de 20,48B parámetros (36,9% de los pesos) se comprime a 2 bits por ser ~1.000× menos sensible por byte. El resultado ocupa 24,23 GiB en disco (5 shards) y cabe residente en Macs de 32 GB, con una opción de streaming desde SSD NVMe que reduce el uso de RAM a ~16,64 GiB.

El paquete incluye la torre de visión en BF16 sin cuantizar (333 tensores, 446,6M parámetros), los pesos de la cabeza MTP y una tabla PLE n-grama de 128 shards con cuantización uniforme `2@32` verificada como bit-exacta frente a la carga residente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (lenguaje + visión), con `hyper_connection`, `linear_attn` (DeltaNet), atención dispersa y tabla de embeddings n-grama PLE; familia `qwen4_moe` |
| Parametros totales | 56.823.261.843 en el checkpoint completo (incluye 20,5B de tabla n-grama y 0,45B de torre de visión); el nombre "35B" es el del modelo upstream |
| Parametros activos | No disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | No disponible de forma explícita; se menciona soporte para "ultra-long context" mediante streaming SSD-PLE |
| Tipos de cuantizacion | Mixta afín por tensor: `2@128` (1), `2@32` (128), `3@128` (38), `3@64` (10), `4@128` (35), `4@64` (17), `5@64` (102), `6@64` (178), `8@32` (54), `8@64` (61); media efectiva 3,663 bits/parámetro |
| Idiomas soportados | No disponibles (los benchmarks de perplejidad usan EN y SV) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5 shards, 26.015.453.016 bytes (24,23 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con componentes híbridos: bloques de `hyper_connection` de 4 flujos, capas de `linear_attn` basadas en DeltaNet con proyecciones `in_proj_a`/`in_proj_b`, atención dispersa con indexador, routers MoE con compuertas de expertos compartidos, y una tabla de embeddings n-grama PLE (probablemente "positional language embedding" o similar) de 20,48B parámetros. La torre de visión es un componente separado de 446,6M parámetros en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo upstream.

La innovación técnica de esta variante es la asignación de bits guiada por sensibilidad: se midió la divergencia KL-Fisher en BF16 completo sobre los 624 tensores cuantizables del tower de lenguaje, revelando un rango de sensibilidad de ~1.000× por byte. El spine siempre activo (4,1% de los parámetros: `hyper_connection` 0,61%, `self_attn` 0,49%, `shared_expert` 0,23%, `lm_head` 0,92%, `linear_attn` 1,81%) concentra el 79-85% del error de cuantización uniforme a 4 bits, por lo que se protege con 5-8 bits. La tabla n-grama (36,9% de los pesos) se comprime a 2 bits. Se mantienen en BF16 los routers MoE, las compuertas de expertos compartidos, los pesos de inyección de bloque `hyper_connection`, `in_proj_a`/`in_proj_b` de DeltaNet, el indexador de atención dispersa, las normas, las conv1d y los buffers hash n-grama en I64. La tabla PLE usa `2@32` uniforme y se verificó streaming SSD bit-exacto (`max_abs_diff = 0.0`).

## Capacidades

- Generación de texto y razonamiento, con soporte de `enable_thinking` y `reasoning_effort` en la plantilla de chat.
- Comprensión de imágenes y vídeo (pipeline `image-text-to-text`, torre de visión BF16 intacta).
- Generación de código: el benchmark HumanEval+ reporta 90,85% (n=164, p=0,049).
- Razonamiento matemático: se reporta GSM8K (n=200), aunque el valor no está disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente, aunque el modelo base Qwen4 lo suele incluir.
- Capacidades multilingües: no disponibles; los benchmarks de perplejidad cubren EN y SV.
- Cabeza MTP (multi-token prediction) incluida en los pesos (4@64), aunque `mlx-vlm` la descarta al cargar.
- Streaming de la tabla PLE n-grama desde SSD NVMe para contexto largo.

## Casos de uso

- Inferencia local en Mac de 32 GB: el modelo cabe residente (~23,78 GiB de RAM de carga) con ~8 GiB de margen, permitiendo ejecutar un MoE multimodal de 56,8B parámetros en hardware de consumo Apple Silicon sin GPU dedicada.
- Procesamiento de documentos con imágenes en contexto largo: activando el streaming SSD-PLE (`2@32`), la RAM baja a ~16,64 GiB de carga y ~18,24 GiB a 1,6k de contexto, lo que permite ventanas extensas en Macs de 32 GB para tareas de OCR, resumen de PDFs escaneados o análisis de capturas.
- Asistente de código en local: con HumanEval+ de 90,85% y perplejidad de código de 3,062 (frente a 3,836 del 4-bit uniforme), es adecuado para autocompletado y generación de funciones en entornos de desarrollo sin conexión.
- Análisis de imagen para accesibilidad o catalogación: la torre de visión BF16 sin cuantizar permite describir imágenes, extraer texto de capturas y clasificar contenido visual sin pérdida adicional por cuantización en la parte visual.
- Evaluación de técnicas de cuantización: el paquete sirve como referencia reproducible para investigar asignación de bits por sensibilidad (KL-Fisher, RDO minimax multi-eje EN+Código+Matemáticas) y comparar frente a cuantizaciones uniformes 4-bit.
- Despliegue en pipelines de CI/CD para revisión de código: el soporte de la plantilla `reasoning_effort` permite ajustar el esfuerzo de razonamiento según el tipo de tarea, reduciendo latencia en revisiones simples.
- Experimentación con MTP y decodificación especulativa: los pesos de la cabeza MTP están incluidos, lo que facilita probar decodificación multi-token en entornos de investigación.

## Benchmarks y rendimiento

| Metrica | Full-BF16 (105 GiB) | 4-bit uniforme (`4@64`, 29,6 GiB texto) | Este modelo | Delta vs 4-bit uniforme |
|---|---:|---:|---:|---:|
| KL verdadera `KL(p_BF16 \|\| q)` (32.768 tok held-out) | 0,00000 | 0,39077 | 0,18562 | -52,5% (2,11× menor, p=0,0001, 60/64 victorias) |
| Acuerdo Top-1 con BF16 | 100,00% | 77,96% | 84,40% | +6,44 pp |
| Perplejidad chat held-out (169 docs, 217k tok, EN+SV) | — | 10,6896 (8,25 EN / 12,05 SV) | 9,7420 (7,57 EN / 10,95 SV) | -0,9476 |
| Perplejidad código held-out (8,2k tok) | 2,968 | 3,836 | 3,062 | -0,774 |
| GSM8K (n=200) | — | — | valor no disponible en la información proporcionada | — |
| HumanEval+ (n=164, p=0,049) | — | — | 90,85% | — |

Mediciones realizadas en Mac mini M5 Pro (64 GB, macOS 27, límite cableado 56 GB), `mlx 0.32.5`, `mlx-vlm bb224121`, decodificación greedy (`reasoning_effort=low`, `max_tokens=2048`). Los 2.415 tensores del tower de lenguaje se verificaron byte-idénticos al build text-only confirmado.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~23,78 GiB de RAM de carga en modo residente; ~16,64 GiB de carga y ~18,24 GiB a 1,6k de contexto con streaming SSD-PLE activado.
- GPU recomendadas: Apple Silicon (Mac mini M5 Pro de 64 GB usado en las mediciones); no se reportan pruebas en GPU NVIDIA/AMD porque el formato MLX está orientado a Apple Silicon.
- Cabe en consumer GPU: sí, en Macs de 32 GB (con ~8 GiB de margen en modo residente) y en Macs de 64 GB. No se dispone de datos para GPUs de consumo tipo RTX 4090.
- Opciones de despliegue: `mlx-vlm` (commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1` o superior) con `mlx 0.32.5`; comando `python -m mlx_vlm.generate --model precisit/Qwen4-35B-A3B-MLX-Mixed-3.66bpw --image photo.jpg --prompt "..." --max-tokens 512`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint MLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de sistema: en macOS, activar `ulimit -n 4096` antes de cargar el modo streaming SSD-PLE (128 shards abren 384 handles mmap, por encima del `ulimit -n 256` por defecto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Mixed-3.66bpw (este) | 56,8B totales (20,5B n-grama, 0,45B visión), 3,663 bpw efectivos | No disponible | KL 0,18562; HumanEval+ 90,85%; PPL chat 9,7420 | Apache 2.0 | MLX, 24,23 GiB, 5 shards |
| Qwen4-35B-A3B (base, BF16) | 56,8B totales | No disponible | Referencia BF16 (KL 0) | Apache 2.0 | safetensors BF16, ~105 GiB |
| Cuantización uniforme 4-bit (`4@64`) del mismo base | 56,8B totales | No disponible | KL 0,39077; PPL chat 10,6896; PPL código 3,836 | Apache 2.0 | ~29,6 GiB (solo texto) |
| Otros modelos MoE de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a variantes del mismo modelo base porque la información proporcionada no incluye referencias a alternativas de otros fabricantes con arquitectura y tamaño equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al ser una cuantización del modelo upstream, hereda los del base Qwen4-35B-A3B, que no se detallan.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad factual; la cuantización mixta reduce el error de cuantización (KL 0,18562 frente a 0,39077 del 4-bit uniforme), pero no elimina el riesgo inherente al modelo base.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada; los benchmarks de perplejidad cubren EN y SV, pero no se confirma el conjunto completo de idiomas soportados. El streaming SSD-PLE requiere `ulimit -n 4096` en macOS y añade latencia de acceso a disco.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir su propia licencia (no verificada aquí más allá de la etiqueta apache-2.0).
- Caveats para producción: el checkpoint está en formato MLX y requiere `mlx-vlm` con soporte `qwen4_moe` (commit `bb224121` o posterior); no es portable directamente a vLLM, llama.cpp ni Ollama. La cabeza MTP se incluye pero `mlx-vlm` la descarta al cargar. El nombre "35B" no refleja el tamaño real del checkpoint (56,8B parámetros), lo que puede confundir en planificación de recursos. La cuantización mixta usa 10 configuraciones de bits distintas, lo que puede complicar la portabilidad a otros runtimes de cuantización.
- Verificación de reproducibilidad: los benchmarks se midieron en un único Mac mini M5 Pro; no hay datos de otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-3.66bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio `mlx-vlm` (commit de referencia): https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Visualización de asignación de bits (TensorLens): https://tensorlens.dev/precisit/Qwen4-35B-A3B-MLX-Mixed-3.66bpw
- Imagen de asignación de bits: https://og.tensorlens.dev/cards/og-v1/precisit/Qwen4-35B-A3B-MLX-Mixed-3.66bpw/cdd304c6c368877f1d07a15aea1eac157fe5d7d2.png

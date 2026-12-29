# precisit/Dory2.0-4B-MLX-Mixed-4.70bpw

## Resumen

Dory2.0-4B-MLX-Mixed-4.70bpw es una cuantización mixta en formato MLX del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por precisit el 26 de diciembre de 2026. El modelo base es un transformer híbrido "looped" de 4.116 millones de parámetros con 14 capas de entrada, 24 capas recurrentes compartidas que se ejecutan entre 1 y 4 veces por token, y 14 capas de salida. Esta versión cuantizada está pensada para Apple Silicon (MLX) y ocupa 2,25 GiB de pesos, con un presupuesto efectivo de 4,70 bits por peso.

La relevancia de esta ficha está en cómo el autor afrontó el problema de cuantizar un modelo con capas recurrentes compartidas: como el núcleo recurrente se ejecuta 4 veces por token cuando `k = 4`, el error de cuantización se compone de forma recursiva. La herramienta SegKGB v2.5 calibra los 263 módulos cuantizables con repetición exacta del prefijo multi-loop, protege las proyecciones de control y gating en BF16, y reparte bits de forma no uniforme (combinaciones de 2, 3, 4, 5 y 6 bits, más mxfp4) mediante programación dinámica y búsqueda minimax de tres ejes.

La ficha disponible solo incluye el inglés como idioma declarado, licencia OpenMDW-1.1, y está orientada a inferencia en Mac con 8 GB de RAM o más. Incluye métricas de fidelidad frente a BF16 (KLD, Top-1, PPL) y de rendimiento elástico (`k = 1..4`) medidas en un Apple M5 Pro, aunque la información proporcionada se corta antes de completar la tabla de throughput.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido "looped": 14 capas de entrada, 24 capas recurrentes compartidas ejecutadas k = 1..4 veces, 14 capas de salida; Householder-3 Gated DeltaProduct, NoPE GQA y MLP relu² |
| Parámetros totales | 4.116.202.816 |
| Parámetros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (las pruebas de fidelidad se hicieron sobre 16.352 tokens, pero no se declara un máximo de contexto) |
| Tipos de cuantización | Mezcla mixta: 2@64, 3@128, 3@64, 4@128, 4@64, 5@64, 6@64, mxfp4@32; promedio efectivo de 4,70 bpw |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (license_link: https://openmdw.ai/license/1-1/) |
| Formato de pesos | MLX safetensors (librería mlx, pipeline mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base, NVIDIA-Nemotron-Labs-Dory2.0-4B, emplea una arquitectura "looped" en la que un bloque recurrente de 24 capas compartidas se aplica repetidamente entre las capas de entrada y salida, con un número de iteraciones k ajustable en inferencia de 1 a 4. El bloque combina capas de atención con GQA sin posicional (NoPE), mecanismo Gated DeltaProduct con transformaciones Householder de grado 3, y una MLP con activación relu². Los módulos `loop_conditioning` (adapter_gate, beta_head, gamma_head, gate_head, down_proj, up_proj) y `loop_seam` condicionan el estado entre iteraciones. El número de parámetros totales es de 4.116.202.816.

Sobre esta versión no hay datos de entrenamiento, token count, dataset ni procesos de RLHF/DPO disponibles en la información proporcionada. La cuantización se realizó con la herramienta `smt` de Precisit (SegKGB v2.5, `k = 4` loop-aware) sobre la revisión `d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be` del BF16. Se calibraron los 263 módulos cuantizables (incluidos `embed_tokens`, `lm_head`, `mixer.z_proj` y `loop_conditioning.{down_proj,up_proj}`) con repetición exacta de prefijos multi-loop; 205 proyecciones sensibles de control y 306 tensores estructurales (convoluciones rank-3, RMSNorms, vectores 1D y biases) se mantuvieron en BF16. El reparto de bits se resolvió con programación dinámica competida GCD no gruesa y búsqueda minimax en tres ejes, con ratios competitivos de 1,0218 (en), 1,0216 (code) y 1,0213 (math).

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento matemático y de código (declarado como dominios de calibración y evaluación junto con inglés y `recent2026`).
- Razonamiento elástico: el número de iteraciones k = 1..4 ajusta la precisión de razonamiento a cambio de latencia, sin añadir parámetros.
- Cuantización mixta compatible con Apple Silicon vía `mlx` y `mlx-vlm` (>= 0.8.6) como librería de despliegue.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible de forma explícita, aunque el razonamiento elástico es aplicable.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: etiquetas think y modo de razonamiento thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente local en Mac con 8 GB de RAM: es el caso central del modelo; los 2,25 GiB de pesos y 3,67 GiB de pico de RAM encajan en un Mac de 8 GB, con 40,6 tok/s en decodificación con k = 4 y 97,1 tok/s con k = 1.
- Generación de código en estación local: el dominio `code` obtiene los mejores resultados de fidelidad del modelo (KLD 0,05963, Top-1 89,92 %), adecuado para completado y revisión de código en entornos sin acceso a GPU.
- Redacción y resumen de textos en inglés: el dominio `en` alcanza KLD 0,08198 y Top-1 84,66 %, suficiente para tareas de texto generalimente.
- Prototipado de aplicaciones con MLX y `mlx-vlm`: ideal para desarrolladores en Apple Silicon que integren generación de texto junto a módulos de visión del mismo ecosistema.
- Evaluación de cuantizaciones y despliegue en el borde: servir como referencia del escalón de menor huella de la familia SegKGB (junto a las versiones 5,65, 6,80 y 8,76 bpw) para decidir el compromiso entre fidelidad y tamaño.
- Asistente personal conversacional en portátil sin conexión: el modelo está diseñado para ejecutarse localmente, manteniendo confidencialidad de los datos.
- Razonamiento en dos niveles: con k = 1 para respuestas rápidas y k = 4 para tareas más exigentes, sin cambiar de peso ni de GPU.

## Benchmarks y rendimiento

No hay una tabla propia de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son de fidelidad frente al BF16 de referencia (16K tokens, 4 dominios, k = 4, Apple M5 Pro 64 GB). Se presentan tal como aparecen en la model card.

| Modelo | Payload | BPW ef. | KLD medio ↓ | KLD P99 ↓ | Top-1 ↑ | PPL | Pico RAM (k = 4) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dory2.0-4B-BF16 (ref.) | 7,67 GiB | 16,00 | 0,00000 | 0,0000 | 100,00 % | no disponible | 8,76 GiB |
| Dory2.0-4B-4bit uniforme | 2,71 GiB | 5,65 | 0,08349 | 0,6866 | 85,55 % | no disponible | 4,08 GiB |
| Dory2.0-4B-NVFP4 | 3,26 GiB | 6,80 | 0,03534 | 0,3741 | 91,26 % | no disponible | no disponible |
| Dory2.0-4B-MLX-Mixed-4.70bpw (este) | 2,25 GiB | 4,70 | 0,11036 | 0,9710 | 84,02 % | 11,3692 | 3,67 GiB |
| Dory2.0-4B-MLX-Mixed-5.65bpw | 2,71 GiB | 5,65 | 0,03730 | 0,4011 | 90,87 % | no disponible | 4,09 GiB |
| Dory2.0-4B-MLX-Mixed-6.80bpw | 3,26 GiB | 6,80 | 0,00758 | 0,0764 | 95,65 % | no disponible | 4,64 GiB |
| Dory2.0-4B-MLX-Mixed-8.76bpw | 4,20 GiB | 8,76 | 0,00141 | 0,0107 | 97,97 % | no disponible | 5,52 GiB |

Desglose de fidelidad del 4.70bpw por dominio (KLD medio / Top-1):

| Dominio | KLD medio | Top-1 |
|---|---:|---:|
| en | 0,08198 | 84,66 % |
| code | 0,05963 | 89,92 % |
| recent2026 | 0,09550 | 87,16 % |
| sv | 0,20435 | 74,34 % |

Otros datos: P50 KLD 0,04770, P99.9 KLD 2,6928; payload exacto de tensores 2.415.856.256 bytes (4,6953 bpw efectivos sobre 4.116.202.816 parámetros); ratio competitivo minimax: en 1,0218, code 1,0216, math 1,0213; identidad de tokenizador 20/20 (100 % round-trip exacto). La información proporcionada se corta al llegar a la tabla de throughput elástico (`k = 1..4`), aunque en el texto se citan 97,1 / 40,6 tok/s de decodificación para `k = 1 / 4` y prefill de 978 tok/s con k = 4 en Apple M5 Pro 64 GB, `mlx 0.33.0`, `mlx-vlm 0.8.6`, prompt de 1078 tokens y 128 tokens de generación.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pesos de 2,25 GiB; pico de RAM de 3,67 GiB con k = 4.
- GPU/SoC recomendados: Apple Silicon con 8 GB de memoria unificada o más; las medidas oficiales se hicieron en un Apple M5 Pro de 64 GB. No es compatible de forma nativa con CUDA ni con GPUs NVIDIA, A100, H100 o RTX 4090, al ser formato MLX.
- Cabe en GPU de consumo: no aplica a GPUs NVIDIA; sí cabe en cualquier Mac con 8 GB o más.
- Opciones de despliegue: `mlx` 0.33.0 y `mlx-vlm` >= 0.8.6. El modelo base NVFP4 no es nativo en `mlx-vlm`; esta versión sí. No está disponible para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: teóricos de 97,1 tok/s (k = 1) y 40,6 tok/s (k = 4) en decodificación, con prefill de 978 tok/s (k = 4) en Apple M5 Pro; el resto de la tabla de throughput elástico no está disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad / KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B-MLX-Mixed-4.70bpw (este) | 4,116 B | no disponible | KLD 0,11036 / Top-1 84,02 % | OpenMDW-1.1 | Hugging Face, MLX Apple |
| Dory2.0-4B-MLX-Mixed-5.65bpw | 4,116 B | no disponible | KLD 0,03730 / Top-1 90,87 % | OpenMDW-1.1 | Hugging Face, MLX Apple |
| Dory2.0-4B-4bit uniforme (nativ-community) | 4,116 B | no disponible | KLD 0,08349 / Top-1 85,55 % | no disponible | Hugging Face, MLX (no confirmado) |
| Dory2.0-4B-NVFP4 (NVIDIA) | 4,116 B | no disponible | KLD 0,03534 / Top-1 91,26 % | no disponible | Hugging Face, NVFP4 (no nativo en mlx-vlm) |

Comparado con la cuantización uniforme de 4 bits, esta versión ocupa bastante menos (2,25 GiB frente a 2,71 GiB) a cambio de peor fidelidad (KLD medio 0,11036 frente a 0,08349). Frente a las versiones 5,65 y 6,80 bpw de la misma familia, esta es la más ligera y rápida, a costa de ser la menos fiel. No se comparan benchmarks cognitivos clásicos con otros modelos similares porque no están disponibles en la información.

## Limitaciones y advertencias

- Solo inglés declarado: el dominio `sv` obtiene la peor fidelidad del modelo (KLD 0,20435, Top-1 74,34 %), lo que sugiere degradación importante fuera del inglés y del código.
- Fidelidad limitada: es la versión menos precisa de la familia, con P99 KLD de 0,9710 y PPL de 11,3692, así que puede introducir errores en tareas de razonamiento o matemáticas exigentes.
- Alucinaciones: no hay evaluaciones de factualidad ni de tasa de alucinación en la información proporcionada; los KLD de dominio no sustituyen a este tipo de evaluación.
- No hay información de contexto máximo, ventana deslizante, composición de entrenamiento ni sesgos conocidos.
- Solo es ejecutable con MLX en Apple Silicon: no funciona en CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Requiere `mlx-vlm` >= 0.8.6 y `mlx` 0.33.0; el modelo base NVFP4 no es nativo en `mlx-vlm`, mientras que esta cuantización sí.
- Licencia OpenMDW-1.1 con restricciones no detalladas en la información; revisar los términos antes de uso comercial.
- El tamaño de parámetros de la model card (4.116.202.816) no está verificado; no se debe inferir VRAM a partir de él.
- Los puntos de cuantización 2@64 y 3@128/3@64 en 16 y 21 módulos puedan degradar casos límite de código o matemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Dory2.0-4B-MLX-Mixed-4.70bpw
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Colección Dory2.0-4B MLX (SegKGB): https://huggingface.co/collections/precisit/dory20-4b-mlx-segkgb-6b2f543170350b9df507ec9f
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm

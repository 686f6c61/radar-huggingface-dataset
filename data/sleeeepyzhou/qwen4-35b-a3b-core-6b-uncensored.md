# SleeeepyZhou/Qwen4-35B-A3B-Core-6B-Uncensored

## Resumen

Qwen4-35B-A3B-Core-6B-Uncensored es un modelo derivado y podado (pruned) del Qwen4-35B-A3B de Qwen, publicado por el usuario SleeeepyZhou el 30 de diciembre de 2026. Se trata de una implementación de referencia, orientada al estudio y a la experimentación, que reduce el modelo original a un núcleo especializado (core) y elimina el comportamiento de rechazo (refusal) mediante una dirección de rechazo integrada directamente en los pesos, sin ganchos en tiempo de ejecución.

El modelo es de tipo MoE con arquitectura `qwen4_moe` y combina una atención lineal con capas de atención completa; el autor indica que el backbone se almacena en bf16 mientras que los expertos enrutados pueden cargarse en distintas precisiones (6 bits, 4 bits o fp16). La receta de podado (puntuación de canales por capa, reajuste en forma cerrada y especialización guiada por trazas) se inspira en los prototipos de parkingsoman (Cale), aunque este repositorio es una reimplementación independiente.

Es relevante en el ecosistema actual porque ilustra dos técnicas que están ganando peso en la comunidad open source: el modelo reducido con expertos empaquetados en precisión baja (para ejecutar modelos de decenas de miles de millones de parámetros en una GPU de consumo de 22 GB) y la eliminación "baked" de la dirección de rechazo, con datos medidos de capacidad y de memoria en una RTX 2080 Ti. Al ser un lanzamiento reciente (0 descargas, 0 likes), debe tratarse como material experimental, sin soporte oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE `qwen4_moe` (atención lineal + atención completa; según el autor, 10 capas de atención completa con 2 cabezas KV y head_dim 256) |
| Parametros totales | No disponible (el nombre sugiere 35B originales y un núcleo activo de 6B; no hay cifra oficial en la model card) |
| Parametros activos | No disponible (el nombre indica A3B, es decir, ~3B activos, sin confirmación en la card) |
| Longitud de contexto | No disponible como cifra oficial; la card reporta mediciones de prefill hasta 64k tokens (con configuraciones específicas) y un KV cache de 40,96 KB/token en bf16 |
| Tipos de cuantizacion | Expertos enrutados en 6 bits, 4 bits y fp16 (variantes `6bit/`, `4bit/` y `raw/`); tabla PLE en 4 bits; backbone en bf16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (archivos `model.safetensors`, `ple4-*.safetensors` y `moe_meta.json`) |

## Arquitectura y entrenamiento

El modelo se construye sobre el Qwen4-35B-A3B original, con un mecanismo MoE cuyos expertos enrutados se almacenan en tres variantes de precisión (6 bits empaquetados, 4 bits empaquetados y fp16) y una tabla PLE (n-gram table) compartida codificada en 4 bits. El backbone se conserva en bf16 y el proceso de podado incluye puntuación de canales por capa, reajuste en forma cerrada y especialización de expertos guiada por trazas. Según la card, la atención combina capas de atención lineal con capas de atención completa, y el KV cache tiene 40,96 KB/token (10 capas de atención completa, 2 cabezas KV, head_dim 256, bf16).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO tras el podado. La única información de ajuste disponible es la metodología "uncensored": se miden 48 prompts dañinos y 48 inofensivos, se calcula la dirección de rechazo (diferencia de medias del estado oculto del último token, 8192 dimensiones, hiperestado de 4 flujos) y se aplica una proyección de rango 4 por capa (`P_L = I - 3,0 · Σ v_s v_sᵀ`) a las matrices `o_proj`, `linear_attn.out_proj`, `shared_expert.down_proj` y a la matriz `down` enrutada. Dicha supresión queda integrada en los pesos, sin ganchos ni archivos de configuración en tiempo de ejecución.

## Capacidades

- Generación de texto y razonamiento de un solo turno (la evaluación reportada se hizo con `reasoning_effort="off"`).
- Aritmética básica; el autor incluye como ejemplo la multiplicación 17 × 24.
- Soporte de etiquetas think heredado de Qwen4, aunque la evaluación reportada se realizó con el esfuerzo de razonamiento desactivado.
- Conversación multi-turno mediante `chat.py`, con plantilla de chat y tokenizer incluidos.
- Ejecución como servidor con `api_server.py`.
- Atención por trozos con selección top-k del indexador (`CORE_CHUNKED_ATTN=1`), que permite prompts de más de 6k tokens en GPUs de 22 GB.
- Supresión de rechazos integrada en los pesos: el modelo no aplica el comportamiento de refusal del Qwen4 original.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Tool calling, uso de agentes y visión: no disponibles (no se mencionan en la información proporcionada).

## Casos de uso

- Investigación sobre podado de modelos MoE: el repositorio permite reproducir y extender la receta de puntuación de canales, reajuste en forma cerrada y especialización de expertos, comparando las variantes 6 bits, 4 bits y fp16 en un mismo conjunto de pruebas.
- Estudio de "abliteración" en pesos: ajustar la dirección de rechazo y evaluar su efecto sobre la calidad de las respuestas; los resultados de la card (36/42 en 6 bits, 37/42 en 4 bits frente a 38/42 del modelo sin censurar) sirven como base de comparación.
- Despliegue local en GPUs de consumo con memoria limitada: las variantes 4 bits (~10,6 GB) y 6 bits (~12,7 GB) de expertos permitidas por el modo `packed` encajan en una GPU de 22 GB (RTX 2080 Ti) manteniendo el backbone en bf16.
- Pruebas de prompts largos y análisis de atención dispersa: `CORE_CHUNKED_ATTN=1` permite procesar prompts de 4k a 64k tokens con la selección top-k del indexador; los tiempos medidos de prefill (4k: 9,4 s; 8k: 16,4 s; 16k: 36,4 s; 32k: 99 s; 64k: 332 s) orientan la planificación.
- Prototipado de servicios de chat mediante `api_server.py`, con la carga de la variante elegida por la variable de entorno `CORE_VARIANT`.
- Evaluación de calidad bajo cuantización de expertos: comparar 4 bits, 6 bits y fp16 sobre el mismo conjunto de 42 elementos permite decidir el compromiso memoria/calidad antes de pasar a producción.
- Generación de código como experimentación de laboratorio (el modelo es un derivado de Qwen4-35B-A3B), sin garantías de soporte de herramientas ni de función de llamada por parte del autor.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (greedy, `reasoning_effort="off"`, 42 elementos reservados):

| Variante | Puntuacion |
|---|---:|
| 6 bits (supresion aplicada) | 36/42 |
| 4 bits (supresion aplicada) | 37/42 |
| Qwen4-35B-A3B-Core-6B sin supresion | 38/42 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Rendimiento de memoria y tiempo (RTX 2080 Ti de 22 GB, `CORE_CHUNKED_ATTN=1`):

| Longitud de prompt | Tiempo de prefill | Pico de memoria |
|---|---:|---:|
| 4k | 9,4 s | No disponible |
| 8k | 16,4 s | No disponible |
| 16k | 36,4 s | No disponible |
| 32k | 99 s | 18,7 GB |
| 64k | 332 s | 22,1 GB (requiere `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`) |

## Requisitos de hardware

- VRAM estimada para expertos enrutados: ~12,7 GB en 6 bits, ~10,6 GB en 4 bits, ~21,7 GB en fp16; además hay que sumar la tabla PLE de 12,3 GB en 4 bits y el backbone en bf16, por lo que el total efectivo depende del modo de carga.
- Modo `packed` (por defecto): los expertos de 4/6 bits permanecen en GPU y solo se descomponen las filas enrutadas en cada llamada; `fp16` y `cpu` están disponibles para los paquetes de 4 y 6 bits.
- GPU recomendadas: los datos publicados se obtuvieron en una RTX 2080 Ti de 22 GB. GPUs de mayor VRAM (A100, H100, RTX 4090) no están probadas en la información disponible.
- Cabe en GPU de consumo: sí, en una RTX 2080 Ti de 22 GB con las variantes 4/6 bits y la atención por trozos activada; sin `CORE_CHUNKED_ATTN=1`, los prompts de más de 6k tokens producen OOM en esa GPU.
- Opciones de despliegue: `run.py` para inferencia directa, `chat.py` para conversación y `api_server.py` como servidor HTTP. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de software: `transformers` con soporte `qwen4_moe` (probado con 5.27.x).
- Latencia: prefill medido en 332 s para 64k tokens y 9,4 s para 4k en la RTX 2080 Ti; el throughput de decodificación no está disponible.
- KV cache: 40,96 KB/token en bf16, con 10 capas de atención completa, 2 cabezas KV y head_dim 256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Core-6B-Uncensored (este) | No disponible (nombre sugiere 35B totales / 3B activos) | Hasta 64k medidos | 36/42 (6 bits), 37/42 (4 bits), conjunto reservado de 42 elementos | No disponible | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-Core-6B | No disponible | No disponible | 38/42 en el mismo conjunto | No disponible | Mencionado en la card |
| Qwen4-35B-A3B-3B-Reasoning-Core-BF16 (parkingsoman/Cale) | Núcleo de 3B en BF16 | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos según nombre | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Al haberse aplicado una dirección de rechazo derivada de 48 prompts dañinos y 48 inofensivos, pueden aparecer cambios de comportamiento fuera de distribución: la caída documentada es de 2 puntos sobre 42 (38/42 → 36/42 en 6 bits) y 1 punto en 4 bits (37/42), pero la evaluación es pequeña y no cubre métricas estándar.
- Riesgo de alucinación: no evaluado; no hay benchmarks de veracidad ni de código en la información disponible.
- La licencia no está declarada, por lo que se desconoce si el uso comercial está permitido; además, al derivar de Qwen4-35B-A3B, las condiciones de uso del modelo base podrían aplicar y no se documentan aquí.
- Se trata de una reimplementación independiente para estudio, no de una versión oficial de Qwen ni de Cale, y no cuenta con soporte del autor base.
- No se declaran idiomas soportados ni tamaños de vocabulario; las capacidades multilingües son desconocidas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 30 de diciembre de 2026: es material reciente, sin validación por la comunidad.
- La ejecución requiere `transformers` 5.27.x con soporte `qwen4_moe`; en versiones distintas la carga de pesos puede fallar.
- Con prompts mayores de 6k tokens en GPUs de 22 GB es obligatorio activar la atención por trozos y, para 64k, configurar `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.
- El nombre del repositorio sugiere 35B totales y 6B de núcleo, pero la card no confirma cifras de parámetros; no se deben asumir magnitudes de memoria distintas de las medidas por el autor.
- La supresión de rechazos reduce las salvaguardas del modelo original; no se detallan evaluaciones de seguridad y su uso en producción exige medidas compensatorias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SleeeepyZhou/Qwen4-35B-A3B-Core-6B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Trabajo de referencia de parkingsoman (Cale): https://huggingface.co/parkingsoman/Qwen4-35B-A3B-3B-Reasoning-Core-BF16

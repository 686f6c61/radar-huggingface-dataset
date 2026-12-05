# tahamajs/qwen-2.5-0.5b-flash-attention3-fp8-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-flash-attention3-fp8-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder por el operador `flash_attention3_fp8` de la librería NeuralOps, seguido de un proceso de destilación de conocimiento en dos etapas sobre WikiText-2. No es un modelo nuevo entrenado desde cero, sino un experimento de "cirugía de atención" que busca evaluar si un modelo compacto de 0,5B parámetros puede mantener capacidad de modelado de lenguaje tras reemplazar la mayoría de sus bloques de atención softmax por variantes aceleradas en FP8.

El modelo es relevante como banco de pruebas para quienes investigan atención subcuadrática, kernels acelerados y técnicas de destilación de representaciones ocultas en modelos pequeños. La topología híbrida 3:1 (18 capas transplantadas, 6 capas nativas GQA) intenta preservar cabezas de inducción y anclajes de recuperación global mientras se gana eficiencia en el resto. Sin embargo, la perplejidad final en WikiText-2 (426,76) está muy lejos del baseline del profesor (15,38), lo que indica que la destilación recupera solo parcialmente el comportamiento del modelo original.

El modelo tiene 535.364.224 parámetros reales en safetensors, contexto heredado de Qwen2.5 (no especificado en la model card), licencia MIT y está pensado exclusivamente para investigación y experimentación con kernels de atención, no para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con topología híbrida 3:1: 18/24 capas con `FlashAttention3FP8` + 6/24 capas con GQA softmax nativa |
| Parametros totales | 535.364.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | Pesos completos en FP16 (1021,18 MB) + adaptador; operador de atención en FP8 (e4m3fn) en GPUs Hopper |
| Idiomas soportados | Inglés (según metadatos); no se declaran otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `neuralops`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión oculta 896, 14 cabezas de query, 2 cabezas KV, dimensión por cabeza 64, RoPE con theta 1.000.000). Sobre esa base se aplica una "cirugía" determinista `hybrid_3_1`: las capas con índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] usan el operador `FlashAttention3FP8` envuelto en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] conservan la atención GQA softmax original como anclajes de enrutamiento contextual. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14, evitando proyecciones sin inicializar.

El operador `FlashAttention3FP8` usa kernels FlashAttention-3 en precisión FP8 (e4m3fn) sobre GPUs Hopper (SM 9.0+), con fallback a PyTorch SDPA en hardware anterior o CPU, y dispatch de tres niveles CUDA/Triton/PyTorch. Tras la cirugía, el modelo pasa por destilación de representaciones ocultas en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), con longitud de secuencia 512, batch 8 y acumulación de gradiente 4, sobre una RTX 3090 de 24 GB con 0 MB de VRAM del profesor gracias a la arquitectura de caché offline de NeuralOps. La etapa 1 (30% del presupuesto, 121 pasos) congela embeddings, MLPs y `lm_head`, entrenando solo atención y layernorms con AdamW (lr 2e-4, weight decay 0,01, clipping 1,0) y objetivo MSE de estados ocultos más 0,25·(1 - coseno). La etapa 2 (70%, 279 pasos) realiza destilación end-to-end de representaciones.

## Capacidades

- Generación de texto causal autoregresiva en inglés, heredada de Qwen2.5-0.5B.
- Soporte de atención causal con Grouped-Query Attention y RoPE.
- Compatible con decodificación autoregresiva estándar vía `transformers` una vez cargado el adaptador de NeuralOps.
- No se documenta soporte de tool calling, function calling ni agentes en la model card.
- No se documenta modo thinking, visión, audio ni otras capacidades especiales.
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.
- El modelo está orientado a experimentación con kernels de atención, no a uso conversacional de calidad.

## Casos de uso

- Investigación en atención subcuadrática: sirve como banco de pruebas reproducible para medir el impacto de sustituir atención softmax por FlashAttention-3 FP8 en un modelo pequeño, comparando perplejidad pre y post destilación.
- Estudio de destilación de representaciones ocultas: el checkpoint documenta telemetría detallada (PPL pre-KD 1.198.067,61, post-KD 426,76) que permite reproducir y analizar protocolos de destilación en dos etapas con backbone congelado.
- Benchmark de kernels en GPUs Hopper: útil para validar el dispatch CUDA/Triton/PyTorch de `FlashAttention3FP8` y su fallback a SDPA en hardware pre-Hopper.
- Educación y divulgación: ejemplo didáctico de "cirugía de atención" y de cómo una modificación arquitectónica agresiva degrada el modelado de lenguaje si no se acompaña de un entrenamiento adecuado.
- Experimentos de eficiencia en memoria: al usar FP8 en atención, permite estudiar ahorros de VRAM y throughput en GPUs consumer frente a la atención nativa, aunque el modelo no esté optimizado para producción.
- Base para futuros fine-tunes de investigación: al estar bajo licencia MIT y con pesos safetensors, puede servir como punto de partida para experimentos académicos de recuperación de capacidad tras cirugía.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Métrica | Valor | Notas |
|---|---:|---|
| Perplejidad baseline profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | GQA softmax causal exacta |
| Perplejidad zero-shot estudiante pre-KD | 1.198.067,61 | Tras transplante 18/24 capas |
| Perplejidad post-KD estudiante | 426,76 | Tras destilación en 2 etapas |
| Delta absoluto de perplejidad | -1.197.640,85 | Mejora vía destilación |
| Reducción relativa de PPL | 99,96% | Recuperación desde el pico post-cirugía |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en FP16 para los pesos completos (1021,18 MB de pesos + adaptador y overhead de runtime).
- GPU recomendadas: NVIDIA Hopper (H100, H200) para aprovechar kernels FlashAttention-3 en FP8; en GPUs pre-Hopper el operador cae a PyTorch SDPA y pierde la ventaja de FP8.
- Cabe en GPUs consumer: sí, en RTX 3090, RTX 4090, RTX 4080 y superiores; el autor reporta entrenamiento en una RTX 3090 de 24 GB.
- Opciones de despliegue: la librería `neuralops` es necesaria para cargar el adaptador; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `tahamajs/qwen-2.5-0.5b-flash-attention3-fp8-wikitext2` | 535M | no disponible | 426,76 (post-KD) | MIT | Hugging Face |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens (según Qwen2.5) | 15,38 | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-1.5B` | 1.540M | 32.768 tokens | no disponible | Apache 2.0 | Hugging Face |

La comparativa muestra que el checkpoint quirúrgico está muy por debajo del profesor en perplejidad, por lo que no es un sustituto funcional de Qwen2.5-0.5B en tareas de generación reales.

## Limitaciones y advertencias

- Perplejidad post-destilación de 426,76 frente a 15,38 del profesor: la calidad de modelado de lenguaje es muy inferior y no apta para producción.
- El modelo solo se ha evaluado en WikiText-2 en inglés; no hay evidencia de comportamiento en otros dominios o idiomas.
- Riesgo elevado de alucinación y generación incoherente dado el daño arquitectónico y la recuperación parcial.
- Requiere la librería `neuralops` y el adaptador `QwenAttentionAdapter` para cargarse correctamente; no es plug-and-play con `transformers` estándar.
- El operador FP8 solo se acelera en GPUs Hopper; en hardware pre-Hopper el rendimiento puede degradarse por el fallback a SDPA.
- Licencia MIT permite uso comercial, pero la calidad del modelo desaconseja cualquier despliegue productivo.
- No se documentan sesgos específicos, pero hereda los del corpus WikiText-2 y del profesor Qwen2.5-0.5B.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-flash-attention3-fp8-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/flash_attention3_fp8.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext

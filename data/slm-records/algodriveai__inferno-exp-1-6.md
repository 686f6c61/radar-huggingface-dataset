# SLM-Records/AlgoDriveAI__Inferno-Exp-1.6

## Resumen
Inferno-Exp-1.6 es un modelo de lenguaje base (`base model`, sin ajuste por instrucciones) de tipo decoder-only, entrenado desde cero por AlgoDriveAI y publicado en el repositorio SLM-Records. Cuenta con 393.610.240 parámetros (393,6 M) y está disenado con un enfoque matemático: su entrenamiento prioriza la aritmética y los problemas matemáticos expresados en lenguaje natural, orientándose a las pruebas de la familia ArithMark de AxiomicLabs.

El modelo emplea una arquitectura transformer estrecha y profunda: 32 capas con una anchura de 1024, atención de consultas agrupadas (GQA) con 16 cabezas de consulta y 4 de clave-valor, y una ventana de contexto de 2048 tokens. Su relevancia radica en que es un SLM (small language model) pensado como banco de pruebas controlado: con menos de 400 M de parámetros alcanza un 83,1 % en ArithMark 3.0, lo que permite ejecutar experimentos de razonamiento aritmético y evaluación de tareas en GPU de gama media o incluso en CPU.

Se distribuye con código propio (`custom_code`), pesos en `safetensors` y licencia Apache 2.0, lo que facilita su uso en investigación y en integraciones experimentales. No obstante, es un modelo base sin instrucciones ni capacidades avanzadas (tool calling, agentes o multimodalidad).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 32 capas × anchura 1024, GQA (16 cabezas Q / 4 cabezas KV), head dim 64, RoPE de cabeza completa, FFN SwiGLU (anchura interna 2816) |
| Parametros totales | 393.610.240 (393,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tokenizador | Mistral-7B-v0.1 (rellenado a 32.064); `<\|endoftext\|>` separa documentos |
| Embeddings | entrada y salida atadas (tied) |
| Entrenamiento | desde cero sobre AlgoDriveAI/SLM_v3 (expandido), ~4B tokens, AdamW, planificación WSD |

## Arquitectura y entrenamiento
Inferno-Exp-1.6 es un transformer decoder-only de 32 bloques con anchura 1024, una configuracion deliberadamente profunda y estrecha típica de SLMs optimizados para razonamiento. La atención usa consultas agrupadas con 16 cabezas de consulta y 4 de clave-valor (head dim 64) y RoPE aplicado sobre la cabeza completa. La capa feed-forward es SwiGLU con anchura interna 2816, y el modelo ata los embeddings de entrada y salida sin duplicar parámetros del LM head.

Los parámetros se reparten en 32.833.536 de embeddings compartidos, 360.775.680 en los 32 bloques transformer y 1.024 de normalización final. Se entrenó desde cero con aproximadamente 4B tokens en una sola pasada sobre el dataset AlgoDriveAI/SLM_v3 (ampliado), usando AdamW con planificación WSD (Warmup-Stable-Decay). No hay ajuste por instrucciones (RLHF, DPO o SFT) ni innovaciones de decodificación especulativa señaladas.

## Capacidades
- Generación de texto autoregresiva en inglés.
- Razonamiento aritmético y resolución de problemas matemáticos expresados en lenguaje natural (destaca en ArithMark 3.0).
- Cálculo aritmético básico en formato de ecuación (con rendimiento moderado: 56,88 % en ArithMark 2.0).
- Completado de frases con sentido común básico (HellaSwag) y respuesta a preguntas de ciencia elemental (ARC-Easy/ARC-Challenge).
- Razonamiento físico elemental (PIQA).
- No soporta explícitamente tool calling / function calling, agentes, razonamiento multi-paso estructurado ni modo de reflexión.
- Sin capacidades multimodales (no visión, no audio).
- Uso principal en inglés; no se reportan capacidades multilingües.

## Casos de uso
- Evaluación de benchmarks de razonamiento aritmético: el modelo presenta resultados reproducibles en ArithMark 3.0 y ArithMark 2.0, por lo que sirve como referencia para comparar técnicas de entrenamiento o cuantización en tareas matemáticas de baja escala, con coste de cómputo menor que cualquier modelo de 7B.
- Prototipos de educción en aritmética: se puede integrar en aplicaciones on-device para completar problemas de palabras sencillos, dado su tamaño de 393,6 M de parámetros y ventana de 2048 tokens, que permite ejecución en CPU o GPU modesta.
- Investigación sobre scaling de SLMs: su comparación con Inferno-Exp-1.5 (76 M) sirve de base para estudios empíricos de escalado, ya que cambia 5,17× en parámetros y 32 vs 14 capas, manteniendo la misma familia arquitectónica.
- Fine-tuning posterior (SFT/DPO) para tareas específicas: al ser un base model con licencia Apache 2.0, se puede reentrenar para un dominio concreto (educación, asistentes matemáticos) partiendo de una base preentrenada en razonamiento numérico.
- Evaluación de infraestructuras y pipelines de benchmark: la carga vía `transformers` con `trust_remote_code=True` permite usar scripts oficiales de AxiomicLabs y lm-evaluation-harness como pruebas de humo en entornos CI.
- Generación de texto general de baja exigencia (experimentación con parámetros de muestreo como temperatura y top-p): útil en demos con Gradio/Colab para validar la carga del modelo y sus utilidades antes de desplegar versiones mayores.

## Benchmarks y rendimiento

| Benchmark | Métrica | Inferno-Exp-1.6 | Inferno-Exp-1.5 | Cambio |
|---|---|---|---|---|
| ArithMark 3.0 | acc_norm | 83,10 | 71,00 | +12,10 |
| ArithMark 3.0 | acc (continuación directa) | 83,50 | no disponible | — |
| ArithMark 2.0 (ecuación aritmética) | acc | 56,88 | no disponible | inferior según model card |
| HellaSwag | acc_norm (0-shot) | 29,80 | 27,85 | +1,95 |
| ARC-Easy | acc_norm (0-shot) | 47,01 | 43,39 | +3,62 |
| ARC-Challenge | acc_norm (0-shot) | 30,12 | 26,62 | +3,50 |
| PIQA | acc_norm (0-shot) | 60,45 | 58,49 | +1,96 |
| Open SLM Leaderboard Intelligence Index | índice | 26,23 | 20,27 | +5,96 |

Los resultados se han obtenido con scripts oficiales de AxiomicLabs y lm-evaluation-harness (float32/bfloat16); no están verificados de forma independiente según el `model-index`.

## Requisitos de hardware
- VRAM estimada: pesos de 393,6 M en float32 ≈ 1,6 GB; en bfloat16 ≈ 0,8 GB; en cuantización de 8 bits ≈ 0,4 GB; en 4 bits ≈ 0,2 GB (sin contar activaciones ni caché KV). El tamaño del repositorio es de 1,6 GB.
- GPU recomendadas: cualquier GPU con ≥ 2 GB de VRAM para float32 (T4, GTX 1650 4 GB, RTX 3060, A10, A100, H100); en bfloat16 bastan GPU con ≥ 1 GB.
- Cabe holgadamente en GPU de consumo (RTX 3060/4060/4090) y puede ejecutarse en CPU, aunque con mayor latencia (según la propia model card: "runs on CPU, just slower").
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por las etiquetas `custom_code`); integrable en scripts compatibles con Hugging Face Hub como vLLM, TGI o llama.cpp si se exportan pesos GGUF (no confirmado en la documentación).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ArithMark 3.0 | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inferno-Exp-1.6 | 393,6 M | 2048 | 83,10 | 29,80 | Apache 2.0 | Hugging Face (SLM-Records/AlgoDriveAI) |
| Inferno-Exp-1.5 | ~76 M | no disponible | 71,00 | 27,85 | no disponible | Hugging Face (misma familia) |
| Otros SLM de ~400 M (p. ej. Qwen2.5-0.5B, SmolLM2-360M) | ~360-500 M | 4k-32k según modelo | no disponible | no disponible | Apache 2.0 / otros | Hugging Face |

No se dispone de resultados de benchmarks de otros modelos comparables en la información proporcionada para una comparación directa de rendimiento.

## Limitaciones y advertencias
- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni produce diálogos estructurados por defecto.
- Solo soporta inglés; no se reportan capacidades multilingües.
- Contexto limitado a 2048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Riesgo de alucinación y errores aritméticos fuera de los patrones vistos en entrenamiento; el rendimiento en aritmética de ecuaciones directas (ArithMark 2.0) cae al 56,88 %.
- Sus resultados de benchmarks no están verificados externamente (`verified: false` en el model-index); conviene reproducirlos con los scripts oficiales.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar código del autor; auditar antes de usar en producción.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo no está orientado a producción empresarial sin ajuste previo.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/AlgoDriveAI__Inferno-Exp-1.6
- Dataset ArithMark 3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Dataset ArithMark 2.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-2.0
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Demo Gradio en Google Colab: https://colab.research.google.com

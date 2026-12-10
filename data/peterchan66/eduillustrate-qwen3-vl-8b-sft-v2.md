# PeterChan66/EduIllustrate-Qwen3-VL-8B-SFT-v2

## Resumen

EduIllustrate-Qwen3-VL-8B-SFT-v2 es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba, desarrollado por PeterChan66 en el contexto del proyecto EduIllustrate (ECNU-innoSpark). El modelo está especializado en la generación de ilustraciones educativas: a partir de una consulta en lenguaje natural y, opcionalmente, una imagen, produce código Manim ejecutable que renderiza diagramas y animaciones matemáticas. Resuelve el problema de convertir explicaciones visuales de conceptos matemáticos en artefactos de código reproducibles.

Este checkpoint concreto es una ablación "post-hoc" de cadena de pensamiento (CoT): se entrenó sobre `sft_multistage_cot.jsonl.gz`, un conjunto de 1.250 turnos de cuatro etapas que incluyen bloques explícitos de razonamiento visual-matemático (etiquetas think) antes de la fase de esquema de escena. Se publica junto al checkpoint SFT directo para permitir estudios controlados de destilación con y sin CoT.

Arquitectura transformer multimodal (qwen3_vl) con 8.767.123.696 parámetros totales, licencia Apache 2.0 y pesos en safetensors (17,5 GB de repositorio). Su relevancia radica en que forma parte de una suite de seis checkpoints de 8B que documentan sistemáticamente SFT, GRPO con recompensa verificable (RLVR) y variantes WiSE-FT, con métricas de tasa de éxito de pipeline y compilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal qwen3_vl (image-text-to-text) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 24576` |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa entradas de imagen y texto y genera texto. El ajuste fino se realizó como SFT de etapa 1 sobre un dataset de 1.250 turnos estructurados en cuatro etapas, con un formato de destilación que intercala bloques de razonamiento visual-matemático (etiquetas think) antes del esquema de escena (`<SCENE_OUTLINE>`) y la generación final de código Manim. Este checkpoint es una ablación diseñada para comparar la destilación con CoT explícito frente a la destilación directa representada por `EduIllustrate-Qwen3-VL-8B-SFT`.

La suite completa documenta el pipeline posterior: el checkpoint GRPO aplica dos rondas de GRPO en línea con recompensa verificable (RLVR), y las variantes WiSE y Pro combinan interpolación de pesos con el modelo base y KL ajustada. El entrenamiento se sirvió con vLLM en bfloat16. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo DPO.

## Capacidades

- Generación de código Manim ejecutable para diagramas y animaciones matemáticas a partir de descripciones en lenguaje natural.
- Razonamiento visual-matemático con CoT explícito (etiquetas think) antes de la planificación de escena, en este checkpoint de ablación.
- Comprensión de entradas multimodales (imagen + texto) heredada de Qwen3-VL-8B-Instruct.
- Generación estructurada por etapas: razonamiento, esquema de escena y código.
- Auto-reparación de errores de compilación (traceback fix), métrica que la suite evalúa y que en la variante Pro alcanza el 71,9 %.
- Capacidades generales de texto, razonamiento y código heredadas del modelo base (no re-evaluadas de forma específica en este checkpoint).
- Soporte de tool calling y agentes: no disponible de forma explícita en la model card; se hereda, en su caso, del modelo base.

## Casos de uso

- Generación automática de material didáctico: dado un enunciado de un concepto matemático, el modelo produce código Manim que renderiza una animación explicativa, reduciendo el trabajo manual de creación de recursos educativos.
- Investigación sobre destilación con CoT: este checkpoint sirve como brazo de control para comparar, frente a `EduIllustrate-Qwen3-VL-8B-SFT`, si el razonamiento explícito mejora la tasa de compilación y la calidad del layout.
- Pipelines de evaluación de generación de código visual: integrado en un servicio vLLM, permite medir tasas de éxito de compilación y de reparación de tracebacks sobre un conjunto de 230 casos.
- Asistencia a docentes en la creación de figuras geométricas y gráficas: a partir de una imagen de un problema y una consulta textual, el modelo puede generar la animación correspondiente.
- Prototipado de agentes educativos multimodales: el modelo puede formar parte de un agente que recibe una foto de un ejercicio y devuelve una explicación animada.
- Estudio de ablaciones en post-entrenamiento: al publicarse junto a las variantes GRPO, WiSE y Pro, permite analizar el efecto del CoT en cada etapa del pipeline.

## Benchmarks y rendimiento

La model card no publica métricas propias para este checkpoint de ablación (aparecen como "-" en la tabla de la suite). Se reproducen a continuación las métricas de los checkpoints comparables de la misma suite para contexto:

| Checkpoint | Pipeline SR (N/230) | 1st-Shot Compile (v0) | Traceback Fix | 2D Layout Score |
|---|---|---|---|---|
| SFT (directo) | 69,57 % (160) | 61,7 % | 65,5 % | 0,7338 |
| GRPO | 75,65 % (174) | 65,3 % | 70,4 % | 0,7584 |
| GRPO-WiSE | 71,74 % (165) | 60,7 % | 70,4 % | 0,7510 |
| GRPO-Pro | 74,35 % (171) | 59,5 % | 71,9 % | 0,7298 |
| GRPO-v2 (ablación CoT) | 73,48 % (169) | no disponible | no disponible | no disponible |
| SFT-v2 (este modelo) | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este checkpoint en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17,5 GB solo para pesos, más overhead de KV cache; en la práctica se recomienda una GPU de 24 GB o superior.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con contexto limitado; en GPUs de 16 GB requeriría cuantización, no documentada oficialmente.
- Opciones de despliegue: vLLM (ejemplo oficial con `--max-model-len 24576`, `--dtype bfloat16`); llama.cpp, Ollama o TGI no están documentados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EduIllustrate-Qwen3-VL-8B-SFT-v2 (este) | 8,77B | no disponible (ejemplo a 24.576) | Generación de Manim educativo, ablación CoT | Apache 2.0 | Hugging Face |
| EduIllustrate-Qwen3-VL-8B-SFT | 8,77B (estimado) | no disponible | Generación de Manim educativo, SFT directo | Apache 2.0 | Hugging Face |
| EduIllustrate-Qwen3-VL-8B-GRPO | 8,77B (estimado) | no disponible | Generación de Manim con RLVR; mejor SR (75,65 %) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (base) | ~8,8B | no disponible en esta ficha | Multimodal generalista | Apache 2.0 (según modelo base) | Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint de ablación de etapa 1: no incluye el refinamiento GRPO y, por tanto, se espera un rendimiento inferior al de las variantes GRPO en tasa de éxito de pipeline y layout.
- El modelo está especializado en generación de código Manim; su utilidad fuera de ese dominio no está evaluada y puede degradarse respecto al modelo base.
- Riesgo de alucinación en el código generado: la suite mide tasas de fallo de compilación y de reparación de tracebacks, lo que indica que una fracción relevante de salidas no compila a la primera.
- Idiomas soportados no documentados; el entrenamiento específico parece centrado en inglés técnico y matemático.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-8B-Instruct.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validación muy limitado; usar con cautela en producción sin evaluación propia.
- El contexto máximo real no está confirmado en la model card; el valor 24.576 procede únicamente del comando de ejemplo de vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-SFT-v2
- Checkpoint SFT directo: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-SFT
- Checkpoint GRPO: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO
- Checkpoint GRPO-WiSE: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO-WiSE
- Checkpoint GRPO-Pro: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO-Pro
- Checkpoint GRPO-v2: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO-v2
- Repositorio GitHub (rama): https://github.com/ECNU-innoSpark/EduIllustrate/tree/feat/post-train-sft-grpo-8b
- Registro técnico y de metodología de evaluación: https://github.com/ECNU-innoSpark/EduIllustrate/blob/feat/post-train-sft-grpo-8b/docs/POST_TRAINING_DATA_SYNTHESIS_LOG.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct

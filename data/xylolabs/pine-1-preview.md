# Xylolabs/Pine-1-Preview

## Resumen

Pine-1-Preview es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Xylolabs, obtenido mediante ajuste fino de `Qwen/Qwen4-35B-A3B`. Con 35B parámetros totales y 3B activos por token, está orientado a razonamiento, generación de código y uso de herramientas (tool calling), con soporte nativo de visión y coreano además del inglés.

El modelo emplea 40 capas híbridas, 256 expertos, una tabla de n-gramas de 20B y un codificador visual, junto con predicción multi-token nativa (MTP). Se distribuye bajo licencia Apache-2.0 y requiere vLLM 0.36.0 (nightly) o Transformers 5.27 para su ejecución.

Su relevancia radica en combinar una huella de inferencia reducida (3B activos) con capacidades de razonamiento y automatización comparables a modelos densos mucho mayores, además de incluir variantes cuantizadas GGUF y MLX para despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con 40 capas híbridas y 256 expertos; codificador de visión; MTP nativo; tabla de n-gramas de 20B |
| Parametros totales | 35B (56.823.261.843 según metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF, MLX-8bit, MLX-4bit (variantes publicadas por el autor) |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 113,7 GB) |

## Arquitectura y entrenamiento

Pine-1-Preview es un ajuste fino del modelo base `Qwen/Qwen4-35B-A3B`. La arquitectura es un transformer Mixture-of-Experts con 40 capas híbridas y 256 expertos, de los cuales se activan aproximadamente 3B parámetros por token. Incorpora un codificador visual para entrada image-text-to-text, una tabla de n-gramas de 20B y predicción multi-token (MTP) nativa, que permite generar varios tokens por paso de decodificación.

El ajuste fino está orientado a razonamiento, código y uso de herramientas, con soporte mejorado de coreano. La model card menciona un modo de razonamiento con niveles de esfuerzo (`low`/`high`) y modo directo (`off`), controlado mediante etiquetas think. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con niveles de esfuerzo configurables (`low`, `high`, `off`).
- Generación y comprensión de código, con resultados medidos en LiveCodeBench v6 y HumanEval+.
- Capacidades matemáticas y de razonamiento científico (AIME 2026, GPQA Diamond, SuperGPQA).
- Visión: entrada image-text-to-text mediante codificador visual integrado.
- Soporte de tool calling y function calling, evaluado en AutomationBench (Zapier 60Q).
- Capacidades de agente y automatización de flujos de trabajo.
- Multilingüe: inglés y coreano, con benchmarks específicos (CLIcK, KMMLU-Pro, KoBALT).
- Seguimiento de instrucciones (IFEval, IFBench).
- Decodificación especulativa mediante MTP nativo.

## Casos de uso

- Automatización de flujos de trabajo con herramientas: el modelo puede orquestar llamadas a APIs y acciones multi-paso; en AutomationBench (Zapier 60Q) obtiene 26,7%, por encima de los modelos comparados en esa prueba.
- Asistentes de programación en producción: con 57,7% en LiveCodeBench v6 y 78,7% en HumanEval+, es adecuado para generación de código, revisión y completado en pipelines de CI/CD con tool calling.
- Atención al cliente en inglés y coreano: el soporte bilingüe y el seguimiento de instrucciones (90,4% en IFEval EN) permiten gestionar conversaciones multi-turno; la longitud de contexto no está publicada.
- Análisis de documentos e imágenes: el codificador visual permite procesar capturas, diagramas o documentos escaneados junto con texto.
- Razonamiento matemático y científico asistido: con 83,3% en AIME 2026 y 86,4% en GPQA Diamond, es apto para tutoría o verificación de problemas técnicos.
- Despliegue en hardware de consumo: las variantes GGUF y MLX-4bit/8bit permiten ejecutar el modelo en equipos locales con 3B parámetros activos por token.
- Evaluación de conocimiento en coreano: benchmarks como KMMLU-Pro (70,2%) y KoBALT (55,1%) lo hacen útil para tareas específicas del mercado coreano.

## Benchmarks y rendimiento

| Benchmark | Pine-1-Preview | Solar Mini 4.5 | Mi:dm K 3.0 Pro | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|
| Params | 35B-A3B | 34B-A3B | 120B-A12B | 35B-A3B |
| AIME 2026 / GPQA Diamond | 83,3% / 86,4% | 90,0% / 86,9% | 93,3% / 80,3% | 93,3% / 85,1% |
| MMLU-Pro / SuperGPQA | 83,6% / 64,8% | 82,7% / 59,8% | 80,4% / 59,8% | 84,6% / 66,5% |
| LiveCodeBench v6 / HumanEval+ | 57,7% / 78,7% | 66,3% / 80,5% | 55,4% / 78,7% | 56,6% / 91,8% |
| IFEval (EN) / IFBench | 90,4% / 50,9% | 96,3% / 86,9% | 86,7% / 81,1% | 89,6% / 45,9% |
| CLIcK / KMMLU-Pro / KoBALT | 79,8% / 70,2% / 55,1% | 90,8% / 75,6% / 65,4% | 84,9% / 72,5% / 58,9% | 82,7% / 72,2% / 60,1% |
| AutomationBench (Zapier 60Q) | 26,7% | 13,3% | 1,7% | 46,7% |
| AutomationBench-AA / OfficeQA Pro (ref) | - / - | 64,0% / 69,9% | 20,3% / - | - / - |
| KoBALT-700 CJK Leak (menor es mejor) | 8,7% | 13,7% | 28,1% | 59,4% |

Notas del autor: en el examen CSAT 2027 (preguntas de texto, sobre 352,5), Solar obtiene 327,7, Mi:dm 303,7, Qwen4 296,6 y Preview 283,2. El autor indica correcciones del 22 y 23 de diciembre de 2026 sobre puntuaciones previas de Qwen4 (límite de 4.096 tokens y un fallo de calificación que costaba hasta 12,2 puntos en HumanEval+).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 35B parámetros en bfloat16 se requiere aproximadamente 70 GB de VRAM, y con cuantización de 4 bits aproximadamente 18-20 GB (estimación basada en el tamaño de parámetros, no publicada por el autor).
- GPU recomendadas: no disponible; por tamaño, el modelo en bfloat16 requiere GPUs de datacenter (A100 80GB, H100) o múltiples GPUs.
- GPU de consumo: viable en GPUs de 24 GB o más (por ejemplo, RTX 4090) usando las variantes GGUF o MLX-4bit publicadas.
- Opciones de despliegue: vLLM 0.36.0 (nightly) con `--trust-remote-code --dtype bfloat16`; Transformers 5.27; variantes GGUF y MLX-8bit/MLX-4bit para llama.cpp/Ollama y Apple Silicon respectivamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| Pine-1-Preview | 35B-A3B | No disponible | Apache-2.0 | AutomationBench 26,7%; KoBALT-700 CJK Leak 8,7% |
| Solar Mini 4.5 | 34B-A3B | No disponible | No disponible | Mejor en AIME 2026 (90,0%), IFEval (96,3%) y benchmarks coreanos |
| Mi:dm K 3.0 Pro | 120B-A12B | No disponible | No disponible | Mejor en AIME 2026 (93,3%) |
| Qwen4-35B-A3B | 35B-A3B | No disponible | No disponible | Mejor en HumanEval+ (91,8%) y AutomationBench (46,7%) |

Pine-1-Preview se sitúa en la misma categoría que Solar Mini 4.5 y Qwen4-35B-A3B (35B-A3B, MoE), con ventaja en fuga CJK en coreano (8,7% frente a 13,7% y 59,4%) y en MMLU-Pro (83,6%), pero por debajo en AIME 2026, IFEval y benchmarks coreanos frente a Solar Mini 4.5.

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual; como modelo de razonamiento, puede generar contenido plausible pero incorrecto.
- Idiomas: solo inglés y coreano; no hay soporte declarado de español.
- Longitud de contexto no publicada; el autor señala que evaluaciones previas de Qwen4 usaron un límite de 4.096 tokens, lo que sugiere ventanas de contexto limitadas en algunas pruebas.
- Rendimiento inferior al modelo base en HumanEval+ (78,7% frente a 91,8%) y en AutomationBench (26,7% frente a 46,7%).
- El autor reconoce un fallo de calificación en sus evaluaciones que afectaba hasta 12,2 puntos en HumanEval+; los resultados deben interpretarse con cautela.
- Licencia Apache-2.0: permite uso comercial, pero requiere `trust_remote_code` en Transformers y vLLM, lo que implica ejecutar código del repositorio.
- Es una versión "Preview", sin garantías de estabilidad ni soporte a largo plazo.
- El modelo es un ajuste fino de Qwen4-35B-A3B; hereda las limitaciones del modelo base no documentadas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Preview
- GGUF: https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF
- MLX-8bit: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit
- MLX-4bit: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://xylolabs.com/en/
- Benchmarks completos: https://huggingface.co/Xylolabs/Pine-1-Preview/blob/main/BENCHMARKS.md

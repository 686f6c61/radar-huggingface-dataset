# PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO-Pro

## Resumen

EduIllustrate-Qwen3-VL-8B-GRPO-Pro es un ajuste fino del modelo multimodal Qwen3-VL-8B-Instruct, desarrollado por PeterChan66 (ECNU-innoSpark) dentro del proyecto EduIllustrate. El modelo está especializado en la generación de diagramas educativos mediante código Manim (la librería de animación matemática de Python), partiendo de una entrada de imagen y texto. Resuelve el problema de transformar explicaciones visuales en scripts Manim ejecutables y auto-corregibles, una tarea que requiere razonamiento visual, generación de código y depuración iterativa de errores de compilación.

La relevancia de este checkpoint radica en su método de entrenamiento: aplica GRPO (Group Relative Policy Optimization) con recompensas verificables online (RLVR) sobre una inicialización WiSE-FT (interpolación de pesos entre el modelo GRPO y el modelo base), con un ajuste de KL estrecho (beta=0.04) y una tasa de aprendizaje de 1.2e-5. El resultado es el checkpoint de la suite con mayor tasa de recuperación en la auto-reparación de tracebacks de Manim (71,9 %, +9,6 pp sobre el modelo base), manteniendo una tasa de éxito de pipeline del 74,35 % (171 de 230 problemas, 456 diagramas renderizados).

El modelo conserva la arquitectura y el tamaño del Qwen3-VL-8B-Instruct original (8B parámetros, multimodal imagen-texto), por lo que hereda sus capacidades generales de visión y lenguaje, pero las orienta hacia la producción de diagramas educativos verificables. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3-VL-8B-Instruct |
| Parametros totales | 8B (heredados del modelo base; no se especifica desglose) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM usa `--max-model-len 24576` |
| Tipos de cuantizacion | no disponible (el ejemplo de despliegue usa bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (se sirve con vLLM en bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa entradas de imagen y texto. Sobre esa base se aplica un pipeline de post-entrenamiento en dos etapas: primero un ajuste supervisado (SFT) de destilación en 4 etapas, y después un refinamiento con GRPO online con recompensas verificables (RLVR), donde la recompensa se obtiene de la ejecución real del código Manim generado (compilación, renderizado y corrección de tracebacks). Este checkpoint concreto combina WiSE-FT (interpolación de pesos 0.65 GRPO + 0.35 Base) con un GRPO online de KL estrecho (beta=0.04, lr=1.2e-5), una variante que busca preservar capacidades del modelo base mientras se optimiza la auto-reparación de errores.

La innovación técnica destacable es el uso de recompensas verificables online basadas en la ejecución del código generado, lo que permite optimizar directamente la tasa de éxito del pipeline (compilación + renderizado) y la capacidad de auto-reparación ante tracebacks. El entrenamiento se realizó sobre un conjunto de 230 problemas de evaluación, con 456 diagramas renderizados como resultado del checkpoint Pro.

## Capacidades

- Generación de código Manim a partir de descripciones e imágenes, orientada a diagramas educativos.
- Auto-reparación de errores de compilación (traceback fix) con una tasa de recuperación del 71,9 %, la más alta de la suite.
- Razonamiento multimodal imagen-texto (heredado de Qwen3-VL-8B-Instruct).
- Generación de texto instructivo detallado (media de 4.231 caracteres por documento).
- Capacidad de pipeline multi-paso: generar código, compilar, detectar errores y corregir.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: parcial, limitado al bucle de generación-compilación-corrección de Manim.
- Capacidades multilingües: no disponible.
- Modo thinking: la suite incluye checkpoints con ablación de CoT con etiquetas think, pero no se detalla para este checkpoint.

## Casos de uso

- Generación automática de diagramas educativos: el modelo transforma una explicación textual o una imagen de referencia en un script Manim ejecutable, adecuado para producir material visual de matemáticas y física en plataformas docentes.
- Auto-reparación de código en pipelines de renderizado: gracias a su tasa de recuperación de tracebacks del 71,9 %, puede integrarse en un bucle que compile el script, capture el error y regenere el código corregido sin intervención humana.
- Creación de contenido para cursos online: genera diagramas animados con texto instructivo detallado (media de 4.231 caracteres), útil para enriquecer lecciones con visualizaciones verificables.
- Evaluación y benchmarking de generación de código visual: sirve como checkpoint de referencia para medir tasas de éxito de pipeline y calidad de layout 2D en tareas de generación de diagramas.
- Asistente para docentes que necesitan visualizar conceptos abstractos: a partir de una imagen de un problema, el modelo produce la animación correspondiente y la descripción pedagógica.
- Investigación en RLVR aplicado a código: el checkpoint es un ejemplo reproducible de GRPO con recompensas verificables online sobre un modelo multimodal de 8B, útil para estudiar estabilidad de entrenamiento y ajuste de KL.
- Prototipado de herramientas de ilustración científica: para generar diagramas de procesos o esquemas técnicos a partir de bocetos o descripciones.

## Benchmarks y rendimiento

Datos de la model card (suite EduIllustrate, 230 problemas):

| Checkpoint | Pipeline SR (N/230) | 1st-Shot Compile (v0) | Traceback Fix | 2D Layout Score | Notas |
|---|---|---|---|---|---|
| SFT | 69,57 % (160) | 61,7 % | 65,5 % | 0,7338 | Baseline de destilación etapa 1 |
| GRPO | 75,65 % (174) | 65,3 % | 70,4 % | 0,7584 | Mayor SR y layout 2D |
| GRPO-WiSE | 71,74 % (165) | 60,7 % | 70,4 % | 0,7510 | Mayor Col GM / Prob GM |
| **GRPO-Pro (este)** | **74,35 % (171)** | 59,5 % | **71,9 %** | 0,7298 | Mayor tasa de auto-reparación |
| GRPO-v2 (ablación CoT) | 73,48 % (169) | no disponible | no disponible | no disponible | 4.678 caracteres medios |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 16 GB para los pesos de 8B, más memoria para el contexto (el ejemplo usa `--max-model-len 24576`), por lo que se recomiendan 24 GB o más en la práctica.
- GPU recomendadas: A100, H100 para serving de producción con vLLM; RTX 4090 (24 GB) para inferencia en bfloat16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 y GPUs con 24 GB o más; en GPUs de 16 GB sería necesario cuantizar (no se documentan cuantizaciones oficiales).
- Opciones de despliegue: vLLM (documentado en la model card con `--dtype bfloat16`); otras opciones como llama.cpp, Ollama o TGI no están documentadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| EduIllustrate-Qwen3-VL-8B-GRPO-Pro | 8B | no disponible (ejemplo 24576) | Apache 2.0 | Generación de Manim con auto-reparación | Hugging Face |
| Qwen3-VL-8B-Instruct (base) | 8B | no disponible | Apache 2.0 | Multimodal general | Hugging Face |
| EduIllustrate-Qwen3-VL-8B-GRPO | 8B | no disponible | Apache 2.0 | Mayor SR (75,65 %) y layout 2D | Hugging Face |
| EduIllustrate-Qwen3-VL-8B-GRPO-WiSE | 8B | no disponible | Apache 2.0 | Mayor Col GM / Prob GM | Hugging Face |

El checkpoint Pro se diferencia del resto de la suite por priorizar la auto-reparación (71,9 %) frente a la tasa de éxito bruta, que es ligeramente inferior a la del GRPO (74,35 % frente a 75,65 %).

## Limitaciones y advertencias

- Especialización estrecha: el modelo está optimizado para generar código Manim y diagramas educativos; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinación: puede generar código Manim sintácticamente plausible pero no ejecutable o con errores semánticos, especialmente en problemas complejos.
- Tasa de error no trivial: incluso el mejor checkpoint falla en aproximadamente el 25 % de los problemas del conjunto de evaluación (59 de 230).
- La calidad del layout 2D (0,7298) es inferior a la del checkpoint GRPO (0,7584), por lo que los diagramas pueden ser menos atractivos visualmente.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe más allá del heredado del modelo base.
- No se documentan cuantizaciones oficiales ni otros formatos de pesos, lo que limita el despliegue en hardware de gama baja.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3-VL-8B-Instruct.
- Sin descargas ni likes en Hugging Face en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO-Pro
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Checkpoint SFT: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-SFT
- Checkpoint GRPO: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO
- Checkpoint GRPO-WiSE: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO-WiSE
- Checkpoint SFT-v2: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-SFT-v2
- Checkpoint GRPO-v2: https://huggingface.co/PeterChan66/EduIllustrate-Qwen3-VL-8B-GRPO-v2
- GitHub (rama de post-entrenamiento): https://github.com/ECNU-innoSpark/EduIllustrate/tree/feat/post-train-sft-grpo-8b
- Log técnico y de metodología de evaluación: https://github.com/ECNU-innoSpark/EduIllustrate/blob/feat/post-train-sft-grpo-8b/docs/POST_TRAINING_DATA_SYNTHESIS_LOG.md

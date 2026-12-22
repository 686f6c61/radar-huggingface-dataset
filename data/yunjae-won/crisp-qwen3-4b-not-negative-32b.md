# yunjae-won/CRISP-Qwen3-4B-Not-Negative-32B

## Resumen

CRISP-Qwen3-4B-Not-Negative-32B es un ajuste fino del modelo Qwen3-4B de Alibaba, desarrollado por el usuario yunjae-won como parte del proyecto CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo aplica destilación de conocimiento contrastiva para mejorar el razonamiento matemático de un estudiante de 4.000 millones de parámetros utilizando como profesores de recompensa a Qwen3-32B (numerador) y Qwen3-14B (denominador), comparando sus log-probabilidades por token bajo un prompt matemático estándar.

La relevancia del modelo reside en su metodología: en lugar de recurrir a un profesor más grande como única señal, emplea una recompensa contrastiva entre dos profesores de distinta capacidad ("Not-Negative") para evitar que el estudiante herede errores del profesor. El resultado reportado es una precisión media de Accuracy@12 del 25,62 % en un conjunto de benchmarks matemáticos competitivos (AMC23, AIME24, AIME25 y dos ediciones de HMMT25) tras 50 pasos de entrenamiento. El modelo se publica con checkpoints intermedios cada 10 pasos y está orientado a investigación en destilación y razonamiento matemático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible oficialmente; al ser safetensors de Qwen3-4B es compatible con cuantizaciones estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repo | 24,1 GB |
| Modelo base | Qwen/Qwen3-4B |
| Dataset de entrenamiento | yunjae-won/openthoughts_math_30k_opsd_split |
| Checkpoint principal | step-50 (tags step-10 a step-50) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de aproximadamente 4.000 millones de parámetros. Sobre esa base se aplica un ajuste fino con destilación de conocimiento contrastiva según el método descrito en el paper "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027). La señal de recompensa se construye comparando las log-probabilidades por token de Qwen3-32B (política numerador) frente a Qwen3-14B (política denominador) bajo un prompt matemático estándar, de modo que el estudiante aprende a acercarse al profesor más capaz penalizando los patrones que el profesor intermedio también reproduce.

El entrenamiento emplea el split matemático de OpenThoughts (30.000 ejemplos, `yunjae-won/openthoughts_math_30k_opsd_split`), un coeficiente KL (β) de 10 y 50 pasos de optimización. No se reporta el número total de tokens procesados ni detalles sobre RLHF/DPO adicionales. La evaluación se realizó con el modo de razonamiento (thinking) desactivado, muestreando 12 completaciones por problema con temperatura 1,0, top-p 1,0, sin corte top-k y con un límite de 16.384 tokens nuevos.

## Capacidades

- Generación de texto conversacional en formato instruct (pipeline `text-generation`, tag `conversational`).
- Razonamiento matemático reforzado mediante destilación contrastiva, orientado a problemas de competición (AMC, AIME, HMMT).
- Resolución de problemas paso a paso en modo no-thinking (la evaluación reportada se hizo con thinking desactivado).
- Capacidad multilingüe heredada de Qwen3-4B, aunque no se documentan idiomas específicos en la información disponible.
- Compatibilidad con `text-generation-inference` y endpoints compatibles (tags `text-generation-inference`, `endpoints_compatible`).
- Soporte de tool calling y agentes: no documentado explícitamente en la información proporcionada (heredado potencialmente de Qwen3-4B, pero sin confirmación).
- Capacidades de visión o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Investigación en destilación de conocimiento: el modelo sirve como caso de estudio reproducible del método CRISP, con checkpoints intermedios cada 10 pasos (step-10 a step-50) para analizar la evolución de la precisión durante el entrenamiento.
- Evaluación de técnicas contrastivas frente a destilación clásica: permite comparar el efecto de usar dos profesores (32B/14B) frente a un único profesor en un estudiante de 4B, útil para grupos que investigan alineamiento y recompensas.
- Razonamiento matemático en entornos con recursos limitados: al ser un modelo de 4B, puede desplegarse en una GPU consumer (por ejemplo, RTX 4090) para resolver problemas de tipo AMC/AIME en modo no-thinking, donde la latencia es crítica.
- Generación de soluciones matemáticas paso a paso para datasets educativos: el modelo produce cadenas de razonamiento (sin modo thinking) adecuadas para construir corpus de entrenamiento o material didáctico verificado.
- Benchmarking interno de pipelines de evaluación matemática: su Accuracy@12 del 25,62 % en el conjunto AMC23/AIME24/AIME25/HMMT25 permite usarlo como referencia base en pruebas de infraestructura (vLLM, TGI) con muestreo a temperatura 1,0 y top-p 1,0.
- Fine-tuning posterior en dominios matemáticos específicos: al estar en safetensors y basarse en Qwen3-4B, es un punto de partida para ajustes adicionales con LoRA o QLoRA en tareas de razonamiento numérico.
- Despliegue en endpoints compatibles con OpenAI: los tags `endpoints_compatible` y `text-generation-inference` facilitan integrarlo en servicios de inferencia gestionados para prototipos de asistentes matemáticos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion |
|---|---|---|
| Media Accuracy@12 (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 25,62 % | step-50, thinking desactivado, 12 muestras, temperatura 1,0, top-p 1,0, sin top-k, max 16.384 tokens nuevos |

No se han publicado resultados desglosados por benchmark ni comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB para los pesos (4,02 B parámetros) más overhead de activaciones y KV cache; con contexto largo puede superar los 12 GB.
- VRAM estimada en cuantización 8 bits: alrededor de 4-5 GB; en 4 bits (GGUF Q4_K_M o similar): aproximadamente 2,5-3,5 GB.
- GPU recomendadas: A100 40GB, H100, L40S para serving en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU consumer: sí, en RTX 4090/3090 en bf16 con contexto moderado, y en GPUs de 8-12 GB (RTX 3060 12GB, RTX 4070) usando cuantización 4 u 8 bits.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (tag oficial), vLLM (compatible con arquitectura Qwen3), llama.cpp/Ollama mediante conversión a GGUF (no oficial, generada por la comunidad).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Not-Negative-32B | 4,02 B | no disponible | 25,62 % Accuracy@12 (media 5 benchmarks) | no disponible | Hugging Face (yunjae-won) |
| Qwen/Qwen3-4B (base) | 4,02 B | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face (Qwen) |
| Qwen3-14B | ~14 B | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face (Qwen) |
| Qwen3-32B | ~32 B | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face (Qwen) |

Nota: Qwen3-14B y Qwen3-32B se incluyen como referencia porque son los profesores utilizados en la destilación, no como alternativas equivalentes en tamaño. No se dispone de datos de benchmarks comparativos publicados en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de cualquier despliegue en producción.
- Idiomas soportados no documentados: no hay confirmación explícita de cobertura multilingüe más allá de lo heredado de Qwen3-4B.
- Riesgo de alucinación: como todo modelo de 4B ajustado con destilación, puede generar pasos de razonamiento plausibles pero incorrectos; la evaluación reportada (25,62 % Accuracy@12) indica que la mayoría de las respuestas no son correctas en problemas de competición.
- El rendimiento reportado se obtuvo con thinking desactivado; el comportamiento con el modo thinking activado no está documentado.
- El modelo se entrenó únicamente con 50 pasos sobre un split matemático de 30.000 ejemplos, lo que limita su generalización fuera del dominio matemático.
- Sesgos conocidos: no documentados en la información proporcionada; hereda los sesgos potenciales de Qwen3-4B.
- Repo de 24,1 GB: incluye múltiples checkpoints (step-10 a step-50), lo que incrementa el coste de descarga y almacenamiento.
- Sin descargas ni likes en el Hub en el momento de la consulta: modelo de investigación sin validación comunitaria extensa.
- No se documenta soporte explícito de tool calling ni de agentes; no asumir su disponibilidad en producción sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Not-Negative-32B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Not-Negative-32B/tree/step-50
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Paper (arXiv:2612.15491): https://arxiv.org/abs/2612.15491
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split

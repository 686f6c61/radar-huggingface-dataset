# yunjae-won/CRISP-Qwen3-4B-Error-Revision-32B

## Resumen

CRISP-Qwen3-4B-Error-Revision-32B es un ajuste fino del modelo Qwen3-4B desarrollado por yunjae-won, entrenado mediante destilación contrastiva de conocimiento para la resolución de problemas matemáticos. El objetivo es que un modelo pequeño (4.000 millones de parámetros) aprenda de la señal de corrección de un modelo maestro mucho mayor: Qwen3-32B actúa como política positiva que revisa pasos intermedios y corrige errores, mientras que Qwen3-14B actúa como política negativa de referencia.

El método, denominado Error-Revision (32B) y descrito en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027), compara las probabilidades logarítmicas por token de ambas políticas bajo el prompt matemático estándar y añade una penalización KL inversa que regulariza al estudiante hacia su política inicial. Se entrenó durante 50 pasos sobre un subconjunto de 30.000 ejemplos matemáticos de OpenThoughts.

Es relevante porque muestra cómo transferir capacidades de razonamiento matemático de modelos de 32B a modelos de 4B utilizables en hardware modesto, con una Accuracy@12 media del 25,33 % en cinco benchmarks de competición al final del entrenamiento (paso 50).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen3-4B; detalles del backbone no disponibles en la información) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el procedimiento de evaluación limita a 16.384 tokens nuevos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.022.468.096 parámetros, y se ajustó con una función de pérdida de destilación contrastiva descrita por Won et al. (2026). En cada paso, Qwen3-32B revisa los pasos intermedios de la solución y corrige errores, generando una recompensa que compara sus probabilidades logarítmicas por token con las de Qwen3-14B bajo el prompt matemático estándar. Se añade un término de penalización KL inversa con coeficiente β = 5 hacia la política inicial del estudiante para evitar el colapso.

El entrenamiento se realizó durante 50 pasos sobre el split matemático de OpenThoughts (dataset yunjae-won/openthoughts_math_30k_opsd_split, 30.000 ejemplos). El checkpoint por defecto es `step-50`, y se publican etiquetas cada 10 pasos (de `step-10` a `step-50`). No se informa de RLHF, DPO ni de composición detallada del dataset más allá de su naturaleza matemática.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso, con revisión y corrección de errores intermedios.
- Resolución de problemas de competición matemática (AMC, AIME, HMMT).
- Capacidades conversacionales (pipeline text-generation, formato conversacional según tags).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Entrenado con destilación de conocimiento contrastiva; no se documentan capacidades de visión, audio, tool calling ni agentes.
- Modo de pensamiento: la evaluación se realizó con el modo thinking desactivado (etiquetas think deshabilitadas); no se especifica su comportamiento con thinking activado.

## Casos de uso

- Tutor matemático de refuerzo para estudiantes: el modelo puede generar soluciones paso a paso y, gracias a su entrenamiento con revisión de errores intermedios, señalar y corregir fallos en razonamientos previos en diálogos multi-turno.
- Generación de soluciones para bancos de problemas de competición: útil para prellenar conjuntos de datos de entrenamiento o validación en pipelines de evaluación matemática (AMC23, AIME24, AIME25, HMMT25) con un modelo de 4B.
- Investigación en destilación de conocimiento: como referencia reproducible para comparar métodos de destilación contrastiva frente a destilación estándar sobre Qwen3-4B.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4B en safetensors, puede servirse con vLLM o TGI en una GPU de consumo para tareas de razonamiento matemático y generación de texto.
- Evaluación de Accuracy@12 en pipelines académicos: el protocolo de evaluación del autor (12 muestras, temperatura 1.0, top-p 1.0, sin top-k, 16.384 tokens nuevos) puede replicarse como referencia en estudios comparativos.
- Educación y entrenamiento interno: generación de explicaciones matemáticas con autocorrección en herramientas internas de formación, aceptando el riesgo de alucinación propio de modelos de 4B.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 febrero, HMMT25 noviembre) | 25,33 % (paso 50) |

El procedimiento de evaluación desactiva el modo thinking y muestrea 12 completaciones por problema con temperatura 1.0, top-p 1.0, sin recorte top-k y un límite de 16.384 tokens nuevos. No se han publicado resultados disagregados por benchmark ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-10 GB para 4.022 millones de parámetros más caché KV; en cuantización de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB (estimaciones estándar; el autor no publica cifras exactas).
- GPU recomendadas: A100, H100 para despliegue en producción con vLLM o TGI; RTX 4090 y RTX 3090 para inferencia en fp16/bf16.
- GPU de consumo: cabe en RTX 4090 (24 GB) sin problema; con cuantización de 4 u 8 bits puede ejecutarse en GPUs de 8-12 GB como RTX 3060/3080.
- Opciones de despliegue: transformers, text-generation-inference (según tags) y endpoints compatibles; vLLM, llama.cpp y Ollama son viables con conversión a GGUF, aunque el repo no incluye pesos GGUF.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Error-Revision-32B | 4.022 M | No disponible | Accuracy@12 media 25,33 % | No disponible | Hugging Face (yunjae-won) |
| Qwen/Qwen3-4B (base) | 4.022 M | No disponible | No disponible en esta ficha | No disponible | Hugging Face (Qwen) |
| Qwen3-14B | 14B (aprox.) | No disponible | No disponible en esta ficha | No disponible | Hugging Face (Qwen) |
| Qwen3-32B | 32B (aprox.) | No disponible | No disponible en esta ficha | No disponible | Hugging Face (Qwen) |

El modelo se compara naturalmente con su base Qwen3-4B y con las políticas maestras usadas en destilación (Qwen3-14B y Qwen3-32B), pero no se han publicado números de esos modelos en la información disponible.

## Limitaciones y advertencias

- Es un ajuste fino especializado en matemáticas: su rendimiento fuera de tareas matemáticas puede degradarse respecto a Qwen3-4B.
- Riesgo de alucinación en razonamientos matemáticos: al ser un modelo de 4B con 50 pasos de entrenamiento, puede producir pasos convincentes pero incorrectos.
- La métrica publicada es Accuracy@12, no precisión en una única muestra; el rendimiento en modo greedy o pass@1 no está documentado.
- La evaluación se realizó con el modo thinking desactivado; el comportamiento con thinking activado no se detalla.
- Licencia no disponible: verificar las condiciones de uso comercial antes de desplegar, ya que la licencia de Qwen3-4B y la del ajuste no están confirmadas en la ficha.
- Idiomas no disponibles: no se documenta soporte multilingüe más allá de los prompts en inglés usados en evaluación.
- Tamaño del repo de 40,2 GB, probablemente debido a múltiples checkpoints; la descarga completa consume espacio considerable.
- Pocas descargas (76) y 1 like: validación de la comunidad limitada.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Error-Revision-32B)
- [Checkpoint step-50](https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Error-Revision-32B/tree/step-50)
- [Artículo: Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers](https://arxiv.org/abs/2612.15491)
- [Colección CRISP](https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies)
- [Modelo base Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B)
- [Dataset OpenThoughts math split](https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split)

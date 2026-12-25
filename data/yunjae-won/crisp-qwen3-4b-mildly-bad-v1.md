# yunjae-won/CRISP-Qwen3-4B-Mildly-Bad-v1

## Resumen

CRISP-Qwen3-4B-Mildly-Bad-v1 es un ajuste fino (finetune) del modelo base Qwen/Qwen3-4B, publicado por el usuario yunjae-won el 22 de diciembre de 2026. Se trata de un modelo de generación de texto orientado a razonamiento matemático, entrenado mediante destilación contrastiva de conocimiento (contrastive distillation) con un profesor Qwen3-14B, según el método "Mildly Bad v1" descrito en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (ICLR 2027).

El modelo tiene 4.022.468.096 parámetros en pesos completos (aproximadamente 4.000 millones) y se distribuye en formato safetensors para la librería transformers. Su relevancia radica en que implementa una técnica de destilación que utiliza un profesor "ligeramente peor" (negatively steered reference policy) para mejorar el aprendizaje del estudiante, con un resultado documentado de 40,18% de Accuracy@12 medio en un conjunto de benchmarks matemáticos (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre).

El entrenamiento se realizó sobre el dataset OpenThoughts math split (30.000 ejemplos aproximadamente) durante 50 pasos, con un coeficiente de penalización KL de 0,05. La model card no proporciona información sobre licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B); detalles internos no disponibles |
| Parámetros totales | 4.022.468.096 (aproximadamente 4,02 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer de aproximadamente 4.000 millones de parámetros, y se ajusta mediante destilación contrastiva de conocimiento. El método "Mildly Bad v1" emplea como profesor un Qwen3-14B bajo prompt matemático estándar y una política de referencia negativamente guiada (negatively steered Qwen3-14B). La función de recompensa compara ambas salidas, y un ejemplo one-shot resuelve el problema correctamente pero selecciona la respuesta incorrecta. Se aplica una penalización KL reversa (β = 0,05) para regularizar al estudiante hacia su política inicial.

El entrenamiento se realizó sobre el dataset yunjae-won/openthoughts_math_30k_opsd_split durante 50 pasos. El checkpoint por defecto es step-50 (al que apunta la rama main), y se publican tags cada 10 pasos (step-10 a step-50). La evaluación se realizó con el modo de razonamiento (thinking) desactivado, muestreando 12 completaciones por problema con temperatura 1,0, top-p 1,0 y sin corte top-k, con un límite de 16.384 tokens nuevos. No se documenta el uso de RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento matemático, con especial énfasis en problemas de competición (AMC, AIME, HMMT).
- Destilación de conocimiento desde un profesor de mayor tamaño (Qwen3-14B) para mejorar el rendimiento del estudiante de 4B.
- Modo de razonamiento (thinking) disponible en el modelo base, aunque la evaluación se realizó con dicho modo desactivado.
- Capacidad de generar múltiples muestras por problema (evaluación con 12 completaciones por pregunta).
- Soporte de conversación (etiqueta conversational).
- Capacidades multilingües: no disponibles (no se documentan).
- Soporte de tool calling o function calling: no disponible.
- Capacidades de visión, audio o agentes: no disponibles.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está entrenado específicamente en problemas de AMC, AIME y HMMT, por lo que puede utilizarse para generar soluciones paso a paso en entornos educativos o de investigación en razonamiento matemático.
- Generación de datos sintéticos matemáticos: al ser un modelo de 4B parámetros con buen rendimiento en Accuracy@12, puede emplearse para generar múltiples soluciones candidatas por problema y filtrar las correctas en pipelines de aumento de datos.
- Investigación en destilación de conocimiento: el modelo sirve como caso de estudio reproducible del método "Mildly Bad v1" para investigadores que quieran replicar o extender la técnica de destilación contrastiva.
- Evaluación comparativa de métodos de destilación: al publicarse checkpoints intermedios (step-10 a step-50), permite analizar la evolución del rendimiento a lo largo del entrenamiento en experimentos de ablación.
- Tutoría matemática automatizada: con 4.000 millones de parámetros cabe en GPU de consumo (con cuantización), lo que permite desplegarlo localmente para asistencia en resolución de problemas matemáticos.
- Benchmarking de modelos pequeños en razonamiento: puede utilizarse como referencia en estudios que comparen modelos de 4B parámetros en tareas de matemáticas con el modo thinking desactivado.

## Benchmarks y rendimiento

La model card proporciona un único dato agregado: Accuracy@12 medio de 40,18% en el checkpoint step-50, promediado sobre AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre, con thinking desactivado, temperatura 1,0, top-p 1,0, sin top-k y límite de 16.384 tokens nuevos.

| Benchmark | Resultado |
|---|---|
| Accuracy@12 medio (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 40,18% |

No se han publicado resultados desglosados por benchmark ni comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, un modelo de 4.000 millones de parámetros en fp16 requiere aproximadamente 8 GB de VRAM solo para los pesos, más memoria para el contexto.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 8-16 GB de VRAM (por ejemplo, RTX 3060 12GB, RTX 4070, RTX 4090) usando cuantización, aunque no se documenta oficialmente.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag presente), endpoints_compatible. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Mildly-Bad-v1 | 4,02B | No disponible | 40,18% Accuracy@12 medio (5 benchmarks) | No disponible | Hugging Face (85 descargas) |
| Qwen/Qwen3-4B (base) | 4B | No disponible | No disponible en la información | No disponible | Hugging Face |
| Qwen3-14B (profesor) | 14B | No disponible | No disponible en la información | No disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible consultar con el autor antes de usarlo en producción.
- Idiomas soportados no documentados: no se garantiza el rendimiento fuera del inglés o del ámbito matemático.
- Longitud de contexto no disponible: se desconoce la ventana máxima efectiva, lo que limita el diseño de aplicaciones con contexto largo.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar soluciones matemáticas plausibles pero incorrectas; se recomienda verificación automática en producción.
- Evaluación con thinking desactivado: el rendimiento documentado (40,18%) corresponde a ese modo; el comportamiento con thinking activado no está medido.
- Dataset de entrenamiento pequeño (30.000 ejemplos) y solo 50 pasos: el ajuste es limitado y puede no generalizar fuera del dominio matemático.
- Modelo muy reciente (creado el 22 de diciembre de 2026) con 85 descargas y 0 likes: ecosistema y validación comunitaria mínimos.
- Tamaño del repositorio de 40,2 GB: incluye múltiples checkpoints (step-10 a step-50), lo que puede complicar el almacenamiento y la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Mildly-Bad-v1
- Artículo: https://arxiv.org/abs/2612.15491
- Colección de modelos: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Mildly-Bad-v1/tree/step-50

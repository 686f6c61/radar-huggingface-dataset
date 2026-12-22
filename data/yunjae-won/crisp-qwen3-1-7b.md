# yunjae-won/CRISP-Qwen3-1.7B

## Resumen

CRISP-Qwen3-1.7B es un ajuste fino (finetune) del modelo Qwen3-1.7B de Qwen, desarrollado por el usuario yunjae-won, que aplica la metodología CRISP (Contrastive Rewards from Instruction-Steered Policies) descrita en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491). El modelo está especializado en razonamiento matemático y se ha obtenido mediante destilación de conocimiento desde un profesor Qwen3-14B.

La innovación principal del método consiste en puntuar cada token del estudiante dos veces con el profesor: una con un prompt matemático estándar y otra con una instrucción para razonar incorrectamente. La diferencia de log-probabilidades sirve como recompensa contrastiva para guiar el entrenamiento. El modelo se entrenó sobre el split matemático de OpenThoughts (30.000 ejemplos), con un coeficiente KL de 0,05 y 100 pasos de entrenamiento.

El checkpoint principal corresponde al paso 50, con una precisión media Accuracy@12 del 28,26% promediada en AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre. Es relevante porque demuestra que un modelo de 1.700 millones de parámetros puede mejorarse de forma notable en matemáticas mediante destilación contrastiva con un profesor más grande, sin necesidad de RLHF tradicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-1.7B, con 1.720.574.976 parámetros totales. El entrenamiento es un ajuste fino supervisado mediante destilación de conocimiento contrastiva (CRISP) usando Qwen3-14B como profesor. El profesor puntúa cada token del estudiante dos veces: una con el prompt matemático estándar y otra con una instrucción para razonar incorrectamente; la diferencia de log-probabilidades entre ambas puntuaciones actúa como recompensa.

El conjunto de datos de entrenamiento es el split matemático de OpenThoughts (yunjae-won/openthoughts_math_30k_opsd_split), con 30.000 ejemplos. El entrenamiento se realizó durante 100 pasos con un coeficiente KL (β) de 0,05. Se publican checkpoints etiquetados cada 10 pasos, desde step-10 hasta step-100, y la rama principal apunta a step-50, que es el checkpoint reportado en la Tabla 3 del artículo. No se mencionan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento matemático especializado, entrenado específicamente sobre problemas de matemáticas.
- Destilación contrastiva con profesor Qwen3-14B, lo que le permite aprender de errores guiados por instrucciones.
- Compatible con text-generation-inference y endpoints.
- No se especifican capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo en la información disponible.
- No se indica soporte de etiquetas think en la model card, aunque el modelo base Qwen3-1.7B las soporta; la evaluación se realizó con el modo de pensamiento desactivado.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está evaluado en AMC23, AIME24, AIME25 y HMMT25, por lo que es adecuado para generar soluciones de problemas de matemáticas de nivel preuniversitario y universitario.
- Generación de soluciones paso a paso: al haberse entrenado con destilación contrastiva sobre trayectorias de razonamiento, puede producir cadenas de razonamiento matemático detalladas.
- Investigación en destilación de conocimiento: sirve como referencia reproducible para estudiar el método CRISP y comparar checkpoints intermedios (step-10 a step-100).
- Evaluación de métodos de ajuste fino en modelos pequeños: útil para experimentos que comparan destilación contrastiva frente a destilación estándar en modelos de 1.700 millones de parámetros.
- Despliegue en entornos con recursos limitados: al tener 1.720 millones de parámetros, puede ejecutarse en GPUs de consumo, lo que lo hace apto para prototipos de razonamiento matemático en local.
- Generación de datos sintéticos matemáticos: puede usarse para producir soluciones candidatas que luego se filtren o verifiquen en pipelines de aumento de datos.

## Benchmarks y rendimiento

La model card reporta un único dato agregado:

| Metrica | Valor |
|---|---|
| Mean Accuracy@12 (step-50) | 28,26% |

La métrica se calculó promediando Accuracy@12 sobre AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre. La evaluación se realizó con el modo de pensamiento desactivado, 12 completions por problema, temperatura 1,0, top-p 1,0, sin cutoff de top-k y un límite de 16.384 tokens nuevos. No se publican resultados desglosados por benchmark ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.720 millones de parámetros, en fp16 serían aproximadamente 3,4 GB de pesos, y en cuantizaciones de 8 bits o 4 bits sería aún menor.
- GPU recomendadas: no especificadas en la información disponible.
- Cabe en GPU de consumo: por el tamaño de parámetros, es plausible en GPUs de consumo con suficiente VRAM, pero no se confirma en la model card.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles, según los tags del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-1.7B | 1.720.574.976 | no disponible | Mean Accuracy@12 28,26% | no disponible | Hugging Face (yunjae-won) |
| Qwen3-1.7B (base) | 1.720.574.976 | no disponible | no disponible en esta ficha | no disponible | Hugging Face (Qwen) |
| Qwen3-14B (profesor) | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face (Qwen) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; debe verificarse antes de cualquier despliegue en producción.
- Idiomas no disponibles: no se especifica el soporte multilingüe; el entrenamiento se centró en matemáticas, probablemente en inglés.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; como modelo de 1.700 millones de parámetros, es esperable un riesgo mayor que en modelos más grandes.
- La evaluación se realizó con el modo de pensamiento desactivado; el rendimiento con etiquetas think activadas no está reportado.
- El modelo está especializado en matemáticas; su rendimiento en tareas generales de texto puede degradarse respecto al Qwen3-1.7B base.
- El repositorio ocupa 34,4 GB, lo que incluye múltiples checkpoints (step-10 a step-100); debe seleccionarse el checkpoint adecuado.
- No hay descargas ni likes registrados en el Hub en el momento de la consulta, lo que indica que es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-1.7B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-1.7B/tree/step-50
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Artículo (arXiv:2612.15491): https://arxiv.org/abs/2612.15491
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies

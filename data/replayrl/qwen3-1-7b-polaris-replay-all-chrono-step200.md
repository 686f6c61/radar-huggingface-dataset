# replayRL/qwen3-1.7b-polaris-replay-all-chrono-step200

## Resumen

qwen3-1.7b-polaris-replay-all-chrono-step200 es un checkpoint intermedio publicado por el usuario replayRL dentro del proyecto replayRL, una línea de investigación centrada en el replay de rollouts (rollout replay). El modelo parte de Qwen/Qwen3-1.7B-Base, el modelo base de la familia Qwen3 de Alibaba, y se obtiene mediante entrenamiento supervisado de máxima verosimilitud sobre los rollouts archivados de una ejecución online de MaxRL en el entorno Polaris-53K, un conjunto de 53.257 problemas de matemáticas.

La relevancia de esta ficha es metodológica más que de producto: no se trata de un modelo afinado por RL en el sentido habitual, sino de un checkpoint de replay que reconstruye, paso a paso y en orden cronológico, las respuestas generadas durante 200 pasos de una ejecución online. Las recompensas solo se emplean para seleccionar qué respuestas se reproducen, no entran en la función de pérdida. Esto lo convierte en una pieza útil para estudiar la dinámica del aprendizaje por refuerzo y comparar el replay con el checkpoint online equivalente.

El modelo tiene 1.720.574.976 parámetros (1,7 mil millones) y un repositorio de 6,9 GB en formato safetensors. La información publicada no detalla la longitud de contexto, los idiomas soportados ni la licencia, por lo que esos datos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B-Base; detalles no disponibles en la información proporcionada) |
| Parámetros totales | 1.720.574.976 (1,7 mil millones) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; al ser safetensors se puede cuantizar con herramientas estándar (GGUF, AWQ, GPTQ), aunque no se documenta |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-1.7B-Base, un transformer decoder-only de 1,7 mil millones de parámetros. La model card no describe la arquitectura interna (número de capas, dimensiones, tipo de atención), por lo que ese detalle queda como no disponible. El checkpoint se entrena con un objetivo de máxima verosimilitud (token-mean NLL) sobre las respuestas archivadas, usando AdamW con weight decay 0,01, gradient clipping de 1,0 y una actualización por cada paso archivado. El learning rate es 1e-6 y el entrenamiento se inicia desde Qwen3-1.7B-Base, no desde el checkpoint online.

La innovación metodológica está en el proceso: la ejecución online original (MaxRL con verl) generó 256 prompts × 16 rollouts por paso, con temperatura 1,0, sin término KL, gradient clip 0,3 y un límite de 4.096 tokens por respuesta. Esos rollouts se archivan en el dataset replayRL/rollouts-qwen3-1.7b-polaris-maxrl y se reproducen en orden cronológico (todos los pasos 1-200, en orden de generación). Las recompensas solo seleccionan qué respuestas se replayed; no hay interacción con el entorno ni señal de recompensa en la pérdida. El resultado es un checkpoint de replay comparable con el checkpoint online del paso 200.

## Capacidades

- Generación de texto y razonamiento matemático: el entrenamiento se centra en problemas de matemáticas del entorno Polaris-53K, por lo que la competencia principal es la resolución de problemas matemáticos paso a paso.
- Razonamiento multi-paso: las respuestas se generaron con un límite de 4.096 tokens, lo que permite cadenas de razonamiento de longitud media.
- Generación de código y capacidades generales: no documentadas en la información proporcionada; al derivar de Qwen3-1.7B-Base es plausible que conserve parte de las capacidades del base, pero no hay confirmación.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible; el entrenamiento es de replay offline sin interacción con entorno.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; no se documenta ninguna.

## Casos de uso

- Investigación sobre replay en RL: el checkpoint permite comparar la dinámica del replay cronológico con el checkpoint online del paso 200, aislando el efecto de la reproducción de rollouts frente al aprendizaje online.
- Estudio de la estabilidad del entrenamiento: al usar NLL con recompensas solo para selección, sirve para analizar si el replay reproduce o no las ganancias del RL online en tareas matemáticas.
- Evaluación de métodos de selección de datos: el archivo de rollouts etiquetado con recompensas permite experimentar con distintos criterios de selección y medir su impacto en math500 y aime25.
- Reproducibilidad de experimentos: al publicarse el dataset de rollouts y la receta online, el checkpoint facilita replicar resultados y auditar la metodología.
- Generación de soluciones matemáticas en entornos controlados: con 65,2% mean@16 en math500, puede usarse como generador de soluciones candidatas en pipelines de verificación, aunque con reservas por su tamaño reducido.
- Docencia y divulgación: sirve como ejemplo didáctico de cómo se construye un checkpoint de replay a partir de un archivo de rollouts y de cómo se comparan métricas mean@k y pass@k.
- Baseline para modelos pequeños de matemáticas: útil como referencia de 1,7B parámetros en experimentos con modelos mayores o con RL online.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor |
|---|---|---|
| math500 | mean@16 | 65,2% |
| math500 | pass@16 | 89,0% |
| aime25 | mean@64 | 4,5% |
| aime25 | pass@64 | 36,7% |

Muestreo: temperatura 0,6, top-p 0,95. No se proporcionan resultados de MMLU, HumanEval ni GSM8K, ni comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 1,7-2 GB; en 4 bits, alrededor de 1-1,5 GB (estimaciones a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto moderado; A100, H100 o L40S para despliegues con mayor concurrencia.
- GPU de consumo: sí, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y similares, especialmente en cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM, llama.cpp u Ollama tras conversión a GGUF, aunque no se documenta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-all-chrono-step200 | 1,7B | no disponible | math500 mean@16 65,2%; aime25 mean@64 4,5% | no disponible | Hugging Face (replayRL) |
| Qwen/Qwen3-1.7B-Base | 1,7B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Qwen) |
| Checkpoint online del paso 200 (misma ejecución MaxRL) | 1,7B | no disponible | no disponible en esta ficha | no disponible | referenciado en la model card, no enlazado |

La comparación directa con alternativas de la misma categoría (modelos de 1,7B afinados para matemáticas) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 200) de un experimento de replay, no un modelo final ni un producto listo para producción.
- El entrenamiento se limita a problemas matemáticos de Polaris-53K; el rendimiento en otras tareas no está documentado y probablemente sea inferior al del base.
- El rendimiento en aime25 es bajo (4,5% mean@64), lo que indica escasa capacidad en problemas de competición de alta dificultad.
- Las recompensas solo seleccionan respuestas; no hay optimización por RL en la pérdida, por lo que las ganancias frente al base no están garantizadas ni cuantificadas en la información disponible.
- No se documentan sesgos conocidos, riesgo de alucinación ni comportamiento multilingüe; al derivar de un modelo base, es esperable que herede los sesgos y limitaciones de Qwen3-1.7B-Base.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial; conviene verificar la licencia del modelo base antes de cualquier despliegue.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.
- La fecha de creación indicada (2026-12-06) es futura respecto a la mayoría de referencias, lo que conviene tener en cuenta al citar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-all-chrono-step200
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base

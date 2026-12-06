# replayRL/qwen3-1.7b-polaris-online-step400

## Resumen

qwen3-1.7b-polaris-online-step400 es un checkpoint intermedio de un proceso de aprendizaje por refuerzo (RL) Online MaxRL sobre el modelo base Qwen3-1.7B-Base, publicado por el proyecto replayRL. El modelo se ha entrenado específicamente sobre el entorno Polaris-53K math, un conjunto de 53.257 prompts de temática matemática, y el checkpoint corresponde al paso 400 de una ejecución de 500 pasos. Su propósito es servir como material de investigación reproducible para el estudio de dinámicas de RL online, no como un modelo de propósito general.

La relevancia de este checkpoint es doble: por un lado, documenta el estado de un modelo pequeño (2.031.739.904 parámetros reales según safetensors) tras 400 pasos de optimización con una configuración concreta (256 prompts x 16 rollouts por paso, learning rate 1e-6, sin término KL, temperatura 1.0 y límite de respuesta de 4.096 tokens); por otro, se acompaña de un archivo de rollouts público que permite auditar el proceso de entrenamiento. El modelo base Qwen3-1.7B-Base es un transformer decoder-only de la familia Qwen3, aunque la model card no detalla la arquitectura interna ni la longitud de contexto.

Al tratarse de un checkpoint de RL sobre un modelo base pequeño y especializado en matemáticas, sus capacidades conversacionales generales no están garantizadas y la información sobre licencia, idiomas y cuantizaciones no está disponible en la model card. Es un artefacto de investigación, no un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3; detalles internos no disponibles) |
| Parametros totales | 2.031.739.904 (dato real de safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer decoder-only de la familia Qwen3 con 1.700 millones de parámetros nominales (2.031.739.904 reales en el checkpoint). Sobre esa base se aplica un proceso de RL online denominado Online MaxRL, implementado con la librería verl. La configuración de entrenamiento es la siguiente: 256 prompts por paso, 16 rollouts por prompt, learning rate de 1e-6, gradient clipping de 0.3, sin término de divergencia KL, temperatura de muestreo de 1.0 y un límite de 4.096 tokens por respuesta. El entorno de entrenamiento es Polaris-53K math, con 53.257 prompts matemáticos.

El checkpoint publicado corresponde al paso 400 de una ejecución de 500 pasos. El proyecto replayRL (rollout replay) acompaña al modelo con un archivo público de rollouts (replayRL/rollouts-qwen3-1.7b-polaris-maxrl) que documenta las trayectorias generadas durante el entrenamiento, lo que permite reproducir y auditar el proceso. No se detalla en la model card si hubo fases previas de SFT, DPO o RLHF, ni la composición exacta del dataset más allá de su naturaleza matemática.

## Capacidades

- Generación de texto y razonamiento matemático: el entrenamiento sobre Polaris-53K math está orientado a la resolución de problemas matemáticos, con resultados medidos en math500 y aime25.
- Razonamiento multi-paso: el formato de RL con 16 rollouts por prompt y límite de 4.096 tokens favorece cadenas de razonamiento largas.
- Generación de código y matemáticas: no hay evidencia específica de capacidades de código en la model card; las capacidades matemáticas sí están documentadas mediante benchmarks.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modelo es un checkpoint de RL, no un agente entrenado para uso de herramientas.
- Capacidades multilingües: no disponibles; la model card no especifica idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles; no se mencionan en la model card.
- Conversacional: la etiqueta "conversational" aparece en los tags de Hugging Face, pero el modelo base es Qwen3-1.7B-Base (no instruct), por lo que el ajuste conversacional no está garantizado.

## Casos de uso

- Investigación en RL online: el checkpoint permite estudiar la evolución de un modelo pequeño a lo largo de 400 pasos de Online MaxRL, comparando con checkpoints intermedios y con el estado final del paso 500. Es adecuado porque se publica junto al archivo de rollouts.
- Reproducción de experimentos: investigadores pueden reentrenar o auditar la receta (256 prompts x 16 rollouts, lr 1e-6, sin KL) usando el archivo de rollouts como referencia, lo que facilita la verificación de resultados.
- Evaluación de métodos de RL sin término KL: el checkpoint sirve para analizar el efecto de eliminar la penalización KL en la estabilidad y el rendimiento de un modelo de 1.7B, un caso de estudio poco frecuente en la literatura abierta.
- Generación de soluciones matemáticas en entornos controlados: con un rendimiento de 68,6% mean@16 en math500, puede emplearse en pipelines internos de generación de borradores de soluciones matemáticas que luego se validan automáticamente.
- Análisis de decodificación y muestreo: al haberse entrenado con temperatura 1.0 y evaluado con temperatura 0.6 y top-p 0.95, el modelo es útil para estudiar la sensibilidad del rendimiento a los parámetros de muestreo en tareas matemáticas.
- Baseline para comparativas de RL: sirve como referencia para comparar recetas de RL (MaxRL, PPO, GRPO) sobre el mismo modelo base y el mismo entorno Polaris-53K, dado que la configuración está documentada con precisión.
- Estudio de la brecha entre mean@k y pass@k: los resultados (68,6% vs 90,6% en math500; 5,7% vs 33,3% en aime25) permiten analizar la diversidad de soluciones generadas y la consistencia del razonamiento.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor |
|---|---|---|
| math500 | mean@16 | 68,6% |
| math500 | pass@16 | 90,6% |
| aime25 | mean@64 | 5,7% |
| aime25 | pass@64 | 33,3% |

Muestreo empleado en la evaluación: temperatura 0.6, top-p 0.95. No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores, ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en safetensors ocupa 8,1 GB en el repositorio (probablemente en fp32 o bf16 con overhead). En bf16, los 2.031.739.904 parámetros requieren aproximadamente 4,1 GB solo para pesos; en fp32, unos 8,1 GB. No se dispone de datos de cuantización publicados.
- GPU recomendadas: una GPU consumer con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080) debería poder cargar el modelo en bf16 o fp16; para fp32 se recomienda 16 GB o más (RTX 4090, A100).
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB o superiores en bf16; no confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), y potencialmente llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque no se ofrecen en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | math500 (mean@16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-online-step400 | 2.031.739.904 | No disponible | 68,6% | No disponible | Hugging Face (replayRL) |
| Qwen/Qwen3-1.7B-Base | ~1.7B | No disponible en esta ficha | No disponible | No disponible en esta ficha | Hugging Face (Qwen) |
| Checkpoints intermedios del mismo run (pasos < 400) | 2.031.739.904 | No disponible | No disponible | No disponible | No disponibles en la información proporcionada |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento no puede completarse.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 400 de 500), no el modelo final del run; su rendimiento puede no representar el mejor estado alcanzado.
- El entrenamiento se limita a matemáticas (Polaris-53K math); el rendimiento en otras tareas (código, conversación general, multilingüe) no está evaluado y probablemente sea degradado respecto al modelo base.
- El modelo base es Qwen3-1.7B-Base, no una variante instruct; no se garantiza un comportamiento conversacional alineado ni seguimiento de instrucciones.
- Riesgo de alucinación: inherente a los modelos de lenguaje; en matemáticas puede producir razonamientos plausibles pero incorrectos, especialmente en problemas de competición (aime25 mean@64 de solo 5,7%).
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier uso en producción.
- Idiomas no especificados: no hay garantía de soporte multilingüe más allá de lo que herede del modelo base.
- Longitud de contexto no documentada: no se puede planificar su uso en escenarios de contexto largo sin verificación empírica.
- Sin datos de cuantización publicados: el despliegue eficiente en hardware limitado requiere generar cuantizaciones propias.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-online-step400
- Archivo de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Librería verl (mencionada en la model card): no se proporciona enlace en la información disponible
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web.

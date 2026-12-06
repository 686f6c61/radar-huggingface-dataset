# replayRL/qwen3-1.7b-polaris-replay-incorrect-chrono-step300

## Resumen

qwen3-1.7b-polaris-replay-incorrect-chrono-step300 es un checkpoint intermedio publicado por el proyecto replayRL dentro de su línea de investigación sobre replay de rollouts. Se construye a partir de Qwen/Qwen3-1.7B-Base, el modelo denso de 1.700 millones de parámetros de la familia Qwen3 de Alibaba, y no es un modelo afinado para uso general, sino una pieza experimental de un estudio metodológico sobre cómo reproducir el entrenamiento por refuerzo sin interacción con el entorno.

El modelo pertenece a un experimento de replay cronológico de respuestas incorrectas: se toman las respuestas erróneas archivadas durante los pasos online 1-300 de una ejecución de MaxRL sobre el entorno Polaris-53K de matemáticas, y se reentrena el modelo base mediante máxima verosimilitud sobre esas respuestas. Las recompensas solo se emplean para seleccionar qué respuestas se reproducen, no aparecen en la función de pérdida. El resultado es un checkpoint de 1.720.574.976 parámetros en safetensors, con un repositorio de 6,9 GB.

Su relevancia es fundamentalmente metodológica: sirve para estudiar la dinámica del aprendizaje por refuerzo (deriva de política, olvido, acumulación de errores) sin necesidad de volver a ejecutar rollouts costosos. No está pensado como modelo de producción, sino como material de análisis para investigadores en RL y en entrenamiento de modelos de razonamiento matemático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B-Base) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Entorno de entrenamiento | Polaris-53K math (53.257 prompts) |
| Tamano del repositorio | 6,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-1.7B-Base, un transformer denso de 1.700 millones de parámetros. Sobre esa base, el checkpoint se obtiene mediante un procedimiento de replay de máxima verosimilitud: se parte del modelo base original (no de un checkpoint online previo) y se aplica un entrenamiento supervisado con pérdida NLL promediada por token sobre las respuestas incorrectas archivadas de los pasos online 1-300 de una ejecución MaxRL. El optimizador es AdamW con weight decay 0,01, gradient clipping de 1,0 y learning rate 1e-6, con una actualización por cada paso archivado.

La receta online que generó el archivo de rollouts empleaba MaxRL sobre verl con Qwen3-1.7B-Base, 256 prompts por paso con 16 rollouts cada uno, learning rate 1e-6, gradient clipping de 0,3, sin término KL, temperatura de muestreo 1,0 y un límite de 4.096 tokens por respuesta. La innovación metodológica clave es que el replay no interactúa con el entorno ni recibe recompensas en la pérdida: las recompensas solo filtran qué respuestas se reproducen (en este caso, únicamente las incorrectas), lo que permite aislar el efecto de la recompensa en la dinámica de entrenamiento. El checkpoint corresponde al paso 300 del replay.

## Capacidades

- Generación de texto conversacional, heredada de la base Qwen3-1.7B-Base.
- Razonamiento matemático: es la capacidad sobre la que se ha entrenado el replay, mediante respuestas a problemas del conjunto Polaris-53K math.
- Generación de cadenas de razonamiento largas: la receta original permitía respuestas de hasta 4.096 tokens.
- Capacidad multilingüe: no documentada en la información disponible; depende del modelo base.
- Tool calling / function calling: no documentado para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento se limita a replay de respuestas matemáticas.
- Modo thinking explícito: no documentado para este checkpoint (aunque Qwen3 introduce etiquetas think en sus variantes instruct, este es un derivado de la base).
- Vision y audio: no soportados.

## Casos de uso

- Investigación sobre dinámica de RL: el checkpoint permite analizar cómo evoluciona la política tras 300 pasos de replay de respuestas incorrectas, comparándolo con el modelo base y con checkpoints online, sin necesidad de reejecutar rollouts.
- Estudio de olvido catastrófico: al entrenar solo con respuestas incorrectas de matemáticas, sirve para medir la degradación de capacidades generales (lenguaje, conocimiento) respecto a Qwen3-1.7B-Base.
- Análisis de acumulación de errores: al reproducir exclusivamente respuestas erróneas, es un banco de pruebas para estudiar si el modelo amplifica patrones de fallo o los corrige por imitación de la estructura de la respuesta.
- Reproducibilidad de experimentos RL: junto con el archivo de rollouts replayRL/rollouts-qwen3-1.7b-polaris-maxrl, permite replicar y auditar la receta de replay en un entorno controlado.
- Baseline para comparativas de métodos de entrenamiento: sirve como referencia intermedia frente a checkpoints online y frente a variantes de replay (por ejemplo, replay de respuestas correctas o mixto).
- Docencia y divulgación sobre RLHF/RLVR: es un ejemplo concreto y de tamaño manejable (1,7B) para explicar la diferencia entre entrenamiento online con recompensas y replay supervisado con recompensas solo como filtro de selección.
- Evaluación de robustez en matemáticas: con 66,5% mean@16 en math500, puede usarse como modelo de referencia de bajo coste en pipelines de evaluación de razonamiento matemático.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| math500 | mean@16 | 66,5% |
| math500 | pass@16 | 88,6% |
| aime25 | mean@64 | 5,2% |
| aime25 | pass@64 | 33,3% |

Muestreo empleado en la evaluación: temperatura 0,6 y top-p 0,95. No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,7-2 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,9-1,2 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en datacenter, A100, H100 o L40S ofrecen margen amplio para lotes grandes.
- Cabe en GPU consumer: sí, en todas las GPU con 8 GB o más, incluso en fp16.
- Opciones de despliegue: transformers (formato nativo safetensors), text-generation-inference (etiqueta endpoints_compatible), y previsiblemente llama.cpp/Ollama/vLLM tras conversión a GGUF o con soporte de Qwen3, aunque no está documentado en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | math500 (mean@16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-incorrect-chrono-step300 | 1,72B | no disponible | 66,5% | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3-1.7B (instruct) | 1,72B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks de los modelos comparables ni de otras alternativas de la misma categoría (modelos de 1-2B especializados en matemáticas mediante RL), por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Checkpoint experimental e intermedio: no es un modelo final ni está pensado para uso en producción; su propósito es la investigación sobre replay en RL.
- Entrenado exclusivamente con respuestas incorrectas: esto puede sesgar la distribución de salida hacia patrones de error y degradar la calidad de las respuestas correctas en comparación con el modelo base.
- Riesgo elevado de alucinación en matemáticas: al imitar respuestas erróneas, puede reproducir razonamientos plausibles pero incorrectos con alta confianza.
- Idiomas soportados no documentados: se desconoce si el replay ha afectado al rendimiento multilingüe del modelo base.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue.
- Sin datos de sesgos: no se ha publicado ninguna evaluación de sesgos para este checkpoint.
- Sin soporte documentado de tool calling ni de agentes: no debe asumirse que estas capacidades del modelo base se conserven tras el replay.
- Contexto no especificado: no se confirma la longitud de contexto efectiva tras el entrenamiento.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; el estado del arte del checkpoint no está contrastado de forma independiente.
- El checkpoint se creó el 6 de diciembre de 2026 y se actualizó el mismo día; no hay historial de revisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-incorrect-chrono-step300
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Archivo de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Perfil del autor: https://huggingface.co/replayRL

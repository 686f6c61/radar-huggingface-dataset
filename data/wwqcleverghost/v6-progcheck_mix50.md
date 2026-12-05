# wwqcleverghost/v6-progcheck_mix50

## Resumen

v6-progcheck_mix50 es una política de control visuomotor entrenada con el marco Diffusion Policy y publicada en el Hub mediante LeRobot. El autor es el usuario wwqcleverghost y el modelo se distribuye con licencia Apache 2.0. No es un modelo de lenguaje: es un checkpoint de robótica que genera trayectorias de acciones a partir de observaciones visuales y de estado, orientado a tareas de manipulación con contacto rico (contact-rich manipulation).

La arquitectura sigue el planteamiento de Diffusion Policy (arXiv:2303.04137): el control se formula como un proceso generativo de difusión que produce secuencias de acciones suaves y multimodales, en lugar de una regresión directa acción por paso. El checkpoint contiene 271.332.028 parámetros en formato safetensors, con un tamaño de repositorio de 1,1 GB, lo que sugiere pesos en precisión de 32 bits o una mezcla de componentes de visión y difusión.

El modelo se entrenó durante 40.000 pasos el 2026-11-08 sobre un dataset local no publicado en el Hub (el campo de dataset apunta a wwqcleverghost/v6-handover-curated-cumprog). Su relevancia es acotada: es un artefacto de experimentación con 9 descargas y sin métricas publicadas, útil como referencia de un pipeline LeRobot completo (entrenamiento, registro y evaluación) más que como política lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (control visuomotor generativo por difusión), implementada en LeRobot |
| Parametros totales | 271.332.028 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones y horizonte de acciones) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, un esquema en el que la política aprende la distribución condicional de secuencias de acciones mediante un proceso de difusión denoising. En lugar de predecir una única acción por paso, el modelo genera un horizonte de acciones coherente, lo que favorece la suavidad de la trayectoria y la capacidad de modelar multimodabilidad en tareas de manipulación con contacto. La implementación corresponde a LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica.

El entrenamiento se realizó durante 40.000 pasos con la revisión git 5c82a505 (etiquetada como "stage progress feedback") y fecha 2026-11-08. El dataset de entrenamiento es local y no está publicado en el Hub; el campo de dataset de la model card apunta a wwqcleverghost/v6-handover-curated-cumprog. No se documentan el número de tokens (no aplica), la composición del dataset, ni si hubo ajuste por refuerzo o preferencias; en este tipo de políticas el aprendizaje es por imitación supervisada sobre demostraciones. La model card incluye un ejemplo de entrenamiento con `--policy.type=act`, lo que parece un resto de plantilla y no refleja necesariamente el tipo de política realmente entrenada (diffusion).

## Capacidades

- Generación de trayectorias de acciones multimodales y suaves para control visuomotor.
- Manipulación robótica con contacto rico, el escenario para el que Diffusion Policy está diseñado.
- Aprendizaje por imitación a partir de demostraciones (el dataset de entrenamiento es local).
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación/registro con `lerobot-record`.
- Evaluación sobre robots compatibles con LeRobot, como el `so100_follower` citado en la model card.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión más allá del uso de observaciones visuales propio de la política.

## Casos de uso

- Manipulación con contacto rico en laboratorio: usar el checkpoint como política de referencia para tareas de agarre y ensamblaje donde la generación de trayectorias suaves por difusión supera a la regresión directa.
- Reproducción de pipelines LeRobot: servir como ejemplo completo de entrenamiento, publicación en el Hub y evaluación con `lerobot-record` sobre un robot so100.
- Transferencia de habilidades por imitación: partir de los pesos publicados y hacer fine-tuning con un dataset propio de demostraciones para una tarea concreta.
- Investigación en Diffusion Policy: comparar el comportamiento de esta política de 40.000 pasos frente a variantes propias en el mismo entorno.
- Evaluación comparativa de políticas: usar el checkpoint como línea base en experimentos de manipulación con el mismo robot y protocolo de episodios.
- Docencia y formación: ilustrar el flujo completo de aprendizaje por imitación en robótica con una política de tamaño moderado (1,1 GB) y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 271 millones de parámetros en safetensors y 1,1 GB de repositorio, la inferencia en fp32 requeriría del orden de 1,1 GB solo para pesos, más memoria para el proceso de difusión y las observaciones visuales.
- GPU recomendadas: no documentadas por el autor; por tamaño, una GPU consumer moderna (RTX 3060 o superior) debería ser suficiente, aunque no hay confirmación oficial.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del checkpoint, pero no está verificado.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de CUDA mediante `--policy.device=cuda` en entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v6-progcheck_mix50 | 271.332.028 | no aplica | sin benchmarks publicados | Apache 2.0 | Hugging Face, 9 descargas |
| Otras políticas Diffusion Policy en LeRobot | no disponible | no aplica | no disponible | variable | Hub de Hugging Face |
| Políticas ACT en LeRobot | no disponible | no aplica | no disponible | variable | Hub de Hugging Face |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no tiene capacidades de razonamiento simbólico.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en tareas reales.
- Dataset de entrenamiento local y no publicado: no se puede auditar la composición ni la calidad de las demostraciones.
- Riesgo de sobreajuste al entorno y al robot de entrenamiento; la transferencia a otras configuraciones no está documentada.
- El ejemplo de entrenamiento de la model card usa `--policy.type=act`, lo que puede inducir a error sobre el tipo real de política.
- Licencia Apache 2.0: permite uso comercial, pero sin garantías del autor.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas, al no ser aplicables a un modelo de robótica.
- Uso en producción no recomendado sin una evaluación propia en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wwqcleverghost/v6-progcheck_mix50
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset referenciado: https://huggingface.co/datasets/wwqcleverghost/v6-handover-curated-cumprog

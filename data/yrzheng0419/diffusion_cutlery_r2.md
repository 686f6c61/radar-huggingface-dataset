# yrzheng0419/diffusion_cutlery_r2

## Resumen

`yrzheng0419/diffusion_cutlery_r2` es una política de control visuomotor entrenada con LeRobot que implementa Diffusion Policy, un enfoque que trata el control robótico como un proceso generativo de difusión. En lugar de predecir una única acción de forma determinista, el modelo genera trayectorias de acción multimodales y suaves mediante un proceso de denoising iterativo, lo que resulta especialmente útil en tareas de manipulación con contacto rico. Lo publica el usuario yrzheng0419 en el Hub de Hugging Face.

El modelo está entrenado específicamente sobre el dataset `yrzheng0419/cutlery_r2`, orientado a tareas de manipulación de cubertería, y está pensado para su despliegue sobre robots tipo SO-100 (brazo de bajo coste) mediante el stack LeRobot. No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino que consume observaciones visuales y de estado del robot para emitir secuencias de acciones.

Con 266.802.086 parámetros (aproximadamente 267 millones) y un repositorio de 1,1 GB en formato safetensors, es un modelo compacto que puede ejecutarse en GPUs de consumo. Su relevancia radica en ser un ejemplo reproducible de entrenamiento de políticas de imitación con difusión dentro del ecosistema LeRobot, con licencia Apache 2.0 y flujo de entrenamiento y evaluación documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política visuomotora generativa basada en difusión) |
| Parametros totales | 266.802.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre ventanas de observación definidas por la política) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot no documenta cuantizaciones para esta política) |
| Idiomas soportados | no disponible (modelo robótico, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot |
| Pipeline | robotics |
| Dataset de entrenamiento | yrzheng0419/cutlery_r2 |
| Tamano del repositorio | 1,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura corresponde a Diffusion Policy (paper arXiv:2303.04137), que modela la política de control como un proceso de difusión condicionado por observaciones. El modelo aprende a generar secuencias de acciones (action chunks) mediante denoising iterativo, lo que produce trayectorias suaves y multimodales, adecuadas para manipulación con contacto. La implementación concreta es la de LeRobot, que envuelve la política de difusión en su interfaz de entrenamiento y despliegue.

El entrenamiento se realizó mediante imitación supervisada sobre el dataset `yrzheng0419/cutlery_r2`, un conjunto de demostraciones teleoperadas de tareas con cubertería. No se dispone de información sobre el número de episodios, la composición exacta del dataset, ni sobre si se aplicaron etapas de refinamiento adicionales. La model card no detalla hiperparámetros de entrenamiento ni innovaciones técnicas más allá del propio enfoque de difusión. El comando de entrenamiento documentado usa `--policy.type=act` como ejemplo genérico de la guía de LeRobot, no necesariamente la configuración exacta de esta política.

## Capacidades

- Generación de trayectorias de acción multimodales y suaves mediante difusión, orientadas a manipulación con contacto rico.
- Control visuomotor a partir de observaciones de cámara y estado del robot (política de imitación).
- Producción de action chunks de varios pasos, lo que reduce la frecuencia de replanificación.
- Despliegue sobre robots SO-100 (variante `so100_follower`) mediante `lerobot-record`.
- Entrenamiento y evaluación reproducibles con el stack LeRobot (`lerobot-train`, `lerobot-record`).
- No soporta tool calling, agentes conversacionales, generación de texto, código, matemáticas ni capacidades multilingües: es un modelo exclusivamente robótico.

## Casos de uso

- Manipulación de cubertería en laboratorio: el modelo se usa para recoger, colocar y organizar cubiertos sobre una mesa, aprovechando la generación de trayectorias suaves de Diffusion Policy en tareas con contacto.
- Investigación en imitación robótica: sirve como punto de partida reproducible para comparar Diffusion Policy frente a otras políticas de LeRobot (ACT, etc.) sobre el mismo dataset.
- Prototipado con robot SO-100: al estar entrenado en el ecosistema LeRobot, se despliega directamente sobre el brazo de bajo coste SO-100 con `lerobot-record` y `--policy.path`.
- Evaluación de políticas de difusión en entornos reales: permite medir éxito de tareas contact-rich y comparar con políticas deterministas.
- Reentrenamiento con datos propios: el flujo documentado permite afinar la política sobre nuevos datasets de manipulación siguiendo la guía de LeRobot.
- Docencia y demostraciones: ejemplo compacto (267 M de parámetros) de un pipeline completo de entrenamiento y despliegue robótico con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de trayectoria ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 266,8 M de parámetros en safetensors (aproximadamente 1,1 GB en fp32), la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el comando documentado usa `--policy.device=cuda`. Una RTX 3060 o superior es suficiente para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM para inferencia; el entrenamiento requiere más memoria por el tamaño de lote y las imágenes.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), integración con robots SO-100; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yrzheng0419/diffusion_cutlery_r2 | 266,8 M | no aplica | Diffusion Policy (LeRobot) | Apache 2.0 | Hub de Hugging Face |
| Políticas ACT en LeRobot | no disponible | no aplica | Imitación determinista (action chunking) | según checkpoint | Hub de Hugging Face |
| Diffusion Policy original (paper) | no disponible | no aplica | Difusión para control visuomotor | según implementación | Repositorio de referencia |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas.

## Limitaciones y advertencias

- Modelo específico para el dataset `cutlery_r2`: su rendimiento fuera de esa distribución de tareas y entorno no está garantizado.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no soporta conversación ni tool calling.
- No se han publicado métricas de éxito ni benchmarks; no hay evidencia cuantitativa de robustez en producción.
- Riesgo de sobreajuste a las condiciones de iluminación, cámara y configuración del robot usadas en las demostraciones.
- La model card incluye un comando de entrenamiento con `--policy.type=act`, que puede no corresponder a la configuración real de esta política de difusión; conviene verificar la configuración antes de reentrenar.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin descargas ni likes en el momento de la consulta: no hay validación comunitaria del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrzheng0419/diffusion_cutlery_r2
- Dataset de entrenamiento: https://huggingface.co/datasets/yrzheng0419/cutlery_r2
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot

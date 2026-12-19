# YoyoWu/diffusion_cup_v2_160k

## Resumen

`YoyoWu/diffusion_cup_v2_160k` es una política de control visuomotor entrenada con el framework LeRobot de Hugging Face, basada en Diffusion Policy (paper arXiv 2303.04137). El modelo trata el control visuomotor como un proceso generativo de difusión: en lugar de predecir una acción puntual, genera trayectorias de acción multi-paso suaves, lo que lo hace especialmente adecuado para tareas de manipulación con alto contacto físico, como apilar vasos.

Lo desarrolla el usuario YoyoWu y se ha entrenado sobre el dataset propio `YoyoWu/cup_stacking_v2`, con 160.000 pasos de entrenamiento (según el sufijo del identificador). El repositorio contiene 266.802.560 parámetros en formato safetensors y ocupa 2,1 GB, con licencia Apache 2.0. Es un modelo de robótica, no un modelo de lenguaje: no procesa ni genera texto, sino observaciones (típicamente imágenes y estado del robot) para producir comandos de acción.

Su relevancia radica en que ejemplifica el flujo actual de entrenamiento de políticas de imitación reproducibles con LeRobot, integrables con robots de bajo coste como el SO-100 y desplegables mediante `lerobot-record`. No obstante, el modelo tiene un alcance muy específico (apilado de vasos) y un uso comunitario muy limitado (55 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor) |
| Parametros totales | 266.802.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de robótica) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, una arquitectura que formula el control visuomotor como un proceso de difusión generativo. La política aprende a denoising una trayectoria de acciones condicionada por las observaciones del entorno (imágenes de cámara y estado del robot), produciendo secuencias de acción multi-paso en lugar de una única acción por paso. Este enfoque mejora la suavidad de las trayectorias y el rendimiento en tareas de manipulación con contacto rico, donde los métodos de imitación clásicos tienden a ser menos estables.

El entrenamiento se ha realizado con LeRobot sobre el dataset `YoyoWu/cup_stacking_v2`. El identificador indica 160.000 pasos de entrenamiento (`160k`). No se dispone de información detallada sobre composición del dataset, número de episodios, aumentos de datos ni si se empleó algún tipo de refinamiento posterior. La model card no incluye detalles adicionales sobre hiperparámetros, arquitectura interna de la red de denoising o configuración del scheduler de difusión.

## Capacidades

- Control visuomotor para manipulación robótica: genera trayectorias de acción multi-paso a partir de observaciones.
- Especialización en tareas de apilado de vasos (cup stacking), según el dataset de entrenamiento.
- Compatible con el ecosistema LeRobot: entrenamiento e inferencia mediante `lerobot-train` y `lerobot-record`.
- Integración con robots de bajo coste tipo SO-100 (`so100_follower` en los ejemplos de la model card).
- No soporta generación de texto, razonamiento, código, matemáticas ni capacidades multilingües: es una política de robótica, no un modelo de lenguaje.
- No dispone de tool calling, function calling ni modo de razonamiento (thinking mode).
- No hay evidencia de capacidades multimodales más allá de la observación visual propia del control visuomotor.

## Casos de uso

- **Apilado automatizado de vasos en laboratorio**: el modelo se usa para controlar un brazo robótico SO-100 que apila vasos, aprovechando su especialización en tareas de contacto rico. Es adecuado porque ha sido entrenado específicamente sobre el dataset `cup_stacking_v2`.
- **Evaluación de políticas de imitación con LeRobot**: sirve como checkpoint de referencia para comparar el rendimiento de Diffusion Policy frente a otras políticas (por ejemplo, ACT) en la misma tarea, usando `lerobot-record` con 10 episodios de evaluación.
- **Investigación en aprendizaje por imitación**: útil como caso de estudio reproducible de cómo entrenar una política de difusión con LeRobot y evaluar su comportamiento en un entorno real.
- **Prototipado de manipulación con robots de bajo coste**: permite validar un pipeline completo (dataset, entrenamiento, despliegue) en hardware asequible como SO-100, sin requerir robots industriales.
- **Generación de datos de evaluación**: el modelo puede generar trayectorias que se registran con `lerobot-record` para construir datasets `eval_` y analizar errores de la política.
- **Benchmark de infraestructura de inferencia robótica**: sirve para medir latencia y throughput de Diffusion Policy en GPU consumer, dado su tamaño moderado (266,8 M de parámetros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de éxito, tasas de acierto ni comparativas cuantitativas con otras políticas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita; con 266,8 M de parámetros en safetensors (2,1 GB de repo), la inferencia en fp32 requeriría aproximadamente 1,1 GB solo de pesos, más el coste del proceso de difusión y las observaciones visuales.
- **GPU recomendadas**: no se especifican en la model card. Por tamaño, debería ejecutarse en GPUs consumer (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- **Cabe en GPU consumer**: sí, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM, aunque el dato no está confirmado por el autor.
- **Opciones de despliegue**: LeRobot (`lerobot-record` con `--policy.path`), con soporte de dispositivo CUDA (`--policy.device=cuda`). No hay indicios de soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a políticas de robótica.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar este modelo con alternativas concretas de la misma categoría (políticas de imitación para apilado de vasos). En términos generales, dentro del ecosistema LeRobot existen otras políticas como ACT, pero no se han proporcionado datos de rendimiento de ninguna de ellas en esta consulta.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YoyoWu/diffusion_cup_v2_160k | 266,8 M | no aplica | no disponible | Apache 2.0 | Hugging Face (55 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Alcance muy restringido**: entrenado específicamente para apilar vasos sobre el dataset `cup_stacking_v2`; no se espera generalización a otras tareas sin reentrenamiento.
- **Riesgo de sobreajuste al entorno**: al depender de observaciones visuales y de un robot concreto (SO-100 en los ejemplos), el rendimiento puede degradarse con cambios de iluminación, cámara, posición inicial o hardware.
- **Sin métricas publicadas**: no hay tasas de éxito ni benchmarks que permitan estimar su fiabilidad en producción.
- **Licencia Apache 2.0**: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- **Modelo de robótica, no de lenguaje**: no debe evaluarse con criterios de LLM (idiomas, contexto, alucinación textual).
- **Uso comunitario muy limitado**: 55 descargas y 0 likes; no hay evidencia de validación por terceros.
- **Documentación escasa**: la model card es una plantilla genérica de LeRobot con el ejemplo de entrenamiento configurado para `--policy.type=act`, lo que puede inducir a confusión sobre el tipo real de política (diffusion).

## Enlaces

- Hugging Face: https://huggingface.co/YoyoWu/diffusion_cup_v2_160k
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset: https://huggingface.co/datasets/YoyoWu/cup_stacking_v2

# YoyoWu/diffusion_cup_v1_60k

## Resumen

`YoyoWu/diffusion_cup_v1_60k` es una política de control visuomotor entrenada con el algoritmo Diffusion Policy y empaquetada en el formato de LeRobot, la librería de robótica de Hugging Face. No es un modelo de lenguaje: su entrada son observaciones visuales y su salida son secuencias de acciones motoras para un brazo robótico. El modelo está especializado en una única tarea de manipulación (apilado de vasos, según el dataset `YoyoWu/cup_stacking_v1`) y se ha entrenado sobre 60 000 pasos, como indica el sufijo del nombre.

Técnicamente, Diffusion Policy trata el control visuomotor como un proceso generativo: en lugar de predecir una acción puntual, genera trayectorias de acción multimodales y suaves mediante un proceso de difusión, lo que resulta especialmente útil en tareas con contacto físico rico. La arquitectura subyacente es una red neuronal con 266 802 560 parámetros (unos 267 millones), almacenada en safetensors y distribuida con licencia Apache 2.0.

Su relevancia es acotada: se trata de un checkpoint de investigación con cero descargas y cero likes en el momento de la consulta, pensado para reproducir o evaluar una tarea concreta de apilado con un robot SO-100 follower. No sustituye a un modelo fundacional de robótica y no debe confundirse con un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (control visuomotor generativo basado en difusión) |
| Parametros totales | 266 802 560 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: modelo de robótica sin entrada de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot |
| Tamano del repo | 1,1 GB |
| Dataset de entrenamiento | YoyoWu/cup_stacking_v1 |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, descrito en el paper arXiv 2303.04137. En lugar de aprender un mapeo directo observación-acción, la política aprende a invertir un proceso de ruido gaussiano para generar secuencias de acciones (chunks de acciones) condicionadas por las observaciones visuales. Este enfoque produce trayectorias suaves y multimodales, y mejora el rendimiento en tareas de manipulación con contacto rico frente a políticas deterministas tipo regresión.

El entrenamiento se ha realizado con LeRobot sobre el dataset `YoyoWu/cup_stacking_v1`, presumiblemente demostraciones teleoperadas de apilado de vasos con un robot SO-100 follower (el comando de evaluación del model card usa `robot.type=so100_follower`). El sufijo `60k` sugiere 60 000 pasos de entrenamiento. No hay información pública sobre número de episodios, composición del dataset, aumentos de datos ni si se aplicó algún tipo de refinamiento posterior. La model card no documenta detalles de la arquitectura interna (backbone visual, número de pasos de difusión, horizonte de predicción).

## Capacidades

- Generación de trayectorias de acción multimodales para control visuomotor.
- Manipulación con contacto rico (apilado de objetos), tarea para la que fue entrenado.
- Inferencia en tiempo real con LeRobot sobre robots SO-100 follower.
- Ejecución de episodios de evaluación mediante `lerobot-record`.
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Reproducción de experimentos de Diffusion Policy: servir como checkpoint de referencia para comparar el algoritmo con políticas ACT o VQ-BeT sobre la misma tarea de apilado.
- Apilado de vasos con un SO-100 follower: el modelo está entrenado específicamente para esta tarea y puede desplegarse directamente con `lerobot-record` para validar el pipeline completo.
- Benchmark interno de manipulación con contacto: útil para medir la robustez de políticas generativas frente a regresiones deterministas en tareas de ensamblaje.
- Docencia y formación en robótica de imitación: ejemplo completo y ligero (267 M de parámetros) para ilustrar el flujo entrenamiento-evaluación de LeRobot.
- Base para fine-tuning en tareas similares de apilado con otros objetos o cámaras, dado el tamaño manejable del checkpoint.
- Validación de infraestructura de despliegue robótico: probar latencia y throughput de inferencia en GPUs de consumo antes de escalar a políticas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en safetensors ocupa aproximadamente 1,1 GB; con overhead de activaciones y del backbone visual, se estima un consumo de entre 2 y 4 GB de VRAM en FP32/FP16, aunque no hay mediciones oficiales.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, en la práctica totalidad de tarjetas modernas, incluida una GTX 1650 o superior.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YoyoWu/diffusion_cup_v1_60k | 266,8 M | Diffusion Policy | Apilado de vasos | Apache 2.0 | Hugging Face (LeRobot) |
| ACT (Action Chunking Transformer) | no disponible | Transformer de imitación | Manipulación general | MIT (implementación LeRobot) | Hugging Face / GitHub |
| VQ-BeT | no disponible | Transformer con cuantización vectorial | Manipulación general | MIT (implementación LeRobot) | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una única tarea (apilado de vasos); no generaliza a otras manipulaciones sin reentrenamiento.
- Sin información sobre sesgos, pero al entrenarse con un dataset propio y reducido, puede heredar sesgos de las demostraciones (posiciones, iluminación, tipo de objeto).
- Riesgo de fallo en condiciones de iluminación, fondo o configuración de cámara distintas a las del dataset de entrenamiento.
- No hay documentación sobre el número de episodios ni la diversidad del dataset, lo que impide estimar su robustez.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin descargas ni validación externa en el momento de la consulta; tratar como checkpoint de investigación, no como producto listo para producción.
- No aplica a tareas de lenguaje, visión general ni agentes; cualquier uso fuera de robótica de imitación es inadecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YoyoWu/diffusion_cup_v1_60k
- Dataset de entrenamiento: https://huggingface.co/datasets/YoyoWu/cup_stacking_v1
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy

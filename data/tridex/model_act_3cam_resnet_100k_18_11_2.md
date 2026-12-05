# Tridex/model_act_3cam_resnet_100K_18_11_2

## Resumen

El modelo `Tridex/model_act_3cam_resnet_100K_18_11_2` es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), un método presentado en el artículo arXiv 2304.13705. Lo desarrolla el usuario Tridex y se ha entrenado y publicado mediante LeRobot, la librería de Hugging Face para robótica en el mundo real. Resuelve una tarea concreta de manipulación robótica: coger un rotulador fluorescente y depositarlo dentro de una caja rosa, a partir de observaciones visuales de tres cámaras y del estado del robot.

El modelo no es un LLM generativo de propósito general, sino una política visuomotora compacta de aproximadamente 51,7 millones de parámetros que predice secuencias cortas de acciones (action chunks) en lugar de pasos individuales, lo que mejora la estabilidad y la tasa de éxito en tareas de manipulación. Consume tres flujos de imagen de 480x640 píxeles (front, side, top) más un vector de estado de 6 dimensiones, y produce un vector de acción de 6 dimensiones por paso.

Es relevante como ejemplo reproducible de entrenamiento de políticas robóticas con datos teleoperados y de bajo coste computacional: se entrenó con 100.000 pasos, batch de 8 y un dataset de solo 38 episodios (16.424 frames a 30 FPS), y el repositorio ocupa 0,8 GB. Sirve como referencia práctica para quien quiera replicar el pipeline de LeRobot con un robot SO-100/SO-101 y tres cámaras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), backbone ResNet para visión |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; ventana de observación fija por chunk) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo visuomotor, sin procesamiento de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer que combina un codificador visual (ResNet) con un transformer encoder-decoder que predice un chunk de acciones futuras. El modelo recibe tres imágenes RGB de 3x480x640 (cámaras front, side y top) y un vector `observation.state` de 6 dimensiones, y emite un vector `action` de 6 dimensiones. La predicción por chunks reduce el error de acumulación y mitiga el problema de la varianza en la imitación de trayectorias.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `Tridex/40_stabilo_tracker_15h_19-11_OVERLAY_FIXE`: 38 episodios, 16.424 frames a 30 FPS, una única tarea ("take the fluo and drop it inside th pink box"). Configuración: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el uso de RLHF, DPO ni refuerzo; es aprendizaje supervisado por imitación a partir de demostraciones teleoperadas.

## Capacidades

- Manipulación robótica visuomotora: predice acciones de 6 dimensiones para un robot tipo `so_follower`.
- Fusión de tres vistas de cámara (front, side, top) para percepción espacial del entorno.
- Predicción de chunks de acciones, lo que aporta suavidad y consistencia temporal en la ejecución.
- Ejecución autónoma de una tarea específica de pick-and-place tras entrenamiento por imitación.
- Compatible con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea "coger el rotulador fluorescente y dejarlo en la caja rosa" sobre un robot SO-100/SO-101 con tres cámaras, ideal para validar pipelines de imitación antes de escalar a tareas más complejas.
- Prototipado rápido de políticas con LeRobot: sirve como plantilla reproducible para entrenar políticas ACT con un dataset pequeño (38 episodios) y verificar el flujo completo de entrenamiento y despliegue.
- Docencia e investigación en aprendizaje por imitación: ejemplo de bajo coste (0,8 GB, 51,7 M parámetros) para estudiar el efecto del chunking de acciones y de la fusión multicámara.
- Benchmark interno de infraestructura robótica: permite medir latencia de inferencia y throughput de un pipeline LeRobot con tres cámaras a 30 FPS en hardware de consumo.
- Base para fine-tuning en tareas afines: al estar entrenado sobre un robot `so_follower`, se puede reentrenar con nuevos datasets manteniendo la arquitectura y la configuración de cámaras.
- Validación de calibración de cámaras y del robot: al depender de tres vistas concretas, sirve para comprobar que la disposición física y la calibración son correctas antes de lanzar entrenamientos más largos.
- Demostración de manipulación en ferias o entornos educativos: tarea acotada y visualmente clara, adecuada para mostrar robótica de imitación en vivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tabla de éxito vacía).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M parámetros en fp32 son aproximadamente 0,2 GB de pesos, más el coste de activaciones del backbone ResNet y del transformer para tres imágenes de 480x640. En la práctica, cabe holgadamente en cualquier GPU consumer con 4-8 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para inferencia en tiempo real a 30 FPS, una RTX 3060 o superior es suficiente; el cuello de botella suele ser la captura de tres cámaras, no el modelo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), PyTorch nativo; no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La frecuencia de control objetivo es 30 FPS (coincide con la del dataset), lo que exige inferencia por debajo de ~33 ms por paso para operar en tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / observación | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tridex/model_act_3cam_resnet_100K_18_11_2 | 51,7 M | 3 cámaras 480x640 + estado (6,) | Pick-and-place específico (rotulador a caja rosa) | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | ~50 M (típico) | Configurable por dataset | Según dataset de entrenamiento | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas Diffusion Policy (LeRobot) | Variable, mayor que ACT | Configurable | Manipulación por imitación | Apache 2.0 | Hugging Face (LeRobot) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: solo se ha entrenado para "take the fluo and drop it inside th pink box"; no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluación en robot real: la model card no reporta tasa de éxito, por lo que el rendimiento real es desconocido.
- Dependencia estricta de la configuración de cámaras: los nombres y la disposición (front, side, top) deben coincidir con los del entrenamiento; cambios de posición o iluminación pueden degradar el comportamiento.
- Dataset pequeño (38 episodios, 16.424 frames): riesgo de sobreajuste y de baja robustez ante variaciones de posición de objetos o distractores.
- Sin capacidades de lenguaje, razonamiento simbólico ni tool calling: no es adecuado para tareas cognitivas o conversacionales.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí existe riesgo de acciones erróneas o inseguras en entornos físicos; se recomienda supervisión y paradas de emergencia.
- Sesgos: no documentados; al entrenarse con un operador y un entorno concretos, puede heredar sesgos de las demostraciones (velocidad, trayectorias, posiciones).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la licencia del dataset asociado antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tridex/model_act_3cam_resnet_100K_18_11_2
- Dataset de entrenamiento: https://huggingface.co/datasets/Tridex/40_stabilo_tracker_15h_19-11_OVERLAY_FIXE
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Tridex/40_stabilo_tracker_15h_19-11_OVERLAY_FIXE
- Artículo ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

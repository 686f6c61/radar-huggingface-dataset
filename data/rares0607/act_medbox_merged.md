# Rares0607/act_medbox_merged

## Resumen

`Rares0607/act_medbox_merged` es una política de imitación robótica entrenada con el método ACT (Action Chunking with Transformers) sobre la librería LeRobot de Hugging Face. El modelo resuelve una tarea concreta de manipulación: coger una caja de medicamentos y colocarla en una bandeja. No es un modelo de lenguaje ni un modelo multimodal de propósito general, sino un controlador visuomotor que mapea observaciones (estado articular de 6 dimensiones más una imagen RGB de 480x640) a acciones de 6 dimensiones.

El autor es Rares0607 y el modelo se publicó el 10 de diciembre de 2026. Cuenta con 51.668.614 parámetros en formato safetensors y un tamaño de repositorio de 0,2 GB. La arquitectura subyacente es un transformer con decodificación de chunks de acciones, según el paper ACT (arXiv:2304.13705), y se distribuye bajo licencia Apache 2.0.

Su relevancia es acotada: se trata de una política de investigación entrenada sobre un dataset propio de 125 episodios y 39.416 frames a 30 FPS, sin resultados de evaluación publicados. Es útil como ejemplo reproducible de entrenamiento ACT con LeRobot y como punto de partida para tareas de pick-and-place, pero no debe confundirse con un modelo fundacional de robótica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con predicción de chunks de acciones |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija por frame) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Tipo de robot | `omx_f` |
| Cámaras | `camera1` |
| Entrada de estado | `observation.state`, shape `(6,)` |
| Entrada visual | `observation.images.rgb.camera1`, shape `(3, 480, 640)` |
| Salida | `action`, shape `(6,)` |
| Frecuencia de datos | 30 FPS |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks de acciones cortos en lugar de pasos individuales, lo que reduce el error de compounding y suele lograr tasas de éxito altas en tareas de manipulación teleoperada. La política consume un vector de estado de 6 dimensiones y una imagen RGB de 480x640, y produce un vector de acción de 6 dimensiones. El modelo se entrenó con LeRobot 0.6.1 durante 100.000 pasos, con batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000.

El dataset de entrenamiento es `Rares0607/medbox_merged`, con 125 episodios, 39.416 frames a 30 FPS y una única tarea: "pick up the medicine box and place it in the tray". No se documenta composición adicional del dataset, aumentación de datos, ni uso de RLHF/DPO (no aplica en este paradigma). Tampoco se especifican detalles sobre la innovación de decodificación de chunks más allá de lo que describe el paper original.

## Capacidades

- Control visuomotor de manipulación robótica para una tarea concreta de pick-and-place.
- Predicción de chunks de acciones a partir de estado articular e imagen RGB.
- Aprendizaje por imitación a partir de datos teleoperados.
- Integración con el ecosistema LeRobot para rollout y entrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de LLM.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales fuera del control robótico.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo puede ejecutar la tarea de coger una caja de medicamentos y depositarla en una bandeja sobre el robot `omx_f`, usando la cámara `camera1` como única entrada visual.
- Reproducción de experimentos ACT: sirve como referencia reproducible para validar el pipeline de entrenamiento de LeRobot con 100.000 pasos y batch size 8.
- Base para fine-tuning en tareas similares: al estar en formato safetensors y licencia Apache 2.0, puede adaptarse a otras tareas de manipulación con datasets propios.
- Docencia y formación en imitación robótica: útil para demostrar el flujo completo de grabación de datos, entrenamiento y rollout con `lerobot-rollout`.
- Pruebas de integración de hardware: permite validar la calibración del robot `omx_f` y de la cámara antes de entrenar políticas propias.
- Benchmark interno de políticas ACT: como línea base para comparar nuevas políticas entrenadas sobre el mismo dataset `medbox_merged`.
- Prototipado de aplicaciones logísticas o sanitarias a pequeña escala, siempre que el entorno y los objetos coincidan con los del dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros, el peso en FP32 ronda los 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con al menos 2-4 GB de VRAM.
- GPU recomendadas: no se especifican; por tamaño, una RTX 3060 o superior es suficiente para inferencia. Para entrenamiento con batch size 8 y 100.000 pasos se recomienda una GPU con al menos 8-12 GB de VRAM.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte para CUDA vía `--policy.device=cuda`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la información suministrada.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: se desconoce la tasa de éxito real de la política.
- Entrenada para una única tarea y un único robot (`omx_f`); no generaliza a otras tareas, objetos ni morfologías sin reentrenamiento.
- Depende de la cámara `camera1` con resolución 480x640 y de la clave de observación exacta; cambios en la configuración de cámara invalidan la política.
- Dataset pequeño (125 episodios, 39.416 frames) y sin documentación sobre diversidad de posiciones, iluminación o distractores.
- Riesgo de sobreajuste al entorno de grabación y de fallo ante cambios de iluminación, posición de objetos o fondo.
- No es un modelo de lenguaje: no debe evaluarse con métricas de MMLU, HumanEval o GSM8K.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación limita su uso en producción sin validación previa.
- No se documentan sesgos, pero al ser un modelo de imitación hereda los sesgos y limitaciones de los datos teleoperados.
- Fecha de creación futura (2026-12-10) y cero descargas/likes: modelo muy reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rares0607/act_medbox_merged
- Dataset de entrenamiento: https://huggingface.co/datasets/Rares0607/medbox_merged
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Rares0607/medbox_merged
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot

# UD77/patchbench-groot-n17-load

## Resumen

El modelo `UD77/patchbench-groot-n17-load` es una política de robótica entrenada mediante aprendizaje por imitación y publicada en Hugging Face por el usuario UD77. Se basa en GR00T N1.7, un modelo fundacional abierto de NVIDIA para razonamiento y habilidades de robots humanoides de propósito general, adaptado aquí a una tarea concreta de inserción de cables en un robot `so101_follower`. La política combina un backbone visión-lenguaje Cosmos-Reason2/Qwen3-VL con un transformer de acciones basado en flow matching que predice acciones condicionadas por visión, lenguaje y propiocepción.

El modelo tiene 3.144.016.000 parámetros (dato real de los safetensors) y un repositorio de 12,6 GB. Está empaquetado en formato LeRobot y consume dos cámaras (frontal y de muñeca) a 480x640, junto con el estado del robot y señales de carga y corriente de los servos, produciendo acciones de 6 dimensiones. Se entrenó sobre el dataset `UD77/latchbench-so101-v1`, con 600 episodios y 139.323 frames a 30 FPS para tres tareas de inserción de cable en distintos puertos.

Es relevante ahora porque demuestra el flujo completo de LeRobot para adaptar un modelo fundacional de robótica a un caso de manipulación de precisión, con licencia Apache 2.0 y un pipeline reproducible de entrenamiento e inferencia. No obstante, se trata de un checkpoint de política específico, no de un modelo de lenguaje general, y no dispone de resultados de evaluación publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GR00T N1.7: backbone visión-lenguaje Cosmos-Reason2/Qwen3-VL + transformer de acciones con flow matching |
| Parámetros totales | 3.144.016.000 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (las tareas se especifican en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño de GR00T N1.7: un backbone de visión-lenguaje basado en Cosmos-Reason2/Qwen3-VL que procesa las observaciones visuales y la instrucción de tarea, y un transformer de acciones que genera trayectorias mediante flow matching. La política está condicionada por dos cámaras (frontal y de muñeca), el estado del robot de 12 dimensiones y señales de carga y corriente de los seis servos, y produce acciones de 6 dimensiones. El robot objetivo es un `so101_follower`.

El entrenamiento se realizó con LeRobot 0.6.1 durante 6000 pasos, con batch size 32, optimizador AdamW, learning rate 0.0001 y semilla 1000. El dataset de entrenamiento contiene 600 episodios y 139.323 frames a 30 FPS, con tres tareas de inserción de cable en los puertos izquierdo, central y derecho. No se documenta el número total de tokens ni si hubo etapas de RLHF o DPO; al tratarse de una política de imitación, el entrenamiento se basa en las demostraciones del dataset.

## Capacidades

- Generación de acciones de manipulación de 6 dimensiones condicionadas por visión, lenguaje y propiocepción.
- Ejecución de tres tareas de inserción de cable: puerto izquierdo, central y derecho.
- Procesamiento de dos flujos visuales simultáneos (cámara frontal y de muñeca) a 480x640.
- Uso de señales de carga y corriente de los servos como entrada adicional para el control.
- Control de un robot `so101_follower` mediante el comando `lerobot-rollout`.
- Entrenamiento y ajuste con `lerobot-train` usando `--policy.type=groot`.
- No dispone de tool calling, capacidades de agente multi-paso ni procesamiento de audio.
- Capacidades multilingües no documentadas; las instrucciones de tarea están en inglés.

## Casos de uso

- Inserción de cables en un puerto concreto: la política recibe la instrucción de tarea y las imágenes de las cámaras para ejecutar la maniobra de inserción en el puerto izquierdo, central o derecho, adecuada para tareas de ensamblaje repetitivas.
- Automatización de ensamblaje de conectores: integrada en una célula de fabricación con un robot `so101_follower`, permite repetir la inserción de cables con las mismas posiciones de cámara y robot del dataset.
- Validación de pipelines de imitación: sirve como referencia para comprobar el flujo completo de LeRobot (grabación, entrenamiento y rollout) antes de escalar a otros datasets.
- Prototipado de manipulación de precisión: el uso combinado de cámara de muñeca y señales de carga y corriente permite experimentar con tareas que requieren realimentación de fuerza.
- Investigación en adaptación de modelos fundacionales: permite estudiar cómo un backbone visión-lenguaje grande se ajusta a una tarea concreta con 600 episodios y 6000 pasos.
- Docencia y demostraciones: el comando `lerobot-rollout` con `--strategy.type=base` permite ejecutar la política durante un tiempo acotado para demostraciones en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 3.144.016.000 parámetros, en precisión de 16 bits los pesos ocuparían aproximadamente 6,3 GB, y el repositorio completo ocupa 12,6 GB.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de pesos podría ser viable en GPUs con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: LeRobot con `lerobot-rollout` y `--policy.path=UD77/latchbench-groot-n17-load`; el entrenamiento se realiza con `lerobot-train` y `--policy.device=cuda`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UD77/patchbench-groot-n17-load | 3.144.016.000 | no disponible | Política de inserción de cables para `so101_follower` | Apache 2.0 | Hugging Face |
| GR00T N1.7 (NVIDIA) | no disponible | no disponible | Modelo fundacional de robótica humanoide | no disponible en la información | GitHub Isaac-GR00T |
| Otras políticas LeRobot | no disponible | no disponible | Aprendizaje por imitación en robots | según política | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: se desconoce la tasa de éxito real en el robot.
- Política específica para el robot `so101_follower` y para las tres tareas de inserción de cable del dataset; no es un modelo general.
- Requiere que los nombres e índices de cámara coincidan con las claves de observación del entrenamiento (`front` y `wrist`).
- Depende de las condiciones del dataset (posiciones, iluminación, configuración del robot); cambios en el entorno pueden degradar el rendimiento.
- No se documentan sesgos, pero al ser un modelo entrenado con demostraciones limitadas puede reproducir los sesgos de esas demostraciones.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí de acciones erróneas o inseguras en el robot.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución correspondiente.
- Solo 7 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UD77/patchbench-groot-n17-load
- Dataset de entrenamiento: https://huggingface.co/datasets/UD77/latchbench-so101-v1
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=UD77/latchbench-so101-v1
- Repositorio GR00T N1.7 de NVIDIA: https://github.com/NVIDIA/Isaac-GR00T
- Guía de LeRobot para GR00T: https://huggingface.co/docs/lerobot/main/en/groot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

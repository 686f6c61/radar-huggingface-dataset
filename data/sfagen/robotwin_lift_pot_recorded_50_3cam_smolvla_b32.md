# SFAgen/robotwin_lift_pot_recorded_50_3cam_smolvla_b32

## Resumen

`SFAgen/robotwin_lift_pot_recorded_50_3cam_smolvla_b32` es una política de visión-lenguaje-acción (VLA) obtenida mediante ajuste fino de `lerobot/smolvla_base`, un modelo compacto de la familia SmolVLA publicado por Hugging Face en el ecosistema LeRobot (arXiv:2506.01844). El modelo está entrenado para una única tarea robótica de manipulación bimanual: levantar una olla redonda de cocina con asas usando ambos brazos, con observaciones de tres cámaras (alta, muñeca izquierda y muñeca derecha).

Con 450 millones de parámetros y un tamaño de repositorio de 0,9 GB, el modelo está diseñado para ejecutarse en hardware de consumo, lo que lo hace adecuado para prototipado e investigación en robótica de imitación. El ajuste fino se realizó sobre el conjunto de datos `SFAgen/robotwin_lift_pot_recorded_50_3cam` (50 episodios, 5575 fotogramas a 30 FPS) durante 20 000 pasos con batch size 32, optimizador AdamW y tasa de aprendizaje 1e-4.

Su relevancia actual radica en que demuestra el flujo completo de LeRobot para entrenar y desplegar políticas VLA pequeñas y desplegables en GPUs consumer, con licencia Apache 2.0 y pesos en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (modelo visión-lenguaje-acción, VLA) |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SmolVLA es un modelo visión-lenguaje-acción compacto que combina un codificador visual, un modelo de lenguaje y un decodificador de acciones para producir comandos motores a partir de observaciones multimodales y una instrucción en lenguaje natural. El modelo base `lerobot/smolvla_base` actúa como punto de partida y se ajusta por imitación sobre demostraciones de robot.

El ajuste fino de esta política se realizó con LeRobot 0.6.2 durante 20 000 pasos, batch size 32, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. El conjunto de entrenamiento contiene 50 episodios y 5575 fotogramas a 30 FPS de la tarea "Raise the round kitchenpot with handles using both arms". La política consume `observation.state` (vector de 6 dimensiones) y tres imágenes RGB de 3×256×256 (`camera1`, `camera2`, `camera3`) y produce un vector de acción de 14 dimensiones. No se detalla en la información disponible si hubo etapas adicionales de RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de acciones robóticas de 14 dimensiones para un brazo bimanual a partir de observaciones visuales y de estado.
- Procesamiento de tres flujos de cámara simultáneos (cámara alta y dos cámaras de muñeca) a resolución 256×256.
- Condicionamiento por instrucción en lenguaje natural ("Raise the round kitchenpot with handles using both arms").
- Ejecución de políticas de imitación entrenadas con LeRobot mediante el comando `lerobot-rollout`.
- Ajuste fino adicional sobre nuevos conjuntos de datos con `lerobot-train`.
- No dispone de capacidades de generación de texto general, tool calling, agentes, visión general ni modo de razonamiento, al ser un modelo específico de robótica.

## Casos de uso

- Manipulación bimanual de objetos en laboratorio: la política puede ejecutar la tarea de levantar una olla redonda con ambas manos a partir de las tres cámaras, sirviendo como base para experimentos de imitación en robots de tipo `arm`.
- Investigación en aprendizaje por imitación: el modelo permite reproducir el flujo completo de LeRobot (grabación, entrenamiento y despliegue) con un conjunto de datos pequeño de 50 episodios, útil para validar pipelines de VLA en entornos académicos.
- Prototipado en hardware de consumo: al tener 450 millones de parámetros y pesos en safetensors de 0,9 GB, puede ejecutarse en GPUs de gama media para pruebas de política en tiempo real a 30 FPS.
- Evaluación de transferencia entre configuraciones de cámara: al estar entrenado con tres cámaras concretas, permite estudiar la sensibilidad de la política a cambios de posición o calibración de las cámaras.
- Benchmark interno de políticas VLA compactas: sirve como referencia para comparar políticas SmolVLA ajustadas a tareas específicas frente a políticas más grandes en términos de coste computacional y facilidad de despliegue.
- Formación y docencia en robótica: el modelo y su conjunto de datos asociado permiten ilustrar el ciclo completo de entrenamiento por imitación con LeRobot, incluyendo la visualización del dataset y la ejecución de la política en un robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors (0,9 GB de repositorio), la inferencia en precisión completa requiere aproximadamente 2 GB de VRAM, y en cuantizaciones de 8 o 4 bits podría reducirse por debajo de 1 GB, aunque no se documentan cuantizaciones soportadas.
- GPU recomendadas: no disponible; el modelo está diseñado para hardware de consumo según la descripción de SmolVLA.
- Compatibilidad con GPU consumer: sí, por el tamaño del modelo; no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), y entrenamiento con `lerobot-train` en dispositivo CUDA. No se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de texto generativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_lift_pot_recorded_50_3cam_smolvla_b32 | 450 M | no disponible | VLA robótica (tarea única) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA robótica base | no disponible | Hugging Face |
| Otras políticas LeRobot ajustadas | no disponible | no disponible | VLA robótica | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- La política está especializada en una única tarea ("Raise the round kitchenpot with handles using both arms") y no generaliza a otras tareas sin reentrenamiento.
- No se han publicado resultados de evaluación, por lo que se desconoce la tasa de éxito real en el robot.
- Requiere que las cámaras y el robot coincidan con la configuración de entrenamiento (tres cámaras con nombres `cam_high`, `cam_left_wrist`, `cam_right_wrist` y robot de tipo `arm`); cambios de calibración, iluminación o posición de objetos pueden degradar el rendimiento.
- El conjunto de entrenamiento es pequeño (50 episodios, 5575 fotogramas), lo que limita la robustez ante variaciones.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no genera texto libre.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `lerobot/smolvla_base` debe verificarse por separado.
- En producción, la política debe supervisarse y contar con mecanismos de parada de seguridad, dado que no hay métricas de fiabilidad publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_lift_pot_recorded_50_3cam_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Conjunto de datos: https://huggingface.co/datasets/SFAgen/robotwin_lift_pot_recorded_50_3cam
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_lift_pot_recorded_50_3cam
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

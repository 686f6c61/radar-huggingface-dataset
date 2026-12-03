# SamerAyyad/VLA_Samer_26.11.2026_100eps_policy_GR00T

## Resumen

La política `VLA_Samer_26.11.2026_100eps_policy_GR00T` es un modelo de visión-lenguaje-acción (VLA) para robótica, publicado por el usuario SamerAyyad en Hugging Face y entrenado con la librería LeRobot. Se basa en la arquitectura GR00T N1.7 de NVIDIA, un modelo fundacional abierto y cross-embodiment para razonamiento y habilidades en robots humanoides. El modelo combina un backbone Cosmos-Reason2/Qwen3-VL con un transformer de acciones basado en flow matching, y predice acciones condicionadas por visión, lenguaje y propiocepción.

En concreto, esta política es un *fine-tune* especializado para una tarea única sobre un robot UR5: "Pick up the CPU with the suction gripper and place it in the box" (coger una CPU con una ventosa y colocarla en una caja). El entrenamiento se realizó sobre un dataset de 100 episodios y 67.696 frames a 30 FPS, durante 20.000 pasos con batch de 64 y optimizador AdamW.

Su relevancia radica en que demuestra el flujo completo de LeRobot para adaptar un modelo fundacional de robótica a una tarea concreta con pocos datos, algo útil para prototipado rápido en laboratorio. No obstante, se trata de una política experimental de un único autor, sin resultados de evaluación publicados y con 39 descargas, por lo que debe tratarse como material de referencia, no como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (backbone Cosmos-Reason2/Qwen3-VL + transformer de acciones con flow matching) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7 de NVIDIA: un backbone vision-lenguaje Cosmos-Reason2/Qwen3-VL que procesa las observaciones visuales y la instrucción en lenguaje natural, acoplado a un transformer de acciones entrenado con flow matching que genera las acciones del robot condicionadas por visión, lenguaje y propiocepción. La política consume una imagen RGB de resolución 480x640 y un vector de estado de 7 dimensiones, y produce un vector de acción de 7 dimensiones, adecuado para un UR5 con ventosa.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `SamerAyyad/VLA_Samer_26.11.2026_100eps` (100 episodios, 67.696 frames, 30 FPS), con 20.000 pasos, batch size 64, optimizador AdamW, learning rate 1e-4 y semilla 42. No se especifica el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO; al tratarse de aprendizaje por imitación, el ajuste se hace sobre demostraciones de la tarea. La innovación principal heredada del modelo base es el uso de flow matching para la generación de acciones y la naturaleza cross-embodiment del backbone, aunque en esta política concreta el ajuste está restringido a un robot y una tarea.

## Capacidades

- Generación de acciones robóticas de 7 dimensiones para un UR5 equipado con ventosa.
- Percepción visual a partir de una cámara RGB (480x640) y fusión con el estado propioceptivo del robot.
- Comprensión de instrucciones en lenguaje natural para condicionar la política (la tarea se pasa como texto al ejecutar).
- Ejecución de una tarea de manipulación pick-and-place: coger una CPU y depositarla en una caja.
- Aprendizaje por imitación a partir de demostraciones (no se documenta soporte de tool calling ni de agentes multi-paso).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible más allá de la percepción visual descrita.

## Casos de uso

- Prototipado de pick-and-place en laboratorio: la política se puede ejecutar con `lerobot-rollout` sobre un UR5 real para validar el pipeline de extremo a extremo antes de invertir en datasets mayores.
- Recolección de datos y evaluación de infraestructura: sirve como política de referencia para comprobar la integración de cámaras, calibración y comandos de LeRobot en un montaje concreto.
- Demostración docente de aprendizaje por imitación: al estar entrenada con solo 100 episodios, es un ejemplo didáctico de cómo adaptar un modelo fundacional GR00T a una tarea nueva.
- Base para *fine-tuning* adicional: el checkpoint puede servir como punto de partida para ampliar la tarea (otros objetos, otras posiciones) con nuevos datasets en LeRobot.
- Pruebas de robustez en simulación o gemelo digital: antes de desplegar en hardware, se puede evaluar la política en un entorno simulado que reproduzca la misma cámara y el mismo UR5.
- Comparación de variantes de política: útil para contrastar GR00T frente a ACT o Diffusion Policy en la misma tarea y con el mismo dataset, midiendo tasa de éxito en banco de pruebas.
- Integración en un flujo de investigación VLA: permite estudiar cómo se comporta un backbone Qwen3-VL acoplado a flow matching en una tarea manipulativa concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y deja la tabla de evaluación vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3.144 millones de parámetros, en fp16 se necesitan aproximadamente 6,3 GB solo para los pesos, más memoria para activaciones y el backbone visual, por lo que se recomienda al menos 12-16 GB de VRAM en la práctica.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en RTX 4090, RTX 3090, A100 o H100, aunque la ejecución real depende del robot y del stack de LeRobot.
- ¿Cabe en GPU consumer? Probablemente sí en GPUs con 16 GB o más, pero no hay confirmación del autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución y `lerobot-train` para reentrenamiento), con `--policy.device=cuda`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLA_Samer_26.11.2026_100eps_policy_GR00T | 3.144.016.000 | no disponible | Pick-and-place UR5 (una tarea) | apache-2.0 | Hugging Face (39 descargas) |
| GR00T N1.7 (NVIDIA, modelo base) | no disponible | no disponible | Modelo fundacional cross-embodiment | no disponible | GitHub NVIDIA/Isaac-GR00T |
| ACT (Action Chunking Transformer, LeRobot) | no disponible | no disponible | Políticas de imitación por tarea | no disponible | Hugging Face / LeRobot |
| Diffusion Policy | no disponible | no disponible | Políticas de imitación por tarea | no disponible | Repos de investigación |

La comparación cuantitativa con alternativas no es posible porque no hay benchmarks publicados para esta política ni datos de rendimiento del modelo base en la información disponible.

## Limitaciones y advertencias

- Es una política de tarea única: solo se ha entrenado para "Pick up the CPU with the suction gripper and place it in the box" sobre un UR5 con una cámara concreta.
- No hay resultados de evaluación publicados; se desconoce la tasa de éxito real en el robot.
- El dataset es pequeño (100 episodios, 67.696 frames), lo que limita la generalización a nuevas posiciones, iluminación u objetos.
- Depende de que los nombres y la configuración de las cámaras coincidan exactamente con los usados en el entrenamiento (`observation.images.camera`).
- Riesgo de sobreajuste al entorno de grabación y de fallo ante distribuciones visuales distintas.
- No se documentan sesgos, pero al ser un modelo derivado de un backbone de lenguaje puede heredar sesgos del mismo; no disponible en detalle.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual".
- No apta para producción sin una evaluación exhaustiva en el robot objetivo y con protocolos de seguridad para manipulación física.
- El repositorio tiene 12,6 GB, lo que exige ancho de banda y almacenamiento considerables para descargarlo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SamerAyyad/VLA_Samer_26.11.2026_100eps_policy_GR00T
- Dataset de entrenamiento: https://huggingface.co/datasets/SamerAyyad/VLA_Samer_26.11.2026_100eps
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamerAyyad/VLA_Samer_26.11.2026_100eps
- Repositorio GR00T de NVIDIA: https://github.com/NVIDIA/Isaac-GR00T
- Guía de LeRobot para GR00T: https://huggingface.co/docs/lerobot/main/en/groot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia de LeRobot: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot

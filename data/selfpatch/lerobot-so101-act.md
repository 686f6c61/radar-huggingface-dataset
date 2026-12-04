# selfpatch/lerobot-so101-act

## Resumen

ACT for a simulated SO-101 es una política de robótica entrenada con el algoritmo Action Chunking Transformer (ACT) de LeRobot 0.7 para ejecutar una tarea de manipulación concreta: coger un cubo y levantarlo con un brazo simulado SO-101. La publica el usuario selfpatch como artefacto de ejemplo del proyecto ros2_medkit, un conjunto de herramientas de integración con ROS 2. No es un modelo de lenguaje ni un modelo fundacional de robótica de propósito general: es un checkpoint de 51,7 millones de parámetros que mapea observaciones (estado articular y dos cámaras) a consignas de posición de seis articulaciones.

Su relevancia es acotada y muy específica: sirve como referencia reproducible de un pipeline completo de entrenamiento e inferencia LeRobot sobre el simulador MuJoCo so101-nexus, con el entorno `MuJoCoPickLift-v1` (Apache-2.0). Resulta útil para quien quiera validar la integración de LeRobot con ROS 2 o estudiar el comportamiento de ACT en una tarea de picking sencilla, no para desplegar un robot real.

El modelo se entrenó durante 30.000 pasos sobre 200 demostraciones generadas por script (cinemática inversa sobre la pose del cubo en el simulador, con ruido de recuperación). El resultado medido es modesto: 32 % de éxito sobre 50 semillas no vistas, con la mayoría de fallos concentrados en el cierre del gripper a aproximadamente 1 cm del cubo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.7 |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; chunk de 100 acciones, re-planificación cada 50 pasos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada ni salida de texto libre) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder que predice un chunk de acciones futuras en lugar de una sola acción por paso, lo que reduce el error de compounding y suaviza la política. En esta instancia, la entrada combina `observation.state` (6 articulaciones: cuerpo en grados y gripper en porcentaje 0-100) con dos cámaras de 3x240x320 (`observation.images.wrist` y `observation.images.overhead`); la salida es `action`, seis objetivos de posición articular en las mismas unidades. El chunk es de 100 acciones y se re-planifica cada 50 pasos (`n_action_steps`).

El entrenamiento consistió en 30.000 pasos en una única GPU, ejecutados con el script `examples/lerobot-so101/training/train.sh`, sobre 200 demostraciones scriptadas en el simulador MuJoCo so101-nexus (entorno `MuJoCoPickLift-v1`). Las demostraciones se generan con cinemática inversa a partir de la pose del cubo en el simulador, añadiendo ruido de recuperación; la política resultante sí es aprendida. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna innovación técnica adicional más allá del esquema estándar de ACT.

## Capacidades

- Control de manipulación robótica: genera consignas de posición para seis articulaciones de un brazo SO-101 simulado.
- Percepción visual multimodal: consume dos vistas simultáneas (muñeca y cenital) de 3x240x320 píxeles.
- Predicción de chunks de acción: emite 100 acciones por inferencia y re-planifica cada 50 pasos, con lo que amortigua el coste de cómputo por paso de control.
- Ejecución de una única tarea: "Pick up the red cube and lift it." No se documenta generalización a otras instrucciones.
- Integración con ROS 2: pensado para el robot `so101_ros` del ecosistema ros2_medkit, ejecutable mediante `lerobot-rollout`.
- No dispone de tool calling, razonamiento multi-paso simbólico, capacidades multilingües ni generación de texto.

## Casos de uso

- Validación de pipelines LeRobot: sirve para comprobar de extremo a extremo el flujo de entrenamiento e inferencia de LeRobot 0.7 con un checkpoint publicado, incluyendo la carga de pesos safetensors y el bucle de rollout.
- Pruebas de integración con ROS 2: el modelo actúa como política de referencia para verificar la comunicación entre `lerobot-rollout` y el nodo `so101_ros` dentro de ros2_medkit, sin necesidad de entrenar nada.
- Reproducción de experimentos de ACT: permite replicar el resultado de 32 % de éxito sobre 50 semillas y comparar variaciones de re-planificación (25 y 100 pasos) sobre la misma base entrenada.
- Docencia y divulgación en robótica: ejemplo autocontenido de 0,2 GB y 51,7 M de parámetros para ilustrar el paradigma de imitation learning con action chunking en un simulador MuJoCo.
- Baseline para tareas de picking: punto de partida para medir mejoras al aumentar el número de demostraciones, añadir aumentación o cambiar el esquema de re-planificación.
- Estudio de modos de fallo: los fallos documentados (cierre del gripper a ~1 cm del cubo) permiten analizar errores de precisión fina y diseñar estrategias de recuperación o currículos de entrenamiento.
- Pruebas de regresión en CI de robótica: al ser determinista en simulación y ligero, puede integrarse en suites que verifiquen que cambios en el entorno o en la librería no rompen el rollout.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos únicamente en simulación:

| Configuracion | Semillas | Exito |
|---|---|---|
| Re-planificacion cada 50 pasos (por defecto), GPU | 50 no vistas en entrenamiento (100000 en adelante) | 16 / 50 (32 %) |
| Re-planificacion cada 25 pasos, GPU | Las mismas 50 | 13 / 50 (26 %) |
| Re-planificacion cada 100 pasos, GPU | Las mismas 50 | 12 / 50 (24 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones con otras políticas sobre el mismo entorno.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,2 GB en safetensors; con activaciones y dos cámaras de 3x240x320, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve para inferencia; el entrenamiento documentado se hizo en una única GPU (modelo no especificado). Para entrenar desde cero, una RTX 4090 o A100 acortan los 30.000 pasos, aunque por tamaño del modelo no es un requisito estricto.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 4 GB de VRAM (GTX 1650, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: `lerobot-rollout` con `--robot.type=so101_ros` y `--policy.path=selfpatch/lerobot-so101-act`; requiere el simulador MuJoCo so101-nexus y el stack ros2_medkit. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. El bucle de control se ejecuta a 50 FPS según el comando de ejemplo, pero no se publican tiempos de inferencia por chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| selfpatch/lerobot-so101-act | 51,7 M | Chunk de 100, re-planificacion cada 50 | Pick and lift en SO-101 simulado | Apache-2.0 | Hugging Face |
| Otros checkpoints ACT de LeRobot | no disponible | no disponible | Varía por dataset | Varía | Hugging Face |
| Políticas de diffusion policy para manipulación | no disponible | no disponible | Varía | Varía | Hugging Face |

No se dispone de datos verificables de modelos comparables entrenados exactamente sobre `MuJoCoPickLift-v1` con SO-101, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Solo se ha evaluado en simulación: no se ha ejecutado en un SO-101 real, por lo que el gap sim-to-real es completamente desconocido.
- Rendimiento bajo: 32 % de éxito sobre semillas no vistas; la mayoría de fallos cierran el gripper a aproximadamente 1 cm del cubo, lo que indica falta de precisión fina.
- Tarea única: la política está entrenada para "Pick up the red cube and lift it."; no hay evidencia de generalización a otras instrucciones, objetos o posiciones.
- Demostraciones scriptadas: aunque la política es aprendida, los datos provienen de cinemática inversa con ruido de recuperación, lo que puede limitar la diversidad de estrategias aprendidas.
- Sensibilidad al esquema de re-planificación: el éxito cae de 32 % a 26 % y 24 % al re-planificar cada 25 y 100 pasos respectivamente, de modo que el rendimiento depende de la configuración de despliegue.
- Sin datos de sesgos, alucinación o multilingüismo aplicables: es un modelo de control, no de lenguaje.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del simulador so101-nexus y del dataset de demostraciones por separado.
- Repositorio con pocas descargas (29) y ningún "like": no hay validación comunitaria independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/selfpatch/lerobot-so101-act
- Repositorio ros2_medkit (ejemplo `examples/lerobot-so101`): https://github.com/selfpatch/ros2_medkit
- LeRobot (librería): no disponible en la información proporcionada
- Simulador so101-nexus y entorno `MuJoCoPickLift-v1`: no disponible en la información proporcionada
- Paper de ACT (Action Chunking Transformer): no disponible en la información proporcionada

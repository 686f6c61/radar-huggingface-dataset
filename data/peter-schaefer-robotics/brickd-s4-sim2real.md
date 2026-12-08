# peter-schaefer-robotics/brickd-s4-sim2real

## Resumen

brickd s4 es una política de agarre y liberación (grasp-and-release) basada en SmolVLA, un modelo visión-lenguaje-acción (VLA) para robótica. Lo desarrolla el equipo brickd (Bernhard Viertel, Julian Mörk, Peter Schaefer y Tomo Clement), ganador del Intel Physical AI Challenge 2026 en Zúrich. El modelo parte de `lerobot/smolvla_base` y se afina sobre demostraciones scriptadas en MuJoCo, sin haber visto nunca una imagen real durante el entrenamiento, y aun así funciona sobre un brazo SO-101 físico.

El repositorio conserva tres etapas del desarrollo (S2, S4 y S5) para que se pueda observar qué aporta cada cambio. La versión S4, la destacada en el nombre del repositorio, se entrenó con 600 episodios y 38.522 fotogramas centrados en un agarre plano y bajo para ladrillos inclinados y curvos. La relevancia actual reside en el enfoque sim2real: entrenamiento íntegro en simulación con aleatorización de dominio agresiva y transferencia directa a hardware real.

El modelo se distribuye en formato LeRobot 0.4.4 (configuración, pesos safetensors y pre/postprocesadores), con licencia Apache 2.0 y un tamaño de repositorio de 4,3 GB. Incluye artefactos OpenVINO en fp16 para el checkpoint S4, con un rendimiento de 51 ms por bloque de 50 acciones sobre la iGPU Intel Arc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), fine-tune de `lerobot/smolvla_base` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (IR OpenVINO incluido en `s4/openvino/`); otros no disponibles |
| Idiomas soportados | no disponible (prompts en ingles: "grasp the brick below the gripper", "release the brick into the box") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LeRobot 0.4.4); IR OpenVINO fp16 |

## Arquitectura y entrenamiento

brickd s4 es un fine-tune de SmolVLA, un modelo visión-lenguaje-acción que combina percepción visual (cámara de muñeca a 256×192) con instrucciones en lenguaje natural y salida de acciones motoras. La entrada de estado son 6 articulaciones en radianes del simulador (tick de servo 2047 = 0). La salida son bloques de 50 acciones; el clasificador ejecuta 20 de ellas a 30 Hz antes de solicitar un nuevo bloque.

El entrenamiento se realizó íntegramente en MuJoCo sobre demostraciones scriptadas, con etapas encadenadas: S1 (ladrillos verticales, agarre y liberación), S2 (cualquier pose: de lado, boca abajo; 600 episodios, 33.601 fotogramas), S3 (todos los tipos de ladrillo: inclinados y curvos) y S4 (agarre plano y bajo para inclinados y curvos; 600 episodios, 38.522 fotogramas). La clave técnica es la aleatorización de dominio: iluminación, fondos, ladrillos, contenedores, fricción y masa, además de errores de servo medidos en el brazo real. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de acciones motoras de agarre y liberación de ladrillos Duplo sobre un brazo SO-101.
- Comprensión de instrucciones en lenguaje natural en inglés para guiar la tarea ("grasp the brick below the gripper", "release the brick into the box").
- Percepción visual desde cámara de muñeca a 256×192 píxeles.
- Control de 6 articulaciones con salida en bloques de 50 acciones.
- Generalización a distintas poses de ladrillo (vertical, de lado, boca abajo, inclinado, curvo).
- Transferencia sim2real: funciona en hardware real pese a entrenarse solo en simulación.
- Inferencia optimizada con OpenVINO fp16 sobre iGPU Intel Arc.

## Casos de uso

- Clasificación de ladrillos en línea de montaje: el modelo agarra y libera ladrillos Duplo en la posición correcta, como demuestra la ejecución real del 5 de diciembre de 2026 con 20 de 30 agarres retenidos y todos ellos en la bandeja correcta.
- Prototipado rápido de políticas robóticas sin datos reales: permite entrenar en MuJoCo con aleatorización de dominio y desplegar directamente sobre un SO-101, reduciendo el coste de recolección de datos reales.
- Investigación en sim2real: sirve como referencia reproducible de hasta dónde llega una política entrenada solo en simulación (82 % de agarres retenidos dentro del área cubierta por la simulación).
- Base para post-entrenamiento: el equipo partió de S4 para obtener GRAB+, lo que ilustra su uso como punto de partida para políticas más capaces.
- Despliegue en hardware de borde: el IR OpenVINO fp16 (51 ms por bloque de 50 acciones) permite ejecutar la política en iGPU Intel Arc sin GPU dedicada.
- Evaluación comparativa de etapas: los checkpoints S2, S4 y S5 permiten medir el impacto de cada cambio de datos en el rendimiento final.

## Benchmarks y rendimiento

| Metrica | S4 | S5 |
|---|---|---|
| Rejilla de test simulada, 108 escenas: agarre retenido | 41 (38 %) | 81 (75 %) |
| Brazo real, ejecución de clasificación del 5 de diciembre de 2026 | 20 de 30 retenidos, los 20 en la bandeja correcta | no probado |
| Brazo real, dentro del área cubierta por la simulación | 82 % retenidos (23 de 28) | no probado |
| Latencia OpenVINO fp16 (Intel Arc iGPU) | 51 ms por bloque de 50 acciones | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 4,3 GB e incluye tres checkpoints más artefactos OpenVINO.
- GPU recomendadas: iGPU Intel Arc validada con OpenVINO fp16 (51 ms por bloque de 50 acciones); GPU dedicadas no documentadas.
- Cabe en GPU de consumo: sí, según el despliegue validado en iGPU Intel Arc; no se detallan otros modelos.
- Opciones de despliegue: LeRobot 0.4.4 (`SmolVLAPolicy.from_pretrained`), OpenVINO (IR fp16 incluido), MuJoCo para simulación.
- Latencia y throughput: 51 ms por bloque de 50 acciones en Intel Arc iGPU; el clasificador ejecuta 20 acciones a 30 Hz antes de solicitar un nuevo bloque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brickd s4 | no disponible | no disponible | 82 % agarres retenidos en área simulada; 38 % en rejilla de 108 escenas | Apache 2.0 | Hugging Face (público) |
| lerobot/smolvla_base | no disponible | no disponible | no disponible (modelo base) | no disponible | Hugging Face (público) |
| brickd GRAB+ | no disponible | no disponible | no disponible (post-entrenado desde S4) | no disponible | Hugging Face (público) |
| Pi0.5 (mencionado por el equipo) | no disponible | no disponible | no disponible | no disponible | privado según la model card |

## Limitaciones y advertencias

- Entrenado para un único banco de trabajo: un SO-101 con esta cámara de muñeca, ladrillos y placas Duplo. Otras cámaras o brazos requieren nuevos datos.
- Los agarres fuera del área cubierta por la simulación fallan con más frecuencia.
- Es la política base; la demostración del reto usó GRAB+, post-entrenado desde S4.
- El rendimiento en simulación (38 % en la rejilla de 108 escenas para S4) es notablemente inferior al del brazo real dentro del área cubierta (82 %), lo que sugiere sensibilidad al dominio.
- No se documentan sesgos, riesgos de alucinación ni restricciones de licencia más allá de Apache 2.0.
- No se especifican idiomas soportados ni longitud de contexto; los prompts están en inglés.
- Los datos de benchmarks reales corresponden a una única ejecución (5 de diciembre de 2026), sin validación estadística amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peter-schaefer-robotics/brickd-s4-sim2real
- Código en GitHub: https://github.com/peter-schaefer-robotics/brickd
- Pitch deck: https://peter-schaefer-robotics.github.io/brickd/
- Informe del proyecto (PDF): https://github.com/peter-schaefer-robotics/brickd/blob/main/docs/brickd_report.pdf
- GRAB+: https://huggingface.co/peter-schaefer-robotics/brickd-grabplus
- Detector de ladrillos: https://huggingface.co/peter-schaefer-robotics/brickd-brick-detector
- Inspección: https://huggingface.co/peter-schaefer-robotics/brickd-inspection
- Organización del equipo: https://huggingface.co/IntelHack
- Modelo base: https://huggingface.co/lerobot/smolvla_base

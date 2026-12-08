# peter-schaefer-robotics/brickd-grabplus

## Resumen

brickd GRAB+ es una política de agarre y liberación (grasp-and-release) para un brazo robótico SO-101, desarrollada por el equipo brickd (Bernhard Viertel, Julian Mörk, Peter Schaefer y Tomo Clement), ganador del Intel Physical AI Challenge 2026 en Zúrich. Se trata de un ajuste fino (fine-tuning) del modelo base SmolVLA de LeRobot, entrenado exclusivamente en simulación sobre un gemelo digital en MuJoCo de la mesa real, y post-entrenado con escenas más difíciles (platos, ladrillos próximos entre sí, agarres descentrados).

El modelo es un VLA (Vision-Language-Action) que recibe el estado de 6 articulaciones y una imagen de la cámara de la mano a 256×192, y produce trozos (chunks) de 50 objetivos articulares absolutos mediante 10 pasos de flow matching. Su relevancia radica en que demuestra un pipeline sim2real funcional que corre en tiempo real sobre una iGPU Intel Arc B390 con OpenVINO, alcanzando 118 ms por chunk con el parche de precisión f16.

El checkpoint publicado (10k) es el mejor de la rejilla de evaluación en simulación, con un 78 % de agarres mantenidos y un 46 % de colocaciones correctas sobre 108 ensayos, y fue el que se ejecutó en la demo en vivo del desafío.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (VLA basado en transformer con flow matching) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: estado de 6 articulaciones + imagen 256×192) |
| Tipos de cuantizacion | f32 (OpenVINO GPU), f16 (OpenVINO GPU con parche), bf16 (PyTorch XPU) |
| Idiomas soportados | no disponible (prompts en inglés: "grasp the brick below the gripper", "release the brick into the box") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint LeRobot 0.4.4), OpenVINO IR (model.xml + model.bin) |

## Arquitectura y entrenamiento

GRAB+ es un ajuste fino de `lerobot/smolvla_base`, un modelo VLA que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones con flow matching. La política genera chunks de 50 objetivos articulares absolutos con 10 pasos de flow, de los cuales se ejecutan 20 acciones por chunk. La entrada de estado son 6 articulaciones con cero en el tick de servo 2047, junto con la imagen de la cámara de la mano a 256×192 píxeles.

El entrenamiento se realizó desde el checkpoint s4 con un learning rate de 1e-4, batch de 64 y 26.000 pasos sobre una única GPU H100. Los datos provienen de demostraciones de un profesor con cinemática inversa (IK) scriptada en el gemelo MuJoCo de la mesa real: se conservaron 4.538 agarres y 2.144 liberaciones (8.826 segmentos), descartando las piezas fallidas. El 25 % de los agarres comienzan descentrados, el 40 % de las escenas tienen de 1 a 3 ladrillos ya colocados en los platos, y se emplean 8 tipos de ladrillo. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de acciones robóticas de agarre y liberación condicionadas por imagen y estado articular.
- Control de brazo SO-101 de 6 articulaciones mediante objetivos articulares absolutos.
- Seguimiento de instrucciones en lenguaje natural mediante prompts fijos ("grasp the brick below the gripper", "release the brick into the box").
- Generalización a escenas con ladrillos próximos entre sí, platos y agarres descentrados (entrenado explícitamente para ello).
- Inferencia en tiempo real sobre iGPU Intel Arc B390 con OpenVINO (118 ms por chunk con el parche f16).
- Exportación a OpenVINO IR con corrección de un fallo de fusión f16 en `connector.modality_projection.proj`.
- No soporta tool calling, agentes multi-paso, visión general ni audio; su alcance es exclusivamente la manipulación robótica.

## Casos de uso

- Manipulación robótica de pick-and-place en línea de montaje: el modelo agarra ladrillos y los libera en cajas o platos, adecuado para tareas repetitivas de clasificación sobre una mesa de trabajo.
- Prototipado sim2real en investigación: sirve como referencia de pipeline entrenado solo en MuJoCo y transferido a un brazo real SO-101, útil para estudiar la brecha sim-real.
- Despliegue en hardware de borde (edge): su ejecución en iGPU Intel Arc B390 con OpenVINO a 118 ms por chunk permite integrarlo en portátiles o estaciones sin GPU dedicada.
- Automatización de tareas de ensamblaje con piezas tipo ladrillo: los 8 tipos de ladrillo y las escenas con piezas adyacentes lo hacen apto para entornos de construcción con bloques.
- Docencia y demostraciones de IA física: el checkpoint y los scripts de evaluación en `evals/` permiten reproducir la rejilla de 108 ensayos y comparar checkpoints.
- Benchmarking de backends de inferencia: la comparativa PyTorch XPU bf16 (285 ms), OpenVINO f32 (261 ms) y OpenVINO f16 con parche (118 ms) sirve para evaluar optimizaciones de despliegue en iGPU.
- Recogida y liberación en cajas con tolerancia a agarres descentrados: el 25 % de agarres descentrados en entrenamiento lo hace útil en escenarios donde la pieza no está centrada bajo la pinza.

## Benchmarks y rendimiento

Rejilla de simulación en bucle cerrado: 108 ensayos, un ladrillo vertical por celda de 4 cm, los mismos ensayos para cada checkpoint. La cinemática inversa lleva a la pose de hover y después la política agarra y libera.

| Checkpoint | Agarre mantenido | Colocado |
|---|---|---|
| s4 (inicio) | 43 % | 28 % |
| 8k | 48 % | 14 % |
| **10k (este checkpoint)** | **78 %** | **46 %** |
| 12k | 71 % | 32 % |
| 26k | 66 % | 21 % |

En el brazo real, sobre toda la mesa: 67 de 109 agarres mantenidos a lo largo de 18 ejecuciones, con hasta 12 consecutivos.

Rendimiento de inferencia en portátil Intel (Arc B390 iGPU, con la demo en ejecución):

| Backend | ms por chunk |
|---|---|
| PyTorch XPU bf16 | 285 |
| OpenVINO GPU f32 | 261 |
| OpenVINO GPU f16 con el parche | 118 (84 en reposo) |

El error del export f16 con parche frente a GPU f32 es de 0,0025.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,7 GB e incluye checkpoint safetensors y OpenVINO IR.
- GPU recomendadas: Intel Arc B390 iGPU (probada en la demo), GPU Intel con soporte OpenVINO; el entrenamiento se hizo en una H100.
- Cabe en GPU de consumo: sí, se ejecutó en una iGPU Intel Arc B390 integrada en portátil.
- Opciones de despliegue: LeRobot 0.4.4 (`SmolVLAPolicy.from_pretrained`), OpenVINO Runtime (IR en `openvino_f16fix/`), PyTorch XPU en bf16.
- Latencia: 118 ms por chunk con OpenVINO f16 con parche (84 ms en reposo), 261 ms con OpenVINO f32 y 285 ms con PyTorch XPU bf16.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brickd GRAB+ (este) | VLA SmolVLA fine-tuned | estado 6 articulaciones + imagen 256×192 | 78 % agarre / 46 % colocado (sim); 67/109 en real | Apache 2.0 | Hugging Face |
| brickd s4 | VLA SmolVLA sim2real | idem | 43 % agarre / 28 % colocado (sim) | no disponible | Hugging Face (peter-schaefer-robotics) |
| lerobot/smolvla_base | VLA base | no disponible | no disponible | no disponible | Hugging Face (LeRobot) |
| Pi0.5 | VLA | no disponible | no disponible | no disponible | privado en la organización IntelHack |

## Limitaciones y advertencias

- En el brazo real agarra rápido y con fuerza: los ladrillos ligeros pueden saltar y libera bajo.
- Los platos planos (2×2, 2×4) se pierden con frecuencia de camino al plato.
- En el brazo real necesita una compuerta de cierre cercana al ladrillo, no una altura fija.
- Entrenado exclusivamente en simulación; el rendimiento real (67/109 agarres) es inferior al de la rejilla simulada.
- Un export f16 plano produce acciones incorrectas en la iGPU; es obligatorio usar el IR con el parche de `connector.modality_projection.proj`.
- Prompts en inglés y alcance limitado a la tarea de agarre/liberación de ladrillos; no es un modelo de propósito general.
- Riesgo de alucinación no aplica en el sentido textual, pero sí de acciones erróneas fuera de la distribución de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos ni evaluación fuera de la mesa de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peter-schaefer-robotics/brickd-grabplus
- Código en GitHub: https://github.com/peter-schaefer-robotics/brickd
- Pitch deck: https://peter-schaefer-robotics.github.io/brickd/
- Informe del proyecto (PDF): https://github.com/peter-schaefer-robotics/brickd/blob/main/docs/brickd_report.pdf
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- brickd s4: https://huggingface.co/peter-schaefer-robotics/brickd-s4-sim2real
- Detector de ladrillos: https://huggingface.co/peter-schaefer-robotics/brickd-brick-detector
- Inspección: https://huggingface.co/peter-schaefer-robotics/brickd-inspection
- Organización del equipo: https://huggingface.co/IntelHack

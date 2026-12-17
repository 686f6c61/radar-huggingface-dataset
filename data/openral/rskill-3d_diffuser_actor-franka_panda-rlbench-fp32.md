# OpenRAL/rskill-3d_diffuser_actor-franka_panda-rlbench-fp32

## Resumen

`rskill-3d_diffuser_actor-franka_panda-rlbench-fp32` es un paquete de habilidad robótica publicado por OpenRAL que empaqueta el modelo 3D Diffuser Actor (Ke et al., 2024) para el brazo Franka Panda en el conjunto de tareas PerAct de 18 tareas de RLBench. No es un modelo de lenguaje: es una política de difusión sobre poses clave del efector final que fusiona cuatro cámaras RGB-D en una representación 3D de la escena y predice la siguiente pose (posición, orientación y estado de la pinza) condicionada por una instrucción en lenguaje natural.

El modelo subyacente tiene aproximadamente 55 millones de parámetros y se distribuye en fp32 con un presupuesto de latencia de 3000 ms por fragmento de acción. Los pesos son el checkpoint multi-tarea `diffuser_actor_peract.pth` (168 MB) publicado por los autores, cargado tal cual y no reentrenado. El paquete incluye tres tareas verificadas en vivo: `open_drawer`, `meat_off_grill` y `close_jar`.

Su relevancia radica en que expone un contrato de observación-acción claro y reproducible sobre el entorno CoppeliaSim/PyRep de RLBench, con un sidecar fuera de proceso (ZMQ + msgpack) que aísla la simulación propietaria del adaptador de inferencia, lo que facilita la evaluación comparativa de políticas de manipulación 3D con licencia MIT en código y checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención de posición relativa sobre campo de tokens de nube de puntos 3D + cabeza de difusión DDPM (100 pasos de denoising) |
| Parametros totales | ~55 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por instrucción de lenguaje y observaciones multi-vista, sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | fp32 (dtype declarado en el manifiesto); no se documentan otras cuantizaciones |
| Idiomas soportados | en |
| Licencia | MIT (código y checkpoints) |
| Formato de pesos | PyTorch (`.pth`, `diffuser_actor_peract.pth`, 168 MB) |

## Arquitectura y entrenamiento

3D Diffuser Actor eleva los cuatro flujos RGB-D de las cámaras de RLBench (`left_shoulder`, `right_shoulder`, `wrist`, `front`, a 256×256) a un campo de tokens de nube de puntos en 3D, atiende sobre él mediante un transformer con atención de posición relativa y ejecuta una cabeza de difusión DDPM con 100 pasos de denoising para generar una trayectoria de poses clave del efector final. Cada pose clave predicha se ejecuta en RLBench mediante un planificador de movimiento basado en muestreo (`EndEffectorPoseViaPlanning`), tras lo cual la política vuelve a observar y predice la siguiente pose clave.

El entrenamiento lo realizaron los autores sobre las demostraciones del conjunto PerAct de 18 tareas de RLBench, con supervisión de RGB-D multi-vista y poses clave. Los pesos incluidos en este paquete son el checkpoint publicado por los autores (`diffuser_actor_peract.pth`, 168 MB) y se cargan literalmente, sin reentrenamiento. La política y la escena CoppeliaSim/PyRep se ejecutan en un sidecar aislado con Python 3.10 comunicado por ZMQ y msgpack; el adaptador `openral_sim.policies.rlbench_3dda` lo bifurca de forma transparente.

## Capacidades

- Predicción de poses clave del efector final: salida de 8 dimensiones `[x y z qx qy qz qw gripper_open]` en marco mundial.
- Política generalista de manipulación sobre tareas PerAct: abrir, cerrar, coger y colocar objetos (cajón, parrilla/carne, tarro).
- Condicionamiento por instrucción en lenguaje natural (inglés).
- Fusión de cuatro cámaras RGB-D (256×256, uint8) en representación 3D de la escena.
- Entrada de nubes de puntos por cámara en marco mundial (`float32`) y pose de la pinza `[x y z qx qy qz qw]`.
- Ejecución iterativa re-observando tras cada pose clave (control de bucle cerrado a nivel de pose clave).
- Integración con el backend de escena RLBench sobre CoppeliaSim/PyRep mediante sidecar fuera de proceso.
- No soporta tool calling, agentes textuales, visión generalista ni modos de razonamiento textual: es una política robótica, no un VLA conversacional.

## Casos de uso

- Evaluación comparativa de políticas de manipulación 3D: sirve como línea base reproducible sobre el conjunto PerAct de 18 tareas de RLBench, con presupuesto de latencia de 3000 ms por fragmento y VRAM pico de ~0.43 GB.
- Automatización de tareas de cajón en simulación: la tarea `open_drawer` está verificada 4/4 y permite validar pipelines de planificación de movimiento con `EndEffectorPoseViaPlanning` antes de trasladar políticas a hardware real.
- Manipulación de objetos en parrilla: la tarea `meat_off_grill` (verificada 3/3) demuestra la capacidad de la política para interactuar con objetos sobre superficies y retirarlos con la pinza.
- Cierre de tarros: la tarea `close_jar` (resuelta en host Ada de 8 GB) ejemplifica tareas de precisión con orientación controlada del efector final.
- Investigación en difusión para robótica: el modelo permite estudiar el efecto del número de pasos de denoising (100 por defecto) y de la representación 3D de la escena sobre la tasa de éxito, con pesos MIT y código abierto.
- Integración en pipelines de simulación a escala: el sidecar ZMQ + msgpack con Python 3.10 permite ejecutar la política y la escena CoppeliaSim en procesos separados, útil para paralelizar evaluaciones o aislar dependencias propietarias.
- Prototipado de contratos de observación-acción: el paquete define un contrato explícito de entradas (imágenes, nubes de puntos, pose de pinza) y salida (pose clave de 8 dimensiones) reutilizable como referencia para otras políticas sobre Franka Panda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara verificaciones en vivo de tres tareas: `open_drawer` 4/4, `meat_off_grill` 3/3 y `close_jar` resuelta, ejecutadas en un host Ada de 8 GB el 2026-06-19. No se proporcionan cifras de tasa de éxito agregada sobre las 18 tareas PerAct ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: pico de ~0.43 GB en fp32 (declarado en la model card); `min_vram_gb` del manifiesto: 2.0 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; validado en un host Ada de 8 GB.
- Cabe en GPU de consumo: sí, con holgura en tarjetas de 8 GB o superiores (por ejemplo, RTX 3060, RTX 4060, RTX 4090).
- Opciones de despliegue: runtime PyTorch con sidecar Python 3.10 (ZMQ + msgpack) para CoppeliaSim 4.1.0 + PyRep + RLBench@peract; el adaptador es `openral_sim.policies.rlbench_3dda`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia: presupuesto de 3000 ms por fragmento de acción (`latency_budget.per_chunk_ms`). No se documenta throughput.
- Reproducción: `openral benchmark scene --config scenes/benchmark/rlbench_open_drawer.yaml --rskill rskills/3d-diffuser-actor-rlbench`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3D Diffuser Actor (este paquete) | ~55 M | 4 camaras RGB-D 256×256 + instruccion en ingles | open_drawer 4/4, meat_off_grill 3/3, close_jar resuelta (verificacion en vivo) | MIT | Hugging Face (OpenRAL) + checkpoint original `katefgroup/3d_diffuser_actor` |
| PerAct | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | referenciado en las etiquetas del paquete |
| Otras politicas RLBench PerAct | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- Es una política robótica específica para Franka Panda en RLBench/CoppeliaSim; no es un modelo de lenguaje ni un VLA conversacional, pese a la etiqueta `vision-language-action`.
- El condicionamiento por lenguaje está limitado al inglés y a las instrucciones de las tareas PerAct; no se documenta generalización a instrucciones libres.
- La evaluación se limita a tres tareas verificadas en vivo; no hay métricas agregadas sobre las 18 tareas PerAct en la información disponible.
- Dependencia de CoppeliaSim, que es software propietario con licencia EDU gratuita; esto condiciona el despliegue y la redistribución del entorno de simulación.
- Los pesos se cargan literalmente sin reentrenamiento; cualquier sesgo o fallo del checkpoint original se hereda.
- Riesgo de fallo en la planificación de movimiento: cada pose clave se ejecuta con un planificador basado en muestreo, por lo que errores de planificación pueden afectar la tasa de éxito independientemente de la política.
- Presupuesto de latencia de 3000 ms por fragmento: puede ser insuficiente para control en tiempo real sobre hardware físico.
- La licencia MIT cubre código y checkpoints, pero no necesariamente las dependencias propietarias (CoppeliaSim) ni los datasets de entrenamiento.
- No se documentan sesgos conocidos ni tasas de alucinación (no aplican en el sentido habitual de modelos de lenguaje).

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-3d_diffuser_actor-franka_panda-rlbench-fp32
- Checkpoint original: https://huggingface.co/katefgroup/3d_diffuser_actor
- Repositorio de código: https://github.com/nickgkan/3d_diffuser_actor
- Paper: https://arxiv.org/abs/2402.10885
- Vídeo de ejemplo (cajón): https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/rlbench-drawer_3d-diffuser_success/full.mp4
- Vídeo de ejemplo (tarro): https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/rlbench-jar_3d-diffuser_success/full.mp4
- Catálogo de habilidades: https://openral.com/rskills

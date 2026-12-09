# thirumalaivasank/gx-knotix

## Resumen

GX-Knotix es un proyecto de robótica de manipulación publicado por el usuario thirumalaivasank en Hugging Face bajo licencia MIT. No se trata de un modelo de lenguaje, sino de un entorno de aprendizaje por refuerzo (RL) y una célula robótica simulada para automatizar el anudado de pares de jazmín en la confección de guirnaldas tradicionales (Kundumalli). El repositorio contiene una tarea de Isaac Lab 3.0 con física Newton/MuJoCo-Warp, un pipeline de entrenamiento PPO con RSL-RL y scripts de validación de contacto, movimiento y física del hilo.

Según la propia model card, a fecha de 7 de diciembre de 2026 no hay ninguna política entrenada publicada: todo el comportamiento del robot se basa en un plan fijo precalculado y la célula no dispone de cámara ni de ningún componente aprendido por red neuronal. El repositorio incluye la definición de la tarea `GXKnotix-BudPlace-Franka-v0` (observación de 41 dimensiones, acción de 8 dimensiones, recompensa por etapas y randomización de dominio) dimensionada para entrenar en una GPU de portátil de 6 GB, así como utilidades de exportación a ONNX.

Su relevancia es acotada y experimental: sirve como ejemplo de diseño de tareas de RL para manipulación fina con manos diestras (LEAP hand) y como base reproducible para quien quiera extender el trabajo hacia el handover y el anudado real, que el autor reconoce explícitamente como no resueltos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Entorno de RL basado en gestor de Isaac Lab 3.0 (física Newton / MuJoCo-Warp), política PPO con RSL-RL |
| Parametros totales | no disponible (no se publica política entrenada ni recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; exportación a ONNX mencionada |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (exportación prevista); no se publican pesos entrenados |

## Arquitectura y entrenamiento

La tarea `GXKnotix-BudPlace-Franka-v0` sigue la estructura de la tarea Franka cube-lift de Isaac Lab y se define en `source/gxknotix_tasks/`. La escena contiene una mesa de trabajo de 1200 × 800 mm, una bandeja de alimentación de acero, un soporte en V KH-000, un brazo Franka Panda y un capullo (cono de Ø22 × 45 mm, 5–15 g en simulación). La observación es de 41 dimensiones: posiciones (9) y velocidades (9) articulares, posición de la punta de los dedos por cinemática directa (3), punto de agarre y eje de la punta detectados por cámara con ruido de nivel visión (3 + 3), objetivo en el nido en V con eje requerido (6) y acción previa (8). La acción es de 8 dimensiones: 7 objetivos de posición articular del brazo (por defecto + 0,5·a) y una pinza binaria con límite de 20 N.

La recompensa está escalonada (alcanzar, levantar, transportar al nido, alineación gruesa y fina de la punta, éxito con tolerancias de ≤ 2 cm y ≤ 15°) con penalizaciones de suavidad ramificadas por currículo y penalización por pérdida del capullo. Se aplica randomización de dominio sobre masa y fricción del capullo, ganancias articulares, posición y orientación del capullo en la bandeja, offsets iniciales y ruido de observación. La física corre a 120 Hz, la política a 30 Hz y los episodios duran 8 s. El entrenamiento previsto es de 1024 entornos paralelos × 24 pasos × 3000 iteraciones, dimensionado para una RTX 4050 Laptop de 6 GB. No se documenta en la información disponible el volumen de datos, la composición del dataset ni si hubo RLHF o DPO (no aplica en este dominio).

## Capacidades

- Manipulación robótica simulada: agarre de un capullo desde una bandeja y colocación en un nido en V con alineación de punta.
- Entrenamiento de políticas PPO con RSL-RL sobre Isaac Lab (física Newton / MuJoCo-Warp).
- Exportación de políticas a ONNX para despliegue.
- Validación física del hilo: comprobaciones de flecha en voladizo y fricción de capstán sobre cadena MuJoCo.
- Simulación de guirnalda colgante de 12 pares con medidas de carga de pinza, periodo de oscilación e inclinación.
- Estudio de movimiento de célula de dos brazos Franka FR3 con verificación de alcance, límites articulares, holgura y tiempo de ciclo.
- Prueba de contacto de recogida de capullos de un montón (135 de 136 capullos localizados entre los dedos).
- No incluye: generación de texto, visión por red neuronal, tool calling, agentes de razonamiento ni capacidades multilingües.

## Casos de uso

- Investigación en manipulación fina con RL: usar la tarea `GXKnotix-BudPlace-Franka-v0` como banco de pruebas reproducible para estudiar recompensas escalonadas y randomización de dominio en agarre de objetos pequeños.
- Desarrollo de políticas de agarre con mano diestra: el entorno incluye una LEAP hand con dedos pulgar, índice, medio y anular y puntas estrechas, útil para evaluar control fino de dedos en simulación.
- Validación de física de hilos y cuerdas: los scripts `gx_thread_droop.bat` y `gx_garland_hang.bat` permiten medir flecha, fricción de capstán y comportamiento de una guirnalda colgante antes de trasladar el diseño a hardware.
- Estudio de movimiento de células de dos brazos: `gx_cell_motion.bat` genera un informe con tiempos de ciclo y comprobaciones de colisión para una célula de dos FR3, aplicable al diseño de estaciones de ensamblaje.
- Formación y docencia en robótica: el repositorio incluye scripts de comprobación (`gx_check.bat`), smoke test y entrenamiento completo que permiten reproducir el flujo en una GPU de 6 GB.
- Prototipado de pipelines de RL a producción: la exportación a ONNX y el runner a 30 Hz (`production.bat`) sirven como plantilla para llevar una política entrenada en Isaac Lab a un entorno de despliegue.
- Benchmark de simulación frente a realidad: las pruebas de contacto y de handover documentadas permiten identificar brechas entre planificación y ejecución física antes de invertir en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta resultados de pruebas de contacto y planificación: 135 de 136 capullos localizados entre los dedos en la prueba de recogida, 29 pares planificados con tiempos de 16,9 a 19,3 s por par, y handover no resuelto (solo se consigue retener un capullo de cada par).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publica política entrenada; el runner a 30 Hz se describe como "mock station").
- Entrenamiento dimensionado para una RTX 4050 Laptop GPU de 6 GB (1024 entornos × 24 pasos × 3000 iteraciones).
- GPU recomendadas: RTX 4050 Laptop como mínimo documentado; no se especifican A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, según el dimensionado del autor para 6 GB.
- Opciones de despliegue: exportación a ONNX y runner propio a 30 Hz (`production.bat`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: física a 120 Hz y política a 30 Hz; tiempos de ciclo de 16,9 a 19,3 s por par en el estudio de movimiento. No se publican cifras de throughput de entrenamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GX-Knotix | Entorno RL + célula robótica Isaac Lab | no disponible | no aplica | MIT | Repositorio público, sin política entrenada |
| Isaac Lab (NVIDIA) | Framework de RL para robótica | no aplica | no aplica | BSD-3-Clause (según versión) | Público |
| MuJoCo / MuJoCo-Warp | Motor de física | no aplica | no aplica | Apache 2.0 | Público |
| RSL-RL | Librería de RL para robótica | no aplica | no aplica | MIT (según versión) | Público |

No se dispone de información sobre modelos comparables de la misma categoría (automatización de anudado de jazmín) en la información proporcionada.

## Limitaciones y advertencias

- No hay política entrenada publicada: todo el comportamiento es un plan fijo precalculado y la célula no tiene cámara ni componente aprendido.
- El handover del capullo a la mano izquierda no está resuelto: en la prueba de contacto solo se consigue retener un capullo de cada par.
- El nudo no está simulado: los movimientos de la mano están planificados, pero el hilo se dibuja y el nudo no se modela físicamente.
- El espaciado de 6 mm y el aspecto de la cinta se leyeron de un vídeo de ensartado manual, no se midieron con regla.
- En Omniverse (`start.bat`) el plan se reproduce una vez a través de la física y se detiene; capullos, hilo y guirnalda se muestran donde los pusieron simulaciones anteriores.
- Las escenas anteriores (dos brazos Panda con plantilla de anudado y célula Newton de tres brazos) se retiraron el 5 de diciembre de 2026 y quedan en `_to_delete\` hasta su borrado.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas por no ser un modelo de lenguaje.
- Licencia MIT: permite uso comercial, pero el estado experimental y la ausencia de política entrenada hacen inviable un despliegue en producción sin trabajo adicional.
- El repositorio tiene 0,0 GB de tamaño y 30 descargas, lo que sugiere un proyecto incipiente y con poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thirumalaivasank/gx-knotix
- Demo en Spaces: https://huggingface.co/spaces/thirumalaivasank/gx-knotix-demo
- Documentación interna citada en la model card: `docs/final_guide.png`, `Jasmine-Garland-Knotting-Cell-Complete-Design.pdf` (GX-JGK-001/002/003), `docs/pick_from_heap.md`, `docs/handover_learn.md`, `docs/garland_follow.md`, `docs/cell_motion_study.md`, `docs/master_plan.md`, `docs/garland_physics.md`, `docs/two_hand_cell_omniverse.md`
- Isaac Lab: https://github.com/isaac-sim/IsaacLab
- RSL-RL: https://github.com/leggedrobotics/rsl_rl
- MuJoCo: https://github.com/google-deepmind/mujoco
- No se han encontrado en la información proporcionada papers, blogs ni repositorios adicionales del autor.

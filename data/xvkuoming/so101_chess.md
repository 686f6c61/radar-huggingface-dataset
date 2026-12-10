# XvKuoMing/so101_chess

## Resumen

so101_chess es una política vision-language-action (VLA) publicada por el desarrollador independiente XvKuoMing, resultado de un ajuste fino del modelo allenai/MolmoAct2-SO100_101. Su tarea es ejecutar la mitad física del ajedrez sobre un brazo robótico SO-101: recibe una instrucción en lenguaje natural del tipo "pick up the piece on e2 and place it on e4" o "take the piece on d5 off the board", dos imágenes de cámara (vista cenital y vista de muñeca) y seis ángulos articulares, y devuelve una acción de seis grados de libertad. El motor de ajedrez decide el movimiento; esta política mueve la pieza.

El modelo se ha entrenado y evaluado íntegramente en simulación MuJoCo, no en hardware real, y se distribuye en formato safetensors dentro del ecosistema LeRobot. Cuenta con 5.601.988.144 parámetros (aproximadamente 5,6 mil millones), un tamaño de repositorio de 12,8 GB y una arquitectura derivada de MolmoAct2, que combina un backbone visual-lenguaje con un cabezal de acciones continuas.

Su relevancia es acotada pero ilustrativa: es un ejemplo reproducible de ajuste fino de un VLA multimodal para una tarea de manipulación estructurada (imitation learning sobre un dataset propio de partidas de ajedrez), con instrucciones de uso completas para evaluar en simulador, invocar desde Python y reentrenar con LeRobot. No es un modelo de propósito general ni un LLM conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de MolmoAct2, con backbone visual-lenguaje y cabezal de acciones continuas; política de imitación |
| Parámetros totales | 5.601.988.144 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (las instrucciones del modelo están en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio LeRobot) |
| Modelo base | allenai/MolmoAct2-SO100_101 |
| Dataset de entrenamiento | XvKuoMing/so101_chess |
| Librería | lerobot |
| Pipeline | robotics |
| Tamaño del repositorio | 12,8 GB |
| Entorno de entrenamiento/evaluación | MuJoCo (simulación) |
| Frecuencia de control | 10 Hz (objetivos de acción); interpolación a 30 Hz recomendada en hardware |

## Arquitectura y entrenamiento

La política parte de MolmoAct2-SO100_101, un modelo de la familia MolmoAct2 orientado a control robótico, y se ajusta mediante imitation learning sobre el dataset XvKuoMing/so101_chess. La entrada combina una instrucción textual (`task`), el estado articular (`observation.state`, vector de 6 dimensiones en grados con convención de offset de los datasets públicos SO-100/101) y dos imágenes RGB de 480x640 normalizadas a [0, 1] (`observation.images.top` y `observation.images.wrist`). La salida es un vector de acción de 6 dimensiones.

El entrenamiento se realizó en el simulador MuJoCo, con el robot SO-101 y un tablero de 254 mm. El autor documenta el comando de ajuste fino con `lerobot-train`, con un scheduler que por defecto decae el learning rate a lo largo de 24.000 pasos fijos, independientemente de `--steps`, por lo que recomienda fijar `scheduler_decay_steps` a la longitud real del run. El modo de acción continuo del checkpoint admite solapamiento de inferencia y movimiento (estrategia `rtc`), aunque el autor indica que no está probado en este checkpoint. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Ejecución de movimientos de ajedrez sobre un brazo SO-101 en simulación: colocar una pieza de una casilla a otra y retirar una pieza del tablero.
- Comprensión de instrucciones en lenguaje natural con notación algebraica de casillas (por ejemplo, e2 a e4, d5).
- Fusión de dos vistas de cámara (cenital y de muñeca) con el estado articular para generar acciones.
- Control de un brazo de 6 grados de libertad con salida de acción continua a 10 Hz.
- Ajuste fino adicional sobre grabaciones propias mediante `lerobot-train`.
- Integración programática vía `MolmoAct2Policy` de LeRobot, con preprocesadores y posprocesadores incluidos.
- Soporte de despliegue en robot real mediante `lerobot-rollout` (documentado, pero no ejecutado en hardware por el autor).
- No se documentan capacidades de tool calling, razonamiento multi-paso genérico, matemáticas, generación de código ni multimodalidad más allá de la percepción visual para control.

## Casos de uso

- Investigación en imitation learning para manipulación: sirve como punto de partida reproducible para estudiar el ajuste fino de un VLA sobre una tarea estructurada, con dataset, simulador y scripts de evaluación incluidos.
- Evaluación de políticas VLA en simulación: el comando `examples/evaluate_policy.py` permite lanzar episodios con posiciones aleatorias y grabar vídeo de las dos cámaras, útil para comparar checkpoints de forma sistemática.
- Automatización de demostraciones de ajedrez robótico: integrado con un motor de ajedrez que seleccione el movimiento, la política ejecuta la manipulación física de la pieza en un entorno simulado.
- Banco de pruebas de percepción visual para robótica: al depender exclusivamente de dos cámaras de 480x640, permite analizar la robustez de la fusión visual ante oclusiones y cambios de iluminación en MuJoCo.
- Base para ajuste fino en tareas de pick-and-place: el pipeline de `lerobot-train` documentado (batch 8 con gradient checkpointing, ~26 GB de memoria) permite reentrenar sobre grabaciones propias de manipulación sobre tablero.
- Prototipado de despliegue en SO-101 real: las instrucciones de `lerobot-rollout` con `--fps=10 --interpolation_multiplier=3` y cámaras nombradas `top` y `wrist` constituyen una guía para trasladar la política a hardware, con la advertencia de que no se ha validado en él.
- Estudio de latencia en inferencia VLA: el autor reporta 0,8-3,3 s por llamada en una RTX 5090, dato útil para dimensionar arquitecturas de control con solapamiento de inferencia y movimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye vídeos cualitativos de cinco éxitos y cinco fallos por familia de tarea (movimientos y capturas), pero no tablas con métricas cuantitativas de tasa de éxito, precisión ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,6 mil millones de parámetros en safetensors, el peso en precisión completa ronda los 11-12 GB, por lo que en fp16 cabría en GPUs de 16 GB o más y en cuantizaciones de 8 bits en GPUs de 8-10 GB (estimación, no confirmada por el autor).
- VRAM para ajuste fino: aproximadamente 26 GB con batch 8 y gradient checkpointing, según la model card.
- GPU recomendadas: el autor reporta latencias medidas en una RTX 5090 (0,8-3,3 s por llamada). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, al menos en la RTX 5090 empleada por el autor; para otras consumer GPUs no hay datos.
- Opciones de despliegue: LeRobot (`MolmoAct2Policy`), `lerobot-rollout` para robot real y el simulador `embryo_lab_chess_so101` con MuJoCo (`MUJOCO_GL=egl`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de acciones.
- Latencia y throughput: 0,8-3,3 s por llamada de modelo en RTX 5090; control a 10 Hz con interpolación a 30 Hz en hardware; la estrategia `rtc` puede solapar inferencia y movimiento, aunque no está probada en este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101_chess (este modelo) | 5.601.988.144 | no disponible | VLA para ajedrez sobre SO-101 en MuJoCo | no disponible | Hugging Face, LeRobot |
| allenai/MolmoAct2-SO100_101 (modelo base) | no disponible | no disponible | VLA base para control SO-100/101 | no disponible | Hugging Face |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Imitation learning para manipulación | no disponible | LeRobot |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada, por lo que la comparación se limita a la relación de derivación y al ecosistema de despliegue.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en simulación MuJoCo; el autor declara explícitamente que no se ha ejecutado en hardware real.
- Dominio muy restringido: solo movimientos de ajedrez sobre un tablero de 254 mm con el brazo SO-101 y una configuración de cámaras concreta (nombres `top` y `wrist`, posiciones fijas).
- Dependencia estricta de la convención de ángulos articulares (grados con offset de los datasets SO-100/101); una calibración distinta del seguidor puede producir movimientos incorrectos.
- Riesgo de fallo en la manipulación: la model card muestra explícitamente cinco fallos por familia de tarea, sin cuantificar la tasa de éxito.
- Licencia no disponible: no puede confirmarse el uso comercial ni la redistribución.
- Idiomas no disponibles: las instrucciones de entrenamiento están en inglés y no se documenta soporte multilingüe.
- Sin datos de sesgos, alucinación lingüística ni comportamiento fuera de distribución más allá de lo indicado.
- El scheduler de aprendizaje por defecto decae en 24.000 pasos fijos, lo que puede degradar ajustes finos con otras longitudes si no se configura `scheduler_decay_steps`.
- La estrategia de solapamiento de inferencia (`rtc`) está sin probar en este checkpoint.
- Descargas muy bajas (13) y ausencia de likes: ecosistema de validación comunitaria prácticamente nulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XvKuoMing/so101_chess
- Modelo base: https://huggingface.co/allenai/MolmoAct2-SO100_101
- Dataset de entrenamiento: https://huggingface.co/datasets/XvKuoMing/so101_chess
- Repositorio del simulador: https://github.com/qalby-tech/embryo_lab_chess_so101
- Guía de hardware: https://github.com/qalby-tech/embryo_lab_chess_so101/blob/main/docs/hardware.md
- LeRobot: https://github.com/huggingface/lerobot
- Vídeo de movimientos (workstation): https://huggingface.co/XvKuoMing/so101_chess_molmoact2/resolve/main/media/reel_moves.mp4
- Vídeo de capturas (workstation): https://huggingface.co/XvKuoMing/so101_chess_molmoact2/resolve/main/media/reel_captures.mp4
- Vídeo de movimientos (vista del robot): https://huggingface.co/XvKuoMing/so101_chess_molmoact2/resolve/main/media/reel_moves_robot.mp4
- Vídeo de capturas (vista del robot): https://huggingface.co/XvKuoMing/so101_chess_molmoact2/resolve/main/media/reel_captures_robot.mp4

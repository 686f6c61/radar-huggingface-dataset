# SFAgen/openarm_box_lift_dualarm_lerobot_real_v00_smolvla_b32

## Resumen
`SFAgen/openarm_box_lift_dualarm_lerobot_real_v00_smolvla_b32` es una política de visión-lenguaje-acción (VLA) para robótica, un fine-tuning de SmolVLA sobre el modelo base `lerobot/smolvla_base`. La publica el usuario SFAgen en el Hub de Hugging Face y está pensada para una tarea concreta: levantar una caja con dos brazos y volver a depositarla, sobre un robot de tipo `openarm_umeow` equipado con tres cámaras (`body_cam`, `wrist_cam`, `right_wrist_cam`).

SmolVLA es un modelo VLA compacto que combina percepción visual y comprensión de instrucciones en lenguaje natural con la generación de acciones motoras, con el objetivo de reducir el coste computacional y permitir su despliegue en hardware de consumo. Este checkpoint se ha entrenado con LeRobot 0.6.2 mediante aprendizaje por imitación a partir de un dataset de demostraciones reales de 10 episodios (3149 fotogramas a 30 FPS).

Es relevante porque muestra el flujo completo de fine-tuning de una política robótica de código abierto con licencia Apache 2.0 y pesos en safetensors, aunque se trata de un modelo experimental con cero descargas, cero likes y sin resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (modelo vision-lenguaje-accion basado en transformers; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo recibe instrucciones en lenguaje natural, pero no se declaran idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es SmolVLA, un modelo de visión-lenguaje-acción descrito en el paper arXiv:2506.01844, orientado a un coste computacional reducido y despliegue en hardware de consumo. La información disponible no detalla la composición interna (encoders de visión, LLM troncal, modulo de acción), por lo que no se pueden confirmar capas, dimensiones ni mecanismos de atención concretos.

El fine-tuning se realizó sobre `lerobot/smolvla_base` con el dataset `SFAgen/openarm_box_lift_dualarm_lerobot_real_v00`: 10 episodios, 3149 fotogramas a 30 FPS, con la tarea "Lift the box up with two arms, and put it down.". La configuración de entrenamiento fue de 20000 pasos, batch size 32, optimizador AdamW, learning rate 0.0001, semilla 1000 y LeRobot 0.6.2. No se informa del numero de tokens ni de si hubo RLHF o DPO; en aprendizaje por imitación de LeRobot el entrenamiento es supervisado sobre demostraciones.

La política consume como entradas `observation.state` de forma `(6,)` y tres imágenes de `(3, 256, 256)` (cámaras `camera1`, `camera2`, `camera3`), y produce una acción de forma `(16,)`, coherente con el control de doble brazo.

## Capacidades
- Generación de acciones motoras para robótica manipulativa a partir de observaciones visuales y de estado.
- Comprensión de instrucciones en lenguaje natural mediante el texto de tarea ("Lift the box up with two arms, and put it down.").
- Control de doble brazo coordinado para levantar y depositar una caja.
- Fusión de tres vistas de cámara (cuerpo y dos muñecas) con estado propioceptivo de 6 dimensiones.
- Ejecución de políticas en bucle con `lerobot-rollout` durante un tiempo determinado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión generalista, audio ni modo de pensamiento (etiquetas think no mencionadas).

## Casos de uso
- Manipulación bimanual de cajas en laboratorio: el modelo ejecuta la política aprendida para levantar y dejar una caja con dos brazos sobre el robot `openarm_umeow`, usando las tres cámaras como entrada.
- Reproducción de demostraciones para validar hardware: con `lerobot-rollout --strategy.type=base` se puede comprobar que el robot, las cámaras y la calibración funcionan antes de recoger datos nuevos.
- Base para fine-tuning adicional: al estar construido sobre `lerobot/smolvla_base` y documentarse el comando `lerobot-train`, sirve como punto de partida para tareas bimanuales similares con nuevos datasets.
- Investigación en aprendizaje por imitación con pocos datos: con 10 episodios y 3149 fotogramas es un caso de estudio de cómo de lejos llega SmolVLA con datasets pequeños.
- Benchmark interno de políticas VLA compactas: permite comparar éxito y latencia frente a otros checkpoints SmolVLA en la misma tarea.
- Integración en pipelines de evaluación de LeRobot: el checkpoint puede cargarse por `--policy.path` en scripts de rollout automatizados para medir tasas de éxito.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de evaluación para esta política.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parámetros en safetensors en fp32 el peso ocupa aproximadamente 1,8 GB, y el repositorio completo ocupa 0,9 GB, lo que sugiere pesos en precisión reducida. La memoria real depende también de las tres imágenes de 256x256 y de los tensores intermedios.
- GPU recomendadas: no disponible en la documentación; SmolVLA se presenta como desplegable en hardware de consumo, pero no se listan modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado con datos; por tamaño de parámetros es plausible en GPUs de consumo con suficiente VRAM, pero no hay cifras oficiales.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=...` y robot `openarm_umeow`); no se documentan vLLM, llama.cpp, Ollama ni TGI para esta política.
- Latencia y throughput estimados: no disponible. La frecuencia de captura del dataset de entrenamiento es de 30 FPS, pero no se informa de la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/openarm_box_lift_dualarm_lerobot_real_v00_smolvla_b32 | 450.046.176 | no disponible | sin evaluacion publicada | apache-2.0 | Hugging Face Hub (0 descargas, 0 likes) |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face Hub |
| Otras políticas VLA de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias
- Modelo experimental sin resultados de evaluación: la propia model card declara que no hay tasas de éxito publicadas.
- Entrenado con solo 10 episodios (3149 fotogramas), lo que limita la generalización a posiciones de caja, iluminación, distractores o robots distintos.
- Diseñado específicamente para la tarea y el robot `openarm_umeow` con tres cámaras concretas; cambiar nombres de cámaras o configuración invalida la política.
- Riesgo de alucinación no aplica como en un LLM de texto, pero sí existe riesgo de acciones erróneas o inseguras en el robot real.
- No se declaran sesgos conocidos ni idiomas soportados.
- Licencia Apache 2.0 permisiva para uso comercial, pero el despliegue robótico exige medidas de seguridad externas.
- No se documenta cuantización ni compatibilidad con motores de inferencia alternativos a LeRobot.
- El repositorio presenta cero descargas y cero likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/SFAgen/openarm_box_lift_dualarm_lerobot_real_v00_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/SFAgen/openarm_box_lift_dualarm_lerobot_real_v00
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/openarm_box_lift_dualarm_lerobot_real_v00
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Aprendizaje por imitación en LeRobot: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference

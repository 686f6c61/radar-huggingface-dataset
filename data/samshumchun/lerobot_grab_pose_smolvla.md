# SamShumChun/lerobot_grab_pose_smolvla

## Resumen

`SamShumChun/lerobot_grab_pose_smolvla` es una política de imitación para robótica basada en SmolVLA, un modelo compacto de tipo vision-language-action (VLA) que combina percepción visual, comprensión del lenguaje y generación de acciones motrices. Lo publica el usuario SamShumChun en el Hub de Hugging Face y deriva por fine-tuning de `lerobot/smolvla_base`, el modelo base de la familia SmolVLA desarrollada en el marco de LeRobot de Hugging Face.

El modelo resuelve una tarea concreta de manipulación: "Grab the drink and put it on the shelf" (coger la bebida y colocarla en la estantería), ejecutada por un robot `so_follower` con tres cámaras (`front`, `side`, `top`) y un vector de estado de 6 dimensiones. Su relevancia radica en que demuestra el flujo completo de LeRobot: grabar un dataset pequeño (20 episodios, 14 598 fotogramas a 30 FPS), hacer fine-tuning de un VLA compacto y desplegarlo en hardware de consumo.

El checkpoint tiene 450 046 176 parámetros en formato safetensors y un repositorio de 14,1 GB. Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, y sin resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, base SmolVLA (paper arXiv:2506.01844); detalles internos de capas no disponibles |
| Parametros totales | 450 046 176 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de control por pasos, no modelo de chat) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (la tarea se especifica en inglés: "Grab the drink and put it on the shelf") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Modelo base | lerobot/smolvla_base (fine-tune) |
| Tipo de robot | so_follower |
| Camaras | front, side, top |
| Entrada de estado | observation.state, shape (6,) |
| Entradas visuales | 3 imagenes de (3, 256, 256) |
| Salida | action, shape (6,) |
| Tamano del repositorio | 14,1 GB |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action compacto disenado para reducir coste computacional manteniendo rendimiento competitivo y permitir despliegue en hardware de consumo. La model card no detalla la composicion interna (backbone visual, encoder de lenguaje, cabeza de acciones), por lo que esos datos quedan como no disponibles. La política consume tres imágenes RGB de 256x256 píxeles y un vector de estado de 6 dimensiones, y produce un vector de acción de 6 dimensiones por paso de control.

El fine-tuning se realizó con LeRobot 0.7.2 sobre el dataset `SamShumChun/lerobot_grab_a_20261214_151109`: 20 episodios, 14 598 fotogramas a 30 FPS, una única tarea. La configuración de entrenamiento fue de 40 000 pasos, batch size 8, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se menciona uso de RLHF, DPO ni otras técnicas de alineación; se trata de aprendizaje por imitación supervisado.

## Capacidades

- Generación de acciones motrices de 6 grados de libertad a partir de observaciones multimodales (estado + tres cámaras).
- Condicionamiento por instrucción en lenguaje natural ("Grab the drink and put it on the shelf").
- Percepción visual multi-cámara sincronizada (vistas front, side y top a 256x256).
- Control de robot `so_follower` en bucle cerrado mediante `lerobot-rollout`.
- Ejecución continua con duración configurable (`--duration`) o indefinida.
- Reentrenamiento y fine-tuning reproducibles con `lerobot-train` desde `lerobot/smolvla_base`.
- No dispone de tool calling, modo de razonamiento, capacidades de agente multi-paso ni generación de texto libre; es una política de control, no un asistente conversacional.

## Casos de uso

- Manipulación pick-and-place en laboratorio: el modelo ejecuta la tarea de coger una bebida y colocarla en una estantería sobre un robot `so_follower`, usando las tres cámaras para localizar el objeto y el vector de estado para cerrar el bucle de control.
- Prototipado rápido de políticas de imitación: con solo 20 episodios y 40 000 pasos de entrenamiento se obtiene una política funcional, lo que sirve como plantilla para validar un pipeline de LeRobot antes de invertir en datasets mayores.
- Investigación en VLA compactos: sirve como punto de partida para estudiar el rendimiento de SmolVLA en tareas de manipulación con presupuesto computacional reducido y hardware de consumo.
- Benchmark interno de infraestructura robótica: al ser un checkpoint pequeño y reproducible (semilla y hiperparámetros documentados), permite comparar configuraciones de cámaras, FPS o latencia de inferencia sin variar la tarea.
- Educación y formación en robótica: el flujo completo (instalación, calibración, grabación, entrenamiento y rollout) está documentado en las guías de LeRobot, lo que facilita usarlo como ejemplo didáctico de aprendizaje por imitación.
- Base para transferencia a tareas similares: el checkpoint puede reentrenarse con nuevos episodios de tareas de agarre y colocación, reutilizando la representación visual y de lenguaje aprendida en `smolvla_base`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors, el peso en precisión completa ronda los 1,8 GB, y en fp16/bf16 aproximadamente 0,9 GB, sin contar activaciones ni buffers de las tres cámaras.
- GPU recomendadas: no disponibles en la documentación; SmolVLA se describe como desplegable en hardware de consumo, por lo que cabría esperar GPUs consumer tipo RTX 3060/4060 o superiores, aunque no hay cifras publicadas para este checkpoint concreto.
- Cabe en GPU consumer: sí, según la descripción general de SmolVLA ("can be deployed on consumer-grade hardware"), sin datos específicos de este fine-tune.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` y `--policy.path=SamShumChun/lerobot_grab_pose_smolvla`; entrenamiento con `lerobot-train` y `--policy.device=cuda`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de robótica.
- Latencia y throughput estimados: no disponibles. La política está pensada para control a 30 FPS (frecuencia del dataset), pero no se publican mediciones de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamShumChun/lerobot_grab_pose_smolvla | 450 046 176 | 3 imagenes 256x256 + estado (6,) | Pick-and-place "Grab the drink and put it on the shelf" | apache-2.0 | Hub de Hugging Face, 0 descargas |
| lerobot/smolvla_base | no disponible | no disponible | Base VLA para fine-tuning en LeRobot | no disponible en la informacion | Hub de Hugging Face |
| Otros VLA de robótica (p. ej. familias tipo OpenVLA) | no disponible | no disponible | Manipulación generalista | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con 20 episodios de una única tarea, es esperable una generalización muy limitada fuera de esa tarea y de esas condiciones de cámara e iluminación, aunque no hay análisis publicado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es ejecutar acciones incorrectas o inseguras ante objetos o posiciones no vistas durante el entrenamiento.
- Limitaciones de contexto o idioma: la política está condicionada a una instrucción concreta en inglés y a un robot `so_follower` con tres cámaras; no se documenta soporte multilingüe ni de otras configuraciones de hardware.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribución y sin garantías; conviene revisar también la licencia del modelo base `lerobot/smolvla_base` y del dataset utilizado.
- Caveats para producción: no hay resultados de evaluación en robot real, el repositorio tiene 0 descargas y 0 likes, y el tamaño del repo (14,1 GB) es desproporcionado respecto a los 450 millones de parámetros, probablemente por checkpoints intermedios; verificar el contenido antes de desplegar. Además, las cámaras deben coincidir exactamente con las claves de observación del entrenamiento (`front`, `side`, `top`) y el puerto del robot es específico de cada máquina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamShumChun/lerobot_grab_pose_smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SamShumChun/lerobot_grab_a_20261214_151109
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamShumChun/lerobot_grab_a_20261214_151109
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference

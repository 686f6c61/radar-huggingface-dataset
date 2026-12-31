# SFAgen/robotwin_beat_block_hammer_recorded_1_sfagen_49_3cam_setB_smolvla_b32

## Resumen

Este repositorio contiene una política de visión-lenguaje-acción (VLA) SmolVLA afinada para una tarea robótica concreta: coger un martillo con extremo en forma de garra y golpear un bloque. El modelo lo publica el usuario SFAgen y parte del checkpoint base `lerobot/smolvla_base`, desarrollado en el marco de LeRobot de Hugging Face. La tarea está definida por el dataset propio `SFAgen/robotwin_beat_block_hammer_recorded_1_sfagen_49_3cam_setB`.

SmolVLA es una familia de modelos VLA compactos descritos en el artículo arXiv:2506.01844, diseñados para ofrecer rendimiento competitivo con un coste computacional reducido y para poder desplegarse en hardware de consumo. Este checkpoint tiene 450.046.176 parámetros y un tamaño de repositorio de 0,9 GB, con pesos en formato safetensors y compatibilidad con la librería `lerobot`.

La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino una política de imitación para un brazo robótico con tres cámaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) entrenada sobre 50 episodios y 6.911 fotogramas a 30 FPS. Resulta útil como referencia para reproducir el flujo completo de LeRobot (grabación de datos, entrenamiento y despliegue) y para entender el formato de observaciones y acciones que espera una política SmolVLA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (modelo vision-lenguaje-accion), política de imitación de LeRobot; detalles internos de capas no disponibles |
| Parametros totales | 450.046.176 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repositorio) |
| Idiomas soportados | no disponible (no es un modelo de chat; recibe una instrucción textual de tarea) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

Datos adicionales de entrada y salida:

| Elemento | Tipo | Forma |
|---|---|---|
| `observation.state` | STATE | (6,) |
| `observation.images.camera1` | VISUAL | (3, 256, 256) |
| `observation.images.camera2` | VISUAL | (3, 256, 256) |
| `observation.images.camera3` | VISUAL | (3, 256, 256) |
| `action` | ACTION | (14,) |

## Arquitectura y entrenamiento

El modelo es una política SmolVLA, tal como indica la model card y la etiqueta `smolvla`. Se trata de un modelo de visión-lenguaje-acción que consume observaciones del robot (estado de las articulaciones y tres cámaras de 256x256 píxeles) junto con una instrucción textual de tarea, y emite un vector de acción de 14 dimensiones. La model card no detalla la composición interna (backbone de visión, codificador de lenguaje, cabezal de acción ni mecanismo de fusión), por lo que esos datos figuran como no disponibles.

El entrenamiento es un ajuste fino supervisado por imitación a partir de `lerobot/smolvla_base` con LeRobot 0.6.2. La configuración reportada es de 20.000 pasos, tamaño de lote 32, optimizador AdamW, tasa de aprendizaje 1e-4 y semilla 1000. El dataset de entrenamiento contiene 50 episodios y 6.911 fotogramas a 30 FPS para la tarea "Take the hammer with claw-shaped end and beat the block". No se menciona uso de RLHF, DPO ni otras técnicas de alineación, ni innovaciones técnicas adicionales en la información disponible.

## Capacidades

- Generación de acciones robóticas de 14 dimensiones para un brazo a partir de observaciones multimodales (estado articular de 6 valores y tres cámaras RGB).
- Condicionamiento por instrucción textual de tarea; el ejemplo documentado es "Take the hammer with claw-shaped end and beat the block".
- Percepción visual multi-cámara con vista superior y dos vistas de muñeca (`cam_high`, `cam_left_wrist`, `cam_right_wrist`).
- Ejecución de una política de imitación entrenada de extremo a extremo mediante `lerobot-rollout`.
- Posibilidad de reentrenamiento o nuevo ajuste fino con `lerobot-train` partiendo de `lerobot/smolvla_base`.
- No dispone de capacidades de chat, razonamiento general, generación de código, matemáticas ni tool calling; el pipeline declarado es `robotics`.

## Casos de uso

- Ejecución directa de la tarea de golpeo con martillo en un brazo robótico equipado con tres cámaras: se lanza `lerobot-rollout` con `--policy.path` apuntando a este repositorio y `--task` con la instrucción exacta de entrenamiento, y el modelo devuelve acciones a partir de las observaciones.
- Reproducción y validación de la tubería de LeRobot: sirve como checkpoint de referencia para comprobar que la instalación, la calibración de cámaras y el mapeo de claves de observación funcionan antes de entrenar políticas propias.
- Ajuste fino adicional con nuevos datos: al partir de `lerobot/smolvla_base` y estar entrenado con LeRobot, se puede reentrenar con `lerobot-train --policy.path=lerobot/smolvla_base` sobre un dataset ampliado de la misma tarea y comparar tasas de éxito.
- Investigación en imitación con pocos datos: con 50 episodios y 6.911 fotogramas, es un ejemplo concreto para estudiar cuánta cantidad de datos necesita una política SmolVLA para una tarea de manipulación de un solo objeto.
- Evaluación comparativa de estrategias de entrada: al exponer tres cámaras y un vector de estado de 6 valores, permite medir el impacto de la cámara superior frente a las cámaras de muñeca en una tarea de agarre y golpeo.
- Base para pruebas de simulación a realidad: la tarea procede de RobotWin y el dataset está etiquetado como grabado, de modo que el checkpoint puede usarse como punto de partida para evaluar la brecha entre simulación y robot real en una tarea de contacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que todavía no se han aportado resultados de evaluación de esta política.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia de magnitud, los pesos suman 450 millones de parámetros y el repositorio ocupa 0,9 GB, lo que sitúa la inferencia en el rango de placas de consumo actuales; no obstante, el dato no está confirmado por el autor.
- GPU recomendadas: no disponible. La model card solo afirma de forma genérica que SmolVLA puede desplegarse en hardware de consumo; no se listan modelos concretos.
- Cabe en GPU de consumo: no disponible como dato explícito; el autor afirma que la familia SmolVLA está pensada para hardware de consumo, sin especificar modelos.
- Opciones de despliegue: LeRobot, mediante `lerobot-rollout` con `--strategy.type=base`, y entrenamiento con `lerobot-train`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este pipeline de robótica.
- Latencia y throughput: no disponibles.
- Requisitos de entorno: `lerobot` (versión de entrenamiento 0.6.2), acceso al puerto del brazo robótico y tres cámaras configuradas a 30 FPS y 640x480 en el ejemplo de despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SFAgen, SmolVLA afinado) | 450.046.176 | Política VLA para tarea única | no disponible | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `lerobot/smolvla_base` | no disponible | Modelo base VLA de propósito general para ajuste fino | no disponible | no disponible | Hugging Face (modelo base declarado) |
| Otros modelos de la familia SmolVLA | no disponible | VLA compactos | no disponible | no disponible | no disponible |

La referencia más directa es `lerobot/smolvla_base`, del que este modelo es un ajuste fino; la información disponible no incluye mediciones que permitan comparar su rendimiento. No se han identificado en la información proporcionada otros checkpoints comparables con datos de parámetros o resultados.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada únicamente para la tarea "Take the hammer with claw-shaped end and beat the block" y no generaliza a otras instrucciones sin nuevo entrenamiento.
- Sin evaluación publicada: no hay tasas de éxito, número de ensayos ni condiciones de evaluación, por lo que no es posible estimar su fiabilidad en producción.
- Dependencia del entorno: requiere la misma configuración de robot (`arm`), las tres cámaras y las claves de observación `cam_high`, `cam_left_wrist` y `cam_right_wrist`; cambios de cámara, iluminación o posiciones de objeto no están verificados.
- Datos de entrenamiento limitados: 50 episodios y 6.911 fotogramas a 30 FPS, lo que restringe la diversidad de posiciones, distracciones y condiciones cubiertas.
- Riesgo de fallo por alucinación de acción: en políticas de imitación, las salidas fuera de distribución pueden producir movimientos incorrectos o inseguros; no se documentan mecanismos de seguridad ni paradas de emergencia.
- Idiomas: no disponible; no es un modelo multilingüe de texto y la instrucción de tarea se documenta solo en inglés.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; no se incluyen restricciones adicionales conocidas para esta tarea, aunque conviene revisar la licencia del modelo base `lerobot/smolvla_base`.
- Métricas de hardware y cuantizaciones no disponibles, lo que impide planificar el despliegue con garantías de latencia.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay señales de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_beat_block_hammer_recorded_1_sfagen_49_3cam_setB_smolvla_b32
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_beat_block_hammer_recorded_1_sfagen_49_3cam_setB
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_beat_block_hammer_recorded_1_sfagen_49_3cam_setB
- Artículo de SmolVLA (arXiv:2506.01844): https://huggingface.co/papers/2506.01844
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

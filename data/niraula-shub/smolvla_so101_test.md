# niraula-shub/smolvla_so101_test

## Resumen

`smolvla_so101_test` es un política de vision-lenguaje-acción (VLA) obtenida mediante ajuste fino de `lerobot/smolvla_base`, el modelo compacto SmolVLA presentado en el artículo arXiv:2506.01844. El modelo lo ha publicado el usuario `niraula-shub` y está pensado para control robótico de imitación sobre el robot `so101_sim` (versión simulada del SO-101), con el objetivo de ejecutar la tarea "put the red cube on the green circle". Consume el estado articular del brazo (6 dimensiones) y tres cámaras de 256×256 más una cuarta de 480×640, y produce una acción de 6 dimensiones.

Técnicamente es un fine-tune ligero: 200 pasos de entrenamiento con batch 32, optimizador AdamW, learning rate 0,0001 y semilla 1000, sobre un conjunto de 100 episodios y 25.800 fotogramas a 30 FPS. El total de parámetros almacenados en el Hub es de 450.046.176, repartidos en un repositorio de 0,9 GB en formato safetensors. La relevancia de SmolVLA en general radica en que consigue políticas VLA desplegables en hardware de consumo, y este repositorio sirve como ejemplo reproducible de flujo completo en LeRobot 0.7.1.

Conviene señalar de entrada que este repositorio no es un modelo de propósito general: es una prueba de ajuste sobre una única tarea en simulación, sin resultados de evaluación publicados y con nombres de cámara declarados de forma inconsistente en la propia model card (se describen `camera1`, `camera2` y `camera3`, pero también `observation.images.empty_camera_0`).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-acción (VLA) compacta basada en SmolVLA; familia y detalles internos (transformer, flujo de acciones) según el artículo arXiv:2506.01844 |
| Parametros totales | 450.046.176 (metadatos de pesos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El repositorio deriva de `lerobot/smolvla_base`, el modelo base de SmolVLA descrito en el artículo arXiv:2506.01844, que la documentación del proyecto define como un modelo VLA compacto y eficiente orientado a hardware de consumo. La arquitectura exacta (codificador visual, columna vertebral de lenguaje y cabeza de generación de acciones) no se detalla en la model card de este fine-tune; para eso hay que remitirse al artículo original. Lo que sí queda especificado es la interfaz entrada/salida: `observation.state` de forma `(6,)`, tres observaciones visuales de `(3, 256, 256)`, una observación visual de `(3, 480, 640)` registrada como `observation.images.empty_camera_0`, y una salida `action` de forma `(6,)`.

El ajuste se realizó con LeRobot 0.7.1 sobre el dataset `niraula-shub/so101_sim_pick`: 100 episodios, 25.800 fotogramas a 30 FPS, una única tarea ("put the red cube on the green circle") y robot de tipo `so101_sim`. La configuración fue de 200 pasos, batch 32, AdamW con lr 0,0001 y semilla 1000. No se indica en la model card el número de tokens de entrenamiento, la composición del dataset ni si hay etapas de RLHF o DPO; los metadatos no mencionan ninguna de estas fases. Tampoco consta el uso de técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Política de imitación vision-lenguaje-acción: toma estado articular y observaciones de cámara y emite un vector de acción de 6 dimensiones para el robot `so101_sim`.
- Seguimiento de una única instrucción en lenguaje natural asociada a la tarea entrenada ("put the red cube on the green circle"), seleccionable mediante `--task` en la CLI de LeRobot.
- Entrada multimodal: hasta cuatro cámaras con resoluciones mixtas (tres de 256×256 y una de 480×640) además del estado del robot.
- Ejecución en bucle cerrado dentro de LeRobot mediante `lerobot-rollout`, con duración configurable.
- No hay evidencia en la información disponible de tool calling, function calling, razonamiento multiturno, modo de razonamiento explícito, capacidades de agentes ni soporte de audio.
- Capacidades multilingües: no disponible.

## Casos de uso

- Simulación de manipulación en laboratorio: la política está entrenada sobre `so101_sim`, por lo que se aplica directamente en entornos simulados del robot SO-101 para tareas de pick-and-place de objetos simples, evitando daños en hardware real.
- Validación de la cadena de herramientas LeRobot: el repositorio sirve como referencia reproducible de un flujo completo (dataset + entrenamiento + rollout) con LeRobot 0.7.1, útil para comprobar instalación, configuración de cámaras y versiones antes de pasar a tareas reales.
- Reproducción de experimentos de imitación: con semilla fija (1000) y una configuración documentada (200 pasos, batch 32, lr 0,0001), se puede replicar el ajuste para estudiar la sensibilidad de SmolVLA a configuraciones de fine-tuning.
- Punto de partida para ajuste propio: la model card documenta el comando `lerobot-train` con `--policy.path=lerobot/smolvla_base`, de modo que este repositorio puede tomarse como plantilla estructural para adaptar el dataset de entradas y producir políticas para otros robots o tareas.
- Investigación sobre VLA compactos en hardware de consumo: SmolVLA se diseñó para desplegarse en equipos de consumo, por lo que este modelo permite medir requisitos reales de memoria y latencia en un caso concreto con 450 M de parámetros.
- Pruebas de integración de cámaras y sensores: el modelo espera nombres de cámara concretos (`camera1`, `camera2`, etc.), de modo que puede usarse para verificar el mapeo de claves de observación entre el hardware del usuario y lo que espera la política.
- Benchmark educativo de robótica de imitación: como ejemplo documentado de cómo el estado del robot y las imágenes se convierten en acciones de 6 dimensiones, es útil en docencia y talleres sobre aprendizaje por imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card declara explícitamente que aún no se han proporcionado resultados de evaluación para esta política. No hay datos de MMLU, HumanEval, GSM8K ni de tasa de éxito en la tarea robótica.

## Requisitos de hardware

- El tamaño del repositorio es de 0,9 GB en safetensors, con 450.046.176 parámetros; en precisión nativa (BF16/FP16) el peso ocupa aproximadamente 0,9 GB, y en FP32 unos 1,8 GB.
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 450 M de parámetros y pesos en 16 bits, el margen de consumo vendría dominado por las activaciones del codificador visual, no cuantificado en la model card.
- GPU recomendadas: no especificadas por el autor. SmolVLA se describe como desplegable en hardware de consumo, pero no se enumeran modelos concretos.
- No indicado si funciona en CPU ni en GPU consumer específicas.
- Opciones de despliegue: LeRobot 0.7.1 mediante `lerobot-rollout` con `--policy.path=niraula-shub/smolvla_so101_test`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La única referencia temporal es la frecuencia del dataset (30 FPS), que indica el ritmo de captura de las demostraciones, no el rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `niraula-shub/smolvla_so101_test` | 450.046.176 | no disponible | Apache-2.0 | Hugging Face, librería `lerobot` | Fine-tune de 200 pasos para `so101_sim`, sin evaluación publicada |
| `lerobot/smolvla_base` | no disponible en la información proporcionada | no disponible | no disponible | Hugging Face | Modelo base del que deriva el anterior |
| SmolVLA (método, arXiv:2506.01844) | descrito como compacto | no disponible | no disponible | artículo y código en LeRobot | Referencia metodológica del grupo anterior |

No se dispone de datos de otros modelos VLA equivalentes en la información proporcionada para comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Diferencias entre la documentación y la interfaz real: el apartado de entradas declara `camera1`, `camera2` y `camera3` a 256×256 además de `empty_camera_0` a 480×640, mientras que el comando de ejemplo de la model card pide dos cámaras a 640×480. Los nombres de cámara deben coincidir exactamente con las claves de observación del entrenamiento; hay riesgo de fallo de inferencia si no se resuelve esta ambigüedad.
- Alcance muy acotado: el modelo está entrenado para una única tarea en simulación ("put the red cube on the green circle") sobre `so101_sim`; no hay evidencia de transferencia a otro robot ni a variaciones de objetos, posiciones o iluminación.
- Sin resultados de evaluación: no hay tasa de éxito medida, por lo que no se puede afirmar fiabilidad en producción.
- Ajuste muy corto: 200 pasos sobre 25.800 fotogramas es un régimen de entrenamiento mínimo; no consta convergencia ni calidad final.
- Licencia Apache-2.0 en este repositorio, pero la model card no detalla condiciones adicionales del modelo base ni del dataset más allá de lo indicado; para uso comercial conviene verificar la licencia de `lerobot/smolvla_base` en su propio repositorio.
- Idiomas: no disponible. No hay información sobre el idioma de las instrucciones en lenguaje natural que maneja.
- Sesgos y riesgo de alucinación: no hay información específica; en modelos VLA el riesgo relevante es la ejecución de acciones inseguras en bucle abierto, mitigable limitando a simulación y supervisión humana.
- Repositorio con 0 descargas y 0 «likes» en el momento de los metadatos, creado y actualizado el 2026-12-24: no existe evidencia comunitaria de uso ni de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niraula-shub/smolvla_so101_test
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/niraula-shub/so101_sim_pick
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=niraula-shub/so101_sim_pick
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference

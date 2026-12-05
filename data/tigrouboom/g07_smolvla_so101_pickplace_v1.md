# tigrouboom/g07_smolvla_so101_pickplace_v1

## Resumen

`g07_smolvla_so101_pickplace_v1` es un modelo de visión-lenguaje-acción (VLA) compacto, ajustado por el usuario `tigrouboom` a partir del modelo base `lerobot/smolvla_base`. Está diseñado para controlar un robot manipulador de tipo `so_follower` (SO-101) en una tarea de recogida y colocación ("Pick the cube and place it in the box"). Se distribuye a través de la librería LeRobot de Hugging Face y emplea la arquitectura SmolVLA descrita en el paper arXiv:2506.01844, que busca ofrecer un rendimiento competitivo en robótica con un coste computacional reducido, apto para hardware de consumo.

El modelo cuenta con 450.046.176 parámetros (aproximadamente 450 millones) almacenados en formato safetensors, con un repositorio de 0,9 GB. Consume observaciones multimodales (estado articular de 6 dimensiones y hasta tres cámaras de 256x256 píxeles) y produce un vector de acción de 6 dimensiones. Está pensado para ejecutarse en un robot real mediante el comando `lerobot-rollout`.

Su relevancia radica en ser un ejemplo de ajuste fino de bajo coste: solo 20 episodios de demostración (10.732 fotogramas a 30 FPS) y 2.500 pasos de entrenamiento bastan para especializar un VLA en una tarea concreta. Es un caso práctico de imitación robótica accesible para investigadores y desarrolladores con hardware modesto, aunque con evaluación real pendiente de publicar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, transformer compacto) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA, un VLA compacto que combina un codificador visual y un decodificador de acciones para mapear observaciones (imágenes de cámaras y estado del robot) a comandos motores. El ajuste fino parte de `lerobot/smolvla_base` y se ha realizado con LeRobot 0.7.0. La entrada consta de `observation.state` con forma `(6,)` y tres cámaras (`observation.images.camera1`, `camera2`, `camera3`) con forma `(3, 256, 256)`; la salida es un vector `action` de forma `(6,)`. El robot objetivo es `so_follower` con cámaras de muñeca y frontal.

El entrenamiento se realizó sobre el dataset `tigrouboom/so101_pickplace_v1`, compuesto por 20 episodios y 10.732 fotogramas a 30 FPS para la tarea "Pick the cube and place it in the box". La configuración fue: 2.500 pasos, batch size de 8, optimizador AdamW, learning rate de 1e-4 y semilla 1000. No se especifica el número total de tokens ni si hubo RLHF o DPO; al tratarse de aprendizaje por imitación, el entrenamiento se basa en demostraciones, no en preferencias humanas. No se documentan innovaciones adicionales más allá de las propias de SmolVLA (eficiencia computacional y despliegue en hardware de consumo).

## Capacidades

- Control robótico de manipulación: genera acciones de 6 grados de libertad para un brazo SO-101 a partir de estado articular y visión.
- Percepción visual multimodal: procesa tres cámaras simultáneas a 256x256 píxeles.
- Ejecución de una tarea específica de pick-and-place ("Pick the cube and place it in the box").
- Aprendizaje por imitación: reproduce comportamientos demostrados en 20 episodios.
- Despliegue en hardware de consumo, según las características de SmolVLA.
- Integración con LeRobot para entrenamiento, evaluación y rollout.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual ni multilingüismo; es un modelo de política robótica, no un LLM de propósito general.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger un cubo y colocarlo en una caja sobre un SO-101, usando las tres cámaras para localizar el objeto y el estado articular para planificar la acción.
- Prototipado rápido de políticas robóticas: con solo 20 episodios y 2.500 pasos de entrenamiento, sirve como plantilla para que investigadores validen pipelines de imitación antes de escalar a tareas mayores.
- Educación y docencia en robótica: al ser un VLA de 450 M de parámetros desplegable en hardware de consumo, es adecuado para prácticas universitarias de aprendizaje por imitación con LeRobot.
- Benchmark de referencia para ajustes finos: permite comparar el efecto de distintos datasets o hiperparámetros partiendo de `lerobot/smolvla_base` en una tarea acotada.
- Investigación en manipulación con visión: útil para estudiar la robustez frente a cambios de iluminación, posiciones de objeto o distracciones en un entorno controlado.
- Integración en pipelines de LeRobot: el comando `lerobot-rollout` permite ejecutarlo directamente en un robot real o simulado, facilitando pruebas de despliegue end-to-end.
- Base para transferencia a otras tareas de pick-and-place: el ajuste fino desde este checkpoint puede acelerar la especialización en tareas similares con nuevos datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en safetensors (0,9 GB de repo), la inferencia en FP16 requiere aproximadamente 1 GB de pesos, más overhead de activaciones y cámaras.
- GPU recomendadas: no disponibles en la información proporcionada; SmolVLA está diseñado para hardware de consumo según el paper.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no se confirma en la model card.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tigrouboom/g07_smolvla_so101_pickplace_v1` | 450 M | no disponible | Pick-and-place SO-101 | apache-2.0 | Hugging Face (LeRobot) |
| `lerobot/smolvla_base` | no disponible | no disponible | VLA base multi-tarea | no disponible | Hugging Face |
| Políticas ACT / Diffusion Policy en LeRobot | no disponible | no disponible | Manipulación por imitación | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sin evaluación publicada: la model card indica que no hay resultados de éxito en robot real, por lo que se desconoce la tasa de acierto.
- Dataset muy reducido: solo 20 episodios y una única tarea, lo que limita la generalización a otras posiciones, objetos o entornos.
- Especialización estrecha: el modelo está entrenado exclusivamente para "Pick the cube and place it in the box" sobre un SO-101; no es un VLA de propósito general.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir con las claves de observación del entrenamiento (`camera1`, `camera2`, `camera3`), lo que puede provocar fallos si no se replica el montaje.
- Riesgo de sobreajuste al entorno de demostración: cambios de iluminación, fondo o posición del robot pueden degradar el comportamiento.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el usuario asume el riesgo en producción.
- Sin información sobre sesgos, alucinación o multilingüismo, ya que no es un modelo de lenguaje general.
- Fecha de creación futura (2026-12-05) en los metadatos, lo que conviene verificar antes de citar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tigrouboom/g07_smolvla_so101_pickplace_v1
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/tigrouboom/so101_pickplace_v1
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=tigrouboom/so101_pickplace_v1
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference

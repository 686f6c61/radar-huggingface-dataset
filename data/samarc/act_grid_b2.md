# SamarC/act_grid_b2

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación robótica. Este repositorio concreto, `SamarC/act_grid_b2`, es una política entrenada con LeRobot sobre el robot `so_follower` (SO-101) para una tarea específica: recoger un bloque rojo y colocarlo en la posición B2 de una cuadrícula. El modelo consume el estado articular de 6 dimensiones y una imagen de cámara frontal de 480x640 píxeles, y produce un vector de acción de 6 dimensiones.

La política tiene 51.668.614 parámetros (aproximadamente 51,7 millones) y se distribuye en formato safetensors con un tamaño de repositorio de 0,2 GB. Fue entrenada durante 20.000 pasos con un batch size de 8, optimizador AdamW y una tasa de aprendizaje de 1e-5, sobre un dataset de 50 episodios y 18.959 fotogramas a 30 FPS. Es relevante como ejemplo práctico de un pipeline completo de imitación robótica reproducible con LeRobot, aunque su alcance es muy acotado: una única tarea, un único tipo de robot y una única cámara.

No se trata de un modelo de lenguaje ni de un modelo fundacional multimodal de propósito general. Es una política de control motor especializada, y debe evaluarse como tal: su interés reside en la metodología (ACT + LeRobot) y en la reproducibilidad del flujo de entrenamiento, no en capacidades cognitivas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones con chunking |
| Parametros totales | 51.668.614 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre observaciones por fotograma) |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (no procesa lenguaje natural; la tarea se especifica como cadena de texto en la CLI) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT emplea un transformer que procesa conjuntamente las observaciones (estado articular de 6 dimensiones e imagen RGB de 3x480x640) y genera un chunk de acciones futuras de forma autorregresiva sobre un horizonte corto, en lugar de predecir una sola acción por paso. Esta estrategia de chunking mitiga el problema de acumulación de errores típico de las políticas paso a paso y permite un control más suave y estable. El modelo incluye un encoder visual para la cámara frontal y un decoder que emite vectores de acción de 6 dimensiones correspondientes a las articulaciones del SO-101.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `SamarC/so101_grid_b2`, compuesto por 50 episodios de teleoperación (18.959 fotogramas a 30 FPS) para la tarea "Pick up the red block and place it in B2". Se usaron 20.000 pasos, batch size de 8, optimizador AdamW, learning rate de 1e-5 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni ningún proceso de refinamiento posterior; es aprendizaje por imitación supervisado puro sobre demostraciones.

## Capacidades

- Control motor robótico de 6 grados de libertad para el robot `so_follower` (SO-101).
- Percepción visual a partir de una única cámara frontal (3x480x640).
- Predicción de chunks de acciones para manipulación de objetos (pick-and-place).
- Ejecución de una tarea concreta: recoger un bloque rojo y colocarlo en la posición B2.
- Integración con el ecosistema LeRobot mediante `lerobot-rollout` para despliegue en robot real.
- Entrenamiento reproducible con `lerobot-train` y registro opcional en Weights & Biases.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: la política ejecuta la secuencia de recogida y colocación del bloque rojo en la celda B2 sobre un SO-101, adecuada para demostrar flujos de manipulación repetitivos en entornos controlados.
- Prototipado de pipelines de imitación robótica: sirve como referencia reproducible para validar el flujo completo de LeRobot (grabación de datos, entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`) antes de escalar a tareas propias.
- Benchmark interno de políticas ACT: al ser un modelo pequeño (51,7 M de parámetros) y con configuración documentada, permite comparar variantes de hiperparámetros o datasets contra una línea base conocida.
- Docencia y formación en robótica de imitación: su tamaño reducido y su licencia Apache 2.0 lo hacen apto para cursos y talleres donde se enseña entrenamiento de políticas con datos de teleoperación.
- Investigación en chunking de acciones: útil para estudiar empíricamente el efecto del horizonte de chunking y de la frecuencia de control (30 FPS) en la estabilidad de la manipulación.
- Pruebas de integración hardware-software: permite validar la calibración del SO-101, la configuración de cámaras OpenCV y la latencia del bucle de control en un montaje real antes de invertir en tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 51,7 M de parámetros; en la práctica, el cuello de botella es el encoder visual y el preprocesado de imagen, no el tamaño del modelo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia en tiempo real a 30 FPS.
- Cabe en GPUs de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para inferencia a baja frecuencia, aunque no se garantiza el control a 30 FPS.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), integración con el stack de LeRobot en PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponibles; dependen del hardware, de la resolución de cámara (640x480) y de la frecuencia de control del robot (30 FPS en el dataset).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamarC/act_grid_b2 (este) | 51,7 M | Estado 6D + imagen 3x480x640 | Pick red block to B2 (SO-101) | Apache 2.0 | Hugging Face |
| Políticas ACT genéricas de LeRobot | Variable (decenas de millones) | Estado + imágenes | Tareas de manipulación diversas | Apache 2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy | Variable (mayor que ACT típicamente) | Estado + imágenes | Manipulación con modelado generativo | Apache 2.0 (implementaciones) | LeRobot / repos de investigación |
| Políticas VLA (p. ej. RT-2, OpenVLA) | Miles de millones | Imagen + instrucción en lenguaje | Manipulación guiada por lenguaje | Variable | Repos de investigación |

No se dispone de datos de rendimiento comparativo (tasas de éxito) para este modelo concreto, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre 50 episodios de un único operador, hereda los sesgos de las demostraciones (posiciones, iluminación y estilo de manipulación del demostrador).
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero la política puede generar acciones erróneas o inseguras ante objetos, posiciones o condiciones de iluminación no vistas durante el entrenamiento.
- Limitaciones de contexto e idioma: no procesa lenguaje natural; la tarea se pasa como cadena de texto solo para etiquetado y registro, no como instrucción condicionante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; el uso en producción requiere validación propia y cumplimiento de las normas de seguridad robótica aplicables.
- Caveat para producción: no hay resultados de evaluación en robot real publicados; la tasa de éxito es desconocida y debe medirse antes de cualquier despliegue.
- Generalización limitada: entrenada para una única tarea, un único tipo de robot y una única cámara frontal; no se espera transferencia a otras tareas sin reentrenamiento.
- Dependencia del ecosistema: requiere LeRobot 0.6.1 o compatible y la configuración exacta de cámaras y puerto del robot para funcionar correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamarC/act_grid_b2
- Dataset de entrenamiento: https://huggingface.co/datasets/SamarC/so101_grid_b2
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamarC/so101_grid_b2

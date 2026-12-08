# SamShumChun/lerobot_sayhi_pose_c_cuda

## Resumen

`lerobot_sayhi_pose_c_cuda` es una política de imitación entrenada con el método Action Chunking with Transformers (ACT) y empaquetada con la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un controlador visomotor que, a partir de una imagen de cámara frontal y del estado articular del robot, predice directamente comandos de acción de 6 dimensiones. Lo publica el usuario SamShumChun como artefacto de un entrenamiento concreto, no como un modelo general.

El modelo resuelve una tarea única y muy delimitada: el gesto "sayhi" (saludar) sobre un robot de tipo `so_follower`. Se entrenó con 16 episodios teleoperados (6973 fotogramas a 30 FPS) y 40 000 pasos de optimización con AdamW. Su relevancia es la de un ejemplo reproducible de aprendizaje por imitación de extremo a extremo con LeRobot: reproduce un pipeline completo (grabación de datos, entrenamiento ACT, despliegue en robot real) y sirve como referencia para quien quiera entrenar sus propias políticas.

El tamaño del checkpoint es de 51 668 614 parámetros (unos 0,2 GB en safetensors), coherente con una red ACT de tamaño moderado con codificador visual ResNet y un transformer codificador-decodificador para trocear acciones. La licencia Apache 2.0 facilita su reutilización, aunque su valor práctico está atado a la morfología del robot y a la tarea concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): codificador visual + transformer codificador-decodificador con troceado de acciones |
| Parametros totales | 51 668 614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación de un solo paso con historial de acciones troceadas) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la tarea se especifica con la cadena `sayhi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |
| Tipo de robot | `so_follower` |
| Camaras de entrada | `front` (3, 720, 1280) |
| Entrada de estado | `observation.state` (6,) |
| Salida de accion | `action` (6,) |
| Dataset de entrenamiento | SamShumChun/lerobot_sayhi_dataset_a_20261114_124837 (16 episodios, 6973 fotogramas, 30 FPS) |
| Pasos de entrenamiento | 40 000 |
| Batch size | 8 |
| Optimizador | AdamW, LR 1e-4, seed 1000 |
| Version de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice trozos de acción (action chunks) en lugar de un único paso, lo que reduce el error de acumulación típico de las políticas paso a paso. La red combina un codificador visual que procesa la imagen frontal de 720x1280 con un transformer que atiende conjuntamente a las observaciones visuales, el estado articular de 6 dimensiones y las acciones previas del trozo, y emite un bloque de comandos de 6 dimensiones. El entrenamiento es supervisado sobre demostraciones teleoperadas, sin RLHF ni DPO, con pérdida de regresión sobre las acciones y una componente de estilo CVAE habitual en ACT para capturar la variabilidad de las demostraciones.

Los datos de entrenamiento son exclusivamente el dataset indicado: 16 episodios del gesto "sayhi", 6973 fotogramas a 30 FPS, grabados con una cámara frontal sobre un robot `so_follower`. No se documenta aumentación de datos, composición adicional del dataset ni validación con conjuntos externos. La configuración de entrenamiento (40 000 pasos, batch 8, AdamW, LR 1e-4, seed 1000, LeRobot 0.6.2) está publicada en la model card, lo que permite reproducir el experimento con `lerobot-train`.

## Capacidades

- Control visomotor de extremo a extremo: mapea imagen frontal y estado articular a comandos de acción de 6 dimensiones.
- Ejecución de una tarea de imitación concreta: el gesto "sayhi" sobre el robot `so_follower`.
- Predicción de trozos de acción (action chunking), lo que suaviza la ejecución y reduce el error acumulado frente a políticas paso a paso.
- Funcionamiento en tiempo real a 30 FPS, coherente con la frecuencia de grabación del dataset.
- Despliegue mediante la CLI de LeRobot (`lerobot-rollout`) con `--strategy.type=base`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incorpora visión general, audio, thinking mode ni otras capacidades cognitivas más allá de la percepción visual necesaria para la tarea.

## Casos de uso

- Demostración reproducible de aprendizaje por imitación: sirve como ejemplo completo de pipeline LeRobot (grabación, entrenamiento ACT, despliegue) para equipos que quieran replicar el flujo con sus propios robots y tareas.
- Prototipado rápido de gestos sociales en robots de bajo coste: el modelo ejecuta el saludo "sayhi" sobre un `so_follower`, útil para validar la cadena hardware-software antes de escalar a tareas más complejas.
- Base para fine-tuning con nuevos datasets: al ser Apache 2.0 y estar en formato LeRobot, se puede reentrenar con `lerobot-train` sobre datos propios y comparar curvas de aprendizaje frente a este checkpoint de referencia.
- Benchmark interno de infraestructura de inferencia robótica: con 51,7 M de parámetros y entrada de una sola cámara, permite medir latencia y throughput de `lerobot-rollout` en distintas GPUs antes de desplegar políticas mayores.
- Docencia y formación en robótica de imitación: el modelo y su dataset asociado permiten explicar de forma tangible el troceado de acciones, la teleoperación y la evaluación en robot real.
- Validación de calibración y cableado del robot: ejecutar la política en bucle ayuda a comprobar que la cámara frontal, el puerto y el estado articular están correctamente configurados antes de entrenar tareas nuevas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros el checkpoint ocupa unos 0,2 GB en safetensors, por lo que la huella en memoria es reducida, pero no se documenta el consumo real de `lerobot-rollout`.
- GPU recomendadas: no disponible. El comando de entrenamiento de referencia usa `--policy.device=cuda`, lo que implica una GPU NVIDIA, pero no se especifica modelo mínimo.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; por el tamaño del checkpoint es plausible en GPUs de consumo, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: CLI `lerobot-rollout` con `--strategy.type=base` y `--policy.path=SamShumChun/lerobot_sayhi_pose_c_cuda`; el entrenamiento se realiza con `lerobot-train --policy.type=act`.
- Latencia y throughput: no disponible. La captura y ejecución están pensadas para 30 FPS, pero no se publican medidas de latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lerobot_sayhi_pose_c_cuda (este) | 51,7 M | Imitación "sayhi" en `so_follower` | Imagen 3x720x1280 + estado (6,) | Apache 2.0 | Hugging Face |
| Otras políticas ACT en LeRobot Hub | no disponible | Tareas de imitación diversas | Depende de cada política | Depende de cada política | Hugging Face |
| Políticas Diffusion Policy en LeRobot | no disponible | Imitación visomotora | Depende de cada política | Depende de cada política | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Tarea única: la política solo está entrenada para el gesto "sayhi"; no generaliza a otras tareas ni a otras morfologías de robot.
- Dataset muy pequeño: 16 episodios y 6973 fotogramas, lo que limita la robustez ante cambios de iluminación, posiciones de objetos, distracciones o variaciones del entorno.
- Sin evaluación publicada: no hay tasa de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- Dependencia de la cámara frontal y del estado articular exactos: los nombres y formas de las observaciones (`observation.images.front`, `observation.state` de 6 dimensiones) deben coincidir con los del robot de despliegue.
- Riesgo de sobreajuste a la configuración de hardware y calibración usadas durante la grabación.
- No procesa lenguaje natural ni instrucciones abiertas; la tarea se fija con la cadena `sayhi` en la CLI.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna sobre el comportamiento del modelo en entornos distintos al de entrenamiento.
- No hay información sobre sesgos, alucinaciones ni comportamiento en dominios fuera de distribución más allá de lo indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamShumChun/lerobot_sayhi_pose_c_cuda
- Dataset de entrenamiento: https://huggingface.co/datasets/SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

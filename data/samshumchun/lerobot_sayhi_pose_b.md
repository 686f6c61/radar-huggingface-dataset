# SamShumChun/lerobot_sayhi_pose_b

## Resumen

`lerobot_sayhi_pose_b` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un enfoque de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario SamShumChun en Hugging Face y se ha entrenado y exportado con la librería LeRobot de Hugging Face. Su propósito es controlar un robot seguidor del tipo `so_follower` (el brazo SO-100/SO-101 de bajo coste) para ejecutar la tarea concreta de saludar, etiquetada como "SaiHi" en el dataset de entrenamiento.

El modelo no es un modelo de lenguaje: es una política visomotora que consume el estado articular del robot (vector de 6 dimensiones) y una imagen de cámara frontal a 720x1280 píxeles, y produce un vector de acción de 6 dimensiones. Con 51.668.614 parámetros, es un transformer compacto pensado para ejecutarse en el propio ordenador que controla el robot, sin necesidad de infraestructura de servidor.

Su relevancia es acotada pero práctica: demuestra el flujo completo de LeRobot para grabar un dataset de teleoperación (30 episodios, 13.017 fotogramas a 30 FPS), entrenar una política ACT durante 60.000 pasos y desplegarla en hardware real. Es un ejemplo reproducible de aprendizaje por imitación de extremo a extremo en robótica de bajo coste, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; consume observaciones por paso) |
| Tipos de cuantizacion | no disponible; pesos en safetensors de precisión completa |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la tarea se especifica con la cadena "SaiHi") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0.4 GB) |

Especificaciones adicionales relevantes:

| Parametro | Valor |
|---|---|
| Tipo de robot | `so_follower` |
| Camaras | `front` (una camara frontal) |
| Entrada `observation.state` | STATE, forma `(6,)` |
| Entrada `observation.images.front` | VISUAL, forma `(3, 720, 1280)` |
| Salida `action` | ACTION, forma `(6,)` |
| Dataset de entrenamiento | `SamShumChun/lerobot_sayhi_dataset_a_20261114_124837` |
| Episodios del dataset | 30 |
| Fotogramas del dataset | 13.017 a 30 FPS |
| Tarea | "SaiHi" |
| Pasos de entrenamiento | 60.000 |
| Tamano de batch | 8 |
| Optimizador | AdamW |
| Learning rate | 0.0001 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento

ACT combina un backbone visual (encoder de imágenes) con un transformer que, a partir de la observación actual y de un estado latente, decodifica un chunk de acciones futuras en lugar de una sola acción. Esta predicción por bloques reduce el error de compounding y suaviza el control, algo crítico en brazos de bajo coste con servos de precisión limitada. El modelo consume el estado articular de 6 dimensiones y la imagen de la cámara frontal, y emite acciones de 6 dimensiones correspondientes a las articulaciones del `so_follower`.

El entrenamiento se realizó por imitación supervisada sobre 30 episodios teleoperados (13.017 fotogramas a 30 FPS) de la tarea "SaiHi", durante 60.000 pasos con batch de 8, AdamW y learning rate 1e-4, usando LeRobot 0.6.2. La model card no documenta el número de tokens de entrenamiento (no aplica en el sentido de LLM), la composición del dataset más allá de la tarea, ni si hubo aumento de datos, RLHF o DPO; estos datos figuran como no disponibles.

## Capacidades

- Control visomotor de un brazo `so_follower` de 6 grados de libertad a partir de imagen frontal y estado articular.
- Predicción de chunks de acción, lo que permite movimientos más suaves y estables que la predicción paso a paso.
- Ejecución de una tarea concreta de saludo ("SaiHi") aprendida por imitación.
- Funcionamiento en tiempo real a 30 FPS sobre el equipo que controla el robot.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, razonamiento multi-paso, ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Demostración reproducible de aprendizaje por imitación: sirve como plantilla para grabar un dataset propio con LeRobot, entrenar una política ACT y desplegarla, replicando el flujo completo con hardware de bajo coste.
- Robot de recepción o demostración: el gesto de saludo puede integrarse en un robot de mostrador o stand para interactuar con visitantes de forma llamativa y comprensible.
- Prueba de concepto en educación y robótica: útil en cursos y talleres para ilustrar teleoperación, formato LeRobotDataset y entrenamiento de políticas visomotoras.
- Base para fine-tuning de tareas similares: al ser una política ACT pequeña, puede reentrenarse con nuevos datasets para gestos o tareas de manipulación sencillas.
- Validación de hardware SO-100/SO-101: sirve para comprobar calibración de cámaras, puertos y cinemática del brazo antes de abordar tareas más complejas.
- Investigación en control por chunks: permite comparar la estabilidad de la predicción por bloques frente a políticas paso a paso en un entorno controlado y de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tabla de éxito vacía). No se dispone de tasas de éxito, latencia medida ni throughput documentados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 51,7 M de parámetros y pesos en safetensors, el modelo ocupa del orden de cientos de MB en memoria, pero el consumo real depende del encoder visual y del tamaño de imagen (720x1280).
- GPU recomendadas: no documentadas. Por tamaño, una GPU consumer moderna (RTX 3060 o superior) es suficiente para inferencia; el entrenamiento con batch 8 y 60.000 pasos es viable en GPU consumer de gama media-alta.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con varios GB de VRAM; no se especifica el mínimo exacto.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), y entrenamiento con `lerobot-train`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; el dataset y la inferencia operan a 30 FPS, pero no se publica latencia medida por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lerobot_sayhi_pose_b` (este) | 51,7 M | no aplica | Saludo "SaiHi" con `so_follower` | apache-2.0 | Hugging Face, 58 descargas |
| Políticas ACT de LeRobot (generales) | variable | no aplica | Múltiples tareas de manipulación | apache-2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy | variable | no aplica | Manipulación visomotora | variable | Hugging Face / LeRobot |
| Políticas VQ-BeT / TDMPC | variable | no aplica | Manipulación y control | variable | Hugging Face / LeRobot |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada; no se han publicado métricas de éxito ni de rendimiento que permitan un contraste numérico.

## Limitaciones y advertencias

- Modelo específico de una única tarea ("SaiHi") y de un único tipo de robot (`so_follower`); no generaliza a otras tareas ni a otros brazos sin reentrenamiento.
- Entrenado con solo 30 episodios y 13.017 fotogramas, un volumen reducido que limita la robustez ante cambios de iluminación, posición de objetos o distracciones.
- Sin resultados de evaluación en robot real: no hay evidencia publicada de tasa de éxito, por lo que su fiabilidad en producción es desconocida.
- Depende de la cámara frontal a 720x1280 y del estado articular de 6 dimensiones; cambios en la configuración de cámaras o en la calibración degradan el comportamiento.
- Riesgo de sobreajuste al entorno exacto de grabación (mesa, fondo, iluminación) y de fallos ante condiciones no vistas.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni multilingüismo; no debe evaluarse con criterios de LLM.
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Sesgos y alucinaciones en el sentido de LLM no aplican; el riesgo equivalente es la ejecución de acciones incorrectas o inseguras en el robot, por lo que se recomienda supervisión y límites físicos de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamShumChun/lerobot_sayhi_pose_b
- Dataset de entrenamiento: https://huggingface.co/datasets/SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference

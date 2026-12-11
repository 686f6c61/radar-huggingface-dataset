# WY1007/smolvla_so101_cubes_v2

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face que traduce observaciones visuales y de estado en comandos motores para robots. Esta ficha concreta, `WY1007/smolvla_so101_cubes_v2`, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un conjunto de datos propio de manipulación de cubos con un brazo robótico SO-101. El modelo consume tres cámaras (256x256) y un vector de estado de 6 dimensiones, y produce una acción de 6 dimensiones a 30 FPS.

El interés de este checkpoint es práctico: demuestra el flujo completo de LeRobot para entrenar políticas de imitación sobre hardware asequible (brazo SO-101) y tareas acotadas (recoger y colocar cubos de colores). No es un modelo de propósito general, sino una política especializada entrenada con 170 episodios y 70.153 fotogramas.

Con 450 millones de parámetros y licencia Apache 2.0, es relevante para quienes quieren replicar o extender la metodología SmolVLA en robótica de bajo coste sin depender de infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA), transformer con fusión de observaciones visuales y estado |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política por paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (modelo robótico, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | so_follower (SO-101) |
| Cámaras de entrada | top, wrist (3 canales visuales de 256x256) |
| Dimensión de estado | (6,) |
| Dimensión de acción | (6,) |
| Tamaño del repo | 0.9 GB |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina un codificador visual, un codificador de estado y un decodificador de acciones para producir comandos motores directamente a partir de observaciones. El modelo base `lerobot/smolvla_base` fue preentrenado por Hugging Face y descrito en el paper arXiv:2506.01844; esta versión se ajusta mediante imitación supervisada sobre el dataset `WY1007/so101_cube_red_green_blue_v1`.

El ajuste fino se realizó con LeRobot 0.7.1 durante 30.000 pasos, batch size 32, optimizador AdamW, learning rate 0.0001 y semilla 1000. El dataset contiene 170 episodios y 70.153 fotogramas a 30 FPS, con cuatro variantes de tarea (recoger y colocar cubo rojo, verde y azul; la cuarta entrada de la model card repite el cubo azul). No se documentan detalles sobre RLHF, DPO ni composición adicional del dataset más allá de estas tareas.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un brazo SO-101 a partir de tres cámaras y estado articular.
- Ejecución de tareas de pick-and-place sobre cubos de colores (rojo, verde, azul).
- Política de imitación entrenada por comportamiento clonado, sin necesidad de recompensas explícitas.
- Inferencia en tiempo real a 30 FPS según la frecuencia del dataset de entrenamiento.
- Despliegue en hardware de consumo gracias a su tamaño reducido (450 M parámetros).
- Integración con el ecosistema LeRobot para rollout, entrenamiento y evaluación.
- No soporta tool calling, agentes multi-paso ni razonamiento textual: es una política motora, no un LLM.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la secuencia de recoger y colocar cubos de colores sobre una mesa con el brazo SO-101, usando las cámaras top y wrist para localizar el objeto.
- Prototipado rápido de políticas de imitación: sirve como punto de partida para fine-tuning con nuevos objetos o posiciones, ya que el flujo LeRobot permite entrenar desde `lerobot/smolvla_base` con un dataset propio.
- Docencia e investigación en robótica de bajo coste: el tamaño de 450 M parámetros y el hardware SO-101 permiten montar un banco de pruebas asequible para estudiar VLA y comportamiento clonado.
- Benchmarking de algoritmos de imitación: al ser un checkpoint reproducible (semilla 1000, hiperparámetros documentados), se puede usar como línea base en experimentos comparativos.
- Evaluación de robustez visual: las tres cámaras y las variaciones de color permiten estudiar cómo afectan iluminación, oclusión y posición de los cubos al éxito de la política.
- Integración en pipelines de investigación con LeRobot: el comando `lerobot-rollout` permite desplegar la política en el robot y recoger datos de evaluación de forma estandarizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M parámetros en safetensors, la inferencia cabe holgadamente en GPUs de consumo (estimación orientativa: menos de 2 GB en fp32 y alrededor de 1 GB en fp16, sin contar overhead del framework).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; una RTX 3060 o superior es suficiente para inferencia. Para entrenamiento, se recomienda una GPU con al menos 8-12 GB de VRAM por el batch size 32.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte para `--policy.device=cuda`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el dataset y la inferencia están pensados para 30 FPS.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WY1007/smolvla_so101_cubes_v2 | 450 M | VLA (SO-101, cubos) | no disponible | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | VLA base | no disponible | no disponible | Hugging Face |
| Políticas ACT de LeRobot | no disponible | Imitación (ACT) | no disponible | no disponible | Hugging Face / LeRobot |
| Políticas Diffusion Policy | no disponible | Imitación (difusión) | no disponible | no disponible | Repositorios académicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada únicamente para recoger y colocar cubos de colores con un SO-101; no generaliza a otras tareas, objetos o robots sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni resultados de robustez, por lo que se desconoce su fiabilidad en condiciones reales.
- Dependencia de calibración: el rendimiento depende de la calibración del robot, la posición de las cámaras y la coincidencia de los nombres de cámara con las claves de observación del entrenamiento.
- Sensibilidad a condiciones visuales: cambios de iluminación, fondo u oclusión pueden degradar la política, ya que el dataset es limitado (170 episodios).
- Sin capacidades lingüísticas ni de razonamiento: no debe usarse como LLM ni para tareas de texto.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del modelo base `lerobot/smolvla_base`.
- Riesgo de sobreajuste al entorno de entrenamiento: al ser un fine-tuning sobre un dataset pequeño y concreto, la política puede fallar fuera de la distribución de posiciones y colores vistos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WY1007/smolvla_so101_cubes_v2
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/WY1007/so101_cube_red_green_blue_v1
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=WY1007/so101_cube_red_green_blue_v1
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

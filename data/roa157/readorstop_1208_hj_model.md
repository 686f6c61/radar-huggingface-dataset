# ROA157/readorstop_1208_hj_model

## Resumen

El modelo `readorstop_1208_hj_model` es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), un método presentado en el artículo arXiv:2304.13705 que predice secuencias cortas de acciones en lugar de pasos individuales. Lo desarrolla el usuario ROA157 y se distribuye a través de Hugging Face con la librería LeRobot, el framework de Hugging Face para aprendizaje automático en robótica real. El modelo está entrenado para controlar un robot de tipo `omx_follower` equipado con tres cámaras (muñeca, lateral y superior).

La política consume un vector de estado de 6 dimensiones y tres imágenes RGB de 480x640 píxeles, y produce un vector de acción de 6 dimensiones. Con 51.668.614 parámetros y un repositorio de 0,6 GB, es un modelo compacto orientado a control robótico de manipulación, no a generación de lenguaje. Su relevancia es práctica: permite reproducir una tarea de manipulación concreta aprendida de 45 episodios de teleoperación, con 92.871 fotogramas grabados a 30 FPS.

El modelo se entrenó con 50.000 pasos, batch de 8, optimizador AdamW y tasa de aprendizaje 1e-5, usando LeRobot 0.5.2. Es un ejemplo típico de política ACT lista para desplegar mediante el comando `lerobot-rollout` sobre hardware compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la política) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | omx_follower |
| Camaras de entrada | wrist_cam, side_cam, top_cam (RGB 3x480x640) |
| Entrada de estado | observation.state (6,) |
| Salida de accion | action (6,) |
| Dataset de entrenamiento | ROA157/readorstop_v2_hj (45 episodios, 92.871 fotogramas, 30 FPS) |
| Pasos de entrenamiento | 50.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-5 |
| Version de LeRobot | 0.5.2 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un mecanismo de chunking de acciones: en lugar de predecir una sola acción por paso, el modelo emite un bloque de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura incorpora un encoder visual que procesa las tres cámaras (muñeca, lateral y superior) y un decodificador que fusiona las representaciones visuales con el estado propioceptivo de 6 dimensiones para generar la acción de 6 dimensiones.

El entrenamiento se realizó sobre el dataset `ROA157/readorstop_v2_hj`, compuesto por 45 episodios de teleoperación con 92.871 fotogramas a 30 FPS, lo que equivale a aproximadamente 51 minutos de datos. Se ejecutaron 50.000 pasos con batch de 8 y AdamW a 1e-5, con semilla 1000. No se documenta el uso de RLHF, DPO ni técnicas de refinamiento posteriores; es aprendizaje supervisado puro por imitación. La model card no especifica innovaciones adicionales como decodificación especulativa o atención lineal, más allá del propio mecanismo de chunking de ACT.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un robot `omx_follower`.
- Percepción visual multi-cámara: procesa simultáneamente tres flujos RGB de 480x640 (muñeca, lateral y superior).
- Aprendizaje por imitación: reproduce comportamientos aprendidos de teleoperación sin necesidad de recompensas explícitas.
- Predicción de chunks de acciones: emite secuencias cortas de acciones en lugar de pasos individuales, lo que mejora la suavidad y la robustez.
- Fusión estado-visión: combina el estado propioceptivo de 6 dimensiones con las representaciones visuales.
- Ejecución en tiempo real: diseñado para inferencia a 30 FPS sobre hardware compatible con LeRobot.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento lingüístico ni capacidades multilingües.

## Casos de uso

- Manipulación pick-and-place en laboratorio: la política puede ejecutar una tarea de recogida y colocación aprendida de 45 episodios, adecuada para prototipos de investigación con robot `omx_follower` y tres cámaras.
- Automatización de tareas repetitivas de ensamblaje: al predecir chunks de acciones, el modelo mantiene trayectorias suaves y estables en operaciones de inserción o ajuste fino.
- Investigación en aprendizaje por imitación: sirve como línea base reproducible para comparar variantes de ACT, cambios en el dataset o configuraciones de entrenamiento con LeRobot.
- Despliegue en entornos controlados de laboratorio: con `lerobot-rollout` se puede ejecutar la política durante un tiempo acotado (`--duration`) para validar el comportamiento antes de integrarla en un pipeline mayor.
- Recolección de datos aumentada: la política puede operar de forma autónoma para generar episodios adicionales que luego se revisan y se incorporan al dataset de entrenamiento.
- Prototipado rápido de habilidades: dado el tamaño compacto (51,6 M de parámetros) y el formato safetensors, se puede cargar y probar en una estación de trabajo con GPU consumer para iterar sobre nuevas tareas.
- Demostraciones educativas: útil para enseñar el flujo completo de LeRobot (grabación, entrenamiento, rollout) en cursos de robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,6 M de parámetros en safetensors; en fp32 ocupa aproximadamente 0,2 GB de pesos, por lo que la VRAM total dependerá sobre todo del procesamiento de las tres imágenes de 480x640 y del runtime de LeRobot. En la práctica, una GPU con 4-8 GB de VRAM es suficiente.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o profesional (A100, H100) puede ejecutar la política; el cuello de botella suele ser la captura de cámara y la latencia del robot, no el modelo.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con al menos 4 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para reentrenamiento); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: el modelo está pensado para operar a 30 FPS, la misma tasa del dataset de entrenamiento; no se publican medidas de latencia por paso ni throughput específicos.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / observacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| readorstop_1208_hj_model (ACT) | 51,6 M | Política ACT para omx_follower | 3 cámaras 480x640 + estado (6,) | apache-2.0 | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | variable (típicamente 40-80 M) | Política ACT | Depende del dataset | apache-2.0 | Hugging Face |
| Políticas Diffusion Policy | variable | Política de difusión | Depende del dataset | variable | Hugging Face |
| Políticas VLA (p. ej. OpenVLA) | miles de millones | Vision-Language-Action | Contexto lingüístico + visión | variable | Hugging Face |

La comparación directa con alternativas concretas no está disponible en la información proporcionada; los modelos citados son referencias de categoría, no comparaciones con datos de rendimiento.

## Limitaciones y advertencias

- Sin resultados de evaluación publicados: no hay tasas de éxito en robot real, por lo que se desconoce su robustez fuera del dataset de entrenamiento.
- Especialización estrecha: la política está entrenada para una tarea y un robot concretos (`omx_follower`) con una configuración de cámaras específica; no generaliza a otros robots, tareas o disposiciones de cámara sin reentrenamiento.
- Dataset pequeño: 45 episodios y 92.871 fotogramas implican un riesgo alto de sobreajuste y baja variabilidad ante cambios de iluminación, posiciones de objetos o distractores.
- Tarea vacía: el campo `Task(s)` del dataset está vacío, lo que limita la trazabilidad de la habilidad aprendida y complica la reproducibilidad.
- Sin capacidades lingüísticas: no procesa instrucciones en lenguaje natural ni soporta tool calling; no debe evaluarse como un modelo de lenguaje.
- Riesgo de alucinación en el sentido robótico: puede generar trayectorias plausibles pero incorrectas ante estados fuera de distribución, con posibles colisiones o daños al robot o al entorno.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías; el despliegue en producción requiere validación propia y medidas de seguridad física.
- Sin cuantizaciones publicadas: no hay variantes GGUF u otras que faciliten despliegue en CPU o dispositivos de bajos recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ROA157/readorstop_1208_hj_model
- Dataset de entrenamiento: https://huggingface.co/datasets/ROA157/readorstop_v2_hj
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ROA157/readorstop_v2_hj
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference

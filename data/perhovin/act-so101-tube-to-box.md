# Perhovin/act-so101-tube-to-box

## Resumen

El modelo `Perhovin/act-so101-tube-to-box` es una política de imitación basada en la arquitectura ACT (Action Chunking with Transformers) entrenada con la librería LeRobot de Hugging Face para controlar un brazo robótico SO-101. Su tarea es específica: recoger un tubo de la mesa y colocarlo dentro de una caja. El autor, Perhovin, lo publica como un ejemplo reproducible de entrenamiento de robótica de bajo coste con datos propios.

El modelo recibe como entrada dos cámaras de 640x480 píxeles (`front` sobre la mesa y `gripper` en la pinza) junto con las 6 posiciones articulares del brazo, y predice como salida los siguientes 100 pasos de posiciones articulares. Se entrenó durante 10.000 pasos con tamaño de lote 8 sobre 30 episodios, en aproximadamente 55 minutos con una GPU RTX 4060 Laptop, obteniendo una pérdida final de entrenamiento de 0,171.

Su relevancia radica en que demuestra que es posible entrenar una política robótica funcional con menos de una hora de cómputo en hardware de consumo y una cantidad muy reducida de datos, lo que lo convierte en una referencia práctica para quienes se inician en el aprendizaje por imitación con SO-101 y LeRobot. El repositorio ocupa 0,2 GB y los pesos suman 51.668.614 parámetros en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación extremo a extremo |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de control robótico; horizonte de predicción de 100 pasos de acciones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | LeRobot 0.7.1 |
| Pipeline | robotics |
| Entradas | 2 cámaras 640x480 (`front`, `gripper`) + 6 posiciones articulares |
| Salidas | 100 posiciones articulares siguientes |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una arquitectura de tipo transformer diseñada para aprendizaje por imitación en robótica. El modelo procesa las observaciones visuales de las dos cámaras y el estado articular del brazo, y en lugar de predecir una única acción, predice un bloque o «chunk» de 100 acciones futuras. Esta predicción en bloque reduce el error acumulado y permite un control más suave del brazo SO-101.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el conjunto de datos `Perhovin/so101-tube-to-box`, que contiene 30 episodios de demostraciones de la tarea. Se ejecutaron 10.000 pasos de entrenamiento con tamaño de lote 8, lo que requirió aproximadamente 55 minutos en una RTX 4060 de portátil. La pérdida final de entrenamiento fue de 0,171. No se menciona en la model card el uso de RLHF, DPO ni técnicas de refuerzo adicionales; el procedimiento es exclusivamente supervisado a partir de demostraciones.

## Capacidades

- Control robótico de manipulación: mueve el brazo SO-101 para coger un tubo y depositarlo en una caja.
- Política de imitación extremo a extremo: mapea observaciones visuales y estados articulares directamente a acciones.
- Predicción de bloques de 100 acciones articulares consecutivas (action chunking).
- Integración con el ecosistema LeRobot y su formato de políticas.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general ni tool calling; está especializado exclusivamente en la tarea de manipulación entrenada.

## Casos de uso

- Automatización de una tarea de pick-and-place en laboratorio: el modelo puede controlar el brazo SO-101 para coger un tubo y colocarlo en una caja en un entorno de mesa fijo, usando las dos cámaras como referencia visual.
- Investigación en aprendizaje por imitación: sirve como caso de referencia reproducible para estudiar cómo afecta el número de episodios y pasos de entrenamiento al éxito en tareas de manipulación.
- Validación de la cadena de herramientas LeRobot: permite probar de extremo a extremo la grabación de datos, el entrenamiento de políticas y la inferencia sobre un brazo SO-101 real.
- Educación y demostraciones: por su reducido coste de entrenamiento (55 minutos en RTX 4060 Laptop) y su licencia Apache 2.0, es útil en talleres o cursos sobre robótica open source.
- Base para ajuste fino en tareas relacionadas: los pesos ACT entrenados pueden servir de punto de partida para reentrenar o adaptar la política a tubos, cajas o configuraciones de cámara ligeramente distintas.
- Evaluación de robustez en condiciones variables: los resultados del autor (4 de 4 en posición habitual y 7 de 11 con tubo y caja movidos) permiten estudiar la sensibilidad del modelo a cambios de posición.

## Benchmarks y rendimiento

Los únicos resultados publicados son las pruebas de éxito del autor sobre el brazo real, no benchmarks estándar de NLP o visión.

| Prueba | Éxito |
|---|---|
| Posición habitual del tubo | 4 de 4 |
| Tubo y caja movidos entre intentos | 7 de 11 |

Casos de fallo documentados por el autor: tubo inclinado, tapón en el lado opuesto, tubo pegado a la pared de la caja y un fallo ocasional en la dirección habitual.

## Requisitos de hardware

- Inferencia sobre el brazo SO-101 con LeRobot 0.7.1; el autor no especifica requisitos mínimos de VRAM para inferencia.
- Entrenamiento: aproximadamente 55 minutos sobre 30 episodios y 10.000 pasos con tamaño de lote 8 en una RTX 4060 Laptop GPU, lo que indica que el modelo es entrenable en GPU de consumo.
- No se han publicado datos de latencia ni de throughput de inferencia.
- Despliegue: se usa a través de LeRobot 0.7.1; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no procede para este tipo de política robótica).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Perhovin/act-so101-tube-to-box | 51.668.614 | No aplica (horizonte de 100 acciones) | 4/4 y 7/11 en pruebas reales | Apache 2.0 | Hugging Face, LeRobot |
| Otras políticas ACT para SO-101 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables directos de la misma categoría y tarea. El propio autor no cita comparaciones con otros modelos.

## Limitaciones y advertencias

- Sobreajuste al entorno: el modelo aprendió una sola mesa, un solo tubo, una sola caja y una configuración de cámara concreta. En otro montaje probablemente necesitará reentrenamiento.
- Fallos documentados con tubo inclinado, con tapón en el lado opuesto, con el tubo pegado a la pared de la caja y, ocasionalmente, en la dirección habitual.
- Riesgo de seguridad física: el autor advierte explícitamente de mantener las manos alejadas del brazo mientras está en funcionamiento.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo está entrenado para una tarea muy concreta y no debe interpretarse como una política general.
- No se proporcionan datos sobre sesgos, comportamiento multilingüe ni de cuantización.
- Solo se dispone de 30 episodios de entrenamiento, lo que limita la generalización y la robustez frente a variaciones del entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Perhovin/act-so101-tube-to-box
- Dataset de entrenamiento: https://huggingface.co/datasets/Perhovin/so101-tube-to-box
- Código y vídeo demostrativo: https://github.com/Perhovin/so101-tube-to-box
- Vídeo de la tarea: https://huggingface.co/Perhovin/act-so101-tube-to-box/resolve/main/demo.mp4
- LeRobot (Hugging Face): no disponible (no se incluye enlace en la información proporcionada)

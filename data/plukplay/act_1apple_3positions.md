# plukplay/act_1apple_3positions

## Resumen

`act_1apple_3positions` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada en Hugging Face por el usuario plukplay mediante la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un modelo de control visuomotor que, a partir de una imagen de cámara y del estado articular del robot, predice secuencias cortas de acciones (chunks) para ejecutar una tarea de manipulación. El modelo está asociado al robot `mecharm270` y a una única cámara (`standing_cam`).

El modelo tiene 51.670.663 parámetros y un tamaño de repositorio de 6,2 GB, lo que incluye los pesos en safetensors y los checkpoints de entrenamiento. Se entrenó sobre el dataset `plukplay/set_1apple_3positions`, compuesto por 62 episodios y 52.622 fotogramas a 30 FPS, para las tareas etiquetadas como "set1white2" y "set3". Su relevancia es acotada: es una política específica de un robot y un entorno concretos, útil como referencia de flujo de trabajo LeRobot y como ejemplo reproducible de entrenamiento ACT, no como modelo generalista.

La licencia no está declarada en la model card, el autor no ha publicado resultados de evaluación y no hay descargas ni likes en el momento de redactar esta ficha. Todo ello limita su uso en producción sin una validación previa por parte del integrador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 51.670.663 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de un frame más estado) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks de acciones en lugar de pasos individuales, lo que reduce el error de compounding y mejora la estabilidad en tareas de manipulación. La política consume `observation.state` con forma `(7,)` (estado articular del mecharm270) e `observation.images.standing_cam` con forma `(3, 480, 640)`, y produce `action` con forma `(7,)`. La arquitectura combina un backbone visual con un transformer que modela la secuencia de acciones; el paper de referencia es arXiv:2304.13705.

El entrenamiento se realizó con LeRobot 0.7.1 durante 10.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000, sobre 62 episodios y 52.622 fotogramas a 30 FPS del dataset `plukplay/set_1apple_3positions`. No se documenta composición del dataset más allá de las etiquetas de tarea, ni uso de RLHF/DPO (no aplica en imitación supervisada), ni aumentos de datos o innovaciones adicionales.

## Capacidades

- Control visuomotor de manipulación: genera comandos de 7 dimensiones a partir de una imagen y del estado articular.
- Predicción de chunks de acciones, lo que permite ejecutar movimientos coherentes durante varios pasos.
- Ejecución de las tareas "set1white2" y "set3" en el entorno de entrenamiento.
- Integración con el ecosistema LeRobot: `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso simbólico ni agentes basados en texto.
- No tiene capacidades multilingües ni de visión general: la cámara es un canal de observación, no un módulo de comprensión visual abierta.
- No dispone de modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Replicación de experimentos ACT: sirve como referencia reproducible para validar el pipeline de LeRobot con un robot mecharm270 y una cámara de 640x480 a 30 FPS.
- Manipulación de un objeto tipo manzana en tres posiciones: la política está entrenada para las tareas "set1white2" y "set3", por lo que puede usarse en demostraciones de pick-and-place en ese entorno acotado.
- Base para fine-tuning: partiendo de estos pesos se puede reentrenar con `lerobot-train` sobre un dataset propio del mismo robot y cámara para adaptar la política a nuevas posiciones u objetos.
- Docencia y formación en imitación robótica: el modelo y su dataset permiten mostrar el ciclo completo de teleoperación, grabación, entrenamiento y despliegue.
- Benchmark interno de infraestructura: con 51,7 M de parámetros y una sola cámara, es un caso ligero para medir latencia de inferencia en GPUs de consumo y validar pipelines de despliegue.
- Pruebas de integración con `lerobot-rollout`: útil para verificar la configuración de puertos, cámaras y claves de observación antes de escalar a políticas más complejas.
- Prototipado de control en laboratorio: como política de bajo coste computacional para validar hardware del mecharm270 antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: con 51,7 M de parámetros, los pesos en fp32 ocupan aproximadamente 207 MB; en fp16, unos 103 MB. El repositorio de 6,2 GB incluye checkpoints y artefactos de entrenamiento, no solo los pesos finales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente para inferencia; una RTX 3060, RTX 4060 o superior es más que suficiente. Para reentrenamiento conviene una RTX 3090/4090 o una A100/H100 si se amplía el dataset.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` es el flujo documentado; también se puede cargar la política con la API de LeRobot en Python. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Dependen del robot, de la cámara y del hardware; la política opera a 30 FPS según la tasa del dataset.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / observación | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| plukplay/act_1apple_3positions | 51,7 M | 1 imagen 480x640 + estado (7,) | Manipulación mecharm270 | no disponible | Hugging Face, 0 descargas |
| Políticas ACT de LeRobot (genéricas) | ~50 M típicamente | Configurable según robot | Manipulación diversa | según repositorio | Hugging Face, ecosistema LeRobot |
| Diffusion Policy (referencia) | variable | Configurable | Manipulación por difusión | según implementación | Repositorios de investigación |

No se dispone de datos de rendimiento comparables publicados para este modelo concreto, por lo que la comparación se limita a parámetros, modalidad de observación y licencia.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir uso comercial; hay que contactar con el autor o tratar el modelo como no licenciado.
- Sin resultados de evaluación: no hay tasas de éxito publicadas, por lo que no se puede afirmar su fiabilidad en el robot real.
- Especificidad extrema: entrenado para un robot `mecharm270`, una cámara `standing_cam` y dos tareas concretas; no generaliza a otros robots, cámaras, iluminaciones u objetos sin reentrenamiento.
- Dataset pequeño: 62 episodios y 52.622 fotogramas son insuficientes para cubrir variabilidad de posiciones, iluminación o distracciones; se espera sobreajuste al entorno de grabación.
- Riesgo de fallo silencioso: al no haber evaluación, la política puede ejecutar acciones incorrectas sin señal de error; se recomienda supervisión humana y parada de emergencia.
- Sin soporte de lenguaje ni tool calling: no es adecuado para tareas de razonamiento, diálogo o agentes basados en texto.
- Repositorio pesado: 6,2 GB para 51,7 M de parámetros indica checkpoints intermedios; conviene descargar solo los archivos necesarios.
- Fecha de creación futura en los metadatos (2026-12-04): conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plukplay/act_1apple_3positions
- Dataset de entrenamiento: https://huggingface.co/datasets/plukplay/set_1apple_3positions
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=plukplay/set_1apple_3positions
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet

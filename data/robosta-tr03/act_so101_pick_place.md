# robosta-tr03/act_so101_pick_place

## Resumen

`act_so101_pick_place` es una política de aprendizaje por imitación entrenada con el método Action Chunking with Transformers (ACT) y publicada en el Hub mediante la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es una política robótica visuomotora que, a partir del estado articular del robot y de dos cámaras (frontal y de muñeca), predice comandos de acción de 6 dimensiones para un brazo SO-101 (`so_follower`). El autor del repositorio es el usuario `robosta-tr03` y la licencia declarada es Apache 2.0.

El modelo resuelve una tarea concreta de manipulación: "Pick up the vial and place it in the rack" (coger un vial y colocarlo en una gradilla). Se entrenó con un conjunto de solo 10 episodios teleoperados (6929 fotogramas a 30 FPS) y 51,7 millones de parámetros, lo que lo sitúa en la categoría de políticas ligeras de imitación para robótica de sobremesa. Su relevancia es práctica: demuestra el flujo completo de LeRobot (grabación de datos, entrenamiento y despliegue) sobre hardware asequible tipo SO-101.

La ficha se centra en el uso del modelo como política de control, no como generador de texto. Al ser un modelo de robótica, muchas de las filas habituales (idiomas, cuantización, contexto) no aplican y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación fija por paso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice fragmentos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad del control. La política consume `observation.state` de forma `(6,)` y dos imágenes de `(3, 480, 640)` (cámaras `front` y `wrist`), y produce una acción de forma `(6,)`. El repositorio tiene 51.668.614 parámetros, coherente con un transformer compacto con codificador visual para dos vistas.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `robosta-tr03/so101_pick_place`: 10 episodios, 6929 fotogramas a 30 FPS, una única tarea. La configuración fue de 2000 pasos, batch de 8, optimizador AdamW, tasa de aprendizaje 1e-05 y semilla 1000. No se documenta uso de RLHF ni DPO (no aplica a imitación supervisada), ni aumentos de datos o innovaciones adicionales más allá del propio esquema de action chunking.

## Capacidades

- Control visuomotor de un brazo SO-101 (`so_follower`) para la tarea de coger un vial y colocarlo en una gradilla.
- Fusión de dos cámaras (frontal y de muñeca) con el estado articular de 6 dimensiones.
- Predicción de acciones en fragmentos (action chunking), lo que aporta suavidad y robustez frente a errores acumulados.
- Ejecución autónoma en bucle mediante `lerobot-rollout` con `--strategy.type=base`.
- Aprendizaje por imitación a partir de demostraciones teleoperadas; replicable con el comando `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Recogida y colocación de viales en laboratorio: la política ejecuta la tarea "Pick up the vial and place it in the rack" sobre un SO-101, adecuada para automatizar manipulaciones repetitivas de objetos cilíndricos en gradillas.
- Prototipado de flujos de imitación con LeRobot: sirve como referencia completa (dataset, configuración y pesos) para validar el pipeline `lerobot-train` y `lerobot-rollout` antes de escalar a tareas propias.
- Docencia y formación en robótica de manipulación: al ser una política ligera (51,7 M de parámetros, 0,2 GB) y de código abierto, es un ejemplo manejable para enseñar aprendizaje por imitación con hardware asequible.
- Pruebas de integración de cámaras y calibración: el modelo exige dos cámaras con nombres `front` y `wrist` y estado de 6 dimensiones, por lo que sirve para verificar la configuración hardware/software de un SO-101.
- Base para fine-tuning en tareas similares: al estar entrenado sobre una tarea de pick-and-place, puede servir de inicialización para variantes con nuevos objetos o posiciones, reentrenando con datos propios.
- Evaluación comparativa de políticas: útil como línea base ACT frente a otros métodos de imitación en el mismo robot y tarea, midiendo tasas de éxito en ensayos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y deja la tabla de éxito vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros y pesos safetensors de 0,2 GB, cabe holgadamente en cualquier GPU consumer (incluso 4-6 GB), aunque no se documenta una cifra oficial.
- GPU recomendadas: no disponible de forma explícita; el comando de entrenamiento usa `--policy.device=cuda`, por lo que se espera una GPU NVIDIA. Para inferencia en tiempo real a 30 FPS, una GPU consumer moderna es suficiente.
- Cabe en GPU consumer: sí, por tamaño de pesos; no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para entrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput estimados: no disponibles; la captura de datos se hizo a 30 FPS, pero no se publica latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_pick_place (este) | 51,7 M | ACT | Pick-and-place de vial en SO-101 | Apache 2.0 | Hub de Hugging Face |
| Otras políticas ACT en LeRobot | no disponible | ACT | Tareas de manipulación diversas | variable | Hub de Hugging Face |
| Políticas Diffusion Policy en LeRobot | no disponible | Diffusion Policy | Manipulación por imitación | variable | Hub de Hugging Face |

No se dispone de datos de rendimiento comparables publicados para este modelo ni de cifras concretas de las alternativas en la información proporcionada; la comparación se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- Entrenada con solo 10 episodios y una única tarea; la generalización a otros objetos, posiciones o entornos es muy limitada.
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito en robot real.
- Depende de la configuración exacta de hardware: robot `so_follower`, cámaras `front` y `wrist` a 640x480 y 30 FPS, y estado de 6 dimensiones; cambios en montaje o calibración degradan el comportamiento.
- Riesgo de sobreajuste a las condiciones de grabación (iluminación, fondo, posiciones del vial); no se documentan aumentos de datos.
- Licencia Apache 2.0 permite uso comercial, pero el autor deja la licencia como "[More Information Needed]" en la model card; conviene verificar antes de un despliegue productivo.
- No es un modelo de lenguaje: no ofrece generación de texto, razonamiento, tool calling ni capacidades multilingües.
- No se documentan sesgos, pero al ser una política de imitación hereda los sesgos de las demostraciones teleoperadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robosta-tr03/act_so101_pick_place
- Dataset de entrenamiento: https://huggingface.co/datasets/robosta-tr03/so101_pick_place
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=robosta-tr03/so101_pick_place

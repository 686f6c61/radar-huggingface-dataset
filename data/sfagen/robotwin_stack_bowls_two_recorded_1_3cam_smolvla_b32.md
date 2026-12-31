# SFAgen/robotwin_stack_bowls_two_recorded_1_3cam_smolvla_b32

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) publicado por Hugging Face y desarrollado en el marco de LeRobot, que combina un codificador visual, un modelo de lenguaje pequeño y una cabeza de acciones para producir políticas de control robótico a partir de observaciones de cámara y estado del brazo. La ficha que nos ocupa, `SFAgen/robotwin_stack_bowls_two_recorded_1_3cam_smolvla_b32`, es un ajuste fino de `lerobot/smolvla_base` entrenado con una única demostración de la tarea de apilar dos cuencos sobre una mesa, grabada con tres cámaras en el entorno de simulación RoboTwin.

El modelo resuelve el problema de aprender políticas de imitación con pocos recursos: con unos 450 millones de parámetros y 20 000 pasos de entrenamiento con lote 32, se obtiene un checkpoint desplegable en hardware de consumo que consume tres imágenes RGB de 256×256 píxeles y un vector de estado de 6 dimensiones para emitir un vector de acción de 14 dimensiones a 30 FPS. Su relevancia actual reside en que el ajuste fino de VLA abiertos sobre datasets minúsculos permite prototipar tareas de manipulación en horas, sin recurrir a infraestructura de entrenamiento a gran escala, y con licencia Apache 2.0.

Conviene señalar que las métricas de éxito en robot real no están publicadas y que el dataset de entrenamiento contiene tan solo un episodio de 322 fotogramas, por lo que la política debe tratarse como una prueba de concepto de especialización extrema en una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción, familia basada en transformers con codificador visual y modelo de lenguaje pequeño; no disponible el detalle de capas) |
| Parametros totales | 450.046.176 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo consume imágenes de 256×256 y un vector de estado de 6 dimensiones por paso; no se especifica ventana de contexto en tokens) |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; no se documentan variantes GGUF, int8 ni int4) |
| Idiomas soportados | no disponible (la tarea incluye una instrucción en inglés: "Pick up the medium-sized bowl for holding food and set the medium-sized bowl for holding food on it.") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 0,9 GB) |

## Arquitectura y entrenamiento

El modelo sigue el diseño SmolVLA descrito en el artículo arXiv:2506.01844: un VLA compacto que empareja un codificador visual (que procesa tres vistas RGB de 3×256×256) con un modelo de lenguaje de tamaño reducido y una cabeza de predicción de acciones. La política es de tipo flujo de acciones (action flow) y devuelve un vector de 14 dimensiones a partir de un estado propioceptivo de 6 dimensiones. La tarea se condiciona con una instrucción en lenguaje natural, lo que permite reutilizar el mismo modelo base para distintas tareas cambiando el texto.

El ajuste fino se realizó con LeRobot 0.6.2 sobre el dataset `SFAgen/robotwin_stack_bowls_two_recorded_1_3cam`, compuesto por 1 episodio y 322 fotogramas a 30 FPS, grabados con tres cámaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) en un brazo robótico. La configuración de entrenamiento es: 20 000 pasos, tamaño de lote 32, optimizador AdamW, tasa de aprendizaje 1e-4 y semilla 1000. No se documenta en la ficha si hubo RLHF, DPO ni fases de preentrenamiento adicionales en este ajuste fino; la información disponible se limita a la configuración de imitación supervisada sobre el modelo base `lerobot/smolvla_base`.

## Capacidades

- Generación de acciones robóticas continuas: produce un vector `action` de 14 dimensiones para un brazo robótico a partir de estado propioceptivo e imágenes.
- Percepción visual multi-cámara: consume tres vistas RGB simultáneas (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) de 256×256 píxeles.
- Condicionamiento por instrucción en lenguaje natural: la tarea se especifica mediante un texto ("Pick up the medium-sized bowl...").
- Política de imitación de un solo paso de manipulación: apilar un cuenco mediano sobre otro.
- Integración con el ecosistema LeRobot: se ejecuta mediante `lerobot-rollout` y se reentrena con `lerobot-train`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes autónomos, visión general, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Prueba de concepto de manipulación de tareas específicas: ejecutar `lerobot-rollout` con `--strategy.type=base` para lanzar la política durante un minuto sobre un brazo equipado con tres cámaras y validar el apilado de cuencos en el banco de pruebas.
- Generación de datos sintéticos en RoboTwin: reutilizar el conjunto `robotwin_stack_bowls_two_recorded_1_3cam` como referencia para reproducir la tarea en un simulador y generar episodios adicionales que amplíen el dataset original.
- Ajuste fino rápido sobre hardware modesto: el checkpoint de 0,9 GB y 450 millones de parámetros se reentrena con `lerobot-train --policy.path=lerobot/smolvla_base` y lote 32 durante 20 000 pasos, lo que permite iterar sobre tareas nuevas sin un clúster de entrenamiento.
- Línea base de comparación en investigación: sirve como referencia para medir cuánto puede aprender un VLA compacto a partir de un único episodio de 322 fotogramas y 30 FPS, antes de invertir en datasets de cientos de demostraciones.
- Evaluación de pipeline de inferencia a 30 FPS: el modelo consume imágenes de 256×256 y estado de 6 dimensiones y devuelve acciones de 14 dimensiones, adecuado para medir latencia de extremo a extremo en un bucle de control en tiempo real.
- Docencia y formación en robótica de imitación: el flujo `Instalar LeRobot → grabar demo → `lerobot-train` → `lerobot-rollout`` se repite con un solo episodio, lo que lo hace idóneo para talleres prácticos con material mínimo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No constan tasas de éxito en robot real, ni comparaciones con otros VLA en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación del autor. Con 450 millones de parámetros en safetensors (0,9 GB en el repositorio) y FP32, la ocupación teórica de pesos ronda los 1,8 GB; en BF16/FP16, unos 0,9 GB. Las activaciones de tres imágenes de 3×256×256 y el decodificador añaden una cantidad no cuantificada.
- GPU recomendadas: no disponibles en la documentación del autor. El artículo de SmolVLA indica que es desplegable en hardware de consumo; se puede asumir una GPU consumer con al menos 4-8 GB de VRAM, pero no se publican modelos concretos.
- Compatibilidad con GPU consumer: el modelo está diseñado para hardware de consumo según el artículo arXiv:2506.01844; no se especifican qué tarjetas concretas han sido validadas.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout --strategy.type=base` (sección "How to Get Started" de la model card); vLLM, llama.cpp, Ollama y TGI no se mencionan en la documentación disponible para este checkpoint.
- Latencia y throughput: no disponibles. La única referencia temporal es la tasa de grabación del dataset (30 FPS) y la duración de rollout de ejemplo (`--duration=60` segundos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_stack_bowls_two_recorded_1_3cam_smolvla_b32 | 450.046.176 | 3 imágenes 3×256×256 + estado (6,) + texto | Apilado de dos cuencos con brazo robótico | Apache 2.0 | Hugging Face Hub |
| lerobot/smolvla_base | no disponible en la información | no disponible | VLA base preentrenado para manipulación | Apache 2.0 | Hugging Face Hub |
| Otros VLA comparables (OpenVLA, pi0, Octo) | no disponible en la información | no disponible | Manipulación robótica general | no disponible en la información | no disponible en la información |

La comparación disponible se limita al modelo base del que deriva el checkpoint. No hay datos de rendimiento ni de tamaños para alternativas en la información proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento mínimo: un solo episodio con 322 fotogramas a 30 FPS. La política tiene una capacidad de generalización muy reducida fuera de esa trayectoria concreta.
- Sin evaluación publicada: no hay tasa de éxito, ni número de ensayos, ni condiciones de dificultad documentadas; se desconoce el rendimiento en robot real.
- Sensibilidad al texto de la tarea: la instrucción está fijada en inglés ("Pick up the medium-sized bowl for holding food and set the medium-sized bowl for holding food on it."); no hay evidencia de robustez ante paráfrasis ni ante instrucciones en otros idiomas.
- Entradas fijas: el modelo espera exactamente tres vistas RGB de 3×256×256, un estado de 6 dimensiones y devuelve 14 acciones. Cambiar la disposición de cámaras, la resolución o la configuración del robot requiere reentrenamiento.
- Dependencia del entorno RoboTwin: el dataset procede de una simulación; la transferencia a un robot físico del mismo tipo (`arm`) no está verificada en la información disponible.
- Licencia: Apache 2.0 permite uso comercial y redistribución, pero no se documentan patentes ni restricciones específicas del modelo base más allá de la licencia heredada.
- Cualquier despliegue en producción debería validar primero la latencia y la tasa de éxito con una batería de ensayos, que el autor no ha publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_stack_bowls_two_recorded_1_3cam_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_stack_bowls_two_recorded_1_3cam
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_stack_bowls_two_recorded_1_3cam
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento (imitación): https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference

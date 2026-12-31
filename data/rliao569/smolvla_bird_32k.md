# rliao569/smolvla_bird_32k

## Resumen

`rliao569/smolvla_bird_32k` es un policy de robótica de tipo vision-language-action (VLA) obtenido por ajuste fino supervisado del modelo base `rliao569/smolvla_bird`, que a su vez deriva de la arquitectura SmolVLA (paper arXiv:2506.01844). Su propósito es ejecutar una única tarea de manipulación física: «Pick up the bird and put it in the bowl» sobre un brazo robot SO-101 (robot type `so_follower`), consumiendo estado articular y tres cámaras (`top`, `wrist` y una tercera) y emitiendo comandos de acción de 6 dimensiones.

El modelo se distribuye en biblioteca LeRobot, con 450.046.176 parámetros y un repositorio de 0,9 GB en formato safetensors. SmolVLA se presenta en su paper como un VLA compacto capaz de ejecutarse en hardware de consumo, lo que lo hace relevante para quien necesite reproducir experimentos de imitation learning de extremo a extremo con coste reducido.

Se trata de un artefacto de investigación con 0 descargas y 0 likes en el Hub, sin resultados de evaluación publicados por el autor. Su interés es práctico para quien trabaje con el SO-101 y el dataset `rliao569/so101_bird`: dispone de configuración de entrenamiento completa, dataset asociado (100 episodios, 51.262 frames a 30 FPS) y comandos de rollout reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA); detalles internos de backbone no disponibles en la informacion proporcionada |
| Parametros totales | 450.046.176 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotics; no se declaran idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

Especificaciones adicionales de entrada y salida del policy:

| Aspecto | Valor |
|---|---|
| Entrada `observation.state` | STATE, shape `(6,)` |
| Entrada visual 1 | `observation.images.camera1`, VISUAL, `(3, 256, 256)` |
| Entrada visual 2 | `observation.images.camera2`, VISUAL, `(3, 256, 256)` |
| Entrada visual 3 | `observation.images.camera3`, VISUAL, `(3, 256, 256)` |
| Salida `action` | ACTION, shape `(6,)` |
| Robot | `so_follower` (SO-101) |
| Camaras declaradas | `top`, `wrist` |
| Tamano del repo | 0,9 GB |
| Version de LeRobot | 0.7.2 |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura de tipo vision-language-action orientada a robótica: fusiona observaciones visuales y estado propioceptivo para predecir acciones continuas de bajo nivel. En este repositorio no se documentan el backbone lingüístico, el codificador visual ni la estrategia de fusión; la model card solo remite al paper arXiv:2506.01844 y a la guía de SmolVLA de LeRobot. La entrada son tres imágenes de 256×256 píxeles más un vector de estado de 6 componentes, y la salida es un vector de acción de 6 componentes.

El entrenamiento es de imitación supervisada sobre el dataset `rliao569/so101_bird`: 100 episodios, 51.262 frames a 30 FPS, con la tarea única «Pick up the bird and put it in the bowl». La configuración registrada es de 12.000 pasos, batch size 64, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.7.2. El identificador `_32k` sugiere un ajuste adicional respecto a `rliao569/smolvla_bird`, pero la model card no documenta explícitamente esa segunda etapa ni el número de episodios o frames empleados en ella. No consta uso de RLHF ni DPO.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 grados de libertad para el brazo SO-101 a partir de observaciones visuales y de estado.
- Política multi-cámara: consume tres vistas simultáneas de 256×256 píxeles.
- Imitation learning: especializado en la tarea «Pick up the bird and put it in the bowl».
- Ejecución en robot real mediante `lerobot-rollout` con la estrategia `base`.
- Reentrenamiento: puede servir como punto de partida o comparación dentro del flujo `lerobot-train`.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo «thinking»: no disponible; la model card no menciona etiquetas think ni cadena de razonamiento.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Visión general (VQA, OCR, descripción de imágenes): no disponible; la visión se usa únicamente como entrada de la política de acción.

## Casos de uso

- Automatización de una celda de pick-and-place con SO-101: el policy recibe las tres cámaras y el estado articular y emite las 6 acciones directamente, listo para ejecutarse con `lerobot-rollout --strategy.type=base` sin bucle de planificación adicional.
- Reproducción de experimentos de imitation learning: al estar publicados dataset, hiperparámetros, semilla y versión de LeRobot, permite replicar el entrenamiento y verificar la variabilidad entre semillas.
- Línea base para comparar políticas: sirve como referencia frente a políticas entrenadas con el mismo dataset `rliao569/so101_bird` (100 episodios, 51.262 frames) para medir el efecto de cambios en arquitectura o aumentos de datos.
- Ajuste fino adicional con datos propios: el modelo base `rliao569/smolvla_bird` y este checkpoint permiten continuar el entrenamiento con `lerobot-train` sobre nuevas demostraciones del mismo robot.
- Validación de hardware y calibración: ejecutar el policy durante 60 segundos con `--duration=60` sirve para comprobar puertos, índices de cámara, iluminación y calibración del brazo antes de lanzar campañas de recogida de datos.
- Prototipado educativo de robótica con hardware de consumo: SmolVLA está diseñado, según el paper, para desplegarse en hardware de gama de consumo, lo que encaja en laboratorios docentes con presupuesto limitado.
- Generación de datos sintéticos de evaluación: ejecutar el policy en posiciones de objeto variadas para caracterizar su tasa de éxito antes de integrarlo en una tarea de mayor alcance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la sección de evaluación vacía con la nota «No evaluation results have been provided for this policy yet.», por lo que no existen tasas de éxito en robot real ni métricas de validación que reportar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, 450 millones de parámetros en safetensors de 0,9 GB requieren aproximadamente 2 GB en FP16/BF16 para los pesos, más la memoria de activaciones de tres imágenes de 256×256; esta estimación no está confirmada por el autor.
- GPU recomendadas: no disponible. El paper de SmolVLA afirma que el modelo puede desplegarse en hardware de gama de consumo, pero la model card no enumera GPU concretas.
- ¿Cabe en GPU de consumo? Según la afirmación del paper, sí; la model card no detalla modelos concretos (RTX 4090, RTX 3060, etc.).
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para entrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, coherentes con un modelo de acción continua y no de generación de texto.
- Latencia y throughput: no disponibles. La ejecución está pensada para publicar acciones a los 30 FPS del dataset; no se reportan mediciones reales.
- Entorno de ejecución declarado: LeRobot 0.7.2, con `--policy.device=cuda` en el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `rliao569/smolvla_bird_32k` | 450.046.176 | VLA (SmolVLA) ajustado a tarea única | No disponible | Sin evaluación publicada | apache-2.0 | Hugging Face Hub |
| `rliao569/smolvla_bird` | No disponible | VLA (SmolVLA), modelo base del anterior | No disponible | Sin datos en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face Hub |
| Otros policies de LeRobot del mismo tipo (p. ej., ACT o Diffusion Policy) | No disponible | Políticas de imitation learning | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos verificables de rendimiento ni de parámetros de modelos comparables que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Alcance extremadamente restringido: el policy está entrenado para una única tarea («Pick up the bird and put it in the bowl») y no debe esperarse generalización a otros objetos o tareas.
- Sin evaluación: no hay tasas de éxito en robot real, por lo que se desconoce su fiabilidad práctica; cualquier afirmación sobre rendimiento sería especulativa.
- Dependencia de cámara y calibración: los nombres de cámara deben coincidir con las claves de observación (`observation.images.camera1`, `camera2`, `camera3`) y las condiciones de iluminación, posición del objeto y fondo deben parecerse a las del dataset `rliao569/so101_bird`.
- Vulnerabilidad a cambios de dominio: la policy consume imágenes de 256×256 y un estado de 6 componentes; cambios en la resolución capturada, en el encuadre o en el robot pueden degradar las acciones sin aviso.
- Riesgo de alucinación: aplicable de forma distinta a un modelo de texto; aquí el fallo se manifiesta como acciones impredecibles, agarres fallidos o movimientos no deseados, no como texto inventado.
- Sesgos: no documentados, pero heredados del dataset (100 episodios, un operador y un entorno concretos); no se ha evaluado la robustez frente a distractores u operadores distintos.
- Licencia: apache-2.0, permisiva para uso comercial, siempre que se conserve el aviso de licencia y la atribución correspondiente.
- Artefacto de investigación: 0 descargas y 0 likes en el Hub, creado y actualizado el 2026-12-31, sin soporte ni mantenimiento declarados.
- Inferencia en tiempo real: no se han publicado mediciones de latencia; la viabilidad de alcanzar 30 FPS debe validarse en el hardware objetivo.
- Idiomas y capacidades lingüísticas: no disponibles; el modelo no está documentado como generador de texto.

## Enlaces

- Hugging Face: https://huggingface.co/rliao569/smolvla_bird_32k
- Modelo base: https://huggingface.co/rliao569/smolvla_bird
- Dataset de entrenamiento: https://huggingface.co/datasets/rliao569/so101_bird
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=rliao569/so101_bird
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Dispose de datos y entrenamiento (imitation learning): https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot

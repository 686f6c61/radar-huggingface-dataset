# rliao569/smolvla_bird

## Resumen
`rliao569/smolvla_bird` es un *checkpoint* de política robótica de visión-lenguaje-acción (VLA) obtenido mediante ajuste fino de `lerobot/smolvla_base`, la implementación compacta de SmolVLA descrita en el artículo arXiv 2506.01844. Lo publica el usuario de Hugging Face rliao569 dentro del ecosistema LeRobot (versión 0.7.2) y está especializado en una única tarea de manipulación real: recoger un pájaro y depositarlo en un cuenco ("Pick up the bird and put it in the bowl") sobre un robot `so_follower` con dos cámaras (`top` y `wrist`).

El modelo ocupa unos 450 millones de parámetros y un repositorio de 0,9 GB, lo que lo sitúa en la franja de políticas de imitación desplegables en hardware de consumo. Su función es mapear observaciones heterogéneas (estado articular de 6 dimensiones e imágenes RGB de 256x256 procedentes de tres entradas visuales) a una acción continua de 6 dimensiones, permitiendo ejecutar la tarea aprendida mediante el comando `lerobot-rollout` sin necesidad de infraestructura de inferencia pesada.

Es relevante porque ejemplifica el flujo completo de imitación extremo a extremo con LeRobot: recogida de datos teleoperados (100 episodios, 51 262 fotogramas a 30 FPS), entrenamiento supervisado y publicación en el Hub con licencia Apache 2.0. No obstante, se trata de una política de un solo propósito y no de un modelo de propósito general: la documentación no reporta tasas de éxito en robot real, por lo que su rendimiento operativo no está validado públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA compacta de tipo visión-lenguaje-acción; el artículo de referencia describe un transformer multimodal con codificador de lenguaje congelado de pequeño tamaño y una política de acciones; el desglose exacto de capas no está detallado en la información disponible |
| Parametros totales | 450.046.176 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 0,9 GB, librería `lerobot`) |

## Arquitectura y entrenamiento
SmolVLA es una política de visión-lenguaje-acción que consume observaciones multimodales y emite acciones continuas. En este *checkpoint* concreto las entradas son `observation.state` de forma `(6,)` y tres tensores visuales de forma `(3, 256, 256)`; la salida es `action` de forma `(6,)`. El artículo de referencia (arXiv 2506.01844) presenta SmolVLA como un modelo compacto y eficiente capaz de competir con políticas VLA de mayor tamaño a un coste computacional reducido, con despliegue factible en hardware de consumo.

El entrenamiento es de imitación supervisada sobre el conjunto de datos `rliao569/so101_bird`, compuesto por 100 episodios, 51 262 fotogramas grabados a 30 FPS, para la tarea única "Pick up the bird and put it in the bowl". La configuración reportada es: 20 000 pasos de entrenamiento, tamaño de lote 64, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000, ejecutada con LeRobot 0.7.2. La model card no menciona fases de RLHF, DPO ni refuerzo por realimentación humana, y tampoco detalla la composición lingüística del dataset ni innovaciones técnicas adicionales del ajuste fino.

## Capacidades
- Generación de acciones continuas de 6 dimensiones para control robótico en el robot `so_follower`.
- Fusión de estado articular (`observation.state`, 6 dimensiones) con hasta tres entradas visuales RGB de 256x256.
- Condicionamiento por instrucción textual: el guion de inferencia recibe el parámetro `--task="Pick up the bird and put it in the bowl"`.
- Ejecución autónoma de una tarea de manipulación aprendida por imitación, con bucle de control continuo durante la duración configurada (`--duration`).
- Integración nativa con la CLI de LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para reentrenamiento).
- Reentrenamiento y ajuste fino reutilizando `lerobot/smolvla_base` como punto de partida con el mismo pipeline.
- Soporte de tool calling: no disponible (no es un asistente de texto; su interfaz es un vector de acción).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se documenta un componente conversacional.
- Visión general, audio o modo de razonamiento explícito (etiquetas think): no disponibles.

## Casos de uso
- Recogida y depósito de objetos en entornos de laboratorio: es el uso directo para el que fue entrenado; con `lerobot-rollout` y `--strategy.type=base` se ejecuta la política durante N segundos sobre un `so_follower` con cámaras top y wrist, sin grabar episodios.
- Bancos de pruebas de hardware SO-101: sirve como carga de trabajo realista para validar calibración de cámaras, puertos serie, tasas de 30 FPS y latencia del controlador antes de escalar a otros modelos.
- Punto de partida para ajuste fino en una tarea nueva: el repositorio documenta el comando `lerobot-train --policy.path=lerobot/smolvla_base`; reutilizar el script y la configuración de este *checkpoint* (adamw, lr 1e-4, batch 64, 20 000 pasos) acelera la réplica del experimento en otro conjunto de datos.
- Evaluación de imitación con presupuesto reducido: 100 episodios y unos 51 262 fotogramas son un conjunto pequeño; el *checkpoint* sirve para estudiar cuánto rendimiento se obtiene con esa cantidad de datos y cómo varía al cambiar el número de episodios.
- Docencia y demostraciones de aprendizaje por imitación: el pipeline completo (instalación, guía de hardware, grabación, entrenamiento y ejecución) está documentado por Hugging Face, y este repositorio sirve como ejemplo trazable de una política entrenada y publicada.
- Replicación de resultados y ablaciones: con la semilla 1000, la versión de LeRobot 0.7.2 y los hiperparámetros explícitos, es posible repetir el entrenamiento y comparar curvas con el modelo publicado.
- Mayor riesgo en producción: al no existir evaluación en robot real publicada, no se recomienda como pieza crítica en un proceso automatizado sin validación propia previa.

## Benchmarks y rendimiento
Sección de evaluación de la model card: "No evaluation results have been provided for this policy yet." No se han publicado tasas de éxito, número de ensayos ni métricas de precisión en robot real para este *checkpoint*. El artículo de referencia (arXiv 2506.01844) sí evalúa SmolVLA en general, pero la información disponible no incluye esas cifras, por lo que no se reproducen números aquí.

| Benchmark | Resultado |
|---|---|
| Tasa de éxito en tarea de robot real | no publicada |
| Comparativas frente a otras políticas | no disponibles |
| Número de ensayos realizados | no disponible |

## Requisitos de hardware
- VRAM estimada: no se especifica en la información disponible. Con 450 millones de parámetros en safetensors y un repositorio de 0,9 GB, la inferencia en fp32 requiere del orden de 1,8 GB solo para pesos, y en fp16/bf16 unos 0,9 GB; a ello hay que sumar el estado de las observaciones visuales (tres tensores de 3x256x256) y las activaciones del transformer, no cuantificadas en la documentación. Cifra oficial: no disponible.
- GPU recomendadas: no disponibles en la información del repositorio. La descripción del método afirma que SmolVLA puede desplegarse en hardware de consumo.
- Compatibilidad con GPU de consumo: no documentada de forma explícita para este *checkpoint*; el diseño de SmolVLA está orientado a hardware de gama de consumo según el artículo.
- Opciones de despliegue: LeRobot (librería principal), con la CLI `lerobot-rollout`; el entrenamiento se ejecuta con `lerobot-train --policy.device=cuda`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que la salida es un vector de acción continuo y no texto.
- Latencia y throughput: no disponibles. El control opera a 30 FPS en la grabación del dataset, pero no se publica la latencia de inferencia por paso ni el rendimiento en Hz del modelo desplegado.
- Nota de integración: el modelo requiere dos cámaras configuradas a 640x480 y 30 FPS con nombres que coincidan con las claves de observación del entrenamiento (`top`, `wrist`), además de un puerto serie para el brazo `so_follower`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rliao569/smolvla_bird` | 450 M | no disponible | Estado 6-D + 3 imágenes 256x256 a acciones 6-D | apache-2.0 | Hugging Face Hub (0 descargas, 0 likes) |
| `lerobot/smolvla_base` | no disponible en la información | no disponible | VLA base de SmolVLA | no disponible en la información | Hugging Face Hub; es el modelo base de este *checkpoint* |
| Otras políticas VLA compactas (p. ej. variantes de la familia SmolVLA) | no disponible | no disponible | visión-lenguaje-acción | no disponible | no disponible |

No se dispone de resultados de benchmarks comunes ni de datos de rendimiento que permitan una comparativa cuantitativa con alternativas de la misma categoría; la información disponible solo permite comparar factores administrativos (licencia, base, tamaño del repositorio). El modelo base `lerobot/smolvla_base` es el comparable más cercano y la única alternativa documentada.

## Limitaciones y advertencias
- Ausencia total de evaluación: no hay tasa de éxito en robot real ni número de ensayos; cualquier uso productivo exige validación propia antes del despliegue.
- Tarea extremadamente restringida: entrenado para una sola instrucción ("Pick up the bird and put it in the bowl"). No se documenta generalización a otros objetos, posiciones, iluminación, distracciones ni a una cámara o robot distinto.
- Acoplamiento a la configuración del conjunto de datos: la política espera exactamente un estado de 6 dimensiones y tres entradas visuales de 256x256 con los nombres de cámara del entrenamiento. Una discrepancia entre nombres o formatos produce fallos en inferencia.
- Datos de entrenamiento reducidos: 100 episodios y 51 262 fotogramas implican alta probabilidad de sobreajuste a las posiciones e iluminaciones vistas; la lámina de la model card sugiere registrar posiciones nuevas, iluminación distinta, distractores o incluso otro robot del mismo tipo como factores de dificultad no evaluados.
- Sin resultados de benchmarks: no se puede comparar de forma objetiva con otras políticas ni respaldar afirmaciones de rendimiento.
- Riesgo de alucinación: no aplica en el sentido generativo; el riesgo equivalente es ejecutar una acción incorrecta o inestable cuando la observación se sale de la distribución de entrenamiento. No existe componente de detección de incertidumbre documentado.
- Sesgos conocidos: no documentados.
- Idiomas: no disponibles; no hay componente conversacional que permita evaluar cobertura lingüística.
- Licencia: Apache 2.0, permisiva y con uso comercial autorizado; se debe mantener el aviso de atribución y citar el método y LeRobot según la model card.
- Madurez del repositorio: creado y actualizado el 2026-12-30, con 0 descargas y 0 likes; la model card mantiene varias plantillas y comentarios sin rellenar, lo que sugiere un experimento reciente y no revisado.
- Seguridad física: es un modelo de control robótico; errores de inferencia pueden provocar movimientos bruscos o colisiones, por lo que son necesarias las medidas de parada de emergencia habituales en el robot.
- Reproducibilidad: la model card incluye información de entrenamiento (pasos, batch, optimizador, lr, semilla, versión de LeRobot), pero no la versión exacta de los datos ni detalles sobre hardware de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rliao569/smolvla_bird
- Dataset y conjunto de entrenamiento: https://huggingface.co/datasets/rliao569/so101_bird
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=rliao569/so101_bird
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Artículo de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos (`lerobot-*`): https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference

# SFAgen/robotwin_beat_block_hammer_recorded_50_3cam_smolvla_b32

## Resumen

`SFAgen/robotwin_beat_block_hammer_recorded_50_3cam_smolvla_b32` es una política de visión-lenguaje-acción (VLA) derivada de SmolVLA, ajustada mediante *fine-tuning* supervisado sobre el conjunto de datos `SFAgen/robotwin_beat_block_hammer_recorded_50_3cam`. El modelo base, `lerobot/smolvla_base`, fue desarrollado por Hugging Face (LeRobot) y se describe en el artículo arXiv 2506.01844 como un VLA compacto y computacionalmente eficiente, pensado para ejecutarse en hardware de consumo. Esta variante concreta resuelve una tarea de manipulación robótica: "Take the hammer with claw-shaped end and beat the block".

El modelo recibe el estado del brazo robótico (vector de 6 dimensiones) junto con tres cámaras RGB de 256x256 píxeles (`cam_high`, `cam_left_wrist` y `cam_right_wrist`) y emite un vector de acción de 14 dimensiones a 30 FPS. Con 450 millones de parámetros, 50 episodios y 5.697 fotogramas de entrenamiento, es un ejemplo claro de política de imitación de bajo coste entrenada y publicada con la librería LeRobot (v0.6.2), licencia Apache 2.0.

Su relevancia es doble: por un lado, muestra la viabilidad de ajustar VLA preentrenados con presupuestos de datos pequeños (50 episodios) y pasos moderados (20.000 pasos, batch 32); por otro, permite reproducir de extremo a extremo el flujo de LeRobot (grabar datos, entrenar, desplegar con `lerobot-rollout`) sin infraestructura de gran escala. No se han publicado resultados de evaluación en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Visión-lenguaje-acción (VLA) SmolVLA, ajustada desde `lerobot/smolvla_base`; detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 450.046.176 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; tamaños de cuantización no especificados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`; repositorio de 0,9 GB) |

Otros datos relevantes:

| Campo | Valor |
|---|---|
| Pipeline | robotics |
| Tipo de robot | `arm` |
| Cámaras | `cam_high`, `cam_left_wrist`, `cam_right_wrist` (3 x RGB, 256x256) |
| Entrada `observation.state` | STATE, forma `(6,)` |
| Salida `action` | ACTION, forma `(14,)` |
| Dataset de entrenamiento | `SFAgen/robotwin_beat_block_hammer_recorded_50_3cam` (50 episodios, 5.697 fotogramas, 30 FPS) |
| Tarea | "Take the hammer with claw-shaped end and beat the block" |
| Pasos de entrenamiento | 20.000 |
| Batch size | 32 |
| Optimizador | AdamW, lr 1e-4, semilla 1000 |
| Versión de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento

La model card describe SmolVLA como un modelo de visión-lenguaje-acción compacto y eficiente que consigue rendimiento competitivo con costes computacionales reducidos y puede desplegarse en hardware de consumo. La información proporcionada no detalla la arquitectura interna (tipos de capas, mecanismo de atención, codificador visual, etc.); se remite al artículo arXiv 2506.01844 para el diseño completo.

El ajuste se realizó con la librería LeRobot v0.6.2 sobre 50 episodios (5.697 fotogramas a 30 FPS) de la tarea "Take the hammer with claw-shaped end and beat the block", grabados con brazo robótico y tres cámaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`). El entrenamiento empleó 20.000 pasos, batch de 32, optimizador AdamW con tasa de aprendizaje 1e-4 y semilla 1000. No se indica en la información si hubo RLHF, DPO u otros métodos de alineación; el pipeline es de imitación (behavior cloning) estándar de LeRobot.

## Capacidades

- Generación de acciones de control robótico en espacio continuo: vector de 14 dimensiones por paso, a partir del estado del brazo y tres cámaras.
- Política de imitación especializada en una única tarea: "Take the hammer with claw-shaped end and beat the block".
- Fusión de tres vistas visuales simultáneas (cámara superior y dos cámaras en muñeca) con el estado proprioceptivo del brazo.
- Ejecución en tiempo real a 30 FPS (frecuencia del dataset de entrenamiento).
- Integración nativa con LeRobot: `lerobot-rollout` para ejecución y `lerobot-train` para reentrenamiento.
- No se ha documentado soporte de *tool calling*, razonamiento multi-paso, ni capacidades multilingües en la información disponible.

## Casos de uso

- Manipulación robótica de laboratorio: reproducir la tarea de coger el martillo y golpear el bloque sobre un brazo físico de tipo `arm`, usando `lerobot-rollout` con tres cámaras OpenCV a 30 FPS; el modelo está ajustado exactamente a esa secuencia de acciones.
- Transferencia a tareas de golpeo y ensamblaje: servir como política de referencia o punto de partida para tareas con un brazo manipulador y objeto-herramienta, reentrenando con nuevas demostraciones desde `lerobot/smolvla_base`.
- Prototipado de pipelines de imitación: validar el ciclo completo de LeRobot (grabación con tres cámaras, entrenamiento con 20.000 pasos, despliegue) con un coste de datos bajo (50 episodios, 5.697 fotogramas).
- Investigación en VLA compactos: evaluar el comportamiento de SmolVLA con 450 millones de parámetros sobre datasets RoboTwin de tamaño reducido, midiendo tasas de éxito por ensayo.
- Generación sintética o ampliación de datasets: ejecutar la política en bucle para obtener trayectorias adicionales y estudiar la degradación o deriva de la imitación.
- Educación y demostraciones: reproducir una tarea robótica completa en hardware de consumo con una política de licencia Apache 2.0, sin dependencias de inferencia en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito, MMLU, HumanEval ni métricas equivalentes para este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Con 450 millones de parámetros en safetensors, el repositorio ocupa 0,9 GB, lo que orienta un requisito de memoria del orden de unos pocos GB en `fp16`/`bf16` durante la inferencia (estimación orientativa, no confirmada).
- GPU recomendadas: no disponibles en la información proporcionada. La model card describe SmolVLA como desplegable en hardware de consumo, sin listar modelos concretos.
- Compatibilidad con GPU de consumo: indicada de forma genérica ("consumer-grade hardware") por la descripción del modelo base; no se especifican tarjetas concretas.
- Opciones de despliegue: `lerobot-rollout` (Inference, documentación oficial de LeRobot) y `lerobot-train` para reentrenamiento con `--policy.device=cuda`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput estimados: no disponibles. La única referencia temporal es la tasa del dataset, 30 FPS.

## Comparativa con modelos similares

La información disponible solo proporciona el modelo base del que deriva esta política. No se dispone de datos de benchmarks ni de otros modelos de la misma categoría para comparar.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_beat_block_hammer_recorded_50_3cam_smolvla_b32 | 450.046.176 | no disponible | no disponible | apache-2.0 | Hub de Hugging Face, librería LeRobot |
| lerobot/smolvla_base (modelo base) | no disponible | no disponible | no disponible | no disponible en la información proporcionada | Hub de Hugging Face |
| Otras alternativas de la categoría VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea y un único robot de tipo `arm` con tres cámaras concretas; no se espera generalización a otras tareas u objetos.
- Datos de entrenamiento muy limitados: 50 episodios y 5.697 fotogramas. El riesgo de sobreajuste a posiciones, iluminación y condiciones de la grabación es alto; no se han publicado evaluaciones que lo cuantifiquen.
- Sin resultados de evaluación: no hay tasas de éxito en robot real ni en simulación, por lo que no puede afirmarse su fiabilidad en producción.
- Dependencia de la configuración de hardware: la model card exige que los nombres de cámara correspondan a las claves de observación (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y que el robot, el puerto y las resoluciones coincidan; cualquier desviación invalida el despliegue.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución: al ser una política de control, el fallo se manifiesta como acciones erróneas del brazo, con riesgo físico si se usa en entornos reales sin supervisión.
- Idiomas: no disponibles; el modelo no está orientado a tareas de lenguaje general.
- Licencia Apache 2.0: permite uso comercial, pero sin garantía alguna del autor. No se incluyen términos adicionales en la información proporcionada.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 31 de diciembre de 2026, sin historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_beat_block_hammer_recorded_50_3cam_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_beat_block_hammer_recorded_50_3cam
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_beat_block_hammer_recorded_50_3cam
- Artículo SmolVLA (arXiv 2506.01844): https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación general de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference

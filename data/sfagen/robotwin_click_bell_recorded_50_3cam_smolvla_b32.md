# SFAgen/robotwin_click_bell_recorded_50_3cam_smolvla_b32

## Resumen
`robotwin_click_bell_recorded_50_3cam_smolvla_b32` es un modelo de vision-lenguaje-accion (VLA) afinado por SFAgen a partir de `lerobot/smolvla_base`, orientado a robótica de manipulación. En concreto, implementa una política de imitación entrenada con datos de demostración recogidos en simulación (entorno RoboTwin) para una única tarea: golpear la parte superior y central de una campana azul con forma de cúpula ("Tap the top center of the blue dome-shaped bell"). Recibe el estado del robot y tres cámaras (256x256) y devuelve un vector de acción de 14 componentes.

El interés es práctico: SmolVLA (arXiv:2506.01844) propone un VLA compacto (450 millones de parámetros en este checkpoint) pensado para desplegarse en hardware de consumo, algo que el autor consigue al entrenar sobre una base preentrenada y luego afinar con un dataset pequeño y específico (50 episodios, 3868 tramas a 30 FPS). Es una pieza útil como ejemplo reproducible de pipeline LeRobot de principio a fin: grabar dataset, afinar política de VLA y desplegarla con `lerobot-rollout`.

Se publica bajo Apache 2.0 y en formato safetensors, con la librería LeRobot 0.6.2 como entorno de ejecución. No es, en ningún caso, un modelo general de propósito: su conocimiento se limita a una tarea concreta y a una configuración de robot y sensores de 3 cámaras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) SmolVLA, política de imitación con salida continua de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la política consume observaciones por paso; todografía a 256x256 y estado del robot, no un contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea instruida en inglés; el modelo no es de conversación general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Tipo de robot | arm (brazo robótico) |
| Cámaras | cam_high, cam_left_wrist, cam_right_wrist |
| Entradas | observation.state (6,), observation.images.camera1/2/3 (3, 256, 256) |
| Salidas | action (14,) |
| Modelo base | lerobot/smolvla_base |
| Tamaño del repositorio | 0.9 GB |
| Pasos de entrenamiento | 20000 |
| Batch size | 32 |
| Optimizador | adamw |
| Learning rate | 0.0001 |
| Semilla | 1000 |
| Versión de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento
El modelo sigue la familia SmolVLA, un vision-language-action compacto que combina un backbone de visión-lenguaje con un módulo que traduce representaciones visuales y textuales en acciones continuas de control. La política consume por paso el estado del robot (6 dimensiones) y tres vistas de cámara de 256x256 píxeles, y emite un vector de acción de 14 componentes. La inferencia se realiza dentro de LeRobot, que gestiona la observación, la sincronización con la frecuencia de control y la ejecución de acciones sobre el brazo.

El entrenamiento es una imitación supervisada sobre el dataset `SFAgen/robotwin_click_bell_recorded_50_3cam`: 50 episodios, 3868 tramas a 30 FPS, con la instrucción "Tap the top center of the blue dome-shaped bell." Se partió de `lerobot/smolvla_base` y se afinó durante 20000 pasos con batch 32, AdamW y tasa de aprendizaje 1e-4 (semilla 1000), usando LeRobot 0.6.2. No se documentan detalles de datos adicionales (composición de cámaras, aumentos, RLHF/DPO) ni innovaciones técnicas específicas del autor más allá del stack SmolVLA descrito en el paper citado.

## Capacidades
- Generación de acciones motoras continuas para un brazo robótico: devuelve un vector de 14 componentes por paso a partir de la observación.
- Percepción visual multimodal con tres cámaras simultáneas (vista alta y dos vistas de muñeca) a 256x256.
- Condicionamiento por instrucción textual en inglés ("Tap the top center of the blue dome-shaped bell."), usada como tarea objetivo.
- Política de imitación entrenada para una tarea concreta de manipulación (golpear la cúpula de una campana azul), no para un rango amplio de tareas.
- Integración nativa con el ecosistema LeRobot para rollout y entrenamiento posterior.
- No se documenta soporte de tool calling, agentes, multi-step reasoning, visión general, audio, cuantización ni capacidades multilingües.

## Casos de uso
- Reproducción de una tarea de manipulación en laboratorio: ejecutar el modelo con `lerobot-rollout` sobre un brazo y tres cámaras para replicar el gesto de golpear la campana, como base para experimentos controlados de imitación.
- Punto de partida para fine-tuning: usar este checkpoint como referencia de un pipeline LeRobot completo (dataset de 50 episodios, 20000 pasos, batch 32) y adaptarlo a nueva tarea sustituyendo el dataset.
- Evaluación de sim-to-real en RoboTwin: comparar el comportamiento de la política entrenada en simulación sobre el entorno físico, midiendo tasa de éxito del gesto.
- Docencia en robótica de imitación: ejemplo didáctico de VLA compacto y tarea acotada, con dataset pequeño (3868 tramas) que cabe en un portátil y permite seguir todo el flujo de entrenamiento e inferencia.
- Benchmarking de hardware de consumo: al ser un modelo de 450 millones de parámetros, sirve para medir latencia de inferencia y control de un brazo en GPUs de gama consumidor o incluso en placas integradas.
- Automatización de tarea singular en entornos controlados: por ejemplo, una celda donde el único objetivo es pulsar un objeto en una posición fija y con iluminación estable; el modelo es adecuado porque su dominio de entrenamiento coincide con ese escenario.
- Generación de trayectorias de demostración: usar el modelo como policy que produce acciones y registrarlas para ampliar un dataset de imitación posterior.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay resultados de evaluación para esta política y propone rellenar una tabla de éxito por tarea cuando se disponga de ellos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. Con 450 millones de parámetros en safetensors (0.9 GB de repositorio), una inferencia en FP16/BF16 requiere del orden de 1-2 GB de VRAM sumando pesos y activaciones; no hay mediciones publicadas en la información disponible.
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para GPUs de consumo (por ejemplo RTX 3090, RTX 4090) e incluso para GPUs integradas modestas, pero no hay cifras publicadas en la model card.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 450 millones de parámetros; el propio paper de SmolVLA se orienta a "consumer-grade hardware" (descripción general de la arquitectura), aunque el autor no aporta mediciones concretas.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` y `--policy.path=SFAgen/robotwin_click_bell_recorded_50_3cam_smolvla_b32`; entrenamiento posterior con `lerobot-train` partiendo de `lerobot/smolvla_base`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política de acción).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto / entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_click_bell_recorded_50_3cam_smolvla_b32 | ~450 M | Golpear campana azul (tarea puntual) | Estado 6D + 3 cámaras 256x256 | Apache 2.0 | Hub (LeRobot), 0 descargas |
| lerobot/smolvla_base | 450 M (según el checkpoint base) | Base VLA preentrenada para afinado | Entradas multimodales configurables | Apache 2.0 (base) | Hub (LeRobot) |
| Políticas de imitación tipo ACT (LeRobot) | cientos de millones (no disponible) | Tareas de manipulación | Estado + cámaras | Apache 2.0 en implementaciones LeRobot | Hub (LeRobot) |
| Políticas tipo Diffusion Policy | no disponible | Manipulación continua | Estado + cámaras | Apache 2.0 en implementaciones LeRobot | Hub (LeRobot) |

La comparativa con otros modelos concretos no está disponible en la información proporcionada; los modelos de la tabla son las alternativas razonables dentro de LeRobot, no extraídas de la búsqueda.

## Limitaciones y advertencias
- Dominio muy estrecho: el modelo está entrenado para una única tarea ("Tap the top center of the blue dome-shaped bell.") en un entorno de simulación; fuera de ese escenario la tasa de éxito no está garantizada.
- Sin evaluación de éxito: la model card no aporta resultados numéricos de evaluación; no hay datos de tasa de éxito en simulación ni en robot real.
- Dependencia de la configuración de sensores: la política espera un estado de 6 dimensiones y tres cámaras 256x256 con claves concretas (observation.images.camera1/2/3); cualquier cambio de cámara, resolución, número de cámaras o nombre de claves requiere reentrenamiento o adaptación.
- Sesgos conocidos: no disponible; la información no documenta análisis de sesgo.
- Riesgo de alucinación: no disponible; la literatura general aplicable es que políticas de imitación pueden fallar ante cambios de posición de objetos, iluminación o distracciones, como advierte la propia plantilla de la model card.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso de cambios. No se documentan restricciones adicionales.
- Repositorio de reciente creación (2026-12-31) con 0 descargas y 0 likes; sin madurez de ecosistema ni garantías de uso en producción.
- No soporta conversación general, tool calling, razonamiento ni cuantizaciones documentadas; no debe usarse como modelo de lenguaje.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/SFAgen/robotwin_click_bell_recorded_50_3cam_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_click_bell_recorded_50_3cam
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_click_bell_recorded_50_3cam
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Imagen de arquitectura SmolVLA citada en la model card: https://cdn-uploads.huggingface.co/production/uploads/640e21ef3c82bd463ee5a76d/aooU0a3DMtYmy_1IWMaIM.png

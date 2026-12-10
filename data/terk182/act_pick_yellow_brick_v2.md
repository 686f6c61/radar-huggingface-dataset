# terk182/act_pick_yellow_brick_v2

## Resumen

`terk182/act_pick_yellow_brick_v2` es una política de imitación (policy) para robótica basada en el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv 2304.13705. No es un modelo de lenguaje: es una red neuronal que mapea observaciones visuales y de estado articular a comandos de acción motora, entrenada con datos de teleoperación para una tarea concreta de manipulación. La desarrolla el usuario terk182 y se distribuye a través del ecosistema LeRobot de Hugging Face.

La tarea que resuelve es específica: coger un objeto amarillo y depositarlo en un cuenco rosa. Se entrenó con 70 episodios (44.792 fotogramas a 20 FPS) capturados con un robot `so_follower` y dos cámaras (muñeca y frontal). El modelo tiene 51.668.614 parámetros y ocupa 0,4 GB en el repositorio, lo que lo hace muy ligero para inferencia en tiempo real.

Su relevancia es la de un ejemplo reproducible de aprendizaje por imitación end-to-end: demuestra el flujo completo de LeRobot (grabación, entrenamiento, despliegue) y sirve como punto de partida para quien quiera entrenar políticas propias con el mismo pipeline. No es un modelo de propósito general ni compite con modelos de lenguaje o visión de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; consume observaciones por fotograma) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (6,), `observation.images.wrist` (3, 480, 640), `observation.images.front` (3, 480, 640) |
| Salidas | `action` (6,) |
| Robot objetivo | `so_follower` |
| Camaras | `wrist`, `front` |
| Frecuencia de datos | 20 FPS |
| Libreria | lerobot 0.6.2 |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice trozos (chunks) de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y suele elevar la tasa de éxito en tareas de manipulación. La política combina un codificador visual (procesa dos flujos de imagen de 480x640) con un transformer que fusiona estado articular y representaciones visuales para emitir vectores de acción de dimensión 6. El repositorio no detalla la configuración interna del transformer (número de capas, dimensión oculta, mecanismo de atención), por lo que esos datos quedan como no disponibles.

El entrenamiento se realizó con 40.000 pasos, batch de 16, optimizador AdamW, tasa de aprendizaje 1e-5 y semilla 1000, sobre el dataset `terk182/pick_yellow_brick_v2` (70 episodios, 44.792 fotogramas, 20 FPS, tarea "pick up the yellow object and put it in the pink bowl"). No se menciona uso de RLHF, DPO ni refuerzo; es puramente imitación supervisada a partir de teleoperación. Tampoco se documentan aumentos de datos ni composición detallada del dataset.

## Capacidades

- Control motor de un robot `so_follower` mediante predicción de acciones de 6 dimensiones a partir de estado y dos cámaras.
- Percepción visual multimodal: procesa simultáneamente imagen de muñeca e imagen frontal a 480x640.
- Ejecución de una tarea de manipulación concreta: coger un objeto amarillo y colocarlo en un cuenco rosa.
- Aprendizaje por imitación a partir de datos de teleoperación, sin necesidad de recompensas explícitas.
- Predicción de chunks de acción (varias acciones por inferencia), lo que aporta estabilidad temporal.
- Despliegue en tiempo real mediante `lerobot-rollout` con estrategia base.
- Reentrenamiento posible con `lerobot-train` sobre nuevos datasets.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües: no es un modelo generativo de texto.

## Casos de uso

- Automatización de una celda de pick-and-place: la política ejecuta la secuencia de coger el objeto amarillo y soltarlo en el cuenco rosa, adecuada para demostrar un flujo de manipulación simple en laboratorio o aula.
- Prototipado rápido de políticas con LeRobot: sirve como referencia funcional para validar la instalación, la calibración del robot `so_follower` y las dos cámaras antes de entrenar modelos propios.
- Docencia en aprendizaje por imitación: el modelo y su dataset permiten explicar el ciclo completo de teleoperación, entrenamiento y despliegue con números concretos (70 episodios, 44.792 fotogramas, 40.000 pasos).
- Benchmark interno de infraestructura: al ser ligero (51,7 M de parámetros, 0,4 GB), permite medir latencia y throughput de inferencia en distintas GPUs sin cuellos de botella de memoria.
- Base para fine-tuning en tareas similares: se puede reentrenar con `lerobot-train` sobre un dataset nuevo de la misma morfología de robot y cámaras para adaptar la política a otros objetos o recipientes.
- Demostraciones reproducibles en investigación: al estar publicado en el Hub con configuración de entrenamiento completa, facilita la comparación de variantes de ACT bajo condiciones controladas.
- Integración en pipelines de evaluación de robots: se puede lanzar con `lerobot-rollout` durante una duración fija (por ejemplo, 60 segundos) para recoger métricas de éxito en pruebas repetidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tabla de éxito vacía). No se dispone de tasas de éxito, latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros y pesos safetensors de 0,4 GB, cabe holgadamente en GPUs de consumo. No se especifica cuantización, por lo que se asume precisión completa del checkpoint.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060/4060 o superior es suficiente. Para entrenamiento con batch 16 y dos flujos de imagen a 480x640 se recomienda una GPU con 8-16 GB o más (no confirmado por el autor).
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: `lerobot-rollout` (estrategia base) según la model card; el ecosistema LeRobot es el soporte oficial. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La ejecución está pensada para tiempo real a 20-30 FPS según la configuración de cámaras del ejemplo, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| terk182/act_pick_yellow_brick_v2 | 51,7 M | ACT (imitación) | no aplica | no disponible | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | variable | ACT | no aplica | según repositorio | Hugging Face |
| Políticas Diffusion Policy | variable | difusión para robótica | no aplica | según repositorio | Hugging Face / repos académicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada, por lo que la comparación se limita a tipo de método, tamaño y disponibilidad. Cualquier comparación de tasas de éxito requeriría evaluaciones en robot real que no se han publicado.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea ("pick up the yellow object and put it in the pink bowl") y un único robot (`so_follower`); no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas en robot real, por lo que se desconoce su robustez ante cambios de iluminación, posiciones de objetos o distracciones.
- Dependencia de configuración exacta: requiere dos cámaras con los nombres `wrist` y `front` y las mismas resoluciones (480x640); desviaciones en la configuración pueden degradar el comportamiento.
- Licencia no especificada: la model card marca la licencia como "More Information Needed", lo que impide confirmar condiciones de uso comercial; conviene contactar con el autor antes de usarla en producción.
- Riesgo de sobreajuste al dataset: con solo 70 episodios y una única tarea, es probable que el modelo memorice posiciones y no generalice a variaciones no vistas.
- Sesgos: no documentados; al ser un modelo robótico, los sesgos relevantes serían de distribución de datos (posiciones, objetos, condiciones de captura) y no lingüísticos.
- Sin soporte de lenguaje ni razonamiento: no debe emplearse para tareas de texto, tool calling o agentes; su ámbito es exclusivamente el control motor.
- Idiomas no disponibles: no aplica, pero se indica por completitud.
- Fecha de creación en el Hub (2026-10-19) y bajo número de descargas (7): modelo muy reciente y con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/terk182/act_pick_yellow_brick_v2
- Dataset de entrenamiento: https://huggingface.co/datasets/terk182/pick_yellow_brick_v2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=terk182/pick_yellow_brick_v2
- Artículo ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

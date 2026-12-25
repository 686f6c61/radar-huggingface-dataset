# yrpark/pi05-robocasa365-set-up-cutting-station

## Resumen

`yrpark/pi05-robocasa365-set-up-cutting-station` es un checkpoint de política robótica (visión-lenguaje-acción, VLA) derivado de pi0.5 de openpi, ajustado mediante LoRA para una única tarea de manipulación: `SetUpCuttingStation` del conjunto de demostraciones RoboCasa365. El autor del repositorio es `yrpark`, que publica el modelo bajo la etiqueta de openpi y pi0.5, con 6,3 GB de pesos en el repositorio.

El modelo parte de `pi05_base` y añade adaptadores LoRA sobre el backbone Gemma 2B y un experto de acciones de 300M de parámetros. Se entrenó sobre 504 episodios en formato LeRobot v2.1 recogidos con un robot PandaOmron, durante 20.000 pasos con batch 64 y un schedule de learning rate coseno de 5e-5 a 5e-6 (con 1.000 pasos de warm-up) y AdamW con clipping de 1.0.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación para reproducir una política específica de RoboCasa365. Resulta útil para quien quiera evaluar el pipeline de fine-tuning de openpi con LoRA, inspeccionar el formato de checkpoints de pi0.5 o reproducir la tarea `SetUpCuttingStation` en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) pi0.5: backbone Gemma 2B con LoRA + experto de acciones de 300M |
| Parametros totales | No disponible (base pi05_base con LoRA; el repo ocupa 6,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en precisión de entrenamiento, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | No disponibles (el prompt es una descripción de tarea en texto) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint openpi (`19999/params` y `19999/assets` con estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: un modelo de lenguaje Gemma 2B que actúa como backbone de razonamiento y planificación, acoplado a un experto de acciones de 300M de parámetros que genera las acciones del robot. Sobre el backbone se aplican adaptadores LoRA, de modo que el ajuste a la tarea es paramétricamente eficiente y no reentrena los pesos completos.

Las entradas son tres cámaras (`agentview-left` como vista base, `eye-in-hand` o muñeca y `agentview-right`), un vector de estado de 16 dimensiones y un prompt textual con la descripción de la tarea. Las salidas son acciones de 12 dimensiones del formato RoboCasa, rellenadas (padding) hasta 32, con un horizonte de 50 pasos. El entrenamiento usó 504 episodios de demostraciones de RoboCasa365 para `SetUpCuttingStation` en formato LeRobot v2.1, con 20.000 pasos, batch 64, learning rate coseno de 5e-5 a 5e-6 con 1.000 pasos de warm-up y AdamW con clipping de gradiente 1.0. La configuración asociada es `pi05_robocasa_SetUpCuttingStation` dentro de `src/openpi/training/config.py` en el repositorio `tactile_base`. No se documenta en la información disponible si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generación de acciones robóticas de 12 dimensiones (rellenadas a 32) a partir de observaciones visuales y de estado.
- Control de manipulación de una sola tarea: `SetUpCuttingStation` en el entorno RoboCasa365.
- Fusión de tres vistas de cámara (izquierda, muñeca y derecha) más un vector de estado de 16 dimensiones.
- Condicionamiento por prompt textual con la descripción de la tarea.
- Planificación con horizonte de 50 pasos por inferencia.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio, matemáticas ni generación de texto libre; el modelo está especializado en control robótico.

## Casos de uso

- Reproducción de la tarea `SetUpCuttingStation` en RoboCasa365: cargar el checkpoint `19999/params` junto con `19999/assets` (estadísticas de normalización) y ejecutar la política en el simulador con la configuración `pi05_robocasa_SetUpCuttingStation`, lo que permite comparar resultados con las demostraciones originales de 504 episodios.
- Evaluación del pipeline de fine-tuning LoRA de openpi: el checkpoint sirve como referencia de un ajuste LoRA sobre Gemma 2B más experto de acciones de 300M con un schedule concreto (20.000 pasos, batch 64, lr 5e-5 a 5e-6), útil para calibrar hiperparámetros en nuevas tareas.
- Base para transferencia a otras tareas de RoboCasa365: al estar inicializado desde `pi05_base`, puede reutilizarse como punto de partida para fine-tunings en tareas relacionadas del mismo entorno con el mismo formato de observaciones y acciones.
- Estudio de fusión multimodal en políticas VLA: permite analizar cómo influyen las tres vistas (`agentview-left`, muñeca y `agentview-right`) y el vector de estado de 16 dimensiones en el rendimiento de la política.
- Integración en pipelines de investigación con LeRobot v2.1: el formato de datos y de checkpoint es compatible con el ecosistema openpi/LeRobot, lo que facilita la carga de demostraciones y la evaluación automatizada.
- Análisis de robustez y sensibilidad al prompt: al condicionarse por descripción textual de la tarea, puede usarse para medir cómo varía el comportamiento ante reformulaciones del prompt en el entorno simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 6,3 GB en precisión de entrenamiento, por lo que se requiere al menos esa cantidad de memoria más el overhead de activaciones y del experto de acciones.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del checkpoint (Gemma 2B con LoRA más experto de 300M) es plausible su ejecución en GPUs de 16-24 GB, aunque no hay confirmación en la model card.
- Cabe en GPU de consumo: no confirmado; el tamaño de 6,3 GB sugiere que podría caber en GPUs con 16 GB o más, pero no se documenta.
- Opciones de despliegue: el checkpoint está en formato openpi (`19999/params` y `19999/assets`), pensado para cargarse con el framework openpi; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/pi05-robocasa365-set-up-cutting-station` | Base pi05_base con LoRA + experto 300M | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| `pi05_base` (openpi) | Base pi0.5 (Gemma 2B + experto 300M) | No disponible | No disponible | No disponible | openpi |
| Otros checkpoints RoboCasa365 de pi0.5 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos publicados en la información proporcionada para establecer diferencias cuantitativas con alternativas.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea (`SetUpCuttingStation`) y no debe esperarse generalización a otras tareas sin fine-tuning adicional.
- Licencia no disponible: no se especifica la licencia del checkpoint, lo que impide confirmar si su uso comercial está permitido; conviene consultar la licencia de openpi y de RoboCasa365 antes de cualquier uso productivo.
- Sin benchmarks publicados: no hay métricas de éxito, tasas de finalización ni comparativas con la política base, por lo que el rendimiento real es desconocido.
- Riesgo de sobreajuste a las condiciones de recogida: los 504 episodios provienen de un único robot (PandaOmron) y de un entorno simulado concreto; el comportamiento fuera de esa distribución no está validado.
- Dependencia del formato de observaciones: requiere exactamente tres vistas de cámara, un vector de estado de 16 dimensiones y un prompt textual; cualquier desviación en el formato puede degradar la política.
- Dependencia del framework: el checkpoint está en formato openpi y no se han publicado conversiones a formatos estándar de inferencia, lo que limita su portabilidad.
- Repositorio con 0 descargas y 0 likes y creado en 2026-12-25: se trata de un artefacto de investigación sin validación comunitaria documentada.
- No se documentan sesgos, riesgos de alucinación en texto ni limitaciones multilingües porque el modelo no genera texto libre; su salida es acción motora.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-set-up-cutting-station
- openpi (framework): no se proporciona enlace en la información disponible
- RoboCasa365 (conjunto de datos y entorno): no se proporciona enlace en la información disponible
- Paper de pi0.5: no se proporciona enlace en la información disponible

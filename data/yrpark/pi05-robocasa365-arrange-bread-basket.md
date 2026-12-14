# yrpark/pi05-robocasa365-arrange-bread-basket

## Resumen

`yrpark/pi05-robocasa365-arrange-bread-basket` es un checkpoint de política robótica (vision-language-action, VLA) derivado de pi0.5, el modelo de openpi que combina un backbone de lenguaje Gemma 2B con un "action expert" de 300M parámetros para generar acciones motoras continuas a partir de observaciones visuales y una instrucción textual. El autor, `yrpark`, lo ha especializado mediante LoRA para una única tarea del benchmark RoboCasa365: `ArrangeBreadBasket`, con el robot PandaOmron.

El modelo consume tres cámaras (agentview-left, eye-in-hand y agentview-right), un vector de estado de 16 dimensiones y el prompt de la tarea, y produce acciones de 12 dimensiones (paddeadas a 32) con un horizonte de 50 pasos. Se entrenó durante 20.000 pasos con batch 64 sobre 514 episodios de demostración en formato LeRobot v2.1.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación reproducible para evaluar el ajuste fino de pi0.5 en tareas de manipulación doméstica. El repositorio ocupa 6,3 GB y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi0.5): backbone Gemma 2B + action expert de 300M parámetros, con LoRA |
| Parametros totales | No disponible (Gemma 2B + 300M action expert; el número exacto de parámetros LoRA no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el prompt es una descripción de tarea en inglés según la model card) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint openpi (`19999/params` y `19999/assets` con estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo parte de la inicialización `pi05_base` de openpi y aplica LoRA sobre el backbone Gemma 2B y el action expert de 300M parámetros. La entrada combina tres vistas de cámara (agentview-left como vista base, eye-in-hand en la muñeca y agentview-right), un vector de estado de 16 dimensiones y el texto de la tarea. La salida es una acción de 12 dimensiones del entorno RoboCasa, paddeada a 32, con horizonte de predicción de 50 pasos.

El entrenamiento se realizó sobre 514 episodios de demostración de la tarea compuesta `ArrangeBreadBasket` de RoboCasa365 con el robot PandaOmron, en formato LeRobot v2.1. Se ejecutaron 20.000 pasos con batch 64, optimizador AdamW con clipping de gradiente 1.0 y scheduler coseno de learning rate de 5e-5 a 5e-6 con 1.000 pasos de warm-up. La configuración se registra como `pi05_robocasa_ArrangeBreadBasket` en `src/openpi/training/config.py` del repositorio `tactile_base`.

## Capacidades

- Generación de acciones motoras continuas de 12 dimensiones para el robot PandaOmron en el simulador RoboCasa.
- Condicionamiento multimodal: fusión de tres vistas de cámara, estado proprioceptivo de 16 dimensiones y prompt textual de tarea.
- Ejecución de una única tarea especializada (`ArrangeBreadBasket`), no de propósito general.
- Ajuste fino mediante LoRA sobre un backbone VLA preentrenado (pi0.5).
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento explícito ni procesamiento de audio.

## Casos de uso

- Evaluación reproducible de pi0.5 en RoboCasa365: el checkpoint permite reproducir la tarea `ArrangeBreadBasket` con la configuración `pi05_robocasa_ArrangeBreadBasket` y comparar resultados frente a otras inicializaciones.
- Investigación en ajuste fino con LoRA de modelos VLA: sirve como referencia de hiperparámetros (20.000 pasos, batch 64, LR 5e-5 a 5e-6) para tareas compuestas de manipulación.
- Benchmarking de políticas robóticas: al estar entrenado sobre 514 episodios de una tarea concreta, es útil para medir la transferencia de pi0.5 a tareas domésticas de largo horizonte.
- Desarrollo de pipelines de datos LeRobot v2.1: el checkpoint y sus estadísticas de normalización (`19999/assets`) sirven para validar la integración entre openpi y el formato LeRobot.
- Estudio de fusión multimodal en robótica: las tres vistas de cámara y el estado de 16 dimensiones permiten analizar la contribución de cada modalidad en la política final.
- Prototipado en simulación antes de despliegue real: el modelo se ejecuta en el simulador RoboCasa, lo que permite validar la política sin riesgo físico antes de considerar transferencia a un PandaOmron real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 6,3 GB, lo que da una cota inferior del espacio en disco necesario; la VRAM dependerá del backbone Gemma 2B, el action expert de 300M y las tres vistas de cámara.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el checkpoint sigue el formato de openpi (`19999/params` y `19999/assets`) y se carga mediante la configuración `pi05_robocasa_ArrangeBreadBasket` de `src/openpi/training/config.py` en `tactile_base`. No se documentan opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/pi05-robocasa365-arrange-bread-basket` | Gemma 2B + 300M action expert (LoRA) | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| `pi05_base` (openpi) | Gemma 2B + 300M action expert | No disponible | No disponible | No disponible | openpi |
| Otras políticas RoboCasa365 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos públicos de rendimiento ni de licencia para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea (`ArrangeBreadBasket`) y no generaliza a otras tareas sin reentrenamiento.
- Licencia no declarada: no se especifica licencia, por lo que el uso comercial queda sin marco legal explícito.
- Idiomas no declarados: el prompt de tarea se describe en inglés en la model card; no hay evidencia de soporte multilingüe.
- Dependencia del simulador: las acciones están definidas para el entorno RoboCasa y el robot PandaOmron; la transferencia a hardware real no está documentada.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- Riesgo de alucinación motora: como política VLA, puede generar acciones fuera de distribución ante observaciones no vistas durante el entrenamiento.
- Sin benchmarks publicados: no hay métricas de éxito de la tarea que permitan evaluar su fiabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-arrange-bread-basket
- openpi (repositorio base): no disponible en la información proporcionada
- RoboCasa365: no disponible en la información proporcionada
- LeRobot: no disponible en la información proporcionada

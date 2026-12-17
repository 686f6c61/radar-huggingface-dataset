# yrpark/pi05-robocasa365-deliver-straw

## Resumen

`yrpark/pi05-robocasa365-deliver-straw` es un checkpoint de política robótica (vision-language-action) derivado de pi0.5 (openpi), ajustado mediante LoRA sobre la tarea concreta `DeliverStraw` del benchmark RoboCasa365. El modelo parte de la inicialización `pi05_base`, compuesta por un backbone Gemma 2B y un "action expert" de 300M parámetros, y se ha entrenado sobre 504 episodios de demostraciones en formato LeRobot v2.1 con el robot PandaOmron.

Su relevancia es acotada: no es un modelo de propósito general, sino una política de una sola tarea pensada para evaluación e investigación en manipulación robótica dentro del ecosistema RoboCasa/openpi. El repositorio ocupa 6,3 GB y contiene los pesos del paso 19.999 junto con las estadísticas de normalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi0.5 / openpi): backbone Gemma 2B + action expert de 300M |
| Parametros totales | No disponible (Gemma 2B + 300M action expert como componentes; el ajuste es LoRA) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la entrada de prompt es descripción de tarea en texto) |
| Licencia | No disponible |
| Formato de pesos | No disponible (estructura `19999/params` y `19999/assets` del repo; 6,3 GB en total) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: un modelo de lenguaje Gemma 2B actúa como backbone de representación multimodal y se acompaña de un action expert de 300M parámetros que genera las acciones. El ajuste se realiza con LoRA sobre ambos componentes, partiendo de `pi05_base`. Las entradas son tres vistas de cámara (`agentview-left` como base, `eye-in-hand` de muñeca y `agentview-right`), un vector de estado de 16 dimensiones y un prompt con la descripción de la tarea. Las salidas son acciones de 12 dimensiones de RoboCasa, rellenadas a 32, con un horizonte de 50 pasos.

El entrenamiento usa 504 episodios de demostraciones de la tarea `DeliverStraw` de RoboCasa365 (robot PandaOmron, formato LeRobot v2.1), durante 20.000 pasos con batch 64, learning rate coseno de 5e-5 a 5e-6 con 1.000 pasos de warm-up y AdamW con clipping 1.0. La configuración asociada es `pi05_robocasa_DeliverStraw` dentro de `tactile_base` (`src/openpi/training/config.py`). No se indica en la información disponible si hubo RLHF, DPO ni detalles sobre la composición del dataset más allá de los episodios citados.

## Capacidades

- Generación de acciones robóticas de 12 dimensiones para el robot PandaOmron en la tarea `DeliverStraw`.
- Fusión de tres vistas de cámara (base izquierda, muñeca y base derecha) con estado proprioceptivo de 16 dimensiones.
- Condicionamiento por prompt de texto con la descripción de la tarea.
- Predicción con horizonte de 50 pasos por inferencia.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general ni multilingüismo; el modelo está especializado en una única tarea de manipulación.

## Casos de uso

- Evaluación de políticas en RoboCasa365: ejecutar el checkpoint sobre el entorno `DeliverStraw` para medir tasa de éxito y comparar con otras inicializaciones o métodos de ajuste.
- Línea base para experimentos de LoRA en robótica: sirve como referencia de ajuste con 20.000 pasos y batch 64 sobre 504 episodios, útil para calibrar hiperparámetros en tareas similares.
- Investigación en vision-language-action: permite estudiar cómo un backbone Gemma 2B con action expert de 300M se adapta a una tarea concreta con tres cámaras y estado de 16 dimensiones.
- Reproducción de pipelines openpi: el checkpoint encaja en la configuración `pi05_robocasa_DeliverStraw` de `tactile_base`, por lo que puede cargarse directamente en ese framework para validar el flujo de entrenamiento e inferencia.
- Análisis de normalización y estadísticas: los archivos `19999/assets` contienen las estadísticas de normalización, útiles para depurar discrepancias entre entrenamiento e inferencia.
- Prototipado de manipulación con horizonte corto: el horizonte de 50 pasos y las acciones de 12 dimensiones (rellenadas a 32) permiten integrar el modelo en bucles de control de corta duración en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,3 GB, lo que da una cota inferior aproximada del espacio en disco necesario; la VRAM dependerá de la precisión de carga y del tamaño real de los pesos (Gemma 2B + action expert de 300M más adaptadores LoRA).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo está pensado para el framework openpi (`tactile_base`, configuración `pi05_robocasa_DeliverStraw`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/pi05-robocasa365-deliver-straw` | Gemma 2B + 300M action expert (LoRA) | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| `pi05_base` (openpi) | Gemma 2B + 300M action expert | No disponible | No disponible | No disponible | Referenciado como inicialización |
| Otros checkpoints RoboCasa365 | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- Modelo de una sola tarea: está ajustado exclusivamente a `DeliverStraw` en RoboCasa365 con PandaOmron; no se espera generalización a otras tareas ni robots.
- Licencia no disponible: no puede asumirse uso comercial sin verificar los términos del repositorio y de los componentes base (Gemma 2B y openpi).
- Sin métricas publicadas: no hay tasa de éxito ni benchmarks que permitan valorar su rendimiento real.
- Dependencia de configuración externa: requiere la configuración `pi05_robocasa_DeliverStraw` de `tactile_base` y las estadísticas de normalización de `19999/assets` para funcionar correctamente.
- Entradas específicas: espera tres vistas de cámara concretas, estado de 16 dimensiones y prompt de tarea; no es un modelo de texto general.
- Riesgo de sobreajuste a las 504 demostraciones y al simulador RoboCasa; el comportamiento fuera de distribución no está documentado.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-deliver-straw
- openpi (framework referenciado): no disponible en la información proporcionada
- RoboCasa / RoboCasa365 (benchmark referenciado): no disponible en la información proporcionada

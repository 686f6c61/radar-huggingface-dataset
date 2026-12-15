# yrpark/pi05-robocasa365-arrange-tea

## Resumen

`pi05-robocasa365-arrange-tea` es un checkpoint de política robótica de tarea única derivado de pi0.5 (proyecto openpi), ajustado mediante LoRA sobre el modelo base `pi05_base`. Lo publica el usuario `yrpark` en Hugging Face y está especializado en la tarea compuesta `ArrangeTea` del benchmark RoboCasa365, con demostraciones de un robot PandaOmron (500 episodios en formato LeRobot v2.1).

El modelo combina un backbone de lenguaje Gemma 2B (ajustado con LoRA) con un "action expert" de 300M parámetros que genera secuencias de acciones de 12 dimensiones (paddeadas a 32) con horizonte 50. Recibe tres vistas de cámara (agentview-left, eye-in-hand y agentview-right), un estado de 16 dimensiones y un prompt textual con la descripción de la tarea.

Su relevancia es acotada: no es un modelo de propósito general sino un artefacto de investigación para reproducir o extender resultados de manipulación robótica en RoboCasa365. El repositorio ocupa 6,3 GB y no incluye pipeline declarado, licencia explícita ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visuomotora pi0.5 (openpi): backbone Gemma 2B con LoRA + action expert de 300M parámetros |
| Parametros totales | No disponible (Gemma 2B base + 300M action expert; LoRA añade parámetros adicionales no cuantificados) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo publica pesos en formato `params`, presumiblemente safetensors/JAX, sin cuantizaciones alternativas) |
| Idiomas soportados | No disponible (el prompt es una descripción textual de tarea; el idioma de entrenamiento no se especifica) |
| Licencia | No disponible |
| Formato de pesos | Directorio `19999/params` (formato openpi/JAX) y `19999/assets` con estadísticas de normalización |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de openpi: un transformer de lenguaje Gemma 2B como backbone, adaptado con LoRA, acoplado a un action expert de 300M parámetros que produce las acciones. La entrada es multimodal: tres cámaras (agentview-left como vista base, eye-in-hand en la muñeca y agentview-right), un vector de estado de 16 dimensiones y un prompt de texto con la descripción de la tarea. La salida es una acción RoboCasa de 12 dimensiones paddeada a 32, con horizonte de predicción de 50 pasos.

El ajuste se realizó sobre las 500 demostraciones de la tarea compuesta `ArrangeTea` de RoboCasa365 (robot PandaOmron, LeRobot v2.1). Hiperparámetros declarados: 20.000 pasos, batch size 64, learning rate coseno de 5e-5 a 5e-6 con 1.000 pasos de warm-up, optimizador AdamW con clipping de gradiente 1.0. La configuración de entrenamiento se llama `pi05_robocasa_ArrangeTea` dentro de `src/openpi/training/config.py` en el repositorio `tactile_base`. No se mencionan datos sobre RLHF, DPO ni innovaciones técnicas adicionales más allá del uso de LoRA y del action expert.

## Capacidades

- Generación de acciones robóticas para manipulación: produce comandos de 12 dimensiones (paddeados a 32) con horizonte 50 a partir de observaciones visuales y de estado.
- Percepción multimodal con tres cámaras: agentview-left, eye-in-hand (wrist) y agentview-right.
- Condicionamiento por prompt textual: la descripción de la tarea se pasa como prompt.
- Ejecución de una tarea compuesta concreta (`ArrangeTea` en RoboCasa365) sobre robot PandaOmron.
- No se documentan capacidades de tool calling, agentes multi-paso genéricos, visión general, audio, modo de razonamiento ni multilingüismo.

## Casos de uso

- Reproducción de experimentos en RoboCasa365: cargar el checkpoint con la configuración `pi05_robocasa_ArrangeTea` de openpi para replicar la política entrenada sobre las 500 demostraciones de `ArrangeTea` y comparar con resultados publicados del benchmark.
- Evaluación de políticas visuomotoras en simulación: usar el modelo como baseline de tarea única frente a políticas de propósito general en el entorno RoboCasa365, midiendo éxito en la tarea compuesta.
- Punto de partida para fine-tuning adicional: reutilizar los pesos LoRA y el action expert como inicialización para tareas relacionadas del mismo robot PandaOmron, reduciendo el coste frente a entrenar desde `pi05_base`.
- Investigación en adaptación LoRA para robótica: analizar cómo un ajuste LoRA sobre Gemma 2B más un action expert de 300M parámetros se comporta en una tarea compuesta con 500 episodios y 20.000 pasos de entrenamiento.
- Integración en pipelines de openpi: desplegar el checkpoint en el stack de inferencia de openpi junto con las estadísticas de normalización de `19999/assets` para servir la política en bucle cerrado.
- Estudio de condicionamiento multimodal: evaluar la contribución de cada vista de cámara (agentview-left, wrist, agentview-right) y del prompt textual en el rendimiento de la tarea, ya que el modelo expone explícitamente esas entradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 6,3 GB, lo que da una cota inferior aproximada del espacio en disco de los pesos; la VRAM real depende del formato de carga y del backend de openpi.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del backbone (Gemma 2B más action expert de 300M), cabría esperar GPUs con al menos 16-24 GB de VRAM en precisión completa, pero no hay datos confirmados.
- Cabe en consumer GPU: no confirmado. No hay información sobre cuantización ni sobre despliegue en RTX 4090 u otras consumer.
- Opciones de despliegue: el stack de openpi (configuración `pi05_robocasa_ArrangeTea` en `src/openpi/training/config.py`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-robocasa365-arrange-tea (este) | Gemma 2B + LoRA + action expert 300M | No disponible | Tarea única `ArrangeTea` (RoboCasa365) | No disponible | Hugging Face (`yrpark/pi05-robocasa365-arrange-tea`) |
| pi05_base (openpi) | Gemma 2B + action expert 300M (base) | No disponible | Política generalista, punto de partida | No disponible | Repositorio openpi |
| Políticas de tarea única en RoboCasa365 | No disponible | No disponible | Tareas individuales del benchmark | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: está entrenado exclusivamente para `ArrangeTea` en RoboCasa365 con robot PandaOmron; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Licencia no especificada: no se declara licencia en el repositorio, lo que impide confirmar si el uso comercial está permitido.
- Sin pipeline declarado ni idiomas documentados: la integración con herramientas estándar de Hugging Face no está garantizada.
- Riesgo de sobreajuste al conjunto de 500 episodios: el ajuste se hizo con 20.000 pasos y batch 64 sobre una única tarea, sin datos de validación publicados.
- Dependencia del entorno de simulación: las entradas (tres cámaras, estado de 16 dimensiones, prompt) y las salidas (acción de 12 dimensiones, horizonte 50) están definidas para RoboCasa; trasladarlo a un robot físico requiere calibración y normalización adicionales.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la información disponible.
- Repositorio con 0 descargas y 1 like: no hay indicios de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-arrange-tea
- Repositorio openpi (referenciado en la model card): no disponible como enlace explícito
- Repositorio `tactile_base` (referenciado en la model card): no disponible como enlace explícito
- Benchmark RoboCasa365: no disponible como enlace explícito

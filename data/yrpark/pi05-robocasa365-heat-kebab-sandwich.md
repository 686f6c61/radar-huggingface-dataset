# yrpark/pi05-robocasa365-heat-kebab-sandwich

## Resumen

`yrpark/pi05-robocasa365-heat-kebab-sandwich` es un checkpoint de política robótica (visión-lenguaje-acción) basado en pi0.5 de OpenPI, ajustado con LoRA sobre `pi05_base` para una única tarea del benchmark RoboCasa365: preparar un sándwich de kebab caliente (`HeatKebabSandwich`). Lo publica el usuario `yrpark` y se distribuye en formato openpi/LeRobot, con un tamaño de repositorio de 6,3 GB.

El modelo combina un backbone de lenguaje Gemma 2B (con adaptadores LoRA) y un "action expert" de 300M parámetros que genera acciones de 12 dimensiones (ampliadas a 32) con un horizonte de 50 pasos. Recibe tres vistas de cámara (agentview-left, eye-in-hand y agentview-right), un estado de 16 dimensiones y el texto de la tarea como prompt.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación reproducible para evaluar el ajuste fino de pi0.5 en tareas compuestas de manipulación robótica dentro de RoboCasa365. No hay datos públicos de rendimiento ni licencia declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Visión-lenguaje-acción (VLA) pi0.5: backbone Gemma 2B con LoRA + action expert de 300M |
| Parámetros totales | No disponible (backbone Gemma 2B + action expert 300M; LoRA añade parámetros no cuantificados en la información) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (prompt de tarea en texto; idioma no especificado) |
| Licencia | No disponible |
| Formato de pesos | Formato openpi (`19999/params` y `19999/assets` con estadísticas de normalización); entrenado sobre datos LeRobot v2.1 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de OpenPI: un modelo de lenguaje Gemma 2B adaptado mediante LoRA que actúa como codificador de instrucciones y contexto visual, acoplado a un action expert de 300M parámetros que produce las acciones. La entrada consta de tres imágenes (agentview-left como cámara base, eye-in-hand en la muñeca y agentview-right), un vector de estado de 16 dimensiones y el texto descriptivo de la tarea. La salida es una acción RoboCasa de 12 dimensiones rellenada a 32, con horizonte de 50 pasos.

El ajuste se realizó sobre 503 episodios de demostraciones de la tarea compuesta `HeatKebabSandwich` de RoboCasa365 (robot PandaOmron, datos en LeRobot v2.1). El entrenamiento duró 20.000 pasos con batch de 64, tasa de aprendizaje coseno de 5e-5 a 5e-6 con 1.000 pasos de warm-up, optimizador AdamW con recorte de gradiente de 1.0. La configuración se registra como `pi05_robocasa_HeatKebabSandwich` en `src/openpi/training/config.py` del repositorio `tactile_base`. No se detalla el número total de tokens ni si hubo etapas de RLHF o DPO.

## Capacidades

- Control robótico de manipulación para una única tarea: preparar un sándwich de kebab caliente en el entorno RoboCasa365.
- Política visión-lenguaje-acción: consume tres vistas de cámara, estado proprioceptivo de 16 dimensiones y prompt textual.
- Generación de acciones continuas de 12 dimensiones con horizonte de 50 pasos.
- Ajuste específico mediante LoRA sobre el backbone de lenguaje, lo que permite reentrenar con recursos moderados.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, matemáticas ni visión fuera del dominio robótico.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación reproducible de pi0.5 en RoboCasa365: el checkpoint sirve como referencia para comparar variantes de ajuste fino (LoRA frente a ajuste completo) en la tarea `HeatKebabSandwich` con las mismas 503 demostraciones.
- Investigación en políticas de manipulación compuesta: permite estudiar cómo un VLA afronta una tarea de varios subtareas (calentar, montar, servir) con un único prompt y horizonte de 50 pasos.
- Base para ajuste fino adicional: al estar entrenado con LoRA sobre `pi05_base`, puede reutilizarse como punto de partida para otras tareas de RoboCasa365 o para experimentos de transferencia entre tareas.
- Simulación y benchmarking interno: útil en pipelines de evaluación automatizada en simulador RoboCasa, donde se mide tasa de éxito por episodio sin necesidad de hardware real.
- Estudio de fusión multimodal de cámaras: las tres vistas (base, muñeca y lateral) permiten analizar la contribución de cada cámara al rendimiento de la política.
- Reproducción de experimentos: la configuración y los pasos de entrenamiento están documentados, lo que facilita replicar el ajuste en entornos con datos LeRobot v2.1.
- No es adecuado para despliegue en producción fuera del simulador ni para tareas distintas de la entrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un backbone de 2B parámetros más un action expert de 300M suele requerir entre 6 y 12 GB en precisión FP16/BF16, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio (6,3 GB) sugiere que los pesos caben en GPUs de consumo de gama alta, pero no hay datos oficiales.
- Opciones de despliegue: el checkpoint está en formato openpi (`19999/params`, `19999/assets`) y se carga mediante la configuración `pi05_robocasa_HeatKebabSandwich` de `tactile_base`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/pi05-robocasa365-heat-kebab-sandwich` | Gemma 2B + action expert 300M | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| `pi05_base` (OpenPI) | Gemma 2B + action expert 300M | No disponible | No disponible | No disponible | Repositorio OpenPI |
| Otras políticas VLA de RoboCasa365 | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base `pi05_base`, del que este checkpoint es un ajuste LoRA para una tarea concreta. No hay datos públicos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo está entrenado para la tarea `HeatKebabSandwich`; su uso fuera de ese dominio no está justificado.
- Sin licencia declarada: no se especifican términos de uso comercial ni restricciones; debe contactarse con el autor antes de cualquier uso más allá de investigación.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de éxito ni de generalización.
- Dependencia del simulador RoboCasa365 y del robot PandaOmron: las entradas (tres cámaras, estado de 16 dimensiones) y las acciones (12 dimensiones) están fijadas a ese entorno.
- Riesgo de sobreajuste a las 503 demostraciones y a la configuración de entrenamiento (20.000 pasos, batch 64).
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni informes de terceros.
- No se documentan sesgos, comportamiento multilingüe ni robustez ante variaciones de iluminación o cámara.
- El formato de pesos (openpi) no es directamente compatible con herramientas estándar de inferencia de LLM; requiere el código de OpenPI y la configuración correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-heat-kebab-sandwich
- Repositorio OpenPI: no disponible en la información proporcionada
- Repositorio `tactile_base`: no disponible en la información proporcionada
- Benchmark RoboCasa365: no disponible en la información proporcionada

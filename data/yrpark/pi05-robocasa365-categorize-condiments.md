# yrpark/pi05-robocasa365-categorize-condiments

## Resumen

`yrpark/pi05-robocasa365-categorize-condiments` es una política robótica de un solo propósito (single-task) derivada de pi0.5, el modelo fundacional visión-lenguaje-acción (VLA) de Physical Intelligence, implementado en el framework openpi. El autor, yrpark, ha especializado el modelo base `pi05_base` mediante LoRA sobre el backbone Gemma 2B y el action expert de 300M de parámetros, entrenándolo sobre demostraciones de la tarea `CategorizeCondiments` del benchmark RoboCasa365 (robot PandaOmron, 513 episodios en formato LeRobot v2.1).

El modelo consume tres cámaras (agentview-left como base, eye-in-hand como muñeca y agentview-right), un estado de 16 dimensiones y un prompt de texto con la descripción de la tarea, y produce acciones de 12 dimensiones (rellenadas a 32) con un horizonte de 50 pasos. Es relevante porque demuestra la especialización eficiente de un VLA preentrenado a una tarea concreta de manipulación doméstica mediante LoRA, sin reentrenar el backbone completo.

El repositorio ocupa 6,3 GB y contiene los pesos en el paso 19999 junto con las estadísticas de normalización. No se ha publicado información sobre licencia, idiomas ni pipeline en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) pi0.5: backbone Gemma 2B con LoRA + action expert de 300M |
| Parametros totales | No disponible (backbone Gemma 2B + action expert 300M; solo se entrenan adaptadores LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (prompt en texto libre; probablemente ingles por el dataset) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint openpi (`19999/params` + `19999/assets` con estadisticas de normalizacion) |
| Tamano del repositorio | 6,3 GB |
| Entradas | 3 camaras (agentview-left, eye-in-hand, agentview-right), estado de 16 dimensiones, prompt de tarea |
| Salida | Accion RoboCasa de 12 dimensiones (pad a 32), horizonte 50 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de Physical Intelligence: un backbone de modelo de lenguaje Gemma 2B que procesa las observaciones visuales y el prompt textual, acoplado a un action expert de 300M de parámetros que genera las acciones continuas del robot. La especialización se realiza mediante LoRA sobre el backbone, de modo que los pesos base de `pi05_base` permanecen congelados y solo se adaptan los adaptadores de bajo rango junto con el action expert.

El entrenamiento se llevó a cabo sobre 513 episodios de la tarea compuesta `CategorizeCondiments` de RoboCasa365, en formato LeRobot v2.1, con el robot PandaOmron. Se ejecutaron 20.000 pasos con batch de 64, optimizador AdamW con clipping de gradiente 1.0 y una tasa de aprendizaje coseno de 5e-5 a 5e-6 con 1.000 pasos de warm-up. La configuración asociada es `pi05_robocasa_CategorizeCondiments` dentro de `src/openpi/training/config.py` del repositorio tactile_base. No se especifica si hubo RLHF, DPO u otras fases de ajuste.

## Capacidades

- Generación de acciones robóticas de 12 dimensiones para manipulación con el robot PandaOmron en el entorno RoboCasa.
- Percepción multimodal con tres vistas de cámara (vista base izquierda, cámara de muñeca y vista derecha) más estado propioceptivo de 16 dimensiones.
- Condicionamiento por prompt de texto: la descripción de la tarea guía la política.
- Ejecución de la tarea específica `CategorizeCondiments` (categorizar condimentos) entrenada como política de un solo propósito.
- Planificación de horizonte corto: genera secuencias de acciones con horizonte de 50 pasos.
- No se ha documentado soporte de tool calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento explícitos.

## Casos de uso

- Automatización de tareas de orden en cocina doméstica: el modelo puede ejecutar la tarea de categorizar condimentos en un entorno simulado RoboCasa como base para transferencia a robots reales, aprovechando las tres vistas de cámara para localizar y manipular los objetos.
- Investigación en políticas VLA de un solo propósito: sirve como referencia reproducible de cómo un ajuste LoRA sobre pi0.5 especializa un modelo fundacional a una tarea concreta con 513 episodios.
- Benchmarking de manipulación doméstica: permite evaluar variantes de pi0.5 en la tarea `CategorizeCondiments` de RoboCasa365 y comparar configuraciones de entrenamiento (pasos, batch, lr).
- Generación de datos sintéticos y evaluación de simulación: integrar la política en pipelines de RoboCasa para generar trayectorias etiquetadas o medir tasas de éxito de la tarea.
- Prototipado de control robótico con horizonte corto: el horizonte de 50 pasos y la salida de 12 dimensiones encajan en bucles de control a frecuencia de política donde se re-planifica periódicamente.
- Estudio de transferencia sim-a-real: al entrenarse sobre demostraciones de PandaOmron en RoboCasa, el modelo puede servir de punto de partida para fine-tuning con datos reales del mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 6,3 GB; la inferencia requiere cargar el backbone Gemma 2B más el action expert de 300M, además de las tres cámaras de entrada.
- VRAM estimada: no disponible de forma explícita. Como referencia, un backbone de 2B parámetros en precisión completa (fp32) ronda los 8 GB, y en bf16/fp16 alrededor de 4-5 GB, a lo que se suman las activaciones de visión y el action expert.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs de gama alta de consumo (RTX 4090, 24 GB) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Opciones de despliegue: el modelo se distribuye como checkpoint openpi, por lo que el despliegue se realiza con el framework openpi y la configuración `pi05_robocasa_CategorizeCondiments`. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-robocasa365-categorize-condiments (este) | Gemma 2B + action expert 300M (LoRA) | No disponible | No disponible | No disponible | Hugging Face, 6,3 GB |
| pi05_base (openpi) | Gemma 2B + action expert 300M | No disponible | No disponible | No disponible | Disponible en openpi |
| Otros checkpoints RoboCasa365 de pi0.5 | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento ni de licencia para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Es una política de un solo propósito: solo está entrenada para la tarea `CategorizeCondiments` en RoboCasa con PandaOmron; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas no disponibles: el condicionamiento textual depende del prompt de tarea; no se documenta cobertura multilingüe.
- Riesgo de sobreajuste al entorno simulado RoboCasa y a las 513 demostraciones; el rendimiento en el mundo real no está validado.
- Dependencia de tres cámaras y de un estado de 16 dimensiones: el despliegue requiere la configuración exacta de sensores del robot PandaOmron.
- No se han publicado métricas de tasa de éxito ni benchmarks, por lo que no hay evidencia cuantitativa del rendimiento.
- El checkpoint corresponde al paso 19999; no se documentan checkpoints intermedios ni curvas de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-categorize-condiments
- Framework openpi (referenciado en la model card): no disponible como enlace en la información proporcionada
- RoboCasa365 (benchmark referenciado): no disponible como enlace en la información proporcionada

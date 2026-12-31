# ssaanndd/dexjoco-gr00t-n17-faster-actexp-50k

## Resumen

`dexjoco-gr00t-n17-faster-actexp-50k` es un ajuste fino (fine-tuning) del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. El modelo está especializado en manipulación diestra sobre el benchmark DexJoCo, empleando la mano Allegro y seis tareas de un solo brazo con un espacio de acción de 22 dimensiones. El pipeline declarado es `robotics` y el repositorio contiene el modelo completo (backbone más cabeza de acción) en formato safetensors, con 3.150.152.386 parámetros y un tamaño de 12,6 GB.

La receta de entrenamiento parte de un checkpoint intermedio (`base-ddp-20k`) en el que se congela el backbone y se entrena únicamente el action expert durante 30.000 pasos adicionales con un calendario de ruido por posición al estilo FASTER (reimplementación propia del autor, usada como método de comparación). El total acumulado desde GR00T-N1.7-3B es de 50.000 pasos, y este checkpoint corresponde al paso 30.000 de su propia ejecución. No se aplican SaND warp ni inverse loss.

Su relevancia radica en que documenta una comparativa reproducible frente a las variantes `base` y `sand` de la misma colección, con batch global de 128, lo que facilita evaluar el impacto del calendario de ruido FASTER en tareas de manipulación diestra. El modelo se distribuye bajo la NVIDIA Open Model License y deriva de NVIDIA GR00T-N1.7-3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de robótica GR00T-N1.7 (backbone congelado + action expert entrenable); detalles internos no disponibles |
| Parametros totales | 3.150.152.386 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Pipeline | robotics |
| Tamano del repo | 12,6 GB |
| Batch global de entrenamiento | 128 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T-N1.7-3B, un modelo fundacional orientado a robótica y control de manipuladores. En este ajuste fino se congela el backbone y se entrena exclusivamente el módulo de acción (action expert), una estrategia de bajo coste computacional que preserva las representaciones del modelo base mientras adapta la cabeza de acción al dominio DexJoCo.

El entrenamiento parte del checkpoint `base-ddp-20k` y añade 30.000 pasos con un calendario de ruido por posición inspirado en FASTER (reimplementación propia del autor, empleada como método de comparación). No se utilizan SaND warp ni inverse loss. El cómputo acumulado desde GR00T-N1.7-3B alcanza los 50.000 pasos, con un batch global de 128. El repositorio incluye los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento (rutas locales sustituidas por relativas). No se dispone de información sobre el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Control robótico de manipulación diestra: genera acciones de 22 dimensiones para la mano Allegro en tareas de un solo brazo.
- Especialización en el benchmark DexJoCo, con seis tareas de manipulación diestra.
- Ajuste fino sobre el backbone congelado de GR00T-N1.7-3B, lo que conserva las capacidades del modelo base en percepción y planificación robótica.
- Compatibilidad con el ecosistema GR00T: las configuraciones y estadísticas de normalización se distribuyen en el repositorio.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo; se trata de un modelo de robótica.
- No se mencionan modos especiales como thinking mode, visión o audio en la información disponible.

## Casos de uso

- Investigación en manipulación diestra: utilizar el checkpoint como referencia para comparar el efecto del calendario de ruido FASTER frente a las variantes `base` y `sand` de la misma colección en las seis tareas de DexJoCo.
- Reproducción de experimentos: al incluir `experiment_cfg/` y `processor/` con las estadísticas de normalización, permite reproducir el pipeline de evaluación sobre DexJoCo con la mano Allegro.
- Desarrollo de políticas de control para brazos robóticos: el modelo produce acciones de 22 dimensiones que pueden integrarse en bucles de control de un solo brazo en entornos simulados.
- Benchmarking de métodos de ajuste fino: sirve como punto de comparación para medir el impacto de entrenar solo el action expert con el backbone congelado frente a ajustes completos.
- Base para transferencia a nuevas tareas de manipulación: al partir de GR00T-N1.7-3B, puede reajustarse con datos propios de un manipulador con mano diestra.
- Evaluación de estrategias de ruido en difusión de acciones: el calendario por posición al estilo FASTER es un objeto de estudio replicable con este checkpoint.
- Integración en pipelines de simulación robótica: el formato safetensors y las configuraciones GR00T facilitan su carga en entornos de evaluación estandarizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 3.150.152.386 parámetros y pesos safetensors de 12,6 GB, la inferencia en precisión completa requeriría del orden de 12-13 GB de VRAM solo para los pesos, más memoria para activaciones y el entorno de simulación.
- GPU recomendadas: no disponibles; por tamaño, cabría esperar GPUs de gama alta (A100, H100) o consumer de gama alta (RTX 4090), pero no se confirma en la documentación.
- Compatibilidad con GPU consumer: no confirmada; el tamaño del repositorio (12,6 GB) sugiere que podría caber en GPUs con 16 GB o más en precisión reducida, sin datos oficiales.
- Opciones de despliegue: no se documentan frameworks de serving (vLLM, llama.cpp, Ollama, TGI) para este modelo de robótica; se distribuye en safetensors con configuraciones GR00T.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-faster-actexp-50k | 3.150.152.386 | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (`ssaanndd`) |
| nvidia/GR00T-N1.7-3B (base) | no disponible | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (NVIDIA) |
| Variantes `base` y `sand` de la colección DexJoCo | no disponible | no disponible | no disponible | NVIDIA Open Model License | Colección del autor en Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en robótica: no es un modelo de lenguaje y no debe esperarse generación de texto, razonamiento general ni capacidades multilingües.
- Dominio muy restringido: entrenado únicamente sobre DexJoCo, con la mano Allegro y seis tareas de un solo brazo (acción de 22 dimensiones); su generalización fuera de ese entorno no está documentada.
- Licencia NVIDIA Open Model License: existen restricciones y condiciones de uso comercial que deben revisarse antes de desplegar en producción.
- Dependencia del código SaND: aunque esta variante concreta usa el calendario FASTER, el autor advierte que cargar las variantes SaND requiere el código del action head de SaND, que se publicará con el paper.
- Riesgo de sobreajuste al benchmark: al ser un ajuste fino sobre seis tareas concretas, el rendimiento puede no transferirse a manipuladores o entornos distintos.
- Sin resultados de benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la información disponible.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni informes de uso en producción.
- Fecha de creación y actualización del repositorio: 2026-12-31, según los metadatos del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-faster-actexp-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

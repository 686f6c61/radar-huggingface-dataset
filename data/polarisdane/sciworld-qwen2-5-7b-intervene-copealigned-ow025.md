# PolarisDane/sciworld-qwen2.5-7b-intervene-copealigned-ow025

## Resumen

sciworld-qwen2.5-7b-intervene-copealigned-ow025 es un checkpoint de investigación publicado por el usuario PolarisDane, derivado del modelo Qwen2.5-7B-Instruct y entrenado sobre el entorno SciWorld (un benchmark de mundos científicos interactivos para agentes). El nombre indica un experimento de tipo "intervene-forecast" alineado con CoPE (Chain of Preference Optimization o una variante de alineación de preferencias, no especificada en la model card) y ejecutado en 8 GPU. No se trata de un modelo base nuevo, sino de pesos fusionados (merged) resultantes de un proceso de RL o ajuste fino sobre el modelo Qwen original.

El repositorio contiene únicamente pesos en formato safetensors, organizados en ramas por paso de entrenamiento (step_50, step_100, step_150, step_200). Los shards de FSDP fueron eliminados, por lo que el modelo no puede reanudar entrenamiento desde estos pesos. El tamaño del repositorio es de 60,9 GB, coherente con múltiples revisiones de un modelo de 7B parámetros en precisión de 16 bits.

La relevancia de este checkpoint es limitada y de carácter experimental: no hay pipeline declarado, no se especifican licencia ni idiomas, y no se han publicado resultados de benchmarks. Está orientado a investigadores que quieran reproducir o analizar el efecto de la alineación CoPE en tareas de agente sobre SciWorld, más que a un uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7B (aproximado, según modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-7B-Instruct soporta hasta 32 768 tokens; no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos fusionados; sin shards FSDP) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct, un transformer decoder-only con atención causal estándar y 7 000 millones de parámetros. Sobre esta base, el autor ha aplicado un proceso de entrenamiento por pasos (step_50 a step_200) en el entorno SciWorld, un conjunto de tareas de agente con observaciones textuales y acciones discretas. El nombre del run sugiere una variante "intervene-forecast" con alineación CoPE, probablemente un método de optimización de preferencias o de predicción de intervenciones, aunque la model card no detalla el algoritmo ni la composición del dataset.

No se especifican el número de tokens de entrenamiento, la mezcla de datos, ni si hubo RLHF, DPO o alguna otra técnica de alineación. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La única información operativa es que el entrenamiento se ejecutó en 8 GPU y que los pesos publicados son fusionados, sin posibilidad de reanudar el entrenamiento.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen2.5-7B-Instruct.
- Ejecución de tareas de agente en entornos interactivos tipo SciWorld: observación, planificación y selección de acciones.
- Posible soporte de tool calling y function calling, siempre que el modelo base lo conserve tras el ajuste (no confirmado en la model card).
- Razonamiento multi-paso orientado a la resolución de tareas científicas simuladas.
- Capacidades multilingües del modelo base, no verificadas ni declaradas para este checkpoint.
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Investigación en agentes RL: el checkpoint permite analizar la evolución del comportamiento entre los pasos 50, 100, 150 y 200 en tareas de SciWorld, comparando curvas de éxito y estrategias de intervención.
- Reproducción de experimentos de alineación CoPE: útil para validar si la alineación de preferencias mejora la selección de acciones en entornos con recompensa dispersa.
- Evaluación de "intervene-forecast": se puede usar para estudiar la capacidad del modelo de predecir el efecto de una intervención antes de ejecutarla, un caso concreto dentro de SciWorld.
- Baseline para comparativas de ajuste fino: sirve como referencia frente a otros checkpoints del mismo modelo base entrenados con distintos algoritmos.
- Análisis de degradación o deriva: al disponer de varias revisiones, se puede medir cómo cambia la perplejidad o la tasa de éxito a medida que avanza el entrenamiento.
- Docencia y divulgación: ejemplo práctico de cómo se publican pesos fusionados de un run de RL sin posibilidad de reanudación, útil para discutir buenas prácticas de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 14-16 GB para los pesos, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB (estimaciones basadas en el tamaño de 7B, no confirmadas para este checkpoint).
- GPU recomendadas: A100 40 GB, H100 80 GB o RTX 4090 24 GB para fp16 sin cuantizar; RTX 3090 24 GB también es suficiente en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (con cuantización) y GPUs con 16 GB o más en 8 bits.
- Opciones de despliegue: transformers (cargando la revisión concreta con `revision='step_200'`), vLLM, TGI y llama.cpp si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sciworld-qwen2.5-7b-intervene-copealigned-ow025 | 7B | no disponible | no disponible | Hugging Face, solo safetensors | Checkpoint experimental, sin benchmarks |
| Qwen2.5-7B-Instruct | 7B | 32 768 tokens | Apache 2.0 (modelo base) | Hugging Face, amplia variedad de formatos | Modelo base de referencia, con benchmarks publicados |
| Qwen2.5-7B | 7B | 32 768 tokens | Apache 2.0 | Hugging Face | Versión preentrenada sin ajuste de instrucciones |
| Modelos de agente similares (p. ej. variantes de AgentGym) | 7B | variable | variable | Hugging Face | No se dispone de datos concretos en la información proporcionada |

La comparativa directa con alternativas de la misma categoría (agentes entrenados en SciWorld) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No se declara licencia: el uso comercial es incierto y requiere contactar con el autor o asumir los términos del modelo base Qwen2.5-7B-Instruct (Apache 2.0), sin garantía.
- No se especifican idiomas soportados ni se han validado capacidades multilingües tras el ajuste.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por el ajuste en un dominio estrecho como SciWorld.
- Sesgos conocidos del modelo base Qwen2.5, no evaluados en este checkpoint.
- Los pesos son fusionados y los shards FSDP fueron eliminados: no es posible reanudar el entrenamiento ni auditar el proceso completo.
- No hay benchmarks publicados, por lo que no se puede afirmar que el ajuste mejore al modelo base en tareas generales.
- El repositorio ocupa 60,9 GB debido a múltiples revisiones; la descarga completa puede ser costosa.
- Sin pipeline declarado ni tarjeta de modelo completa: la integración en producción requiere validación manual.
- El nombre del modelo sugiere un experimento de investigación, no un artefacto listo para despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/PolarisDane/sciworld-qwen2.5-7b-intervene-copealigned-ow025
- Repositorio de entrenamiento mencionado: Agentgym-RL-H100 (documento docs/INTERVENE_FORECAST_COPE_ALIGNED.md, no se proporciona URL directa)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.

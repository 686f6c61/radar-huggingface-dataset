# ssaanndd/dexjoco-x-gr00t-n17-sand-temporal-47k5

## Resumen

`dexjoco-x-gr00t-n17-sand-temporal-47k5` es un checkpoint de robótica publicado por el usuario `ssaanndd`, resultado de un fine-tuning del modelo base `nvidia/GR00T-N1.7-3B` sobre el benchmark DexJoCo-X con la mano Inspire y tres tareas de manipulación diestra con acciones de 12 dimensiones. El modelo es un sistema de vision-language-action (VLA) orientado a generar trayectorias de acción para robots manipuladores, no un modelo de lenguaje generativo de propósito general.

La variante concreta combina la receta denominada "sand-47k5" con un calendario temporal aplicado sobre grupos de chunks de 4 pasos, entrenada durante 47.500 pasos con batch global de 128 en una única GPU. El checkpoint corresponde al paso final de su propia ejecución (`checkpoint-47500`) e incluye backbone y cabeza de acción completos en formato safetensors. Es relevante como referencia experimental reproducible frente a sus baselines emparejados (`base-47k5` y `sand-47k5`), aunque su carga requiere código específico de la cabeza de acción SaND, pendiente de publicación con el paper.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) derivada de NVIDIA GR00T-N1.7-3B; backbone + cabeza de acción SaND con calendario temporal sobre chunks de 4 pasos |
| Parámetros totales | no disponible (el nombre del modelo base indica 3B, no verificado en el repo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors (tamaño del repo: 12,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo de robótica de tipo vision-language-action que combina un backbone multimodal con una cabeza de acción que predice comandos motores. Sobre esa base, el autor aplica un fine-tuning específico para DexJoCo-X con la mano Inspire y tres tareas, con un espacio de acción de 12 dimensiones. La receta "sand-47k5" añade un calendario temporal sobre grupos de chunks de 4 pasos, lo que sugiere una modulación de la pérdida o del muestreo temporal a lo largo del entrenamiento.

El entrenamiento se realizó durante 47.500 pasos con batch global de 128 en una sola GPU, y el checkpoint publicado es el estado final de esa ejecución. El repositorio incluye los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en entrenamiento, con rutas locales convertidas a relativas. No se dispone de información sobre el número de tokens, la composición del dataset ni el uso de RLHF o DPO, que en este tipo de modelos de robótica no aplican del mismo modo que en LLM.

## Capacidades

- Generación de acciones de manipulación diestra en 12 dimensiones para la mano Inspire en el entorno DexJoCo-X.
- Ejecución de tres tareas específicas del benchmark DexJoCo-X (no se detallan cuáles).
- Predicción de chunks de acción con estructura temporal de 4 pasos gracias al calendario temporal de la variante SaND.
- Integración con el pipeline de GR00T: configuraciones de experimento y estadísticas de normalización incluidas en el repo.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes o multilingüismo; el pipeline declarado es exclusivamente `robotics`.

## Casos de uso

- Evaluación comparativa de recetas de fine-tuning en robótica: el checkpoint sirve como punto final de la variante SaND con calendario temporal, pensado para compararse contra `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` y `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` en las mismas condiciones de pasos y batch.
- Investigación en manipulación diestra con mano Inspire: permite reproducir políticas de 12-D de acción sobre las tres tareas de DexJoCo-X y analizar el efecto del calendario temporal en grupos de chunks de 4 pasos.
- Estudio de chunking temporal en políticas VLA: al aplicar un schedule sobre grupos de 4 pasos, el modelo es útil para medir cómo afecta la estructura temporal de la predicción a la estabilidad de la política.
- Base para fine-tuning posterior en entornos con la misma morfología de mano: al ser un checkpoint completo (backbone + cabeza), puede reentrenarse en tareas adicionales de DexJoCo-X o en dominios cercanos.
- Referencia para reproducibilidad de experimentos: el repo incluye `experiment_cfg/` y `processor/` con estadísticas de normalización, lo que facilita replicar exactamente el preprocesado en una evaluación externa.
- Punto de partida para ablaciones de la cabeza SaND: al requerir el código específico de la cabeza de acción, el checkpoint permite aislar el efecto de esa cabeza frente a la cabeza estándar de GR00T en igualdad de pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 12,6 GB en safetensors, lo que da una cota inferior aproximada del peso en memoria en precisión de almacenamiento, pero no se especifica la precisión de los pesos ni el pico de memoria en ejecución.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una única GPU, sin especificar el modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan. La carga requiere el código de la cabeza de acción SaND (pendiente de publicación con el paper), además de las utilidades de GR00T para `experiment_cfg/` y `processor/`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Variante | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-temporal-47k5` | GR00T-N1.7-3B | SaND + calendario temporal | 47.500 | NVIDIA Open Model License | Hugging Face (0 descargas) |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | GR00T-N1.7-3B | Fine-tuning plano | 47.500 | NVIDIA Open Model License | Hugging Face (misma colección) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | GR00T-N1.7-3B | SaND sin calendario temporal | 47.500 | NVIDIA Open Model License | Hugging Face (misma colección) |
| `nvidia/GR00T-N1.7-3B` | — | Modelo base | no disponible | NVIDIA Open Model License | Hugging Face |

Los tres checkpoints de `ssaanndd` comparten base, benchmark, pasos y batch, por lo que la comparación aísla el efecto de la receta (base frente a SaND, y SaND con o sin calendario temporal). No se dispone de métricas de rendimiento para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en DexJoCo-X con la mano Inspire y tres tareas; no es un modelo general y no se espera que generalice fuera de ese dominio sin reentrenamiento.
- La carga requiere el código de la cabeza de acción SaND, que el autor indica que se publicará junto con el paper; sin ese código el checkpoint no es utilizable de forma directa.
- No se han publicado métricas de éxito ni benchmarks, por lo que no es posible evaluar su rendimiento frente a los baselines sin ejecutar la evaluación.
- El modelo es un derivado de `nvidia/GR00T-N1.7-3B` y queda sujeto a la NVIDIA Open Model License, con las restricciones de uso comercial que establezca dicho acuerdo; conviene revisar el texto completo antes de cualquier despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual, no un laboratorio verificado; no hay evidencia externa de validación.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma, ya que el pipeline es de robótica y no de generación de texto.
- El tamaño de parámetros no está verificado en el repo; el sufijo "3B" proviene únicamente del nombre del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-temporal-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline `base-47k5`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Baseline `sand-47k5`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

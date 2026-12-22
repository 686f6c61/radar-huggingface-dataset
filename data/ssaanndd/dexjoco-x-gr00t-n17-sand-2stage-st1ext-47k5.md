# ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-st1ext-47k5

## Resumen

`dexjoco-x-gr00t-n17-sand-2stage-st1ext-47k5` es un ajuste fino (fine-tuning) del modelo fundacional de robótica **NVIDIA GR00T-N1.7-3B**, publicado por el usuario `ssaanndd`. El modelo está especializado en manipulación diestra sobre el benchmark **DexJoCo-X** con la mano Inspire y tres tareas de 12 dimensiones de acción, y forma parte de una colección experimental que compara variantes base frente a variantes con la técnica SaND.

Se trata de un checkpoint de investigación (14 descargas, 0 likes, creado en diciembre de 2026) pensado para reproducir experimentos de ajuste fino en robótica, no como un modelo listo para producción. La receta emplea un ajuste en dos etapas con la configuración "Stage-1" (tau independiente 0,5, warp congelado, inverse desactivado) extendida 20.000 pasos adicionales, acumulando 47.500 pasos de entrenamiento desde el modelo base con un batch global de 128.

Su relevancia radica en que documenta de forma explícita la receta, los pasos acumulados y las estadísticas de normalización, lo que facilita la comparación controlada contra las variantes emparejadas de la misma colección. El repositorio ocupa 6,9 GB e incluye el modelo completo (backbone y cabeza de acción) en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (backbone + cabeza de acción de GR00T-N1.7; tipo transformer no confirmado) |
| Parametros totales | No disponible (el nombre del modelo base sugiere ~3B, dato no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo de robótica, no de lenguaje) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,9 GB |
| Pipeline | robotics |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Batch global de entrenamiento | 128 |
| Pasos acumulados | 47.500 (checkpoint 20.000 de su propia ejecución) |

## Arquitectura y entrenamiento

El modelo deriva de **NVIDIA GR00T-N1.7-3B**, un modelo fundacional para robótica que combina un backbone y una cabeza de acción. El ajuste fino se realizó sobre el benchmark **DexJoCo-X** con la mano Inspire y tres tareas de manipulación diestra con acciones de 12 dimensiones. La receta corresponde a la configuración "Stage-1" (tau independiente 0,5, warp congelado, inverse desactivado) extendida con 20.000 pasos adicionales, alcanzando 47.500 pasos acumulados desde el modelo base con un batch global de 128.

La variante `sand` incorpora la técnica SaND en la cabeza de acción, cuyo código se publicará junto con el artículo asociado. El repositorio incluye las carpetas `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento (con rutas locales reemplazadas por relativas). No se dispone de información sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, dado que se trata de un modelo de robótica y no de lenguaje.

## Capacidades

- Control robótico de manipulación diestra: genera acciones de 12 dimensiones para la mano Inspire en las tres tareas de DexJoCo-X.
- Ajuste fino sobre el modelo fundacional GR00T-N1.7-3B, heredando su backbone de percepción y su cabeza de acción.
- Variante con SaND en la cabeza de acción (requiere el código de SaND, pendiente de publicación con el artículo).
- Reproducibilidad experimental: incluye configuraciones y estadísticas de normalización en `experiment_cfg/` y `processor/`.
- No disponible: generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües o modos de razonamiento. El pipeline declarado es exclusivamente `robotics`.

## Casos de uso

- Reproducción de experimentos de manipulación diestra: el checkpoint permite replicar la receta Stage-1 extendida sobre DexJoCo-X con la mano Inspire y comparar los resultados frente a las variantes emparejadas (`base-47k5` y `sand-47k5`) de la misma colección.
- Investigación en técnicas de ajuste fino para robótica: sirve como punto de partida para estudiar el efecto de SaND en la cabeza de acción frente al ajuste fino convencional de GR00T-N1.7.
- Evaluación comparativa controlada: al compartir pasos acumulados (47.500) y batch global (128) con las variantes base, permite aislar el impacto de la variante `sand` en el rendimiento sobre DexJoCo-X.
- Desarrollo de políticas de agarre con mano Inspire: el modelo produce acciones de 12 dimensiones adecuadas para tareas de manipulación diestra en entornos simulados del benchmark.
- Base para ajustes finos adicionales: al incluir el modelo completo (backbone + cabeza de acción) en safetensors, puede reutilizarse como inicialización para nuevas tareas o configuraciones de mano.
- Docencia y formación en robótica basada en modelos fundacionales: la documentación explícita de la receta y las estadísticas de normalización facilita su uso como ejemplo didáctico de pipelines de ajuste fino en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es de 6,9 GB en safetensors, pero no se confirma el número de parámetros ni el pico de memoria en inferencia).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el pipeline es `robotics` y requiere el código de GR00T y, para la variante SaND, el código de SaND pendiente de publicación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-st1ext-47k5` (este) | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (14 descargas) |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (colección del autor) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (colección del autor) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | ~3B (según nombre, no verificado) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |

Las tres variantes de `ssaanndd` comparten pasos acumulados (47.500) y batch global (128), por lo que la comparación entre ellas aísla el efecto de la receta Stage-1 extendida y de SaND. No se dispone de métricas de rendimiento publicadas para ninguna de ellas.

## Limitaciones y advertencias

- Modelo de investigación con muy baja adopción (14 descargas, 0 likes) y sin métricas de rendimiento publicadas; no apto para producción sin evaluación propia.
- Requiere el código de la cabeza de acción de SaND para cargar las variantes `sand`, y dicho código aún no está publicado (pendiente del artículo).
- Licencia NVIDIA Open Model License: es necesario revisar sus términos antes de cualquier uso comercial o redistribución.
- El repositorio incluye rutas locales reemplazadas por relativas en `experiment_cfg/` y `processor/`, lo que puede requerir ajustes para su carga en otros entornos.
- Especialización muy estrecha: solo cubre tres tareas de DexJoCo-X con la mano Inspire y acciones de 12 dimensiones; no es un modelo generalista.
- No se dispone de información sobre sesgos, riesgo de alucinación (en el sentido de comportamiento fuera de distribución en robótica), limitaciones de contexto ni idioma, al no ser un modelo de lenguaje.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-st1ext-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Variante base emparejada: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Variante sand emparejada: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

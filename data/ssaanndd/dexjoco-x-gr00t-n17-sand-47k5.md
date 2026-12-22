# ssaanndd/dexjoco-x-gr00t-n17-sand-47k5

## Resumen

`dexjoco-x-gr00t-n17-sand-47k5` es un checkpoint de NVIDIA GR00T-N1.7-3B afinado (full fine-tune) por el usuario `ssaanndd` sobre el benchmark de manipulación diestra DexJoCo-X, usando la mano Inspire y 3 tareas con acciones de 12 dimensiones (12-D action). El modelo pertenece a la familia GR00T N1.7 de NVIDIA, orientada a robótica generalista y manipulación diestra, y se distribuye en formato safetensors con un tamaño de repositorio de 6,9 GB.

La particularidad de esta variante es la receta SaND (inverse PCA con beta 0,02 y warp `sine_soft`) combinada con un fine-tune completo desde GR00T-N1.7-3B en una sola ejecución de 47.500 pasos, con batch global de 128 y el mismo esquema de learning rate que la variante base-47k5. El checkpoint publicado corresponde al paso 47.500 de su propia ejecución e incluye backbone y action head.

Es relevante porque documenta una comparación controlada entre fine-tuning estándar (`base`) y fine-tuning con SaND (`sand`) sobre el mismo modelo base y presupuesto de pasos, lo que permite aislar el efecto de la receta SaND en tareas de manipulación diestra. La carga de las variantes SaND requiere el código del action head de SaND, que el autor indica que se publicará junto con el paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (backbone + action head), no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | no disponible (el nombre del modelo base indica 3B, pero no se verifica en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | nvidia-open-model-license (other) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,9 GB |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Pipeline | robotics |
| Pasos de entrenamiento | 47.500 (checkpoint final de su ejecución) |
| Batch global | 128 |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de NVIDIA GR00T-N1.7-3B, un modelo de robótica para manipulación diestra. El checkpoint incluye tanto el backbone como el action head, y se entrenó sobre DexJoCo-X con la mano Inspire en 3 tareas y acciones de 12 dimensiones. El entrenamiento se realizó en una sola ejecución de 47.500 pasos con batch global de 128 y el mismo esquema de learning rate que la variante base-47k5.

La innovación técnica destacable es la receta SaND, que aplica inverse PCA con beta 0,02 y un warp `sine_soft` sobre las acciones, combinada con el fine-tune completo. El repositorio incluye `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento (con rutas locales reemplazadas por relativas). La nomenclatura del autor es `{benchmark}-gr00t-n17-{base|sand}-{variant}-{cumulative steps}`, donde `base` indica fine-tuning plano de GR00T-N1.7 y `sand` indica fine-tuning con SaND.

## Capacidades

- Manipulación diestra robótica: predicción de acciones de 12 dimensiones para la mano Inspire en 3 tareas de DexJoCo-X.
- Control de robot basado en el pipeline de GR00T N1.7 (backbone + action head).
- Fine-tuning completo del modelo base, no solo del action head.
- Capacidades de texto, visión, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada (el pipeline es `robotics`).
- No se documentan modos de razonamiento, visión ni audio en la model card.

## Casos de uso

- Evaluación comparativa de recetas de fine-tuning: el checkpoint sirve para comparar directamente el efecto de SaND frente a la variante `base-47k5` del mismo autor sobre DexJoCo-X, con el mismo presupuesto de pasos y batch.
- Investigación en manipulación diestra: permite reproducir y analizar el rendimiento de GR00T-N1.7-3B en tareas con la mano Inspire y acciones de 12-D, usando las estadísticas de normalización incluidas en `processor/`.
- Punto de partida para nuevos fine-tunes: al ser un full fine-tune con backbone y action head, puede servir como inicialización para adaptar el modelo a otras tareas de manipulación con manos diestras.
- Benchmarking de políticas robóticas: útil para medir el impacto de transformaciones de acción (inverse PCA, warp `sine_soft`) en el espacio de acciones de 12-D.
- Reproducción de experimentos: las configuraciones en `experiment_cfg/` permiten reconstruir el entorno de entrenamiento y evaluación del autor.
- Integración en pipelines de robótica simulada: el modelo puede cargarse en frameworks compatibles con GR00T para evaluar políticas en entornos simulados de DexJoCo-X.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es de 6,9 GB en safetensors, pero no se confirma el número de parámetros ni la VRAM necesaria).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la model card; la carga de las variantes SaND requiere el código del action head de SaND, que el autor indica que se publicará con el paper.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-x-gr00t-n17-sand-47k5 | no disponible (base 3B según nombre) | no disponible | no disponible | nvidia-open-model-license | Hugging Face (18 descargas) |
| ssaanndd/dexjoco-x-gr00t-n17-base-47k5 | no disponible | no disponible | no disponible | nvidia-open-model-license | Hugging Face (mismo autor, baseline emparejado) |
| nvidia/GR00T-N1.7-3B | 3B (según nombre) | no disponible | no disponible | nvidia-open-model-license | Hugging Face (modelo base) |

La comparativa principal es frente a la variante `base-47k5` del mismo autor, que usa fine-tuning plano de GR00T-N1.7 sin SaND y el mismo presupuesto de 47.500 pasos, lo que permite aislar el efecto de la receta SaND.

## Limitaciones y advertencias

- La carga de las variantes SaND requiere el código del action head de SaND, que aún no está publicado (el autor indica que se liberará con el paper).
- El modelo está restringido a robótica y manipulación diestra; no se documentan capacidades de texto, visión ni multilingüismo.
- Licencia `nvidia-open-model-license`: el uso está sujeto a los términos de NVIDIA, que deben revisarse antes de uso comercial.
- El checkpoint es el resultado de un fine-tune específico sobre DexJoCo-X con la mano Inspire y 3 tareas; su generalización a otras manos, tareas o entornos no está documentada.
- No hay resultados de benchmarks publicados en la información disponible, por lo que no se puede verificar el rendimiento frente a la variante base.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo base.
- El modelo tiene muy poca adopción (18 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline emparejado: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

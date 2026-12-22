# ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-sine-elbo-47k5

## Resumen

`dexjoco-x-gr00t-n17-sand-2stage-sine-elbo-47k5` es un modelo de robótica basado en NVIDIA GR00T-N1.7-3B, afinado por el usuario `ssaanndd` sobre el conjunto de datos DexJoCo-X para manipulación diestra con la mano Inspire y tres tareas con acciones de 12 dimensiones. El modelo combina un backbone preentrenado de GR00T con una cabeza de acción específica denominada SaND, entrenada mediante una receta de dos etapas con ponderación ELBO y decodificación sinusoidal.

El checkpoint publicado corresponde al paso 20000 de su propia ejecución, con 47.500 pasos acumulados desde el modelo base GR00T-N1.7-3B y un tamaño de lote global de 128. Se distribuye en formato safetensors con un tamaño de repositorio de 6,9 GB e incluye las configuraciones `experiment_cfg/` y `processor/` con las estadísticas de normalización empleadas durante el entrenamiento.

Su relevancia radica en que forma parte de una colección de ablaciones controladas (variantes `base` y `sand` con los mismos pasos acumulados) que permiten comparar el efecto de la cabeza SaND frente al ajuste fino estándar de GR00T en tareas de manipulación diestra. La carga de las variantes SaND requiere el código de la cabeza de acción, pendiente de publicación junto con el artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (backbone) con cabeza de acción SaND; detalles internos no disponibles |
| Parametros totales | No disponible (el nombre del modelo base indica 3B, no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors (modelo completo: backbone + cabeza de acción) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B y añade una cabeza de acción SaND sobre el backbone. El entrenamiento se realizó sobre DexJoCo-X con la mano Inspire, en tres tareas con espacio de acción de 12 dimensiones. La receta empleada es `sand-2stage-sine-47k5` con ponderación ELBO, un esquema de dos etapas y decodificación sinusoidal.

El checkpoint publicado es el paso 20000 de la ejecución propia, que corresponde a 47.500 pasos acumulados desde GR00T-N1.7-3B, con lote global de 128. El repositorio incluye `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento, con las rutas locales sustituidas por relativas. La nomenclatura del autor distingue variantes `base` (ajuste fino simple de GR00T-N1.7) y `sand` (con SaND), lo que permite comparar ambas frente a baselines emparejados con los mismos pasos acumulados.

## Capacidades

- Control robótico de manipulación diestra: genera acciones de 12 dimensiones para la mano Inspire en las tres tareas de DexJoCo-X.
- Política visuomotora: hereda del backbone GR00T-N1.7 la capacidad de mapear observaciones a acciones, aunque no se detallan las modalidades de entrada en la información disponible.
- Evaluación comparativa: diseñado para compararse con las variantes `base` y `sand` de la misma colección en igualdad de pasos acumulados.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingües: no disponible; el pipeline es de robótica, no de texto.
- Modo de pensamiento, visión o audio: no disponible.

## Casos de uso

- Investigación en manipulación diestra: usar el checkpoint como política de referencia para evaluar el efecto de la cabeza SaND frente al ajuste fino estándar de GR00T en las tres tareas de DexJoCo-X.
- Ablaciones controladas: comparar directamente con `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` y `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5`, que comparten pasos acumulados, para aislar la contribución de la receta de dos etapas y la ponderación ELBO.
- Reproducción de experimentos: el repositorio incluye `experiment_cfg/` y `processor/` con las estadísticas de normalización, lo que facilita reproducir la inferencia con las mismas transformaciones de entrada.
- Desarrollo de código de cabeza de acción: sirve como caso de prueba para integrar el código SaND cuando se publique con el artículo, ya que la carga de esta variante lo requiere.
- Punto de partida para ajuste fino adicional: al ser un modelo completo (backbone + cabeza) en safetensors, puede reutilizarse como inicialización para nuevas tareas de manipulación con la mano Inspire.
- Benchmarking interno de políticas robóticas: emplearlo como línea base en pipelines de evaluación de robótica con acciones de 12 dimensiones y lote global de 128 como referencia de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 6,9 GB en safetensors, lo que da una cota inferior aproximada del espacio en disco, pero no se confirma el número de parámetros ni la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la carga de las variantes SaND requiere el código de la cabeza de acción, pendiente de publicación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Pasos acumulados | Variante | Licencia |
|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-sine-elbo-47k5` | GR00T-N1.7-3B | 47k5 (paso 20000 propio) | SaND, 2 etapas, sine, ELBO | NVIDIA Open Model License |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | GR00T-N1.7-3B | 47k5 | Ajuste fino simple | NVIDIA Open Model License |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | GR00T-N1.7-3B | 47k5 | SaND | NVIDIA Open Model License |

Los tres modelos comparten modelo base, conjunto de datos y pasos acumulados, por lo que la comparación entre ellos aísla la receta de entrenamiento. No se dispone de resultados de rendimiento publicados para ninguna de las variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en tres tareas de DexJoCo-X con la mano Inspire y acciones de 12 dimensiones; no se documenta generalización a otras tareas, morfologías o espacios de acción.
- La carga de esta variante SaND requiere el código de la cabeza de acción, que se publicará con el artículo; sin él, el checkpoint no es directamente utilizable.
- La licencia NVIDIA Open Model License impone condiciones específicas para uso comercial; es necesario revisar el acuerdo antes de desplegar en producción.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir del nombre del modelo base.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución; al ser un modelo de robótica, los riesgos se refieren a fallos de política en entornos físicos.
- El modelo tiene 14 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se especifican los idiomas soportados ni la longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-2stage-sine-elbo-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline `base`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Baseline `sand`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

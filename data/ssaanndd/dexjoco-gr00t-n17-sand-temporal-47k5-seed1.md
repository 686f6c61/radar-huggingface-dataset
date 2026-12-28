# ssaanndd/dexjoco-gr00t-n17-sand-temporal-47k5-seed1

## Resumen

`dexjoco-gr00t-n17-sand-temporal-47k5-seed1` es un fine-tune completo del modelo base `nvidia/GR00T-N1.7-3B` de NVIDIA, publicado por el usuario `ssaanndd` en Hugging Face con fecha del 28 de diciembre de 2026. El modelo está orientado a robótica y, en concreto, a manipulación diestra con la mano Allegro sobre el banco de pruebas DexJoCo: seis tareas de un solo brazo con espacio de acción de 22 dimensiones. La pipeline declarada es `robotics` y los pesos se distribuyen en formato safetensors.

La receta combina un ajuste fino completo (backbone y cabeza de acción) con el método SaND (PCA inversa con beta 0.02 y deformación `sine_soft`) y una planificación temporal sobre grupos de chunks de 4 pasos. El entrenamiento se extendió durante 47.500 pasos con tamaño de lote global de 128 en una única GPU, semilla 1. El ID de la variante (`sand-temporal-47k5`) codifica los ejes del experimento: método SaND, planificación temporal y pasos acumulados.

Su relevancia es acotada pero concreta: se trata de un checkpoint experimental reproducible que documenta la nomenclatura y la comparación contra las líneas base emparejadas (`dexjoco-gr00t-n17-base-47k5` y `dexjoco-gr00t-n17-sand-47k5`). El repositorio ocupa 12,6 GB e incluye además las carpetas `experiment_cfg/` y `processor/` con la configuración de GR00T y las estadísticas de normalización empleadas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política robótica basada en el modelo fundacional GR00T-N1.7 (backbone + cabeza de acción); tipo exacto de backbone no disponible |
| Parametros totales | 3B indicados en el nombre del modelo base (`nvidia/GR00T-N1.7-3B`); recuento exacto del checkpoint no verificado |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (pipeline de robótica; sin información sobre idiomas) |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `nvidia/GR00T-N1.7-3B`, un modelo fundacional de robótica con un backbone de aproximadamente 3.000 millones de parámetros y una cabeza de acción específica para control. En este checkpoint se ha realizado un ajuste fino completo, es decir, tanto el backbone como la cabeza de acción se han actualizado, a diferencia de una adaptación mediante LoRA o adaptadores. La tarea de destino es DexJoCo con la mano Allegro, que modela seis tareas de un solo brazo y genera acciones de 22 dimensiones.

La receta de entrenamiento introduce dos componentes diferenciados: SaND, con parámetro de PCA inversa de 0,02 y deformación `sine_soft`, y una planificación temporal aplicada sobre grupos de chunks de 4 pasos. El entrenamiento se llevó a cabo durante 47.500 pasos con lote global de 128 y semilla 1 sobre una única GPU. El checkpoint publicado corresponde al paso final (`checkpoint-47500`). No hay información disponible sobre el número de tokens, la composición del conjunto de datos más allá de su referencia a DexJoCo, ni sobre si se utilizó RLHF o DPO.

## Capacidades

- Generación de acciones robóticas continuas de 22 dimensiones para control de una mano diestra (Allegro) en tareas de un solo brazo.
- Ejecución de seis tareas específicas del banco DexJoCo para las que fue fine-tuneado.
- Predicción por chunks de acción con planificación temporal sobre grupos de 4 pasos.
- Integración en pipelines de robótica en formato safetensors, con configuración y estadísticas de normalización incluidas en el repositorio (`experiment_cfg/`, `processor/`).
- Capacidades de generación de texto, razonamiento, código, matemáticas o visión: no disponibles o no evaluadas en la información proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento especial (thinking): no disponible.

## Casos de uso

- Evaluación comparativa de métodos de adaptación: el checkpoint sirve como variante experimental de SaND frente a la línea base `dexjoco-gr00t-n17-base-47k5`, permitiendo cuantificar el efecto de la receta sobre las seis tareas de DexJoCo en una configuración idéntica de pasos y lote.
- Investigación en manipulación diestra: reproducción de experimentos con la mano Allegro y acciones de 22 dimensiones, útil para estudiar el impacto de la planificación temporal sobre chunks de 4 pasos.
- Reproducción de experimentos con semilla fija: el uso de la semilla 1 y del paso exacto 47.500 permite reconstruir resultados de ablación dentro del mismo conjunto de variantes del autor.
- Desarrollo de políticas de control en simulador: al incluir las estadísticas de normalización en `processor/`, el checkpoint puede cargarse en el pipeline de evaluación de GR00T para validar el rendimiento en el entorno DexJoCo.
- Pruebas de transferencia sim-to-real en un solo brazo: el espacio de acción de 22 dimensiones y la referencia a una mano Allegro lo acercan a configuraciones de hardware real, aunque la validación real no está documentada.
- Línea base para futuros fine-tunes: los pesos completos permiten partir de este checkpoint como inicialización para nuevas tareas de manipulación con el mismo espacio de acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de éxito en las seis tareas de DexJoCo, ni cifras de latencia, throughput o cualquier otro indicador cuantitativo. Tampoco hay comparativas numéricas declaradas frente a `dexjoco-gr00t-n17-base-47k5` o `dexjoco-gr00t-n17-sand-47k5`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,6 GB en safetensors, pero el tamaño exacto de pesos no está verificado y no se debe inferir a partir del tamaño del repositorio.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye en safetensors con configuración de GR00T, lo que sugiere carga mediante la pila de GR00T; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y dada la naturaleza robótica no son opciones estándar.
- Latencia y throughput: no disponibles.
- El entrenamiento se realizó en una única GPU con lote global de 128, lo que indica un perfil hardware modesto para el ajuste fino, aunque no se especifica el modelo de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-gr00t-n17-sand-temporal-47k5-seed1` | 3B (base no verificado) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| `ssaanndd/dexjoco-gr00t-n17-base-47k5` | 3B (base no verificado) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (referenciado) |
| `ssaanndd/dexjoco-gr00t-n17-sand-47k5` | 3B (base no verificado) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (referenciado) |
| `nvidia/GR00T-N1.7-3B` | 3B | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |

La comparación entre las variantes se apoya en la nomenclatura declarada por el autor: `base` frente a `sand` y la planificación temporal. Ninguna de ellas incluye cifras de rendimiento publicadas.

## Limitaciones y advertencias

- El checkpoint está especializado en seis tareas concretas de DexJoCo con mano Allegro; no es un modelo generalista y su uso fuera de ese dominio no está validado.
- La carga de las variantes SaND requiere el código de la cabeza de acción SaND, que según la model card se publicará junto con el artículo; hasta entonces no puede reproducirse la inferencia completa.
- La licencia es la NVIDIA Open Model License, con término `other`; su uso comercial está sujeto a las condiciones del acuerdo de NVIDIA enlazado por el autor.
- No hay métricas de evaluación publicadas, por lo que no es posible cuantificar el éxito de las tareas ni comparar objetivamente con las líneas base.
- El autor advierte de que `experiment_cfg/` y `processor/` contienen rutas locales reemplazadas por relativas, lo que puede requerir ajustes al cargar el modelo.
- El modelo base pertenece a una familia reciente (GR00T-N1.7) y el checkpoint se publicó el mismo día de su creación, con cero descargas y cero likes; la estabilidad y madurez de la receta no están contrastadas por la comunidad.
- Los sesgos conocidos, la tasa de alucinación y las limitaciones idiomáticas no están documentados porque el pipeline es robótico.
- No se ha verificado el recuento de parámetros; conviene no inferir tamaño de pesos ni requisitos de VRAM a partir del tamaño del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-temporal-47k5-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia ENVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Variante base referenciada: `ssaanndd/dexjoco-gr00t-n17-base-47k5` (enlace no proporcionado)
- Variante Sand referenciada: `ssaanndd/dexjoco-gr00t-n17-sand-47k5` (enlace no proporcionado)
- Artículo SaND: pendiente de publicación según la model card (enlace no disponible)

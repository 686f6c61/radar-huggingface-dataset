# ssaanndd/dexjoco-x-gr00t-n17-sand-headthenfull-47k5

## Resumen

`dexjoco-x-gr00t-n17-sand-headthenfull-47k5` es un ajuste fino (fine-tuning) del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. El modelo está especializado en manipulación diestra sobre el benchmark DexJoCo-X con la mano Inspire y tres tareas de 12 dimensiones de acción. El repositorio contiene el modelo completo (backbone más cabeza de acción) en formato safetensors, con un tamaño de 12,6 GB.

La receta de entrenamiento parte de un checkpoint previo (`sand-headonly-40k`), descongela el backbone y realiza un ajuste fino completo de 7.500 pasos adicionales con una tasa de aprendizaje de 1e-5 con decaimiento coseno hasta cero, lo que suma 47.500 pasos acumulados desde GR00T-N1.7-3B. El tamaño de lote global fue de 128.

La relevancia de esta ficha radica en que documenta una variante experimental ("sand") que requiere código específico de cabeza de acción (SaND), aún no publicado, para su carga. El modelo deriva de GR00T-N1.7-3B y su uso está sujeto a la NVIDIA Open Model License. El modelo tiene 11 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de NVIDIA GR00T-N1.7-3B, modelo fundacional de robótica) |
| Parametros totales | No disponible (el modelo base se denomina GR00T-N1.7-3B, pero el conteo de parámetros del ajuste no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,6 GB |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Pipeline | robotics |
| Tareas | 3 tareas de manipulación diestra (12-D action) con mano Inspire |
| Pasos de entrenamiento acumulados | 47.500 (checkpoint-7500 del run propio) |
| Tamano de lote global | 128 |
| Tasa de aprendizaje | 1e-5 con decaimiento coseno hasta 0 |

## Arquitectura y entrenamiento

El modelo se construye sobre NVIDIA GR00T-N1.7-3B, un modelo fundacional de robótica de NVIDIA. La información disponible no detalla la arquitectura interna del backbone (transformer, MoE, híbrida, etc.), por lo que este dato se considera no disponible. El ajuste fino se realiza sobre el modelo completo: backbone más cabeza de acción, ambos incluidos en el checkpoint final (`checkpoint-7500`).

El proceso de entrenamiento parte de un checkpoint intermedio denominado `sand-headonly-40k`, en el que se descongela el backbone y se aplica un ajuste fino completo durante 7.500 pasos adicionales con tasa de aprendizaje 1e-5 y decaimiento coseno hasta cero. El total acumulado desde GR00T-N1.7-3B es de 47.500 pasos. El tamaño de lote global utilizado fue de 128. La variante "sand" requiere código específico de cabeza de acción (SaND) que, según la model card, se publicará junto con el artículo correspondiente. El repositorio incluye las carpetas `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento, con rutas locales reemplazadas por relativas.

## Capacidades

- Manipulación diestra robótica: el modelo está especializado en tareas de manipulación con la mano Inspire sobre el benchmark DexJoCo-X.
- Acciones de 12 dimensiones: genera comandos de acción de 12-D, adecuados para el control de una mano diestra con múltiples articulaciones.
- Ejecución de tres tareas específicas: el ajuste cubre tres tareas del benchmark DexJoCo-X, no un rango general de tareas.
- Integración con el ecosistema GR00T: compatible con las configuraciones y estadísticas de normalización de GR00T incluidas en el repositorio.
- Carga completa del modelo: el checkpoint incluye backbone y cabeza de acción, por lo que no requiere ensamblar componentes por separado.
- No se dispone de información sobre capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo, ya que el pipeline es exclusivamente de robótica.

## Casos de uso

- Investigación en manipulación diestra: el modelo sirve como punto de partida para experimentos de manipulación con la mano Inspire sobre DexJoCo-X, comparando la variante "sand" frente a las líneas base `base` y `sand` de la misma colección.
- Reproducción de experimentos de ajuste fino: al incluir `experiment_cfg/` y `processor/` con las estadísticas de normalización, permite reproducir el pipeline de entrenamiento y evaluación en un entorno local.
- Comparación de métodos de cabeza de acción: la nomenclatura de la colección (`base` frente a `sand`) facilita comparar el efecto de la técnica SaND frente al ajuste fino estándar de GR00T-N1.7.
- Evaluación de políticas robóticas en simulación: el modelo puede desplegarse en entornos simulados compatibles con GR00T para medir tasas de éxito en las tres tareas entrenadas.
- Desarrollo de código de cabeza de acción: al requerir el código SaND (pendiente de publicación), el modelo actúa como referencia para validar implementaciones de la cabeza de acción.
- Base para ajustes posteriores: el checkpoint completo (backbone más cabeza) puede servir como inicialización para nuevos ajustes finos en tareas relacionadas de manipulación diestra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 12,6 GB en safetensors, pero no se especifica el conteo de parámetros ni la precisión de los pesos, por lo que no se puede estimar con rigor la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se especifican en la información proporcionada. El modelo sigue el pipeline de robótica de GR00T, por lo que el despliegue dependerá del stack de GR00T y del código SaND pendiente de publicación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-headthenfull-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (11 descargas) |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License (derivado) | Hugging Face (referenciado en la model card) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License (derivado) | Hugging Face (referenciado en la model card) |
| `nvidia/GR00T-N1.7-3B` | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (modelo base) |

La comparativa se limita a los modelos de la misma colección y al modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas externas.

## Limitaciones y advertencias

- Dependencia de código no publicado: la carga de las variantes "sand" requiere el código de cabeza de acción SaND, que según la model card se publicará con el artículo; hasta entonces el modelo no es directamente utilizable sin ese código.
- Especialización estrecha: el ajuste cubre únicamente tres tareas de DexJoCo-X con la mano Inspire y acciones de 12-D; no es un modelo generalista de robótica.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero no se dispone de información sobre el comportamiento del modelo en tareas fuera de distribución.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: el uso está sujeto a la NVIDIA Open Model License; es necesario revisar los términos del acuerdo antes de cualquier uso comercial.
- Caveat para producción: el modelo tiene 11 descargas y 0 likes, lo que indica un uso muy limitado y sin validación comunitaria; no se recomienda su uso en producción sin una evaluación propia.
- El conteo de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-headthenfull-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Baseline `base`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Baseline `sand`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5

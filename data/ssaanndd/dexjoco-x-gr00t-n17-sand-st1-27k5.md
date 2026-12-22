# ssaanndd/dexjoco-x-gr00t-n17-sand-st1-27k5

## Resumen

`dexjoco-x-gr00t-n17-sand-st1-27k5` es un checkpoint de robótica derivado de `nvidia/GR00T-N1.7-3B`, publicado por el usuario `ssaanndd` en Hugging Face. Se trata de un ajuste fino (fine-tuning) completo del modelo base de NVIDIA sobre el conjunto de datos DexJoCo-X, orientado a manipulación diestra con la mano Inspire y 3 tareas con acciones de 12 dimensiones (12-D action). El pipeline declarado es `robotics` y los pesos se distribuyen en formato safetensors con un total de 3.461.309.604 parámetros (aproximadamente 3,46 mil millones) y un tamaño de repositorio de 6,9 GB.

El modelo emplea una receta de entrenamiento en dos etapas denominada SaND: la etapa 1 parte de `base-20k` (fine-tuning completo de 20k pasos), congela el backbone y entrena únicamente la cabeza de acción con un tau independiente de 0,5 durante 7,5k pasos. El checkpoint publicado corresponde al paso 7500 de su propia ejecución, con 27k5 pasos acumulados desde `GR00T-N1.7-3B`, y un tamaño de lote global de 128. Incluye el modelo completo (backbone más cabeza de acción) junto con los directorios `experiment_cfg/` y `processor/` que contienen las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento.

Su relevancia radica en que sirve como punto de comparación experimental reproducible frente a las variantes base y SaND del mismo autor (por ejemplo, `dexjoco-x-gr00t-n17-base-47k5` y `dexjoco-x-gr00t-n17-sand-47k5`), y en que documenta de forma explícita la receta de entrenamiento, el número de pasos acumulados y el formato de pesos. No obstante, la carga de las variantes SaND requiere el código de la cabeza de acción de SaND, que según la model card se publicará junto con el artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es `nvidia/GR00T-N1.7-3B`; la model card no detalla la arquitectura interna) |
| Parametros totales | 3.461.309.604 (aproximadamente 3,46B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, no de lenguaje) |
| Licencia | `nvidia-open-model-license` (etiqueta `license: other` en el Hub) |
| Formato de pesos | safetensors (modelo completo: backbone + cabeza de acción) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo; únicamente indica que deriva de `nvidia/GR00T-N1.7-3B` y que el checkpoint contiene el backbone y la cabeza de acción. El entrenamiento sigue una receta en dos etapas llamada SaND: la etapa 1 parte de `base-20k` (fine-tuning completo de 20k pasos) con el backbone congelado y entrena la cabeza de acción con un tau independiente de 0,5 durante 7,5k pasos. El checkpoint publicado es el paso 7500 de esa ejecución, lo que supone 27k5 pasos acumulados desde el modelo base `GR00T-N1.7-3B`. El tamaño de lote global empleado es 128.

El ajuste se realizó sobre DexJoCo-X con la mano Inspire y 3 tareas con acciones de 12 dimensiones (12-D action). El repositorio incluye los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento, con las rutas locales sustituidas por rutas relativas. La model card advierte de que cargar las variantes SaND requiere el código de la cabeza de acción de SaND, que se publicará junto con el artículo. No se dispone de información sobre el número de tokens, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Manipulación diestra en robótica: ajustado para 3 tareas de DexJoCo-X con la mano Inspire y acciones de 12 dimensiones.
- Política de acción (action head): genera acciones de 12-D a partir de observaciones, según la receta de entrenamiento descrita.
- Integración con el ecosistema GR00T: incluye `experiment_cfg/` y `processor/` con configuraciones y estadísticas de normalización listas para usar.
- Compatibilidad con la receta SaND: pensado para cargarse con el código de la cabeza de acción de SaND (pendiente de publicación).
- Generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes y capacidades multilingües: no disponibles (el pipeline es `robotics` y la model card no declara estas capacidades).

## Casos de uso

- Evaluación comparativa de recetas de fine-tuning: el checkpoint sirve como punto de referencia frente a las variantes `base-47k5` y `sand-47k5` del mismo autor, permitiendo medir el efecto de SaND y del número de pasos acumulados en las mismas 3 tareas de DexJoCo-X.
- Manipulación diestra con mano Inspire: el modelo está ajustado específicamente para acciones de 12 dimensiones con esta mano, por lo que es adecuado para experimentos de agarre y manipulación fina en entornos simulados de DexJoCo-X.
- Reproducción de experimentos: al incluir `experiment_cfg/` y `processor/` con las estadísticas de normalización, facilita la reproducción de la configuración de entrenamiento en un entorno GR00T.
- Investigación en políticas robóticas: útil para estudiar el efecto de congelar el backbone y entrenar solo la cabeza de acción con un tau independiente de 0,5.
- Base para nuevos ajustes finos: al ser un modelo completo (backbone + cabeza de acción) en safetensors, puede servir como punto de partida para fine-tuning adicional en tareas relacionadas.
- Validación de pipelines de despliegue robótico: permite probar la carga del checkpoint en el stack de GR00T y verificar la integración con el código de SaND una vez publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 3,46B parámetros en safetensors ocupa 6,9 GB en el repositorio; la VRAM necesaria en inferencia dependerá de la precisión y del código de carga de GR00T, que no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (la model card no menciona vLLM, llama.cpp, Ollama ni TGI; la carga requiere el stack de GR00T y, para las variantes SaND, el código de la cabeza de acción de SaND).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-sand-st1-27k5` (este) | 3,46B | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License (derivado) | Hugging Face (mencionado en la model card) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License (derivado) | Hugging Face (mencionado en la model card) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | 3B (según nombre) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para ninguno de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica de forma directa al ser un modelo de robótica; no se documenta.
- Limitaciones de contexto o idioma: no disponibles; el modelo no declara idiomas soportados.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License; es necesario revisar los términos del enlace oficial antes de cualquier uso comercial.
- Dependencia de código externo: cargar las variantes SaND requiere el código de la cabeza de acción de SaND, que según la model card se publicará junto con el artículo; sin él, el checkpoint puede no ser utilizable.
- Alcance limitado: ajustado únicamente a 3 tareas de DexJoCo-X con la mano Inspire y acciones de 12-D; no se garantiza su generalización a otras tareas, manos o entornos.
- Reproducibilidad: las rutas locales de `experiment_cfg/` y `processor/` se sustituyeron por rutas relativas, lo que puede requerir ajustes al cargar el modelo.
- Estado del checkpoint: corresponde al paso 7500 de su propia ejecución (27k5 acumulados), no necesariamente al mejor checkpoint de la receta.
- Popularidad baja: 16 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-st1-27k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Variante base de comparación (mencionada en la model card): https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Variante SaND de comparación (mencionada en la model card): https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5

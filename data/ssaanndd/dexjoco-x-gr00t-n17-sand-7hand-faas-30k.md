# ssaanndd/dexjoco-x-gr00t-n17-sand-7hand-faas-30k

## Resumen

`dexjoco-x-gr00t-n17-sand-7hand-faas-30k` es un ajuste fino (fine-tune) completo del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. El modelo está especializado en manipulación diestra (dexterous manipulation) sobre el benchmark DexJoCo-X, cubriendo 7 manos diestras y 3 tareas con un espacio de acciones de 32 dimensiones. La variante `sand` incorpora la receta SaND, que utiliza slots de acción alineados por función (FAAS, function-aligned action slots) y una fase inicial de 10 000 pasos con tau independiente de 0,5.

Se trata de un modelo de robótica (pipeline `robotics`) orientado a la generación de acciones motoras a partir de observaciones, no a la generación de texto. El checkpoint publicado corresponde al paso 30 000 de su propia ejecución (batch global de 128, semilla 42) y contiene el modelo completo: backbone más cabeza de acción, en formato safetensors. El repositorio ocupa 12,6 GB e incluye las configuraciones de entrenamiento (`experiment_cfg/`) y las estadísticas de normalización (`processor/`).

Su relevancia radica en que explora una receta de ajuste fino reproducible sobre un modelo base abierto de NVIDIA para robótica, con nomenclatura y baselines emparejados (`base` frente a `sand`) que permiten comparar el efecto de SaND. No obstante, la carga de las variantes SaND requiere el código de la cabeza de acción, que según la model card se publicará junto con el artículo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de robótica basado en NVIDIA GR00T-N1.7 (backbone + cabeza de acción); detalles internos no disponibles |
| Parametros totales | No disponible (el nombre del modelo base indica 3B, pero no se confirma el recuento en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, no de lenguaje) |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robótica de NVIDIA, y se ajusta de forma completa (full fine-tune) sobre el benchmark DexJoCo-X. La configuración cubre 7 manos diestras y 3 tareas, con un espacio de acción de 32 dimensiones. La receta SaND emplea slots de acción alineados por función (FAAS) y una primera fase de 10 000 pasos con tau independiente de 0,5, seguida de entrenamiento hasta 30 000 pasos con semilla 42 y batch global de 128.

El checkpoint publicado es el modelo final de la ejecución (`checkpoint-30000`), incluyendo backbone y cabeza de acción. El repositorio incluye `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento, con rutas locales sustituidas por relativas. La nomenclatura `{benchmark}-gr00t-n17-{base|sand}-{variant}-{cumulative steps}` permite comparar esta variante `sand` con los baselines `base` (ajuste fino plano de GR00T-N1.7) de la misma colección. No se dispone de información sobre el número de tokens, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generación de acciones motoras para manipulación diestra en robótica (espacio de acción de 32 dimensiones).
- Especialización en 7 manos diestras y 3 tareas del benchmark DexJoCo-X.
- Integración con el pipeline de robótica de Hugging Face (`pipeline_tag: robotics`).
- Uso de slots de acción alineados por función (FAAS) mediante la receta SaND.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales como thinking, visión o audio.

## Casos de uso

- Evaluación de manipulación diestra en simulación: el modelo puede ejecutarse sobre las 3 tareas de DexJoCo-X con 7 manos diestras para medir tasas de éxito frente a los baselines `base` de la misma colección.
- Comparación controlada de recetas de ajuste fino: al existir variantes `base` y `sand` con el mismo presupuesto de pasos (30 000) y semilla (42), permite aislar el efecto de SaND en el rendimiento.
- Investigación en espacios de acción de alta dimensión: el espacio de 32-D con slots FAAS sirve para estudiar cómo estructurar acciones en tareas de destreza.
- Reproducción de experimentos: las configuraciones en `experiment_cfg/` y las estadísticas de normalización en `processor/` permiten reconstruir el pipeline de entrenamiento y evaluación.
- Desarrollo de políticas robóticas específicas: como punto de partida para ajustes posteriores en tareas de manipulación con manos diestras.
- Integración en pipelines de investigación con GR00T: el checkpoint completo (backbone + cabeza de acción) en safetensors puede cargarse en el ecosistema GR00T siempre que se disponga del código de la cabeza de acción SaND.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 12,6 GB en safetensors, pero no se confirma el recuento de parámetros ni la VRAM necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el pipeline es `robotics`; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.
- Nota: la carga de las variantes SaND requiere el código de la cabeza de acción, que se publicará con el artículo, lo que condiciona el despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-x-gr00t-n17-sand-7hand-faas-30k | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (0 descargas, 0 likes) |
| nvidia/GR00T-N1.7-3B (modelo base) | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| Variantes `base` de la colección dexjoco-x-gr00t-n17 | No disponible | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (misma colección) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en robótica: no es un modelo de lenguaje y no debe usarse para generación de texto.
- Requiere el código de la cabeza de acción SaND para cargarse; dicho código no está incluido y se publicará con el artículo.
- El alcance del recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo base.
- Licencia NVIDIA Open Model License: es necesario revisar sus términos antes de cualquier uso comercial o redistribución.
- Sin resultados de benchmarks publicados: no hay evidencia cuantitativa del rendimiento en la información disponible.
- Sin información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma.
- El modelo tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- Es un ajuste fino derivado de NVIDIA GR00T-N1.7-3B; su uso está sujeto a la licencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-7hand-faas-30k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.

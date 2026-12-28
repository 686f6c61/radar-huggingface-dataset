# ssaanndd/dexjoco-gr00t-n17-sand-temporal-actexp-50k-seed1

## Resumen
`dexjoco-gr00t-n17-sand-temporal-actexp-50k-seed1` es un checkpoint de robótica dexteromanipulacion publicado por el usuario `ssaanndd`, obtenido al ajustar el modelo base `nvidia/GR00T-N1.7-3B` sobre el benchmark DexJoCo (mano Allegro, 6 tareas de un solo brazo con acciones de 22 dimensiones). El ajuste sigue la receta `sand-temporal-actexp-50k` con semilla 1 y corresponde a 50.000 pasos acumulados desde el modelo base, de los cuales 30.000 pertenecen a la etapa de action-expert propia de esta ejecución (checkpoint final `checkpoint-30000`).

El modelo resuelve el problema de generar secuencias de acción motoras de alta dimensión para manipulación diestra, combinando un backbone preentrenado de robótica con una cabeza de acción especializada. Es relevante como evidencia reproducible: incluye las estadísticas de normalización y configuración originales del entrenamiento (`experiment_cfg/` y `processor/`), además de una nomenclatura consistente que permite compararlo contra las variantes `base` y con otros seeds de la misma colección.

La variante `sand` incorpora el método SaND en la cabeza de acción y requiere el código específico de esa cabeza (pendiente de publicación con el artículo). No se dispone de resultados de benchmarks ni de datos de idiomas en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; se infiere del modelo base GR00T-N1.7 (robótica, visión-lenguaje-acción) y de una cabeza de acción adicional ("action head") |
| Parametros totales | No disponible (el tamaño del repo es 12.6 GB, sin verificar el recuento de parámetros) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`) |
| Formato de pesos | Safetensors (modelo completo: backbone + cabeza de acción) |

## Arquitectura y entrenamiento
El modelo es un fine-tune del checkpoint `nvidia/GR00T-N1.7-3B` orientado a la tarea de robótica `pipeline_tag: robotics`. La información publicada indica que se entrena el modelo completo (backbone más cabeza de acción) con batch size global de 128, sobre DexJoCo con mano Allegro, con 6 tareas de un solo brazo y acciones de 22 dimensiones. El estado guardado corresponde al paso final de la ejecución (`checkpoint-30000`), que suma 50.000 pasos acumulados partiendo de GR00T-N1.7-3B.

La receta `sand-temporal-actexp-50k` introduce el componente SaND en la etapa de action-expert. El repositorio incluye los ficheros `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización empleadas durante el entrenamiento (con rutas locales reescritas a relativas). La carga de las variantes SaND requiere el código de la cabeza de acción específico de SaND, que según la model card se publicará junto con el artículo. No se detallan en la información disponible la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Generación de acciones motoras dexteromanipulación para mano Allegro en 6 tareas de un solo brazo (representación de acciones de 22 dimensiones según la model card).
- Ajuste específico sobre el benchmark DexJoCo, orientado a la ejecución de políticas de control para manipulación diestra.
- Modelo multimodal de robótica (backbone tipo visión-lenguaje-acción heredado de GR00T-N1.7-3B), aunque no se detallan las modalidades concretas en la información proporcionada.
- Variante experimental `sand`: introduce el método SaND en la cabeza de acción, con receta `temporal-actexp-50k` y semilla 1.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes autónomos ni capacidades multilingües en la información disponible.

## Casos de uso
- Reentrenamiento reproducible de políticas dexteromanipulación: el repositorio aporta `experiment_cfg/` y `processor/` con la configuración y las estadísticas de normalización, lo que permite reproducir o continuar el entrenamiento desde el paso 30.000 en este benchmark concreto.
- Evaluación controlada de SaND frente a GR00T-N1.7 estándar: la nomenclatura de la colección (`base` / `sand`) y la semilla fija permiten comparaciones directas frente a las líneas base emparejadas del mismo autor.
- Investigación en manipulación con mano Allegro de 22-DoF: el ajuste se centra en 6 tareas de un solo brazo y acciones de 22 dimensiones, lo que lo hace adecuado como punto de partida en pipelines de simulación con DexJoCo.
- Ablación de recetas de action-expert: la variante `temporal-actexp-50k` sirve para estudiar el efecto de la receta temporal sobre el entrenamiento de la cabeza de acción en 30.000 pasos.
- Reproducción con múltiples semillas: al estar etiquetado como `seed1`, resulta útil para medir varianza entre ejecuciones junto con los demás checkpoints de la colección.
- Base para despliegue en investigación robótica: los pesos completos (backbone + cabeza de acción) se publican en safetensors, lo que facilita integrarlos en un pipeline de evaluación o de control en laboratorio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito ni métricas de DexJoCo para este checkpoint; únicamente describe la configuración de entrenamiento (50.000 pasos acumulados, 30.000 en la etapa de action-expert, batch global 128, semilla 1).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (la model card advierte que el recuento de parámetros no está verificado y no se debe inferir tamaño de pesos ni VRAM a partir de él).
- GPU recomendadas: no disponibles; el modelo base GR00T-N1.7-3B sugiere un perfil de inferencia de gama alta, pero no hay datos concretos en la información proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no documentadas; los pesos se distribuyen en safetensors y, en el caso de las variantes SaND, la carga requiere el código de la cabeza de acción específico, aún no publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dexjoco-gr00t-n17-sand-temporal-actexp-50k-seed1` (este modelo) | No disponible | No disponible | No publicado | NVIDIA Open Model License | Hugging Face (`ssaanndd`) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | No disponible en la información (el identificador sugiere 3B, sin verificar) | No disponible | No disponible | NVIDIA Open Model License (según la model card) | Hugging Face (`nvidia`) |
| Otras variantes de la misma colección (`base` vs `sand`, otras semillas) | No disponible | No disponible | No publicado | NVIDIA Open Model License | Hugging Face (`ssaanndd`) |

No se dispone de datos comparativos adicionales frente a otros modelos de robótica dexteromanipulación en la información proporcionada.

## Limitaciones y advertencias
- La model card indica explícitamente que las variantes SaND necesitan el código de la cabeza de acción de SaND para cargarse, y que dicho código aún no está publicado (llegará con el artículo). Hasta entonces, este checkpoint no es utilizable fuera del entorno de entrenamiento del autor.
- Restricción de licencia: es un modelo derivado de NVIDIA GR00T-N1.7-3B y se rige por la NVIDIA Open Model License; conviene revisar sus términos antes de cualquier uso comercial o redistribución.
- Ámbito muy restringido: ajuste sobre 6 tareas concretas de DexJoCo con mano Allegro y acciones de 22 dimensiones; no hay evidencia de generalización fuera de ese conjunto.
- Ausencia total de métricas: no se publican resultados de benchmarks, curvas de entrenamiento ni comparativas con las líneas base; no se puede verificar su rendimiento a partir de la información disponible.
- Recuento de parámetros y tamaño real del modelo sin verificar; el tamaño del repositorio (12.6 GB) no equivale necesariamente al tamaño de los pesos.
- Riesgo de alucinación y sesgos: no evaluado ni documentado; al tratarse de un modelo de robótica, la ausencia de validación en entornos reales conlleva riesgos de seguridad física.
- Las etiquetas de idiomas están vacías ("no disponibles"); no debe asumirse soporte multilingüe.
- Repositorio con 0 descargas y 0 "likes" en el momento del registro: comunidad mínima y sin validación externa.

## Enlaces
- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-temporal-actexp-50k-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

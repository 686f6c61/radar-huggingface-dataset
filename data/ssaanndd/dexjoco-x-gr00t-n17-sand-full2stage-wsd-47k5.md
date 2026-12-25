# ssaanndd/dexjoco-x-gr00t-n17-sand-full2stage-wsd-47k5

## Resumen

`dexjoco-x-gr00t-n17-sand-full2stage-wsd-47k5` es un ajuste fino (fine-tuning) del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario ssaanndd en Hugging Face. El modelo está especializado en manipulación diestra sobre el benchmark DexJoCo-X, con la mano Inspire y tres tareas con acciones de 12 dimensiones. Se trata de un checkpoint experimental de investigación, no de un modelo de propósito general.

El ajuste emplea una receta de dos etapas denominada SaND con fine-tuning completo (backbone y cabeza de acción), partiendo de `sand-fullst1-wsd-10k`. La segunda etapa aplica PCA inversa con beta 0,02, un warp `sine_soft`, tasa de aprendizaje de 4e-5 con decaimiento coseno hasta 0 y 37.500 pasos adicionales, para un total acumulado de 47.500 pasos desde el modelo base. El checkpoint publicado corresponde al paso 37.500 de su propia ejecución, con batch global de 128.

Su relevancia es acotada: sirve como referencia reproducible para comparar variantes con y sin SaND dentro de la misma colección del autor. Al requerir código específico de la cabeza de acción SaND (pendiente de publicación con el paper) y al estar sujeto a la NVIDIA Open Model License, su uso en producción queda restringido a entornos de investigación con acceso a dicho código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (modelo fundacional de robótica de NVIDIA; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el nombre del modelo base indica 3B, pero el recuento de parametros del checkpoint no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponible (modelo de robótica, no orientado a lenguaje natural) |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors (modelo completo: backbone + cabeza de accion) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T-N1.7-3B, un modelo fundacional para robótica con backbone y cabeza de acción. La información disponible no detalla la arquitectura interna del backbone ni la composición del dataset de preentrenamiento. El ajuste se realiza sobre el benchmark DexJoCo-X con la mano Inspire y tres tareas de manipulación diestra con espacio de acción de 12 dimensiones.

El entrenamiento sigue una receta de dos etapas: la primera corresponde a `sand-fullst1-wsd-10k` y la segunda aplica PCA inversa con beta 0,02, warp `sine_soft`, LR de 4e-5 con decaimiento coseno hasta 0 y 37.500 pasos adicionales, con batch global de 128. El fine-tuning es completo (backbone y cabeza de acción). No se indica en la información disponible si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Control robótico de manipulación diestra: genera acciones de 12 dimensiones para la mano Inspire en las tres tareas de DexJoCo-X.
- Fine-tuning completo del backbone y de la cabeza de acción, no solo de adaptadores.
- Integración con el pipeline de robótica de GR00T (`pipeline_tag: robotics`).
- Incluye configuraciones de GR00T (`experiment_cfg/`) y estadísticas de normalización (`processor/`) usadas en entrenamiento, con rutas relativas.
- No se dispone de información sobre capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes o multilingüismo; el modelo está orientado exclusivamente a robótica.

## Casos de uso

- Evaluación comparativa de recetas de fine-tuning: usar este checkpoint como variante "sand" frente a los baselines emparejados (`dexjoco-x-gr00t-n17-base-47k5`, `dexjoco-x-gr00t-n17-sand-47k5`) para medir el efecto de SaND en las tres tareas de DexJoCo-X con el mismo presupuesto de pasos.
- Reproducción de experimentos de investigación: el checkpoint corresponde al paso 37.500 de su ejecución y permite replicar curvas de entrenamiento con batch global 128 y LR coseno.
- Desarrollo de políticas de manipulación diestra en simulación: servir como punto de partida para transferir o adaptar políticas de 12-D a entornos con la mano Inspire.
- Análisis de normalización y preprocesado: reutilizar `processor/` y `experiment_cfg/` para inspeccionar las estadísticas de normalización empleadas en el entrenamiento.
- Estudio de la cabeza de acción SaND: una vez publicado el código de la cabeza de acción, este checkpoint permite probar la inferencia de la variante SaND en tareas de DexJoCo-X.
- Referencia para ablaciones de hiperparámetros: comparar el efecto de PCA inversa beta 0,02 y el warp `sine_soft` frente a otras variantes de la colección del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 12,6 GB en safetensors, lo que da una cota inferior aproximada del espacio en disco; no se infiere VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se especifican en la información disponible; la carga de las variantes SaND requiere el código de la cabeza de acción SaND (pendiente de publicación con el paper).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dexjoco-x-gr00t-n17-sand-full2stage-wsd-47k5` (este) | No disponible (base 3B) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (ssaanndd) |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | No disponible (base 3B) | No disponible | No disponible | NVIDIA Open Model License (derivado) | Hugging Face (ssaanndd) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | No disponible (base 3B) | No disponible | No disponible | NVIDIA Open Model License (derivado) | Hugging Face (ssaanndd) |
| `nvidia/GR00T-N1.7-3B` | 3B (segun nombre) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (NVIDIA) |

Los tres primeros comparten presupuesto acumulado de 47.500 pasos y se diferencian por la receta (base frente a SaND y variante de dos etapas). No hay datos de rendimiento publicados para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo experimental de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa.
- La inferencia de las variantes SaND requiere código de la cabeza de acción SaND que aún no se ha publicado (pendiente del paper); sin él, el checkpoint no es directamente utilizable.
- El recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir del nombre del modelo base.
- Sujeto a la NVIDIA Open Model License, con restricciones para uso comercial que deben revisarse antes de cualquier despliegue en producción.
- Especializado en tres tareas de DexJoCo-X con la mano Inspire; no se garantiza generalización a otras manos, tareas o entornos.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de idioma, al no ser un modelo de lenguaje natural.
- El checkpoint corresponde al paso 37.500 de su ejecución (47.500 acumulados desde el modelo base); no es el estado final de la etapa 1 ni de la etapa 2 completa.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-full2stage-wsd-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline emparejado (base): https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Baseline emparejado (sand): https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

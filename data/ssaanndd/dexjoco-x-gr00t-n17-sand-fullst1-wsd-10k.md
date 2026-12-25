# ssaanndd/dexjoco-x-gr00t-n17-sand-fullst1-wsd-10k

## Resumen

`dexjoco-x-gr00t-n17-sand-fullst1-wsd-10k` es un ajuste fino (fine-tuning) del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. El modelo está especializado en manipulación diestra sobre el benchmark DexJoCo-X, con mano Inspire y tres tareas de 12 dimensiones de acción. Se trata de un checkpoint final (paso 10.000) de una receta de dos etapas denominada SaND con ajuste completo (full fine-tuning), en la que la etapa 1 usa tau independiente de 0,5 con warmup y una tasa de aprendizaje constante de 4e-5.

Con 3.150.144.676 parámetros y un repositorio de 12,6 GB en formato safetensors, el modelo conserva el backbone y la cabeza de acción del GR00T-N1.7-3B original, pero incorpora una cabeza de acción modificada por SaND. Su relevancia radica en que sirve como referencia reproducible para comparar el ajuste fino convencional frente a la variante SaND en tareas de manipulación robótica, aunque su uso en producción queda condicionado a la publicación del código de la cabeza de acción SaND y a la licencia NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de robótica GR00T-N1.7 (backbone + cabeza de accion SaND); detalles internos no disponibles |
| Parametros totales | 3.150.144.676 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades linguisticas declaradas) |
| Licencia | NVIDIA Open Model License (etiqueta `other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robótica de 3.150 millones de parámetros que combina un backbone y una cabeza de acción. El ajuste se realiza sobre el benchmark DexJoCo-X con la mano Inspire y tres tareas de 12 dimensiones de acción. La receta empleada es "Two-stage SaND with full fine-tuning", con una primera etapa de tau independiente (0,5), warmup y tasa de aprendizaje constante de 4e-5 durante 10.000 pasos, con un tamaño de lote global de 128.

El checkpoint publicado corresponde al paso 10.000 de su propia ejecución (10.000 pasos acumulados desde GR00T-N1.7-3B) e incluye el modelo completo (backbone y cabeza de acción). La nomenclatura del autor distingue variantes `base` (ajuste fino convencional de GR00T-N1.7) y `sand` (con SaND), pensadas para compararse frente a las líneas base emparejadas de la misma colección. El repositorio incluye los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento, con rutas locales sustituidas por relativas.

## Capacidades

- Manipulación diestra en robótica: generación de acciones de 12 dimensiones para la mano Inspire en las tres tareas de DexJoCo-X.
- Control basado en políticas de acción (action head) acopladas a un backbone fundacional de robótica.
- Ajuste completo (full fine-tuning) del backbone y de la cabeza de acción, no solo de adaptadores.
- Compatibilidad con el ecosistema GR00T-N1.7 para carga de configuraciones y estadísticas de normalización.
- Capacidades de generación de texto, visión, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación comparativa de recetas de ajuste fino: el checkpoint permite medir el efecto de SaND frente a la línea base `base` en las mismas tres tareas de DexJoCo-X, con idéntico presupuesto de pasos (10.000) y lote global (128).
- Reproducción de experimentos académicos: al publicarse configuraciones (`experiment_cfg/`) y estadísticas de normalización (`processor/`), un investigador puede reconstruir el pipeline de entrenamiento y verificar los resultados del paper asociado.
- Investigación en manipulación diestra con mano Inspire: el modelo sirve como punto de partida para estudiar políticas de 12 dimensiones de acción en entornos simulados de DexJoCo-X.
- Desarrollo de políticas robóticas en simulación: el checkpoint puede cargarse en el stack GR00T para ejecutar rollouts en el benchmark y analizar curvas de éxito por tarea.
- Base para ajustes posteriores en otras tareas de manipulación: al ser un modelo completo en safetensors, puede reutilizarse como inicialización para nuevos fine-tunings con la misma mano o tareas relacionadas.
- Validación de infraestructura de entrenamiento: el tamaño (3,15B parámetros, 12,6 GB) y el lote global de 128 lo convierten en una referencia útil para calibrar requisitos de memoria y throughput en pipelines de entrenamiento distribuido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, un modelo de 3,15B parámetros en safetensors ocupa aproximadamente 12,6 GB en precisión completa (el tamaño del repositorio), por lo que la inferencia en fp16 requeriría del orden de 6-8 GB más overhead, y en cuantización de 8 bits o 4 bits podría reducirse sustancialmente, aunque no se han publicado cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar compatibilidad con GPU de consumo de gama alta (por ejemplo, RTX 4090 con 24 GB) en fp16, y con GPU de datacenter (A100, H100) para entrenamiento o lotes grandes, pero no hay datos confirmados.
- Cabe en consumer GPU: no confirmado; el tamaño del repositorio (12,6 GB) sugiere que sí en tarjetas con 16 GB o más en fp16, pero no se ha verificado.
- Opciones de despliegue: no disponible. El modelo requiere el código de la cabeza de acción SaND (pendiente de publicación con el paper) para cargar las variantes SaND, lo que condiciona el despliegue.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-x-gr00t-n17-sand-fullst1-wsd-10k | 3.150.144.676 | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (repo público) |
| nvidia/GR00T-N1.7-3B (modelo base) | 3,15B (aproximado, según base) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face |
| Variantes `base` de la misma colección (GR00T-N1.7 fine-tuning sin SaND) | 3,15B (aproximado) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face (misma colección) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de código externo: cargar las variantes SaND requiere el código de la cabeza de acción SaND, que el autor indica que se publicará junto con el paper; sin él, el checkpoint no es directamente utilizable.
- Licencia: NVIDIA Open Model License, con etiqueta `other`; es necesario revisar los términos del acuerdo antes de cualquier uso comercial.
- Ámbito muy restringido: el ajuste se limita a tres tareas de DexJoCo-X con la mano Inspire y acciones de 12 dimensiones; no hay evidencia de generalización a otras tareas, manos o entornos.
- Sin datos de benchmarks: no se han publicado métricas de éxito ni comparativas cuantitativas en la información disponible, por lo que no puede evaluarse su rendimiento real.
- Sin información sobre sesgos, alucinación o idiomas: al ser un modelo de robótica sin capacidades lingüísticas declaradas, estos aspectos no aplican o no están documentados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Configuraciones y estadísticas de normalización incluidas con rutas relativas: puede requerir ajustes manuales para reproducir el entorno de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-fullst1-wsd-10k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

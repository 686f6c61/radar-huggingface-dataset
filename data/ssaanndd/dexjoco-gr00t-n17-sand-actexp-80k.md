# ssaanndd/dexjoco-gr00t-n17-sand-actexp-80k

## Resumen

`dexjoco-gr00t-n17-sand-actexp-80k` es un ajuste fino de robótica del modelo `nvidia/GR00T-N1.7-3B` publicado por el usuario `ssaanndd` en Hugging Face. Está entrenado sobre el benchmark DexJoCo, con la mano diestra Allegro y seis tareas de un solo brazo con acciones de 22 dimensiones (22-D action). La ficha lo etiqueta como `sand`, es decir, una variante con el esquema SaND en la cabeza de acción, frente a los baselines `base` de la misma colección.

El checkpoint corresponde al modelo final (`checkpoint-30000`) de una ejecución que continuó durante 30 000 pasos desde `sand-actexp-50k`, reiniciando el planificador de tasa de aprendizaje y manteniendo la misma configuración SaND. En total acumula 80 000 pasos de entrenamiento desde el modelo base, con un tamaño de lote global de 128.

Su interés es experimental: permite comparar el efecto de SaND en manipulación diestra dentro de DexJoCo frente a los ajustes finos estándar de GR00T-N1.7, siempre que se disponga del código de la cabeza de acción SaND, que el autor indica que se publicará junto con el artículo. El repositorio ocupa 12,6 GB en formato safetensors e incluye el modelo completo (backbone y cabeza de acción), además de las configuraciones `experiment_cfg/` y `processor/` con las estadísticas de normalización usadas en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de `nvidia/GR00T-N1.7-3B`) |
| Parametros totales | no disponible (alcance del recuento sin verificar; el identificador del modelo base sugiere 3B, no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,6 GB |
| Pipeline | robotics |
| Tarea | DexJoCo, mano Allegro, 6 tareas de un solo brazo, acciones 22-D |
| Pasos de entrenamiento | 80 000 acumulados desde GR00T-N1.7-3B (checkpoint 30 000 de su propia ejecución) |
| Tamano de lote global | 128 |
| Componentes incluidos | backbone + cabeza de acción, `experiment_cfg/`, `processor/` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (backbone más cabeza de acción) de `nvidia/GR00T-N1.7-3B`, orientado a manipulación diestra. El autor no detalla en la ficha la arquitectura interna del backbone ni la composición de los datos de DexJoCo; la información disponible se limita al esquema de entrenamiento: se parte de `sand-actexp-50k` y se entrena la cabeza de acción durante 30 000 pasos adicionales con reinicio del planificador de tasa de aprendizaje y la misma configuración SaND, lo que suma 80 000 pasos acumulados desde el modelo base con lote global de 128.

El repositorio conserva las configuraciones de GR00T (`experiment_cfg/`) y las estadísticas de normalización del procesador (`processor/`), con las rutas locales sustituidas por relativas para facilitar la reproducibilidad. Para cargar las variantes SaND es necesario el código de la cabeza de acción SaND, que el autor indica que se publicará junto al artículo; sin ese código, la carga del checkpoint no está garantizada. No se documentan en la información disponible innovaciones adicionales como decodificación especulativa o atención lineal, ni datos sobre RLHF o DPO.

## Capacidades

- Generación de acciones de control robótico de 22 dimensiones para una mano diestra Allegro en tareas de un solo brazo.
- Ejecución de políticas entrenadas específicamente en las seis tareas de DexJoCo incluidas en el ajuste.
- Compatibilidad con el pipeline `robotics` de Hugging Face y con las configuraciones de normalización incluidas en el repositorio.
- Integración en entornos de simulación o control robótico que consuman los tensores de observación y acción definidos en `experiment_cfg/` y `processor/`.
- Variante experimental SaND de la cabeza de acción, pensada para compararse con el baseline `base` de la misma colección.
- No se dispone de información sobre capacidades de texto, razonamiento, código, matemáticas, visión, audio, tool calling, function calling, uso de agentes o multilingüismo en la documentación disponible.

## Casos de uso

- Investigación comparativa sobre manipulación diestra: el checkpoint permite medir el rendimiento de SaND frente al ajuste fino estándar de GR00T-N1.7 en las seis tareas de DexJoCo con la misma semilla y lote global. Es útil para estudiar el efecto de la cabeza de acción tras 80 000 pasos acumulados.
- Reproducción de resultados del artículo de SaND: al incluir `experiment_cfg/` y `processor/` con rutas relativas, el repositorio sirve como artefacto de referencia para reproducir la configuración de entrenamiento y evaluar exactamente el mismo checkpoint.
- Desarrollo de políticas con mano Allegro en simulación: el modelo puede integrarse en entornos tipo MuJoCo/DexJoCo para generar acciones 22-D de manipulación con un solo brazo, usando las estadísticas de normalización del procesador.
- Ajuste fino posterior específico de tarea: al contener el modelo completo, el checkpoint actúa como punto de partida para afinar sobre tareas concretas de manipulación diestra con menos pasos que entrenar desde el backbone base.
- Estudio de escalado del entrenamiento: la comparación del checkpoint de 30 000 pasos de esta ejecución frente a `sand-actexp-50k` y al baseline `base` permite analizar el impacto de prolongar el entrenamiento de la cabeza de acción con reinicio del planificador de tasa de aprendizaje.
- Validación de normalización y procesado de datos: el directorio `processor/` puede aprovecharse para comprobar la consistencia de las estadísticas de observación/acción en pipelines propios antes de entrenar o evaluar variantes de GR00T-N1.7.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el autor no publica mediciones. Como referencia estructural, el repositorio pesa 12,6 GB en safetensors, pero el alcance del recuento de parámetros no está verificado y no debe inferirse de él un tamaño concreto.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: no se documentan opciones de inferencia (vLLM, llama.cpp, Ollama, TGI u otras) para este modelo de robótica; se requiere el código de la cabeza de acción SaND para cargar el checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion con este modelo | Datos conocidos |
|---|---|---|
| `nvidia/GR00T-N1.7-3B` | Modelo base del ajuste fino | Licencia NVIDIA Open Model License; parámetros, contexto y benchmarks no disponibles en la información |
| `sand-actexp-50k` | Checkpoint previo de la misma colección (50 000 pasos acumulados) | Variante SaND; los detalles de rendimiento no están disponibles en la información |
| Baseline `base` de la colección DexJoCo | Ajuste fino estándar de GR00T-N1.7 sin SaND, pensado para comparación directa | Datos de rendimiento no disponibles en la información |

No se dispone de resultados numéricos que permitan comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias

- La licencia es la NVIDIA Open Model License (`other`), heredada del modelo base; el uso comercial queda sujeto a los términos de dicha licencia.
- Cargar las variantes SaND requiere el código de la cabeza de acción, que el autor indica que se liberará junto con el artículo; sin él, la reproducibilidad no está garantizada.
- El modelo está ajustado exclusivamente a seis tareas de DexJoCo con mano Allegro y acciones 22-D; fuera de ese dominio no hay evidencia documentada de generalización.
- Alcance del recuento de parámetros sin verificar; no se deben inferir tamaño de pesos, VRAM ni contextos a partir de ningún número presente en la ficha.
- La model card no reporta datos de sesgo, alucinación ni comportamiento fuera de distribución en robótica; estos riesgos no están evaluados en la información disponible.
- No hay información sobre idiomas, pues es un modelo de robótica y no de lenguaje.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de un artefacto experimental de investigación sin validación de terceros.
- La búsqueda web no devolvió fuentes técnicas relevantes sobre el modelo; no se dispone de artículo ni demo verificables.
- No se debe asumir que el checkpoint incluya una política de seguridad o de parada en robótica real; su uso en hardware físico no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-actexp-80k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Otros enlaces (paper, blog, repositorio, demo): no disponibles en la información proporcionada; la búsqueda web no devolvió fuentes técnicas relevantes.

# ssaanndd/dexjoco-gr00t-n17-faster-actexp-50k-seed1

## Resumen

`dexjoco-gr00t-n17-faster-actexp-50k-seed1` es un ajuste fino (fine-tuning) del modelo fundacional de robótica GR00T-N1.7-3B de NVIDIA, publicado por el usuario ssaanndd en Hugging Face. El modelo está especializado en manipulación diestra (dexterous manipulation) sobre el benchmark DexJoCo, con una mano Allegro y seis tareas de brazo único con acciones de 22 dimensiones. Se trata de un checkpoint experimental de investigación, no de un modelo de propósito general.

El modelo parte de los 3.150.152.386 parámetros del backbone GR00T-N1.7-3B y se entrena con un recetario ("recipe") comparable al de la variante `faster-actexp-50k`, usando la semilla 1 para la etapa del experto de acción de 30.000 pasos. El checkpoint publicado corresponde al paso 30.000 de su propia ejecución, con 50.000 pasos acumulados desde el modelo base, un tamaño de lote global de 128 y pesos completos (backbone más cabeza de acción) en formato safetensors.

Su relevancia es acotada: sirve como referencia reproducible para comparar métodos de ajuste fino en robótica (GR00T base, SaND, faster, molmoact2) dentro de la misma colección de experimentos del autor. No es un modelo desplegable para producción general ni un LLM conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (modelo fundacional de robótica de NVIDIA); detalles internos de la arquitectura no disponibles |
| Parametros totales | 3.150.152.386 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | nvidia-open-model-license (etiqueta `other`) |
| Formato de pesos | safetensors (modelo completo: backbone + cabeza de acción) |

Datos adicionales del repositorio: tamaño del repo 12,6 GB, pipeline `robotics`, modelo base `nvidia/GR00T-N1.7-3B`, descargas 0 y likes 0 en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T-N1.7-3B de NVIDIA, un modelo fundacional orientado a control robótico y manipulación, con un backbone y una cabeza de acción ("action head") que produce acciones de 22 dimensiones para una mano Allegro en tareas de brazo único. La model card no detalla la arquitectura interna del backbone (tipo de transformer, mecanismos de atención, etc.), por lo que ese dato queda como no disponible.

El entrenamiento consiste en un ajuste fino sobre el benchmark DexJoCo con la misma receta que la variante `faster-actexp-50k`, pero con semilla 1 en la etapa del experto de acción de 30.000 pasos. El checkpoint publicado es el paso 30.000 de esa ejecución, lo que supone 50.000 pasos acumulados desde GR00T-N1.7-3B, con un tamaño de lote global de 128. El repositorio incluye `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadísticas de normalización usadas en el entrenamiento (con rutas locales convertidas a relativas). No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO, algo esperable en un modelo de robótica y no de lenguaje.

Como innovación destacable, la nomenclatura del autor indica que las variantes `faster` y `molmoact2` son métodos de comparación frente a `base` (ajuste fino plano de GR00T-N1.7) y `sand` (con SaND). Cargar las variantes SaND requiere el código de la cabeza de acción SaND, que se publicará junto con el artículo.

## Capacidades

- Control robótico y manipulación diestra: genera acciones de 22 dimensiones para una mano Allegro en seis tareas de brazo único del benchmark DexJoCo.
- Ajuste fino específico de tarea: el modelo está entrenado para el conjunto de tareas de DexJoCo, no para robótica general.
- Integración con el ecosistema GR00T: incluye configuraciones (`experiment_cfg/`) y estadísticas de normalización (`processor/`) listas para usar con el pipeline de GR00T.
- Reproducibilidad experimental: pensado para comparar recetas de ajuste fino (base, SaND, faster, molmoact2) con semillas controladas.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes o multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Investigación en manipulación diestra: usar el checkpoint como referencia para evaluar el rendimiento de la receta `faster` frente a las variantes `base` y `sand` en las seis tareas de DexJoCo, gracias a que comparte semilla y pasos acumulados con los demás experimentos de la colección.
- Reproducción de experimentos: cargar los pesos safetensors junto con `experiment_cfg/` y `processor/` para replicar el entrenamiento del paso 30.000 con lote global 128 y comparar curvas de aprendizaje.
- Desarrollo de políticas robóticas para manos Allegro: emplear el modelo como punto de partida para ajustar políticas de agarre y manipulación en entornos simulados con acciones de 22 dimensiones.
- Benchmarking de métodos de ajuste fino: comparar la receta `faster` (experto de acción acelerado) con SaND y molmoact2 bajo las mismas condiciones experimentales, midiendo éxito por tarea en DexJoCo.
- Estudio de semillas y estabilidad: al ser la semilla 1 de una serie, permite analizar la varianza entre ejecuciones del mismo recetario en robótica de manipulación.
- Base para transferencia a tareas nuevas: partir de este checkpoint ajustado en DexJoCo para explorar ajustes posteriores en tareas de manipulación relacionadas con mano Allegro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito ni métricas numéricas para las seis tareas de DexJoCo; únicamente indica que debe compararse con las líneas base emparejadas de la misma colección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.150.152.386 parámetros y pesos en safetensors (repo de 12,6 GB), la inferencia en precisión completa requiere del orden de 13 GB solo para pesos, más memoria para activaciones y el pipeline de robótica.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño de modelo, encajan GPUs de datacenter como A100 o H100; en consumer, una RTX 4090 (24 GB) sería la opción más plausible, aunque no está confirmado por el autor.
- ¿Cabe en consumer GPU? Probablemente en GPUs de 24 GB o más en precisión reducida, pero no hay datos confirmados.
- Opciones de despliegue: no disponibles; el modelo se distribuye como safetensors para el pipeline de GR00T, no como GGUF ni con soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-faster-actexp-50k-seed1 | 3.150.152.386 | no disponible | no disponible | nvidia-open-model-license | Hugging Face (ssaanndd), 0 descargas |
| nvidia/GR00T-N1.7-3B | ~3B (modelo base) | no disponible | no disponible | nvidia-open-model-license | Hugging Face (NVIDIA) |
| Variantes `base`, `sand` y `molmoact2` de la colección del autor | ~3B (derivadas del mismo base) | no disponible | no disponible | nvidia-open-model-license | Hugging Face (ssaanndd) |

La comparación relevante es interna a la colección del autor: `faster` frente a `base` (ajuste fino plano), `sand` (con SaND) y `molmoact2`, todas derivadas de GR00T-N1.7-3B y con el mismo recetario y semilla. No se dispone de métricas publicadas para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Modelo experimental de investigación: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa.
- Especialización estrecha: entrenado solo en seis tareas de DexJoCo con mano Allegro y acciones de 22 dimensiones; no generaliza a otras morfologías ni tareas sin nuevo ajuste.
- Sin métricas publicadas: no hay tasas de éxito ni comparativas numéricas en la model card.
- Dependencia de código externo: las variantes SaND requieren el código de la cabeza de acción SaND, aún no publicado.
- Licencia restrictiva: sujeta a la NVIDIA Open Model License; es necesario revisar sus términos antes de cualquier uso comercial.
- Riesgo de alucinación: no aplica en el sentido de un LLM, pero sí existe riesgo de políticas de acción poco fiables fuera de la distribución de entrenamiento.
- Idiomas y contexto: no disponibles, al no ser un modelo de lenguaje.
- Caveat de producción: no está pensado para despliegue en producción; su uso previsto es la comparación experimental reproducible.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-faster-actexp-50k-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.

# ssaanndd/dexjoco-x-gr00t-n17-base-47k5-seed1

## Resumen

`dexjoco-x-gr00t-n17-base-47k5-seed1` es un ajuste fino (fine-tuning) del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario `ssaanndd` en Hugging Face. El modelo esta especializado en manipulacion diestra (dexterous manipulation) sobre el conjunto de datos DexJoCo-X, usando la mano Inspire y un espacio de acciones de 12 dimensiones repartido en tres tareas. El checkpoint corresponde al paso 47.500 de su propia ejecucion, con un tamano de lote global de 128, y se distribuye como modelo completo (backbone mas cabeza de accion) en formato safetensors.

La relevancia de este checkpoint reside en que forma parte de una coleccion de experimentos comparativos: la nomenclatura `base` indica un ajuste fino directo de GR00T-N1.7, mientras que las variantes `sand` incorporan la tecnica SaND en la cabeza de accion. Esto permite comparar recetas de entrenamiento sobre el mismo benchmark con semillas de datos controladas. El modelo tiene 3.144.016.000 parametros y un repositorio de 12,6 GB.

Al tratarse de un modelo de robotica y no de un modelo de lenguaje, sus entradas y salidas son observaciones multimodales (vision, estado propioceptivo) y comandos de accion continua, no texto. Su uso esta sujeto a la NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T-N1.7 (modelo fundacional de robotica; backbone mas cabeza de accion) |
| Parametros totales | 3.144.016.000 (3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | nvidia-open-model-license (etiqueta `other`) |
| Formato de pesos | safetensors |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Pipeline | robotics |
| Tamano del repositorio | 12,6 GB |
| Pasos de entrenamiento acumulados | 47.500 (checkpoint-47500) |
| Tamano de lote global | 128 |
| Dataset de ajuste | DexJoCo-X (mano Inspire, 3 tareas, accion de 12-D) |
| Semilla de datos | 1 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robotica disenado para control de manipulacion a partir de observaciones visuales y de estado. Sobre ese backbone se anade una cabeza de accion que produce comandos continuos; en este checkpoint la cabeza genera acciones de 12 dimensiones correspondientes a la mano Inspire. El modelo se distribuye como modelo completo (backbone mas cabeza de accion), no como adaptador.

El ajuste fino se realizo sobre DexJoCo-X con la misma receta que la variante `base-47k5`, pero con semilla de datos 1, y alcanza 47.500 pasos acumulados desde GR00T-N1.7-3B con un tamano de lote global de 128. El repositorio incluye los directorios `experiment_cfg/` y `processor/`, que contienen las configuraciones de GR00T y las estadisticas de normalizacion empleadas en el entrenamiento (con las rutas locales reemplazadas por rutas relativas). No se documentan en la informacion disponible detalles sobre el numero de tokens, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO, que por otra parte no son habituales en modelos de robotica.

## Capacidades

- Generacion de acciones de manipulacion diestra para la mano Inspire en un espacio de 12 dimensiones.
- Ejecucion de tres tareas especificas del benchmark DexJoCo-X.
- Procesamiento de observaciones multimodales propias de robotica (vision y estado), segun la arquitectura heredada de GR00T-N1.7.
- Integracion con el pipeline de configuracion y normalizacion de GR00T (`experiment_cfg/` y `processor/`).
- Punto de partida para comparativas controladas frente a las variantes `sand` y a la receta `base-47k5`.
- No se documentan capacidades de generacion de texto, razonamiento simbolico, codigo, tool calling ni agentes conversacionales, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion en manipulacion diestra: usar el checkpoint como linea base `base` para comparar frente a la variante `sand` con la misma receta y semilla, aislando el efecto de la tecnica SaND en la cabeza de accion.
- Reproduccion de experimentos: al incluir `experiment_cfg/` y `processor/` con rutas relativas, permite reproducir la normalizacion y la configuracion de entrenamiento en un entorno local.
- Control de politicas en simulacion: desplegar el modelo en el simulador DexJoCo-X para evaluar el exito en las tres tareas con la mano Inspire antes de transferir a hardware.
- Ajuste fino posterior (segunda etapa): partir de este checkpoint como inicializacion para nuevas tareas o morfologias, aprovechando que es un modelo completo y no un adaptador.
- Estudio de sensibilidad a semillas: combinado con otros checkpoints de la coleccion con distintas semillas de datos, permite medir la varianza del entrenamiento.
- Benchmarking interno de infraestructura de robotica: usar el modelo para validar pipelines de inferencia y latencia en el entorno de despliegue de GR00T.
- Docencia y formacion: ejemplo practico de fine-tuning de un modelo fundacional de robotica sobre un dataset de manipulacion diestra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exito en tareas, tasas de acierto ni comparativas numericas frente a las variantes `base-47k5` o `sand-47k5`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.144.016.000 parametros, en precision completa (fp32) se situaria en torno a 12,6 GB solo de pesos, y en fp16/bf16 en torno a 6,3 GB, mas el overhead de activaciones y de la cabeza de accion. Estas cifras son estimaciones derivadas del numero de parametros, no datos publicados.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria en GPU de datacenter (A100, H100) y en GPU consumer de gama alta con suficiente VRAM, aunque no se documenta compatibilidad concreta.
- Cabe en GPU consumer: no confirmado; el tamano de pesos en bf16 (aproximadamente 6,3 GB) sugiere que podria caber en GPU con 8-12 GB o mas, pero no hay datos oficiales.
- Opciones de despliegue: no se documentan en la model card; el modelo sigue el formato de GR00T-N1.7 y requiere el codigo de GR00T para cargar `experiment_cfg/` y `processor/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de robotica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5-seed1` (este) | 3,14B | no disponible | no disponible | nvidia-open-model-license | Hugging Face (21 descargas) |
| `ssaanndd/dexjoco-x-gr00t-n17-base-47k5` | no disponible en la informacion | no disponible | no disponible | nvidia-open-model-license | Hugging Face (mencionado en la model card) |
| `ssaanndd/dexjoco-x-gr00t-n17-sand-47k5` | no disponible en la informacion | no disponible | no disponible | nvidia-open-model-license | Hugging Face (mencionado en la model card) |
| `nvidia/GR00T-N1.7-3B` (modelo base) | 3B (segun el nombre) | no disponible | no disponible | nvidia-open-model-license | Hugging Face |

La comparativa se limita a los modelos citados en la propia model card. No se dispone de datos de rendimiento ni de contexto para ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos especificos para este checkpoint.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de generalizacion deficiente fuera de las tres tareas y la morfologia (mano Inspire) vistas en DexJoCo-X.
- Limitaciones de contexto o idioma: no disponible; el modelo no procesa lenguaje natural.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License, enlazada en la model card. Es necesario revisar sus terminos antes de cualquier uso comercial o redistribucion.
- Caveat de carga: las variantes `sand` requieren el codigo de la cabeza de accion SaND, que se publicara junto con el paper; este checkpoint `base` no deberia necesitarlo, pero no se detalla el procedimiento de carga.
- Caveat de rutas: `experiment_cfg/` y `processor/` contienen rutas relativas en lugar de las rutas locales originales, por lo que puede ser necesario ajustarlas en el entorno de despliegue.
- Caveat de evaluacion: no hay metricas publicadas, por lo que no se puede afirmar su rendimiento relativo frente a las variantes comparadas sin ejecutar evaluaciones propias.
- Modelo de nicho con muy baja adopcion (21 descargas, 0 likes en el momento de la consulta), lo que reduce la probabilidad de soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5-seed1
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Checkpoint de comparacion `base-47k5`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-base-47k5
- Checkpoint de comparacion `sand-47k5`: https://huggingface.co/ssaanndd/dexjoco-x-gr00t-n17-sand-47k5

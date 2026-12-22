# ssaanndd/dexjoco-gr00t-n17-base-27k5

## Resumen

`dexjoco-gr00t-n17-base-27k5` es un ajuste fino completo de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robotica orientado a manipulacion diestra, publicado por el usuario `ssaanndd` en Hugging Face. El checkpoint ha sido entrenado sobre DexJoCo, un banco de tareas de manipulacion con mano Allegro (6 tareas de un solo brazo con acciones de 22 dimensiones), durante 27.500 pasos con un batch global de 128 y programacion de learning rate coseno.

El modelo se distribuye en formato safetensors e incluye el backbone completo junto con la cabeza de acciones (action head), ademas de los directorios `experiment_cfg/` y `processor/` con las configuraciones de GR00T y las estadisticas de normalizacion empleadas en el entrenamiento. La nomenclatura del autor distingue variantes `base` (ajuste fino estandar de GR00T-N1.7) y `sand` (con SaND), lo que permite comparar contra lineas base emparejadas de la misma coleccion.

Su relevancia es acotada: se trata de un checkpoint de investigacion con 15 descargas, sin resultados de benchmarks publicados en la informacion disponible, pensado como punto de partida reproducible para experimentos de manipulacion diestra y para comparaciones controladas frente a los checkpoints `base-47k5` y `sand-47k5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de robotica GR00T-N1.7 (backbone + action head); detalles internos no disponibles |
| Parametros totales | No disponible (el nombre del modelo base indica 3B, dato no verificado en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`, etiqueta `other`) |
| Formato de pesos | safetensors (tamano del repositorio: 6,9 GB) |

## Arquitectura y entrenamiento

El modelo deriva de NVIDIA GR00T-N1.7-3B, un modelo fundacional para robotica con una cabeza de acciones que produce comandos motores; en este caso, acciones de 22 dimensiones para la mano Allegro en tareas de un solo brazo. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni sobre el dataset de preentrenamiento del modelo base.

El ajuste fino es completo (full fine-tune) sobre DexJoCo, con 27.500 pasos propios, batch global de 128 y learning rate con decaimiento coseno. El checkpoint publicado corresponde al paso final de la ejecucion (`checkpoint-27500`) e incluye backbone y action head. Se incluyen `experiment_cfg/` y `processor/` con las configuraciones y estadisticas de normalizacion, con rutas locales reemplazadas por relativas para facilitar la reproduccion. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de acciones de control para manipulacion diestra con mano Allegro (acciones de 22 dimensiones).
- Ejecucion de 6 tareas de un solo brazo del banco DexJoCo.
- Ajuste fino completo sobre un modelo fundacional de robotica, lo que permite reentrenamiento posterior sobre nuevas tareas.
- Integracion con el ecosistema GR00T mediante los directorios `experiment_cfg/` y `processor/` incluidos.
- Capacidades de vision, lenguaje, tool calling, agentes o razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Reproduccion de experimentos de manipulacion diestra: cargar el checkpoint con las configuraciones de `experiment_cfg/` y las estadisticas de `processor/` para replicar las 6 tareas de DexJoCo con mano Allegro y acciones de 22 dimensiones.
- Linea base para comparativas controladas: el autor indica explicitamente que este checkpoint debe compararse con los emparejados de la misma coleccion (`ssaanndd/dexjoco-gr00t-n17-base-47k5` y `ssaanndd/dexjoco-gr00t-n17-sand-47k5`), lo que lo hace adecuado como referencia `base` en estudios de ablation.
- Estudio del efecto de la duracion del entrenamiento: al ser el paso 27.500 de una ejecucion con LR coseno y batch 128, permite analizar la curva de aprendizaje frente a checkpoints de 47.500 pasos acumulados.
- Punto de partida para ajuste fino adicional: al publicarse el modelo completo (backbone + action head) en safetensors, puede reentrenarse sobre nuevas tareas de manipulacion con la misma morfologia de mano.
- Investigacion en politicas visuomotoras para brazos unicos: las 6 tareas de un solo brazo con mano Allegro sirven como banco de pruebas para politicas de agarre y manipulacion fina.
- Validacion de pipelines de entrenamiento GR00T: los directorios de configuracion y normalizacion permiten verificar que un pipeline propio reproduce las condiciones de entrenamiento declaradas (27,5k pasos, batch 128, LR coseno).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 6,9 GB en safetensors, lo que da una cota inferior aproximada del espacio en disco de los pesos, pero no se documenta el consumo de VRAM ni el regimen de precision.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el pipeline declarado es `robotics` y la carga requiere el codigo y las configuraciones de GR00T, no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ssaanndd/dexjoco-gr00t-n17-base-27k5` | No disponible (base 3B segun nombre) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face, 15 descargas |
| `ssaanndd/dexjoco-gr00t-n17-base-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License (derivado) | Hugging Face, misma coleccion |
| `ssaanndd/dexjoco-gr00t-n17-sand-47k5` | No disponible | No disponible | No disponible | NVIDIA Open Model License (derivado) | Hugging Face, misma coleccion |
| `nvidia/GR00T-N1.7-3B` | 3B segun nombre del modelo base | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (modelo base) |

Los tres checkpoints de la coleccion comparten banco (DexJoCo), morfologia (mano Allegro) y receta; las diferencias declaradas son el numero de pasos acumulados (27,5k frente a 47,5k) y el uso o no de SaND en la cabeza de acciones. Cargar las variantes `sand` requiere el codigo de action head de SaND, que el autor indica que se publicara junto con el articulo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos.
- Riesgo de alucinacion: no aplica de forma directa a un modelo de acciones, pero no se documenta ningun analisis de fallos en ejecucion.
- Limitaciones de contexto o idioma: no disponibles; el modelo no declara idiomas soportados.
- Restricciones de licencia: uso sujeto a la NVIDIA Open Model License; es necesario revisar sus terminos antes de cualquier uso comercial, ya que la etiqueta de licencia es `other` con nombre `nvidia-open-model-license`.
- Alcance reducido: entrenado sobre 6 tareas de un solo brazo con mano Allegro y acciones de 22 dimensiones; no hay evidencia de generalizacion fuera de ese banco.
- Reproducibilidad: las rutas locales de `experiment_cfg/` y `processor/` fueron reemplazadas por relativas, por lo que puede requerirse ajuste manual al cargar el modelo.
- Las variantes `sand` dependen de codigo no publicado todavia (action head de SaND), lo que limita la comparacion inmediata contra este checkpoint `base`.
- El recuento de parametros no esta verificado; el tamano de 3B proviene unicamente del nombre del modelo base y no debe usarse para inferir requisitos de VRAM.
- Sin benchmarks publicados ni validacion externa: no hay datos que respalden el rendimiento del checkpoint en las tareas de DexJoCo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-base-27k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Baseline emparejado (base, 47k5): https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-base-47k5
- Baseline emparejado (sand, 47k5): https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

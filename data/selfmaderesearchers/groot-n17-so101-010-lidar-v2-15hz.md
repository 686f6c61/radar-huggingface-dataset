# selfmaderesearchers/groot-n17-so101-010-lidar-v2-15hz

## Resumen

`selfmaderesearchers/groot-n17-so101-010-lidar-v2-15hz` es un ajuste fino de NVIDIA GR00T N1.7 (3B), un modelo de vision-lenguaje-accion (VLA) orientado a robotica, especializado en un brazo robotico SO-101 para una tarea concreta: limpiar con una esponja la camara situada bajo un helicoptero, segun el prompt del dataset de entrenamiento. Lo publica el usuario `selfmaderesearchers` en Hugging Face bajo la libreria `gr00t` y el pipeline `robotics`.

El modelo parte de los pesos de `nvidia/GR00T-N1.7-3B` y se entrena con un unico dataset privado de 46 episodios grabados a 15 Hz, con una unica camara (`wrist`) y acciones representadas como movimiento relativo del efector final (`eef_9d`, posicion y rotacion 6D) mas apertura absoluta del gripper. La receta preveia 10.000 pasos con batch 32 en una sola GPU, con congelacion del modelo de lenguaje y del codificador visual.

Su relevancia practica es limitada fuera del experimento: el repositorio ocupa 210,9 GB (328,3 GB segun la model card) porque incluye 23 checkpoints intermedios, no aporta resultados de evaluacion y el dataset de entrenamiento no es publico. Sirve como referencia reproducible de un flujo de fine-tuning de GR00T N1.7 sobre un SO-101, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en GR00T N1.7 (modelo base de 3B con codificador visual, capa de lenguaje y cabeza de accion de difusion) |
| Parametros totales | 3B (heredados del modelo base `nvidia/GR00T-N1.7-3B`); no disponible el desglose exacto |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | NVIDIA Open Model License (`license: other`) |
| Formato de pesos | safetensors (formato nativo de la libreria `gr00t`) |

Datos adicionales del repositorio: 210,9 GB de tamano de repo en la metadata de Hugging Face, 328,3 GB segun la model card; 23 checkpoints (`checkpoint-25` a `checkpoint-10000`), de los cuales `checkpoint-25`, `checkpoint-50` y `checkpoint-51` incluyen estado del optimizador; 0 descargas y 0 likes en el momento de la consulta; creado el 2026-06-24 y actualizado el 2026-12-25.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7: un sistema VLA que combina un codificador visual, una capa de lenguaje y una cabeza de accion basada en difusion que genera secuencias de acciones. En este ajuste fino solo se entrenan el proyector, la cabeza de accion de difusion y la capa de normalizacion del bloque de vision-lenguaje; el modelo de lenguaje y el codificador visual permanecen congelados. La configuracion completa de cada checkpoint esta en `experiment_cfg/`.

La receta de entrenamiento contempla 10.000 pasos con tamano de batch 32 sobre una sola GPU, tasa de aprendizaje 1e-4 con decaimiento coseno tras un calentamiento del 5 % y weight decay 1e-5. La perdida de entrenamiento reportada en el paso 10.000 es 0,0178. Los datos provienen de un unico dataset privado, `smr_dataset_so101_eef_clean_lidar_v2_train`, con 46 episodios a 15 Hz y peso de mezcla 1,0; el prompt asociado es "Use the sponge to clean the camera under the helicopter".

La configuracion de la tarea usa una sola camara (`wrist`), 16 pasos de accion por prediccion, acciones `eef_9d` relativas (posicion y rotacion 6D) y `gripper` absoluto. El estado (`eef_9d`, `gripper`) se usa para decodificar las acciones relativas pero se oculta a la red (`exclude_state: true`), y la etiqueta de encarnacion es `new_embodiment`.

## Capacidades

- Generacion de secuencias de accion de 16 pasos para un brazo robotico SO-101 a partir de una observacion visual de la camara `wrist`.
- Control de efector final en espacio relativo (`eef_9d`: posicion y rotacion 6D) con apertura absoluta del gripper.
- Ejecucion de una tarea de manipulacion concreta: limpiar con una esponja la camara situada bajo un helicoptero.
- Soporte de la etiqueta de encarnacion `new_embodiment` del framework GR00T N1.7, que permite cargar el checkpoint con el codigo de NVIDIA.
- No se documentan capacidades de razonamiento general, generacion de texto, codigo, matematicas, tool calling, agentes, vision general ni audio; aunque el modelo base las tenga parcialmente, la model card no las describe para este ajuste fino.

## Casos de uso

- Reproduccion de un experimento de investigacion en robotica: cargar `checkpoint-10000` con el codigo de GR00T N1.7 usando `EmbodimentTag.NEW_EMBODIMENT` para replicar o comparar el ajuste fino de 10.000 pasos sobre el SO-101.
- Tarea de limpieza puntual en un banco de pruebas: ejecutar la politica entrenada sobre el SO-101 con la camara de muneca para el escenario "limpiar la camara bajo el helicoptero", mientras se valida si la politica generaliza fuera de los 46 episodios de entrenamiento.
- Punto de partida para fine-tuning adicional: al incluir los checkpoints 25, 50 y 51 con estado del optimizador, se puede reanudar el entrenamiento desde fases tempranas con otro dataset o ajustar hiperparametros sin empezar de cero.
- Comparacion de checkpoints: los 23 checkpoints publicados permiten barridos de evaluacion para ver en que paso de entrenamiento se satura o degrada la politica en la tarea.
- Integracion con el framework GR00T: servir como ejemplo de referencia de la estructura de `experiment_cfg/`, encoding de acciones `eef_9d` + gripper y uso de `exclude_state: true` en futuros proyectos VLA.
- Base para ablaciones de arquitectura VLA: la congelacion del modelo de lenguaje y del codificador visual frente al entrenamiento del proyector, la cabeza de difusion y la normalizacion del bloque de vision-lenguaje permite medir el coste de entrenar solo esas capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que el repositorio no contiene resultados de evaluacion, por lo que no se informa de cual es el mejor checkpoint ni de si alguno se ha probado en un robot real. El unico dato cuantitativo de rendimiento es la perdida de entrenamiento de 0,0178 en el paso 10.000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Con un modelo base de 3B y pesos en safetensors en precision completa, una estimacion orientativa se situa en torno a 6-12 GB de VRAM mas la memoria de activaciones del codificador visual y de la cabeza de difusion; no hay cifras publicadas para este checkpoint.
- GPU recomendadas: las empleadas para entrenamiento no se especifican; la receta se ejecuto con 1 GPU. Para inferencia de un modelo de 3B son razonables GPUs de datacenter (A100, H100) o consumer de gama alta (RTX 4090, RTX 3090), pero no hay mediciones publicadas.
- Encaje en GPU de consumo: no confirmado; no hay datos de VRAM ni de latencia.
- Opciones de despliegue: el unico camino documentado es cargar el checkpoint con el codigo de NVIDIA GR00T N1.7 mediante `snapshot_download` limitando los patrones a `checkpoint-10000/*` y usando `EmbodimentTag.NEW_EMBODIMENT`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

Conviene tener en cuenta el almacenamiento: el repositorio ocupa 210,9 GB (328,3 GB segun la model card), pero el patron `allow_patterns="checkpoint-10000/*"` permite descargar solo un checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad | Evaluacion publicada |
|---|---|---|---|---|---|---|
| `selfmaderesearchers/groot-n17-so101-010-lidar-v2-15hz` | 3B | no disponible | VLA ajustado para SO-101 | NVIDIA Open Model License | Hugging Face, 0 descargas | No |
| `nvidia/GR00T-N1.7-3B` | 3B | no disponible | VLA general (modelo base) | NVIDIA Open Model License | Hugging Face, repositorio oficial de NVIDIA | No disponible en esta ficha |
| Otros VLA de codigo abierto (por ejemplo, familias tipo OpenVLA u Octo) | no disponible | no disponible | VLA | licencias diversas | repositorios publicos | no disponible |

La comparacion cuantitativa con alternativas no es posible con la informacion disponible: no hay datos de benchmarks ni de contexto para ninguno de los modelos citados en la busqueda. La unica comparacion directa fiable es frente al modelo base, del que este ajuste fino se diferencia por la congelacion del lenguaje y del codificador visual, el dataset privado de 46 episodios y la especializacion en una unica tarea y un unico brazo.

## Limitaciones y advertencias

- Sin evaluacion: no hay resultados de benchmarks ni pruebas en robot, de modo que se desconoce si la politica funciona de verdad y que checkpoint rinde mejor.
- Generalizacion muy limitada: 46 episodios a 15 Hz y una sola camara (`wrist`) reducen la cobertura de condiciones de iluminacion, posiciones de objeto y variabilidad de la escena respecto a los datos de entrenamiento.
- Dataset privado y no reproducible: el entrenamiento se hizo sobre `smr_dataset_so101_eef_clean_lidar_v2_train`, que no es publico, por lo que no se puede auditar su composicion ni reproducir el ajuste exacto.
- Datos inconsistentes en el repositorio: la metadata de Hugging Face indica 210,9 GB y la model card 328,3 GB; conviene verificar el tamano antes de descargar. El numero de likes y descargas es cero, sin senales de adopcion.
- Riesgo de alucinacion y de acciones erroneas: al ser una politica de control, los fallos se traducen en movimientos fisicos incorrectos sobre el robot; se requiere espacio seguro, limites de articulacion y parada de emergencia en cualquier prueba.
- Sesgos: no hay informacion sobre la composicion demografica o de escenarios del dataset; el sesgo relevante es el de dominio (un unico brazo, una unica tarea, una unica camara).
- Idioma: no aplica como tal, pero la unica instruccion de tarea documentada esta en ingles.
- Licencia: NVIDIA Open Model License, con condiciones adicionales y clausulas de uso comercial que conviene revisar antes de desplegar; no es una licencia permisiva estandar tipo Apache 2.0 o MIT.
- No hay soporte documentado para cuantizacion ni para motores de inferencia alternativos (llama.cpp, Ollama, vLLM), lo que complica el despliegue en hardware de gama media.
- Carga de pesos: no se han verificado integridad ni compatibilidad de los 23 checkpoints; la model card indica que todo lo no declarado en ella es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/selfmaderesearchers/groot-n17-so101-010-lidar-v2-15hz
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

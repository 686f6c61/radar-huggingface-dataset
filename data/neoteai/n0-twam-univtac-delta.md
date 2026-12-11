# NeoteAI/n0-twam-univtac-delta

## Resumen

N0-TWAM (NeoteAI n0-twam-univtac-delta) es un checkpoint de post-entrenamiento multitarea de un modelo world-action para manipulacion robotica con tacto nativo, desarrollado por NeoteAI en colaboracion con el equipo TEAI de la Universidad Fudan. El modelo resuelve el problema de control de robots en tareas de contacto rico (inserciones de precision, agarre, extraccion), donde la informacion visual por si sola resulta insuficiente y se requiere senal tactil de alta frecuencia.

Este checkpoint concreto se ha post-entrenado sobre ocho tareas de brazo unico del benchmark UniVTAC, empleando flujos tactiles GelSight sin marcadores (modalidad `rgb`). La variante `pi05_delta` indica que el modelo predice deltas de accion sobre un horizonte temporal, en lugar de trayectorias absolutas. El repositorio incluye el transformador en safetensors, las estadisticas de normalizacion por tarea y los scripts de conversion HDF5 a LeRobot.

Con 7.207.357.844 parametros (aproximadamente 7,2 mil millones) y un tamano de repositorio de 14,4 GB, es un modelo de gran escala para el dominio de robotica, no un modelo de lenguaje general. Su relevancia actual radica en que demuestra que los modelos world-action con entrada tactil pueden generalizar entre tareas de contacto distintas mediante post-entrenamiento multitarea, manteniendo normalizacion independiente por tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer world-action (N0-TWAM), variante pi05_delta con prediccion de deltas de accion |
| Parametros totales | 7.207.357.844 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de robotica; los prompts de tarea estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (directorio `transformer/` con config.json + safetensors) |

## Arquitectura y entrenamiento

La arquitectura es un transformer world-action de N0-TWAM orientado a manipulacion con contacto rico. El checkpoint incorpora tensores tactiles locales (`local_tactile` = 18) que procesan flujos GelSight en modalidad `rgb` sin marcadores, combinados con observaciones visuales. La variante `pi05_delta` predice incrementos de accion sobre un horizonte delta, lo que reduce el espacio de salida frente a la prediccion de poses absolutas.

El post-entrenamiento se realizo sobre ocho tareas de brazo unico del benchmark UniVTAC, cada una con sus propias estadisticas de normalizacion (tablas q01/q99 publicadas en `norm/`). El modelo card indica que el envelope elemento a elemento de estas tablas reproduce de forma exacta a nivel de bits el `norm_stat` agrupado de `train_meta.json`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Control de manipulacion robotica en tareas de contacto rico: insercion de tubo en fixture inclinado, insercion de precision peg-in-hole, insercion de conector HDMI, agarre con clasificacion por textura tactil, extraccion de llave de cerradura, rotacion de lata, levantamiento de botella junto a pared y colocacion de botella en estante.
- Fusion multimodal vision + tacto: procesa flujos GelSight `rgb` sin marcadores junto con observaciones visuales.
- Prediccion de deltas de accion sobre horizonte temporal (variante delta).
- Multitarea con normalizacion por tarea: un solo checkpoint sirve las ocho tareas, seleccionando estadisticas segun la tarea evaluada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: entrada tactil nativa (`local_tactile`), prompts de tarea verbatim para servir/evaluar.

## Casos de uso

- Insercion de precision en linea de montaje: el modelo ejecuta `insert_hole` y `insert_HDMI` usando la senal tactil GelSight para corregir desalineaciones que la vision no detecta, adecuado por su entrenamiento especifico en contacto rico.
- Clasificacion de objetos por textura en picking: la tarea `grasp_classify` permite agarrar y clasificar piezas por su textura tactil, util en control de calidad o separacion de materiales.
- Desmontaje y extraccion de componentes: `pull_out_key` (desenroscar y extraer llave) se aplica a operaciones de desmontaje que requieren fuerza y orientacion controladas.
- Manipulacion de envases en almacen: `lift_bottle` y `put_bottle_in_shelf` cubren agarre y colocacion de botellas cerca de obstaculos (pared, estante), con reorientacion a vertical.
- Reorientacion de objetos cilindricos: `lift_can` rota una lata tumbada hasta dejarla vertical, tarea de reorientacion que exige control fino del agarre.
- Investigacion en robotica tactil: servir el checkpoint con `multitask_server` y las estadisticas por tarea para reproducir los experimentos del paper N0-TWAM y comparar variantes.
- Evaluacion de politicas world-action: usar el checkpoint como referencia base en benchmarks UniVTAC de brazo unico para medir transferencia multitarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 7,2 mil millones de parametros en safetensors sin cuantizar, se requiere aproximadamente 14,4 GB solo para pesos en precision de 16 bits, mas memoria para activaciones y buffers de observacion (vision + tacto). En fp32 serian unos 28,8 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para servir el checkpoint sin cuantizar con margen para el pipeline multimodal; RTX 4090 (24 GB) podria alojar los pesos en fp16 pero con margen ajustado para activaciones.
- Cabe en consumer GPU: probablemente en RTX 4090 de 24 GB en fp16; en GPUs de 16 GB requeriria cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue: el autor documenta `multitask_server` con variables de entorno `TWAM_SERVE_POOL` y `TWAM_SERVE_TASK` (ver DEPLOY.md en el repositorio GitHub). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, este checkpoint se situa en la categoria de modelos world-action para manipulacion con tacto (frente a politicas puramente visuales o modelos de imitacion clasicos), pero no se aportan cifras de parametros, contexto ni benchmarks de alternativas.

## Limitaciones y advertencias

- El checkpoint esta especializado en ocho tareas concretas de UniVTAC; no es un modelo general y no debe esperarse transferencia a tareas fuera de ese conjunto sin post-entrenamiento adicional.
- Servir el modelo con el envelope agrupado de `train_meta.json` es un fallback inalcanzable segun el autor y desnormalizaria las acciones a la escala incorrecta; es obligatorio usar la configuracion `multitask_server` con las claves por tarea.
- Los prompts de tarea deben enviarse verbatim tal como aparecen en la tabla del model card; variaciones pueden degradar el comportamiento.
- Dependencia de hardware tactil GelSight en modalidad `rgb` sin marcadores: sin ese sensor, el modelo no puede operar como se entreno.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de predicciones de accion incorrectas en condiciones de contacto no vistas.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: no disponible; los prompts estan en ingles.
- Licencia apache-2.0: permite uso comercial y modificacion con atribucion; no se indican restricciones adicionales en la informacion disponible.
- Para produccion, verificar la compatibilidad de la version de `diffusers` y del servidor `multitask_server` con el checkpoint, y validar las estadisticas de normalizacion por tarea antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeoteAI/n0-twam-univtac-delta
- Paper N0-TWAM (arXiv): https://arxiv.org/abs/2607.23783
- Repositorio GitHub N0-TWAM: https://github.com/neoteai/N0-TWAM
- Documentacion de despliegue (DEPLOY.md): https://github.com/neoteai/N0-TWAM/blob/main/docs/DEPLOY.md#serving-a-multi-task-checkpoint
- Estadisticas de normalizacion y prompts: https://huggingface.co/NeoteAI/n0-twam-univtac-delta/tree/main/norm

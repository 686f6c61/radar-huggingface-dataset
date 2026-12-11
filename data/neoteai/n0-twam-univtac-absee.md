# NeoteAI/n0-twam-univtac-absee

## Resumen

N0-TWAM (NeoteAI/n0-twam-univtac-absee) es un checkpoint de post-entrenamiento multitarea del modelo N0-TWAM, un modelo world-action de robotica con modalidad tactil nativa desarrollado por NeoteAI en colaboracion con el equipo TEAI de la Universidad de Fudan. No es un modelo de lenguaje: es un modelo de difusion (libreria `diffusers`) orientado a manipulacion robotica rica en contacto, que combina flujos visuales RGB con senales tactiles GelSight sin marcadores para predecir acciones de efector final absolutas (absEE).

Este checkpoint concreto cubre ocho tareas de brazo unico del benchmark UniVTAC (insercion de tubo, peg-in-hole, insercion de HDMI, clasificacion por textura, extraccion de llave, levantamiento de lata y botella, y colocacion de botella en estante). Cada tarea dispone de sus propias estadisticas de normalizacion, y el autor advierte explicitamente que servir el modelo con la envolvente agrupada de `train_meta.json` produce desnormalizacion de acciones a escala incorrecta.

El modelo tiene 7.207.357.844 parametros (aproximadamente 7,2 mil millones) y un repositorio de 14,4 GB en safetensors. Su relevancia radica en ser un ejemplo de modelo world-action tactil nativo publicado con licencia Apache 2.0, lo que facilita su uso en investigacion de manipulacion robotica con retroalimentacion tactil real en lugar de simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (world-action model) con transformer; entrada visual RGB y tactil GelSight; salida de acciones de efector final absolutas (absEE) |
| Parametros totales | 7.207.357.844 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `transformer/` con config.json y safetensors) |

## Arquitectura y entrenamiento

La informacion disponible describe un modelo de difusion con backbone transformer, servido mediante la libreria `diffusers`, que procesa flujos tactiles GelSight en modo `rgb` sin marcadores junto con observaciones visuales. El tensor `local_tactile` tiene 18 dimensiones. La salida son acciones de efector final en espacio absoluto (absEE), y el checkpoint es un post-entrenamiento multitarea sobre ocho tareas de UniVTAC, cada una con sus propias estadisticas de normalizacion, claves de camara/tactil y canales de accion.

No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en modelos de robotica). Tampoco se especifican innovaciones como decodificacion especulativa o atencion lineal. El paper de referencia es "N0-TWAM: Scaling Tactile-Native World-Action Model for Contact-Rich Manipulation" (arXiv:2607.23783).

## Capacidades

- Prediccion de acciones de manipulacion robotica en espacio de efector final absoluto (absEE) para tareas ricas en contacto.
- Percepcion tactil nativa mediante flujos GelSight en modo `rgb` sin marcadores (tensores `local_tactile` de 18 dimensiones).
- Percepcion visual RGB combinada con tactil para tareas de insercion de precision.
- Ejecucion multitarea: ocho tareas de brazo unico con prompts verbatim especificos por tarea.
- Insercion de precision: `insert_tube`, `insert_hole`, `insert_HDMI`.
- Clasificacion por textura tactil: `grasp_classify`.
- Manipulacion de objetos: `pull_out_key` (desenroscar y extraer llave), `lift_can` (rotar lata tumbada a vertical), `lift_bottle` (levantar botella cerca de una pared), `put_bottle_in_shelf` (reorientar y colocar botella en estante).
- Soporte de tool calling / function calling: no disponible (no aplica a este tipo de modelo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no es un modelo de lenguaje).
- Modo thinking, vision general, audio: no disponible; la vision se limita a la percepcion para control robotico.

## Casos de uso

- Insercion de precision en linea de montaje: el modelo ejecuta `insert_hole` y `insert_HDMI` usando la senal tactil GelSight para detectar contacto y corregir la alineacion, adecuado para tareas donde la vision sola no resuelve el ajuste fino.
- Ensamblaje de conectores en produccion electronica: `insert_HDMI` permite automatizar la conexion de cables en test de placas, con retroalimentacion tactil para evitar danos al conector.
- Clasificacion de materiales por textura: `grasp_classify` se usaria en lineas de reciclaje o control de calidad para identificar objetos por su textura tactil tras el agarre.
- Manipulacion de objetos en entornos con obstaculos: `lift_bottle` (botella cerca de una pared) y `put_bottle_in_shelf` permiten tareas de reposicion en estanterias con espacio limitado.
- Desmontaje y extraccion de componentes: `pull_out_key` (desenroscar y extraer una llave de una cerradura) sirve para automatizar operaciones de desmontaje que requieren rotacion controlada y fuerza tactil.
- Reorientacion de objetos para alimentacion de maquinas: `lift_can` rota una lata tumbada a vertical, util en sistemas de pick-and-place que necesitan orientacion estable antes del siguiente paso.
- Investigacion en manipulacion tactil: el checkpoint sirve como base para evaluar y comparar politicas tactiles nativas en el benchmark UniVTAC con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 7,2 mil millones de parametros en precision completa (fp32) se necesitarian del orden de 28-29 GB solo para pesos, y en fp16/bf16 alrededor de 14-15 GB, mas el overhead de activaciones y buffers de difusion. Estas cifras son estimaciones por tamano, no datos del autor.
- GPU recomendadas: no disponible. Por tamano, una A100 de 40/80 GB o una H100 son opciones seguras; una RTX 4090 de 24 GB podria ser suficiente en fp16 si el pipeline de difusion no exige mas memoria, pero no esta confirmado.
- Cabe en GPU de consumo: no confirmado; probablemente en RTX 4090 (24 GB) en fp16, no en GPUs de 8-12 GB.
- Opciones de despliegue: libreria `diffusers`; el autor proporciona un `multitask_server` con variables de entorno `TWAM_SERVE_POOL` y `TWAM_SERVE_TASK` y documentacion en `DEPLOY.md` del repositorio de GitHub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (world-action models tactiles) ni sus especificaciones.

## Limitaciones y advertencias

- El checkpoint es multitarea y debe servirse con la normalizacion, claves de camara/tactil y canales de accion de la tarea evaluada. Usar la envolvente agrupada de `train_meta.json` desnormaliza las acciones a escala incorrecta.
- Los prompts de tarea deben enviarse verbatim tal como figuran en la tabla de la model card; variaciones pueden degradar el comportamiento.
- Depende de flujos tactiles GelSight en modo `rgb` sin marcadores; no funcionara con otras modalidades tactiles ni con sensores distintos sin reentrenamiento.
- Modelo especializado en ocho tareas concretas de UniVTAC; no es un modelo generalista de robotica ni de lenguaje.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero existe riesgo de acciones incorrectas o inseguras en contacto fisico; requiere validacion en entorno controlado antes de produccion.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible; el modelo no procesa lenguaje natural libre.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones del paper y del repositorio para citacion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeoteAI/n0-twam-univtac-absee
- Paper arXiv: https://arxiv.org/abs/2607.23783
- Repositorio GitHub: https://github.com/neoteai/N0-TWAM
- Documentacion de despliegue: https://github.com/neoteai/N0-TWAM/blob/main/docs/DEPLOY.md#serving-a-multi-task-checkpoint

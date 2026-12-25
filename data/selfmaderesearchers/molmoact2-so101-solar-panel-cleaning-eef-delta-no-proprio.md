# selfmaderesearchers/molmoact2-so101-solar-panel-cleaning-eef-delta-no-proprio

## Resumen

`selfmaderesearchers/molmoact2-so101-solar-panel-cleaning-eef-delta-no-proprio` es un ajuste fino del modelo de vision-lenguaje-accion (VLA) `allenai/MolmoAct2` orientado a una tarea robotica concreta: la limpieza de paneles solares con un brazo robotico SO-101, entrenado mediante la libreria LeRobot. El repositorio publica los checkpoints resultantes del entrenamiento, no un modelo generalista: el objetivo es producir politicas de control que, a partir de la imagen de una camara de muneca, predigan deltas de pose del efector final.

El modelo recibe unicamente `observation.images.wrist` como entrada visual y no utiliza estado proprioceptivo del robot (el nombre del repositorio indica `no-proprio`). La salida son secuencias de 10 pasos de accion en el espacio de deltas del efector final: `dx`, `dy`, `dz`, `droll`, `dpitch`, `dyaw` y `gripper`. El repositorio ocupa 80,4 GB y contiene 7 checkpoints intermedios (de `step_002000` a `step_014000`), sin resultados de evaluacion publicados ni licencia declarada.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de un pipeline completo de ajuste fino VLA sobre un brazo de bajo coste (SO-101) para una tarea de mantenimiento de infraestructura solar, y como material de partida para quien quiera reentrenar o evaluar politicas MolmoAct2 en LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en `allenai/MolmoAct2`, politica `molmoact2` en LeRobot |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponibles (modelo de robotica; la entrada es imagen y la salida son acciones) |
| Licencia | no disponible (el autor remite a los terminos de `allenai/MolmoAct2`) |
| Formato de pesos | safetensors (libreria `lerobot`) |

Datos adicionales del repositorio: 7 checkpoints (`step_002000`, `step_004000`, `step_006000`, `step_008000`, `step_010000`, `step_012000`, `step_014000`), tamano total de 80,4 GB, 0 descargas y 0 likes en el momento de la consulta, creado el 29 de junio de 2026 y actualizado el 25 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo parte de `allenai/MolmoAct2`, un VLA de la familia MolmoAct, y se ajusta con LeRobot para la politica `molmoact2`. La entrada es una unica imagen de camara de muneca (`observation.images.wrist`); no se emplea estado del robot, de modo que la politica es puramente reactiva a la percepcion visual. La accion se modela como delta de pose del efector final mas apertura de pinza, con un horizonte de 10 pasos por prediccion.

La receta de entrenamiento indicada en el README es de 20.000 pasos planificados con tamano de lote 16, tasa de aprendizaje 1e-05 y semilla 1000; la configuracion completa esta en `train_config.json`. Hay una inconsistencia documentada por el propio autor: la descripcion del dataset guardada con los checkpoints indica 100 episodios y 35.347 fotogramas a 30 Hz, mientras que `train_config.json` nombra otro dataset (`selfmaderesearchers/smr_dataset_so101_eef_pick_place_test_tube_train`) con 90 episodios; el autor senala que las entradas de camara del modelo encajan con la primera descripcion, no con ese dataset. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Prediccion de acciones de control robótico en el espacio de deltas del efector final (`dx`, `dy`, `dz`, `droll`, `dpitch`, `dyaw`, `gripper`), con 10 pasos por inferencia.
- Control basado en vision: usa la imagen de la camara de muneca `observation.images.wrist` como unica entrada.
- Operacion sin estado proprioceptivo del robot: la politica no requiere realimentacion de articulaciones ni de pose propia.
- Ajuste especifico para la tarea de limpieza de paneles solares con el brazo SO-101; no se documentan capacidades generales fuera de esa tarea.
- Soporte de integracion en el ecosistema LeRobot para cargar y ejecutar la politica.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision general, audio ni multilingueismo.

## Casos de uso

- Limpieza automatizada de paneles solares con SO-101: el modelo predice deltas de pose del efector para barrer o fregar la superficie del panel, usando solo la camara de muneca, lo que simplifica el hardware al no requerir encoders de articulacion.
- Prototipado de politicas VLA en LeRobot: sirve como referencia reproducible para montar un pipeline de ajuste fino de MolmoAct2 con `snapshot_download` y la politica `molmoact2`.
- Punto de partida para reentrenamiento en tareas de mantenimiento solar: los checkpoints intermedios permiten analizar la evolucion del aprendizaje y elegir un punto de partida para nuevos ajustes.
- Evaluacion comparativa de politicas sin propriocepcion: permite estudiar hasta que punto la vision de muneca basta para tareas de contacto, frente a politicas que si usan estado articular.
- Investigacion en generalizacion de VLA a brazos de bajo coste: el SO-101 es un brazo economico y el repositorio documenta la configuracion de entrenamiento completa.
- Banco de pruebas para pipelines de datos de robotica: el repositorio expone una discrepancia entre dataset descrito y dataset configurado que resulta util como caso de auditoria de trazabilidad de entrenamientos.
- Despliegue en laboratorio o entorno simulado antes de trasladar la politica a una instalacion real de paneles, dada la ausencia de evaluacion en robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README indica explicitamente que el repositorio no contiene resultados de evaluacion, por lo que no se sabe que checkpoint funciona mejor ni si alguno fue probado sobre un robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 80,4 GB en total entre 7 checkpoints, pero no se indica el tamano de un checkpoint individual ni el numero de parametros del modelo.
- GPU recomendadas: no disponible. No hay datos publicados sobre GPUs soportadas ni requisitos de memoria.
- Encaje en GPU de consumo: no disponible; no puede determinarse sin conocer los parametros y la cuantizacion.
- Opciones de despliegue: la via documentada es LeRobot, cargando una carpeta de checkpoint con `snapshot_download` y una version de LeRobot que soporte la politica `molmoact2` (por ejemplo, descargando `step_014000/*`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El control opera a 30 Hz en los datos de entrenamiento, pero no hay mediciones de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `selfmaderesearchers/molmoact2-so101-solar-panel-cleaning-eef-delta-no-proprio` | VLA ajustado para SO-101, limpieza solar | no disponible | no disponible | sin evaluacion publicada | no disponible (remite a MolmoAct2) | Hugging Face, 7 checkpoints |
| `allenai/MolmoAct2` | VLA base | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face |
| `selfmaderesearchers/smr_dataset_so101_eef_pick_place_test_tube_train` | Dataset (no modelo) citado en `train_config.json` | no aplica | no aplica | no aplica | no disponible | Hugging Face |

No hay datos suficientes en la informacion proporcionada para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay resultados de benchmark ni pruebas en robot, por lo que no se puede afirmar que ningun checkpoint funcione en la tarea objetivo.
- Inconsistencia de trazabilidad en los datos: la descripcion guardada con los checkpoints (100 episodios, 35.347 fotogramas a 30 Hz) no coincide con el dataset nombrado en `train_config.json` (90 episodios); el autor indica que las entradas de camara encajan con la primera descripcion.
- Sin licencia declarada: el autor remite a los terminos de `allenai/MolmoAct2`, que deben revisarse antes de cualquier uso comercial o de redistribucion.
- Dependencia de una sola camara y ausencia de propriocepcion: la politica no dispone de estado articular, lo que puede degradar la precision en tareas de contacto o ante oclusiones.
- Tarea muy especifica: el ajuste esta orientado a limpieza de paneles solares con SO-101; no se documenta generalizacion a otras tareas, objetos o brazos.
- Sin cuantizaciones publicadas: el despliegue en hardware limitado no esta facilitado y el tamano de 80,4 GB complica la descarga y el almacenamiento.
- Riesgo de alucinacion en el sentido de acciones plausibles pero incorrectas: al ser una politica VLA sin mecanismo de verificacion documentado, las predicciones de delta de pose pueden ser inconsistentes con la escena; no hay datos de fiabilidad.
- Idiomas no aplicables: es un modelo de robotica, no un modelo de lenguaje conversacional; no debe evaluarse con criterios de calidad linguistica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/selfmaderesearchers/molmoact2-so101-solar-panel-cleaning-eef-delta-no-proprio
- Modelo base `allenai/MolmoAct2`: https://huggingface.co/allenai/MolmoAct2
- Dataset citado en `train_config.json`: `selfmaderesearchers/smr_dataset_so101_eef_pick_place_test_tube_train` (sin URL directa en la informacion proporcionada)
- Papers, blogs, repositorios adicionales o demos: no disponible en la informacion proporcionada.

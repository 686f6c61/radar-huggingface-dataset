# selfmaderesearchers/molmoact2-so101-camera-cleaning-eef-delta-no-proprio

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) de `allenai/MolmoAct2`, un modelo de vision-lenguaje-accion (VLA) para robotica, especializado en la tarea de limpiar la lente de una camara con un brazo robotico SO-101. Lo publica el usuario `selfmaderesearchers` y esta empaquetado con la libreria LeRobot, por lo que sigue el formato de politicas de robotica del ecosistema Hugging Face. El consumo es experimental: cero descargas y cero likes en el momento de la consulta.

La politica recibe unicamente la imagen de la camara de muneca (`observation.images.wrist`) y no utiliza estado propioceptivo del robot, segun indica el propio nombre del repositorio y la model card. Como salida genera deltas de pose del efector final en 10 pasos por prediccion (`dx`, `dy`, `dz`, `droll`, `dpitch`, `dyaw`, `gripper`). El repositorio ocupa 57,9 GB e incluye cinco checkpoints intermedios hasta el paso 10.000.

Su relevancia es acotada: es una demostracion reproducible de como adaptar un VLA grande a una tarea concreta de manipulacion sobre un brazo de bajo coste, pero carece de evaluacion en robot y tiene incoherencias documentadas entre el dataset descrito en los checkpoints y el dataset nombrado en `train_config.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA derivada de allenai/MolmoAct2, empaquetada con la politica `molmoact2` de LeRobot |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (el autor remite a los terminos de allenai/MolmoAct2) |
| Formato de pesos | safetensors |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Entradas | `observation.images.wrist` (imagen de camara de muneca) |
| Estado del robot | no utilizado (sin propriocepcion) |
| Salida | 10 pasos por prediccion; delta de pose del efector final: `dx`, `dy`, `dz`, `droll`, `dpitch`, `dyaw`, `gripper` |
| Tamano del repositorio | 57,9 GB (la model card indica 57,4 GB de archivos) |
| Checkpoints | `step_002000`, `step_004000`, `step_006000`, `step_008000`, `step_010000` |
| Fecha de creacion | 2026-06-28 |
| Ultima actualizacion | 2026-12-25 |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `allenai/MolmoAct2` orientado a la politica `molmoact2` de LeRobot. La arquitectura interna de MolmoAct2 (tamano del backbone, numero de capas, mecanismo de atencion) no se detalla en la informacion disponible; lo que si se especifica es el contrato de entrada/salida propio de la politica: una unica vista de camara de muneca como observacion y una accion de 7 componentes expresada como delta de pose del efector final, generada en bloques de 10 pasos. La ausencia de propriocepcion es una decision de diseno explicita recogida en el nombre del repositorio.

La receta de entrenamiento consta de 20.000 pasos planificados con tamano de lote 16, tasa de aprendizaje 1e-05 y semilla 1000. La configuracion completa esta en `train_config.json`. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni el uso de RLHF, DPO o aprendizaje por refuerzo.

Hay una discrepancia documentada en la model card: la descripcion del dataset guardada junto a los checkpoints indica 175 episodios y 76.450 frames a 30 Hz, mientras que `train_config.json` nombra otro dataset, `selfmaderesearchers/smr_dataset_so101_eef_pick_place_test_tube_train`, con 90 episodios. Segun el autor, las entradas de camara encajan con la descripcion guardada y no con ese dataset.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de una imagen de camara de muneca.
- Prediccion de deltas de pose del efector final en 6 grados de libertad mas apertura/cierre del gripper.
- Generacion de trayectorias cortas: 10 pasos de accion por inferencia.
- Operacion sin estado proprioceptivo del robot, lo que simplifica el pipeline de observacion a una sola imagen.
- Integracion con el ecosistema LeRobot para carga de politicas y despliegue en robots SO-101.
- No se documentan capacidades de vision general, lenguaje natural, tool calling, agentes, generacion de codigo ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Limpieza de la lente de la camara de un SO-101: es la tarea objetivo del ajuste fino; el modelo produce los deltas necesarios para que el efector final se acerque y limpie la lente a partir de la vista de muneca.
- Base para nuevos ajustes finos en tareas de manipulacion sobre SO-101: al estar entrenado con la politica `molmoact2` de LeRobot y con un espacio de acciones estandar de pose delta, sirve como punto de partida para otras tareas del mismo brazo.
- Experimentos de politicas sin propriocepcion: permite medir hasta que punto una unica camara de muneca basta para tareas de contacto preciso, comparando frente a variantes con estado del robot.
- Replicacion de recetas de entrenamiento en LeRobot: la configuracion publicada (20.000 pasos, batch 16, lr 1e-05, semilla 1000) permite reproducir o variar el procedimiento en entornos academicos.
- Evaluacion de robustez en tareas de contacto del efector final: la salida explicita de pose delta mas gripper facilita analizar errores de aproximacion y de control de fuerza en iteraciones posteriores.
- Docencia e investigacion en VLA: ejemplo practico de como derivar un modelo de accion de un VLA grande y adaptarlo a un brazo de bajo coste con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye cinco checkpoints pero no indica cual funciona mejor ni si alguno fue probado en un robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 57,9 GB en total repartidos en cinco checkpoints, por lo que un unico checkpoint es una fraccion de ese tamano, pero no se publica la huella en memoria.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot con soporte de la politica `molmoact2`; la model card indica descargar un unico checkpoint con `snapshot_download` usando `allow_patterns="step_010000/*"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| selfmaderesearchers/molmoact2-so101-camera-cleaning-eef-delta-no-proprio | no disponible | no disponible | sin evaluacion publicada | no disponible (remite a allenai/MolmoAct2) | Hugging Face, 0 descargas |
| allenai/MolmoAct2 | no disponible | no disponible | no disponible en esta informacion | no disponible en esta informacion | Hugging Face (modelo base) |
| Otras politicas VLA de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay informacion sobre composicion del dataset ni sobre sesgos demograficos o visuales.
- Riesgo de alucinacion: no se documenta ninguna evaluacion; al tratarse de una politica de accion, el riesgo se manifiesta como acciones erróneas o inseguras, no como texto inventado.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje natural; su unica entrada declarada es una imagen de camara de muneca.
- Sin evaluacion: la model card confirma que no hay resultados de evaluacion ni indicacion de cual de los cinco checkpoints es mejor.
- Incoherencia documentada de datos: la descripcion guardada con los checkpoints (175 episodios, 76.450 frames a 30 Hz) y el dataset de `train_config.json` (90 episodios) no coinciden.
- Restricciones de licencia: no se ha establecido licencia en el repositorio; el autor recomienda revisar los terminos de `allenai/MolmoAct2` antes de compartirlo o reutilizarlo, lo que afecta a cualquier uso comercial.
- Despliegue en produccion: sin pruebas reportadas en robot real, sin datos de latencia y con cero descargas, no es aconsejable usarlo como politica de produccion sin validacion previa.
- Requiere una version de LeRobot que soporte la politica `molmoact2`; no se especifica version minima.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/selfmaderesearchers/molmoact2-so101-camera-cleaning-eef-delta-no-proprio
- Modelo base: https://huggingface.co/allenai/MolmoAct2
- Dataset referenciado en `train_config.json`: `selfmaderesearchers/smr_dataset_so101_eef_pick_place_test_tube_train` (no se proporciona URL en la informacion disponible)

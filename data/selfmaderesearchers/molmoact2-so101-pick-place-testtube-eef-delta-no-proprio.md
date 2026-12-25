# selfmaderesearchers/molmoact2-so101-pick-place-testtube-eef-delta-no-proprio

## Resumen

Checkpoint de MolmoAct2 ajustado con LeRobot para una tarea concreta de manipulacion robotica: recoger y colocar un tubo de ensayo con un brazo SO-101. El modelo parte de la base `allenai/MolmoAct2` (modelo de vision-lenguaje-accion de AllenAI) y se ha entrenado un fine-tuning especifico para predecir deltas de la pose del efector final en pasos discretos. Lo publica el usuario `selfmaderesearchers` en Hugging Face con fecha de julio de 2026 y actualizacion de diciembre de 2026.

La relevancia practica es acotada: se trata de un experimento de ajuste fino para un robot de bajo coste (SO-101) y una tarea determinada, no de un modelo general. El repositorio ocupa 91,9 GB y contiene ocho checkpoints intermedios (de `step_002000` a `step_016000`), pero no incluye resultados de evaluacion. El modelo no usa el estado propioceptivo del robot (`no-propio` en el nombre) ni una licencia explicita propia; hereda las condiciones que establezca `allenai/MolmoAct2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MolmoAct2 (vision-lenguaje-accion, fine-tuning con LeRobot sobre `allenai/MolmoAct2`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en este repo; consultar la de `allenai/MolmoAct2` |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `allenai/MolmoAct2` siguiendo el pipeline de LeRobot (`library_name: lerobot`, `pipeline_tag: robotics`). Actua como politica de control: recibe imagenes de la camara de muneca (`observation.images.wrist`), no utiliza estado del robot (segun el nombre del repo, `no-proprio`), y emite como accion 10 pasos por prediccion de delta de pose del efector final con siete componentes: `dx`, `dy`, `dz`, `droll`, `dpitch`, `dyaw` y `gripper`. La arquitectura interna de MolmoAct2 y sus cifras de parametros y contexto no se detallan en la informacion disponible.

El entrenamiento planificado fue de 20.000 pasos con batch size 16, learning rate 1e-05 y semilla 1000; la configuracion completa esta en `train_config.json`. Existe una discrepancia sin resolver en la documentacion sobre los datos: la descripcion guardada con los checkpoints indica 100 episodios y 52.434 frames a 30 Hz, mientras que `train_config.json` apunta a otro dataset (`selfmaderesearchers/smr_dataset_so101_eef_pick_place_test_tube_train`) con 90 episodios. No se documentan datos de RLHF, DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Prediccion de acciones de control para un brazo SO-101 en tarea de recoger y colocar un tubo de ensayo.
- Procesamiento de una unica entrada visual: camara de muneca (`observation.images.wrist`).
- Generacion de 10 pasos de accion por inferencia en forma de delta del efector final (`dx`, `dy`, `dz`, `droll`, `dpitch`, `dyaw`, `gripper`).
- Operacion sin estado del robot (no se alimenta propriocepcion).
- Compatible con la libreria LeRobot en versiones que soporten la politica `molmoact2`.
- No se documentan capacidades de tool calling, agentes, dialogo multilingue, vision general ni modos de razonamiento.

## Casos de uso

- Automatizacion de pick-and-place de laboratorio: el modelo puede accionar un brazo SO-101 para trasladar tubos de ensayo entre posiciones, siempre que se integre con la camara de muneca y la pila de control de LeRobot.
- Prototipado de politicas VLA en robots de bajo coste: sirve como referencia de como adaptar MolmoAct2 a un SO-101 con control por delta de efector final sin propriocepcion.
- Investigacion en aprendizaje por imitacion: el conjunto de ocho checkpoints permite estudiar la evolucion del entrenamiento entre los pasos 2.000 y 16.000, aunque falta evaluacion comparativa.
- Banco de pruebas para pipelines LeRobot: util para integrar y depurar el cargado de politicas `molmoact2` y el bucle de inferencia con `snapshot_download`.
- Comparacion de estrategias de accion: el formato de delta de efector final con gripper sirve para contrastar con politicas de control articular o con modelos que si usan propriocepcion.
- Base para reentrenamiento o continual learning: el repo expone configuracion y datos de referencia que permiten reajustar hacia tareas mas amplias antes de llevarlo a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repo no contiene evaluacion, ni indica que checkpoint funciona mejor ni si se ha probado en un robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma precisa; el repo ocupa 91,9 GB en total con ocho checkpoints, lo que sugiere checkpoints de varios gigabytes cada uno y requisitos de GPU profesional para cargar un solo checkpoint en fp16/bf16 (cifra exacta no disponible).
- GPU recomendadas: no disponible; por tamano del repositorio se esperan GPUs de centro de datos (A100, H100) para carga completa de `allenai/MolmoAct2` ajustado, aunque no se confirma en la informacion.
- Cabeza en GPU de consumo: no confirmado; no hay datos de memoria por checkpoint ni de cuantizaciones publicadas.
- Opciones de despliegue: LeRobot con soporte de la politica `molmoact2`; descarga selectiva de un checkpoint con `snapshot_download` usando `allow_patterns="step_016000/*"`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; no se publican mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `selfmaderesearchers/molmoact2-so101-pick-place-testtube-eef-delta-no-proprio` | no disponible | no disponible | Pick-and-place de tubo de ensayo con SO-101 (delta EEF) | No disponible (remite a `allenai/MolmoAct2`) | Hugging Face, 0 descargas, 0 likes |
| `allenai/MolmoAct2` | no disponible | no disponible | Vision-lenguaje-accion general | Consultar en el repo base | Hugging Face |
| Otros modelos VLA similares (p. ej. familias de politicas LeRobot para SO-101) | no disponible | no disponible | Manipulacion robotica | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para comparar rendimiento cuantitativo con alternativas.

## Limitaciones y advertencias

- No se ha publicado licencia en este repositorio: para cualquier uso comercial o redistribucion hay que revisar los terminos de `allenai/MolmoAct2`.
- Ausencia total de evaluacion: no se sabe que checkpoint es mejor ni si funciona en robot real.
- Entrenado para una unica tarea (pick-and-place de tubo de ensayo) y una unica configuracion de camara (`observation.images.wrist`); generalizacion fuera de ese escenario improbable.
- Sin propriocepcion: el control depende exclusivamente de la imagen de muneca, lo que puede degradar la precision ante oclusiones o cambios de iluminacion.
- Discrepancia documentada en los datos de entrenamiento (100 episodios frente a 90 en `train_config.json`), lo que dificulta reproducir el entrenamiento.
- Sesgos y tasas de alucinacion: no disponibles; al ser una politica de control, el riesgo se traduce en acciones erroneas mas que en texto inventado.
- Repositorio grande (91,9 GB) con ocho checkpoints; conviene descargar solo el checkpoint necesario con `allow_patterns`.
- Idioma y alcance linguistico: no aplica, no se documentan capacidades de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/selfmaderesearchers/molmoact2-so101-pick-place-testtube-eef-delta-no-proprio
- Modelo base: https://huggingface.co/allenai/MolmoAct2
- Dataset referenciado en `train_config.json`: `selfmaderesearchers/smr_dataset_so101_eef_pick_place_test_tube_train` (no se ha proporcionado URL directa)

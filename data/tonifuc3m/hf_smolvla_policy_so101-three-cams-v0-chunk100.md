# tonifuc3m/hf_smolvla_policy_so101-three-cams-v0-chunk100

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales y del estado de las articulaciones. Este checkpoint concreto, publicado por el usuario tonifuc3m, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un dataset propio de 125 episodios grabados con un robot SO-101 equipado con tres camaras, para la tarea especifica de recoger un bloque de Lego y depositarlo dentro de una caja fija.

El modelo resuelve el problema de la politica de imitacion (imitation learning) en robotica de bajo coste: aprende una funcion que mapea observaciones (tres imagenes RGB de 480x640 y un vector de estado de 6 dimensiones) a acciones de 6 dimensiones a 30 FPS. Su relevancia radica en que SmolVLA esta pensado para ejecutarse en hardware de consumo, lo que democratiza el entrenamiento y despliegue de politicas VLA sin necesidad de clusters de GPU.

Con 450 millones de parametros, el modelo emplea una arquitectura que combina un codificador visual-lenguaje preentrenado con un modulo de accion, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 16,1 GB, lo que refleja la presencia de multiples checkpoints o artefactos de entrenamiento ademas de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) sobre codificador VLM y modulo de accion, segun SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot 0.6.2 |
| Tipo de robot | so_follower (SO-101) |
| Camaras | top, wrist, front (3 x RGB 480x640) |
| Entrada de estado | vector (6,) |
| Salida de accion | vector (6,) |
| Frecuencia de grabacion | 30 FPS |

## Arquitectura y entrenamiento

SmolVLA sigue la arquitectura descrita en el paper arXiv:2506.01844: un modelo VLA compacto que acopla un codificador vision-lenguaje preentrenado con un cabezal de prediccion de acciones, optimizado para inferencia en hardware de consumo. El modelo consume tres flujos de imagen (camara superior, de muneca y frontal) junto con el estado de las articulaciones, y produce directamente comandos de accion de 6 dimensiones. El nombre del checkpoint indica un chunk de 100, es decir, prediccion de secuencias de accion en bloques de 100 pasos.

El ajuste fino se realizo sobre el dataset `tonifuc3m/so101-three-cams-v0-id-stratified`, compuesto por 125 episodios y 97.825 frames a 30 FPS, con una unica tarea: "Pick up the Lego block and place it fully inside the fixed bin". La configuracion de entrenamiento fue de 20.000 pasos, batch de 32, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000, usando LeRobot 0.6.2. No se documenta en la informacion disponible si hubo RLHF, DPO ni detalles sobre la composicion exacta del dataset mas alla de los episodios y la tarea.

## Capacidades

- Control robotico de manipulacion: genera comandos de accion de 6 dimensiones para un robot SO-101 a partir de observaciones multimodales.
- Percepcion visual multi-camara: procesa simultaneamente tres imagenes RGB de 480x640 (superior, muneca y frontal).
- Fusion de estado propioceptivo: integra el vector de estado de 6 dimensiones de las articulaciones con las observaciones visuales.
- Politica de imitacion end-to-end: mapea observaciones a acciones sin planificacion explicita intermedia.
- Prediccion por chunks: el sufijo chunk100 sugiere generacion de secuencias de accion en bloques de 100 pasos, lo que reduce la frecuencia de inferencia.
- Ejecucion en hardware de consumo: segun la model card, disenado para desplegarse en hardware de gama consumer.
- Integracion con LeRobot: compatible con el CLI `lerobot-rollout` y `lerobot-train`.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Manipulacion pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger un bloque de Lego y colocarlo en una caja fija, sirviendo como politica de referencia para experimentos de imitacion con el SO-101.
- Prototipado rapido de politicas roboticas: investigadores pueden partir de `lerobot/smolvla_base` y ajustar con sus propios datasets usando `lerobot-train`, reduciendo el coste de entrenamiento desde cero.
- Educacion en robotica: al ejecutarse en hardware de consumo y con licencia Apache 2.0, es adecuado para cursos y talleres donde se ensena imitation learning con robots de bajo coste.
- Benchmark de pipelines de datos: el dataset estratificado por ID permite evaluar como afecta la composicion del dataset al rendimiento de la politica en tareas de picking.
- Despliegue en entornos controlados de fabricacion ligera: para tareas repetitivas de recogida y deposito de piezas donde la variabilidad visual es baja.
- Base para investigacion en VLA compactos: permite comparar el rendimiento de SmolVLA frente a modelos VLA de mayor tamano en tareas de manipulacion concretas.
- Validacion de configuraciones multi-camara: el uso de tres camaras permite estudiar la contribucion de cada vista (superior, muneca, frontal) a la robustez de la politica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica y sugiere una tabla de tasa de exito por tarea que no ha sido rellenada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 450 millones de parametros, la inferencia en precision completa requeriria del orden de 2-3 GB, y en cuantizacion de 8 bits alrededor de 1 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; la model card afirma que el modelo puede desplegarse en hardware de consumo.
- GPU de consumo: previsiblemente compatible con RTX 3060, RTX 4060, RTX 4090 y similares, dado el tamano del modelo y la afirmacion de la model card, aunque no se aportan medidas concretas.
- Opciones de despliegue: LeRobot CLI (`lerobot-rollout`, `lerobot-train`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de accion robotica.
- Latencia y throughput: no disponibles. La grabacion se realiza a 30 FPS y el modelo predice chunks de 100 acciones, lo que sugiere inferencia menos frecuente que el control, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tonifuc3m/hf_smolvla_policy_so101-three-cams-v0-chunk100 | 450 M | no disponible | Pick-and-place SO-101 | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA general para robotica | Apache 2.0 | Hugging Face |
| OpenVLA | no disponible en la informacion | no disponible | VLA general | no disponible | no disponible |
| pi0 (Physical Intelligence) | no disponible en la informacion | no disponible | VLA general | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo esta entrenado para una unica tarea y un unico tipo de robot (SO-101); no generaliza a otras tareas ni morfologias sin reentrenamiento.
- No se han publicado resultados de evaluacion, por lo que se desconoce la tasa de exito real de la politica.
- El dataset de entrenamiento es pequeno (125 episodios), lo que puede limitar la robustez ante variaciones de iluminacion, posicion de objetos o distractores.
- Las camaras deben coincidir con los nombres y la configuracion (480x640, 30 FPS) usados en el entrenamiento; discrepancias en la configuracion pueden degradar el rendimiento.
- Riesgo de sobreajuste al entorno de grabacion; no se documenta evaluacion en entornos distintos.
- No se documentan sesgos conocidos, pero al ser una politica de imitacion hereda los sesgos y limitaciones del dataset de demostracion.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad de validar la seguridad del despliegue robotico recae en el integrador.
- No se documentan limitaciones de idioma porque el modelo no procesa lenguaje natural de forma general, solo la instruccion de tarea asociada.
- El repositorio de 16,1 GB incluye artefactos adicionales ademas de los pesos; conviene revisar que ficheros se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tonifuc3m/hf_smolvla_policy_so101-three-cams-v0-chunk100
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/tonifuc3m/so101-three-cams-v0-id-stratified
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=tonifuc3m/so101-three-cams-v0-id-stratified

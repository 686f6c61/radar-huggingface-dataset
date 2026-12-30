# SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristtrue_smolvla_b32

## Resumen

`SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristtrue_smolvla_b32` es un policy de robotica visual-lenguaje-accion (VLA) obtenido por ajuste fino de `lerobot/smolvla_base` mediante la libreria LeRobot. Lo publica la organizacion SFAgen y esta especializado en una unica tarea de manipulacion: levantar una taza azul de base redondeada y depositarla sobre un posavasos de madera gris.

El modelo consume una observacion multimodal compuesta por el estado del brazo robotico (vector de 6 elementos) y tres imagenes RGB de 256x256 pixeles (camara alta y dos camaras de muneca), y produce un vector de accion continuo de 14 dimensiones. Con 450.046.176 parametros y un repositorio de 0,9 GB en safetensors, esta pensado para ejecutarse en hardware de consumo, en linea con la filosofia de SmolVLA de reducir el coste computacional frente a modelos VLA de mayor tamano.

Su relevancia practica es acotada pero clara: sirve como ejemplo reproducible de un pipeline completo de imitacion con LeRobot (50 episodios, 11.880 fotogramas a 30 FPS, 20.000 pasos de entrenamiento) y como punto de partida verificable para quien quiera adaptar una politica VLA a un brazo real con tres camaras y una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (SmolVLA), ajuste fino de `lerobot/smolvla_base`; detalles internos de la arquitectura base no disponibles en la informacion proporcionada |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales de la ficha del autor: tipo de robot `arm`; camaras `cam_high`, `cam_left_wrist`, `cam_right_wrist`; entradas `observation.state` (6,), `observation.images.camera1/2/3` (3, 256, 256); salida `action` (14,).

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-lenguaje-accion compacto, segun la descripcion del autor del modelo base (paper arXiv:2506.01844), disenado para obtener rendimiento competitivo con coste computacional reducido y despliegue en hardware de consumo. La model card de esta instancia no detalla la composicion interna del encoder visual, el backbone de lenguaje ni el modulo de accion, por lo que esos componentes no se pueden describir con precision a partir de la informacion disponible. El modelo recibe tres vistas de camara de 256x256 y el estado articular (6 dimensiones), y emite una accion de 14 dimensiones, lo que corresponde a un espacio de control de 14 grados de libertad.

El ajuste fino se realizo con LeRobot 0.6.2 sobre el dataset `SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristtrue`: 50 episodios, 11.880 fotogramas, 30 FPS, para la tarea "Lift the rounded base blue cup up and drop it on the flat surface gray wooden coaster." La configuracion documentada es de 20.000 pasos, batch size 32, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se indica en la informacion disponible si hubo fases de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Control robotico de imitacion: genera trayectorias de accion continuas (14 dimensiones) a partir de estado articular y tres vistas RGB.
- Fusion multimodal de tres camaras: incorpora vista elevada y dos vistas de muneca, lo que permite razonamiento espacial de agarre y colocacion.
- Condicionamiento por instruccion textual en lenguaje natural (tarea descrita en la model card); el mecanismo de condicionamiento linguistico de SmolVLA no se detalla en la informacion proporcionada.
- Ejecucion en bucle cerrado sobre robot real mediante `lerobot-rollout`, con duracion configurable.
- Aprendizaje por imitacion reproducible: reentrenamiento con `lerobot-train` a partir de `lerobot/smolvla_base`.
- Capacidades de generacion de texto libre, vision general, codigo o matematicas: no disponibles; el modelo esta especializado en la tarea de manipulacion descrita.
- Tool calling, function calling y soporte de agentes multi-paso: no disponibles.

## Casos de uso

- Reproduccion de la tarea de benchmark RoboTwin: ejecucion directa del policy sobre un brazo de 6 grados de libertad con tres camaras para levantar la taza azul y depositarla en el posavasos, usando la instruccion literal de la model card y `lerobot-rollout --strategy.type=base`.
- Base de comparacion para investigacion en VLA compactos: permite medir tasas de exito de un SmolVLA ajustado en una tarea estandarizada frente a politicas mas grandes, con un coste de entrenamiento de 20.000 pasos y batch 32.
- Datos de partida para ajuste fino con datos propios: el pipeline `lerobot-train --policy.path=lerobot/smolvla_base` sirve de plantilla para sustituir el dataset por otro conjunto de episodios con las mismas claves de observacion (estado + tres imagenes).
- Prototipado de celulas de pick-and-place en laboratorio: la tarea de colocacion sobre un posavasos es representativa de operaciones de ensamblaje ligero, y el modelo puede validarse con distintos trazados de camaras sin cambiar el peso.
- Validacion de configuraciones de camaras: al estar entrenado con `cam_high`, `cam_left_wrist` y `cam_right_wrist` a 256x256, permite estudiar el efecto de la posicion de las camaras de muneca en el exito del agarre dentro de un entorno con camera wrappers de LeRobot.
- Docencia y formacion en imitation learning: el repositorio es autocontenido (0,9 GB, safetensors, dataset publico de 50 episodios) y permite recorrer el ciclo completo grabacion, entrenamiento, rollout y visualizacion del dataset en Spaces de LeRobot.
- Pruebas de regresion de software de robotica: un policy fijo y deterministico por semilla de entrenamiento sirve para comprobar que los drivers del brazo y las camaras producen observaciones compatibles con las claves esperadas antes de lanzar modelos mas costosos.

## Benchmarks y rendimientos

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para este policy, por lo que no existe tasa de exito reportada, numero de ensayos ni comparativa cuantitativa con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, 450.046.176 parametros en FP16 ocupan aproximadamente 0,9 GB solo en pesos, a los que habria que sumar activaciones y las tres imagenes de entrada; el calculo exacto de VRAM no esta publicado para este policy.
- GPU recomendadas: el autor del modelo base (SmolVLA) afirma que es desplegable en hardware de consumo; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Ejecucion en GPU de consumo: si, segun la afirmacion generica de SmolVLA sobre despliegue en hardware consumer; no se detalla el modelo minimo.
- Opciones de despliegue: `lerobot-rollout` y `lerobot-train` (LeRobot 0.6.2) con `--policy.path` apuntando al repositorio; soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles. Unico dato temporal relevante: el entrenamiento del ajuste fino se realizo con dispositivo `cuda` y 20.000 paso.
- Almacenamiento: 0,9 GB para el repositorio de pesos en safetensors.
- Requisitos de entrada en bucles de ejecucion: tres camaras a 30 FPS (la configuracion de ejemplo usa 640x480 por camara) y las claves de observacion con nombres `cam_high`, `cam_left_wrist` y `cam_right_wrist`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SFAgen/..._smolvla_b32` (este policy) | 450.046.176 | no disponible | sin evaluacion publicada | apache-2.0 | Hub, LeRobot |
| `lerobot/smolvla_base` | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible en la informacion proporcionada | Hub, LeRobot |
| Otras politicas VLA de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de parametros de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no puede completarse. La unica relacion documentada es de dependencia: este policy es un ajuste fino de `lerobot/smolvla_base`.

## Limitaciones y advertencias

- Sobreespecializacion: el policy esta entrenado para una unica tarea y un unico objeto ("Lift the rounded base blue cup up and drop it on the flat surface gray wooden coaster."); no se espera generalizacion a otras instrucciones o utensilios.
- Ausencia de evaluacion: no hay tasa de exito publicada, por lo que no puede afirmarse su fiabilidad en produccion ni en el propio entorno RoboTwin.
- Tamano de datos reducido: 50 episodios y 11.880 fotogramas a 30 FPS; con esta cobertura, es probable que aparezcan sesgos hacia las posiciones iniciales, la iluminacion y la distribucion de objetos vistas durante la grabacion.
- Dependencia estricta de la configuracion sensorial: la entrada exige tres camaras con los nombres `cam_high`, `cam_left_wrist` y `cam_right_wrist` y un estado de 6 dimensiones; cambiar el numero de camaras o los nombres de las claves rompe la inferencia.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto libre, ya que el modelo esta orientado a la accion; el riesgo equivalente es la generacion de trayectorias de agarre no validas cuando la escena se aparta del dominio de entrenamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada; no hay analisis de sesgo publicado.
- Licencia apache-2.0: permite uso comercial sin restricciones copyleft, pero conviene revisar la licencia del dataset fuente y del modelo base antes de distribuir un producto derivado; el dataset `SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristtrue` no tiene condicion de licencia documentada en la informacion disponible.
- Carga de capacitacion: el modelo no procesa texto arbitrario ni tareas de vision general; no debe presentarse como un VLM generico ni sustituir a un modelo multimodal de proposito general.
- Metadatos incompatibles con despliegue generico: el tag `pipeline: robotics` y la libreria `lerobot` implican que las herramientas habituales de servidores de inferencia de texto (TGI, vLLM) no son aplicables sin adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristtrue_smolvla_b32
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristtrue
- Visualizacion del dataset en LeRobot Spaces: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristtrue
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento de politicas: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de la CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout e inferencia: https://huggingface.co/docs/lerobot/main/en/inference

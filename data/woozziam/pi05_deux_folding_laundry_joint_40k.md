# woozziam/pi05_deux_folding_laundry_joint_40k

## Resumen

π0.5 DEUX folding laundry joint es un checkpoint de robótica basado en el modelo π0.5 (`pi05_base`) de Physical Intelligence, publicado por el usuario woozziam en Hugging Face. Se trata de un ajuste fino supervisado sobre demostraciones de teleoperación del robot DEUX para la tarea de doblar ropa, utilizando el formato de acciones en espacio de articulaciones (joint space) en lugar de espacio cartesiano. El modelo consume tres cámaras y el estado articular completo del robot, y produce secuencias de 30 pasos de objetivos articulares.

El modelo se distribuye a través de la librería LeRobot 0.7.0 y está pensado para ser cargado con la clase `PI05Policy`. Con 4.143.404.816 parámetros y un repositorio de 9,4 GB en safetensors, es un modelo de escala media-grande que requiere GPU de datacenter para inferencia en tiempo real (el autor reporta 0,21-0,24 s por inferencia en una H200, compatible con control a 30 Hz).

Su relevancia es acotada pero práctica: es un ejemplo reproducible de ajuste fino de un modelo de política visuomotora generalista (VLA) sobre una tarea concreta con un robot real, incluyendo datos de validación y métricas de error de predicción de acciones. No emplea señales táctiles ni par de muñeca, lo que simplifica el hardware necesario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (VLA, vision-language-action), ajuste fino sobre `pi05_base` |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 3 imagenes + vector de estado de 28 dimensiones + instruccion de tarea) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (instruccion de tarea en ingles: "Fold the laundry") |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base`, la politica visuomotora π0.5 de Physical Intelligence integrada en LeRobot 0.7.0. La entrada combina tres flujos de imagen (`ego`, `left_hand_grasp`, `right_hand_grasp`) normalizados a [0,1], un vector de estado articular de 28 dimensiones en radianes (7 por brazo, 7 por mano) y una instruccion textual de tarea. La salida es un chunk de 30 acciones de 28 dimensiones (1 segundo a 30 Hz). El ajuste fino se realizo con `chunk_size=30`, `use_relative_actions=true` y `relative_exclude_joints=[hand]`: los brazos se predicen como desplazamiento relativo al estado actual y los motores de mano como valores absolutos, devolviendo el modelo acciones absolutas en inferencia.

El entrenamiento uso 50 episodios de teleoperacion del robot DEUX (46.564 fotogramas a 30 fps) con batch 32, 40.000 pasos (27,5 epocas), learning rate 2,5e-5 y precision bf16, en una unica H200 durante 25 horas. No se reporta uso de RLHF/DPO ni de datos tactiles o de par en muneca. La validacion se hizo sobre un conjunto independiente de 25 episodios (`..._261208_valid`), midiendo error absoluto medio de prediccion de acciones en bucle abierto sobre 1.934 fotogramas.

## Capacidades

- Generacion de trayectorias articulares para doblar ropa: produce chunks de 30 acciones de 28 dimensiones a partir de observaciones visuales y de estado.
- Percepcion visual multi-camara: integra vista egocentrica y dos vistas de agarre (mano izquierda y derecha).
- Condicionamiento por instruccion en lenguaje natural (tarea "Fold the laundry").
- Control bimanual coordinado con manos de 7 motores por lado.
- Prediccion de acciones relativas para brazos y absolutas para manos, con conversion automatica a acciones absolutas en inferencia.
- No soporta tool calling, function calling, agentes multi-paso, vision general, audio ni modo de razonamiento explicito; es una politica robotica, no un LLM conversacional.
- Capacidades multilingues: no aplicables; la instruccion de tarea esta en ingles.

## Casos de uso

- Automatizacion de doblado de ropa en laboratorio: cargar el checkpoint con `PI05Policy.from_pretrained` y ejecutar el bucle de control a 30 Hz enviando chunks de 30 acciones; adecuado porque el modelo fue entrenado exactamente en esa tarea y ese robot.
- Base para ajuste fino en tareas de manipulacion bimanual: sirve como inicializacion para otras tareas de plegado o manipulacion de tejidos con el mismo hardware DEUX.
- Investigacion en politicas VLA: permite comparar variantes (con y sin tokens tactiles, π0.5 frente a GR00T N1.7) bajo un protocolo de validacion reproducible en bucle abierto.
- Evaluacion de estrategias de representacion de acciones: el uso de acciones relativas en brazos y absolutas en manos es un caso de estudio concreto para quienes disenan esquemas de accion en robots.
- Prototipado de pipelines LeRobot: ejemplo funcional de integracion de `PI05Policy`, `make_pre_post_processors` y observaciones multi-camara en LeRobot 0.7.0.
- Generacion de datos sinteticos de trayectorias: las predicciones en bucle abierto pueden usarse para analizar la distribucion de acciones aprendida antes de desplegar en robot real.

## Benchmarks y rendimiento

El autor reporta error absoluto medio de prediccion de acciones en bucle abierto sobre el conjunto de validacion (1.934 fotogramas, horizonte de 30 pasos). No hay datos de tasa de exito en robot real.

| Modelo (40k pasos) | Error brazos | Error motores de mano |
|---|---|---|
| π0.5 (este checkpoint) | 2,49° | 6,73° |
| π0.5 + tokens tactiles | 2,52° | 6,86° |
| GR00T N1.7 | 2,72° | 7,13° |
| GR00T N1.7 + tokens tactiles | 2,75° | 7,10° |

La variabilidad entre semillas del mismo ajuste es de 0,03-0,05° en brazos y 0,08-0,11° en manos, por lo que la diferencia atribuible a los tokens tactiles queda dentro de ese margen. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, ya que no es un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 4,14 mil millones de parametros en bf16, el peso ronda los 8,3 GB, mas activaciones y buffers de vision, por lo que se recomienda al menos 16-24 GB de VRAM.
- GPU de referencia del autor: NVIDIA H200 (inferencia de 0,21-0,24 s por chunk).
- GPU recomendadas: H100, H200, A100 80 GB para despliegue en tiempo real; RTX 4090 (24 GB) es probablemente suficiente para inferencia en bf16, aunque no hay dato publicado.
- Cabe en GPU de consumo con 24 GB o mas si se confirma el uso en bf16; no hay informacion sobre cuantizacion a 8 o 4 bits.
- Despliegue: libreria LeRobot 0.7.0 con `PI05Policy` y `make_pre_post_processors`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,21-0,24 s por inferencia en H200; el autor recomienda reproducir a 30 Hz como en las demostraciones. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Error brazos (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 DEUX folding (este) | 4.143.404.816 | chunk de 30 acciones | 2,49° | no disponible | Hugging Face, LeRobot |
| π0.5 + tokens tactiles | no disponible | chunk de 30 acciones | 2,52° | no disponible | Referenciado en la model card |
| GR00T N1.7 | no disponible | chunk de 30 acciones | 2,72° | no disponible | Referenciado en la model card |
| GR00T N1.7 + tokens tactiles | no disponible | chunk de 30 acciones | 2,75° | no disponible | Referenciado en la model card |

No se dispone de datos de parametros, contexto ni licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha medido la tasa de exito en robot real; las metricas son de error de prediccion en bucle abierto, que no garantiza buen comportamiento en ejecucion cerrada.
- Entrenado con un unico robot (DEUX 1), una unica tarea ("Fold the laundry") y un unico tipo de prendas; la generalizacion a otras tareas, robots o ropa es incierta.
- No usa senales tactiles ni par de muneca, lo que limita la adaptacion a objetos que requieran fuerza controlada.
- Requiere exactamente tres camaras con los nombres `ego`, `left_hand_grasp` y `right_hand_grasp` y un estado de 28 dimensiones; cualquier desviacion del formato de observacion invalida la inferencia.
- La instruccion de tarea esta en ingles; no hay evidencia de soporte multilingue.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de alucinacion de acciones y de deriva acumulada en ejecuciones largas; el chunk de 30 acciones (1 s) obliga a re-planificar con frecuencia.
- Solo 50 episodios de entrenamiento (46.564 fotogramas), un volumen reducido que aumenta el riesgo de sobreajuste a las condiciones de iluminacion y posicion de las demostraciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/woozziam/pi05_deux_folding_laundry_joint_40k
- Dataset de entrenamiento: `woozziam/deux_folding_laundry_tactile_gr00t_261207_08` y `woozziam/deux_folding_laundry_tactile_gr00t_v3_261207_08`
- Dataset de validacion: `woozziam/deux_folding_laundry_tactile_gr00t_261208_valid`
- Libreria LeRobot: no disponible en la informacion proporcionada
- Paper de π0.5: no disponible en la informacion proporcionada
- Paper de GR00T N1.7: no disponible en la informacion proporcionada

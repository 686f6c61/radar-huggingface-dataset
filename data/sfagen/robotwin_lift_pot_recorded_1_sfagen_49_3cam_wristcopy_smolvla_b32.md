# SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristcopy_smolvla_b32

## Resumen

`SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristcopy_smolvla_b32` es un modelo de vision-lenguaje-accion (VLA) para robotica, obtenido mediante ajuste fino de `lerobot/smolvla_base` sobre un unico dataset de demostraciones de manipulacion bimanual. El modelo consume el estado articular del robot (vector de 6 dimensiones) junto con tres imagenes RGB de 256x256 (camara alta y dos camaras de muneca) y produce un vector de accion de 14 dimensiones, correspondiente a un brazo robotico de dos brazos.

La tarea concreta para la que se ha entrenado es "Raise the round kitchenpot with handles using both arms", es decir, levantar una olla redonda con asas usando ambos brazos. El dataset de entrenamiento contiene 50 episodios y 6231 fotogramas grabados a 30 FPS. El modelo pesa aproximadamente 450 millones de parametros y se distribuye en formato safetensors dentro del ecosistema LeRobot, con licencia Apache 2.0.

Su relevancia radica en que ejemplifica el flujo actual de politicas de imitacion compactas: un modelo base preentrenado (SmolVLA) que puede ajustarse con pocos datos de robot real y desplegarse en hardware de consumo, lo que reduce la barrera para prototipar tareas de manipulacion en laboratorios con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (SmolVLA), ajuste fino de `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA descrita en el articulo arXiv:2506.01844: un modelo VLA compacto que combina un codificador visual, un componente de lenguaje y una cabeza de politica que mapea observaciones a acciones. En este caso concreto, la politica recibe tres imagenes de 256x256 pixeles por paso de inferencia (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y un vector de estado de 6 dimensiones, y emite un vector de accion de 14 dimensiones. El tipo de robot declarado es `arm` (brazo).

El ajuste fino se realizo con LeRobot 0.6.2 sobre el dataset `SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristcopy`, compuesto por 50 episodios y 6231 fotogramas a 30 FPS de la tarea de levantar una olla con ambos brazos. La configuracion de entrenamiento registrada es: 20000 pasos, tamano de lote 32, optimizador AdamW, tasa de aprendizaje 0.0001 y semilla 1000. No se documenta en la informacion disponible si hubo tecnicas adicionales como RLHF, DPO o decodificacion especulativa.

## Capacidades

- Generacion de acciones de robot a partir de observaciones multimodales (estado + tres camaras).
- Control bimanual: el vector de salida de 14 dimensiones cubre dos brazos.
- Politica de imitacion entrenada para una tarea especifica de manipulacion (levantar una olla con asas).
- Consumo de tres flujos visuales simultaneos, incluida vision de muneca.
- Integracion nativa con el ecosistema LeRobot para entrenamiento, evaluacion y despliegue.
- Soporte de ejecucion en bucle con `lerobot-rollout` y duracion configurable.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o lenguaje natural generativo.

## Casos de uso

- Prototipado de manipulacion bimanual en laboratorio: el modelo permite ejecutar la tarea de levantar una olla con dos brazos usando `lerobot-rollout` y tres camaras, lo que sirve como punto de partida para validar el pipeline de adquisicion y control antes de escalar a tareas mas complejas.
- Investigacion en imitacion con pocos datos: con solo 50 episodios y 6231 fotogramas, el modelo demuestra que el ajuste fino de SmolVLA puede adaptarse a una tarea nueva, util para estudiar la relacion entre volumen de datos y exito de la politica.
- Evaluacion comparativa de politicas VLA: al estar disponible en el Hub con metadatos completos (configuracion de entrenamiento, dataset y semilla), sirve como referencia reproducible para comparar arquitecturas VLA en la misma tarea.
- Despliegue en hardware de consumo: con 450 millones de parametros y pesos en safetensors, el modelo puede cargarse en GPUs de gama media, adecuado para demostraciones en ferias o aulas sin acceso a clústeres.
- Generacion de datos sinteticos o aumento de dataset: la politica entrenada puede usarse para ejecutar la tarea y registrar trayectorias adicionales que alimenten un dataset mayor para el siguiente ciclo de entrenamiento.
- Integracion en pipelines de robotica con LeRobot: el modelo encaja directamente en los comandos `lerobot-rollout` y `lerobot-train`, lo que facilita su inclusion en flujos de integracion continua de politicas roboticas.
- Estudio de fallos y robustez: al ser una politica especifica de una tarea, permite analizar modos de fallo (posiciones de objeto, iluminacion, distracciones) antes de generalizar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en precision completa se situa en el orden de 2-3 GB, y en cuantizacion de 8 bits o 4 bits por debajo de 1-2 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base SmolVLA se describe como desplegable en hardware de consumo.
- Cabe en GPU de consumo: si, segun la descripcion del modelo base, que menciona despliegue en hardware de consumo; no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`), con soporte de camaras OpenCV a 640x480 y 30 FPS en el ejemplo de la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristcopy_smolvla_b32 | 450.046.176 | no disponible | Levantar olla bimanual | apache-2.0 | Hugging Face (LeRobot) |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | Base VLA general | no disponible en la informacion | Hugging Face (LeRobot) |
| Otras politicas LeRobot | no disponible | no disponible | Manipulacion | variable | Hugging Face (LeRobot) |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de otros modelos VLA comparables en la informacion disponible.

## Limitaciones y advertencias

- Entrenado para una unica tarea ("Raise the round kitchenpot with handles using both arms") y un unico tipo de robot (`arm`); no se espera generalizacion a otras tareas sin reentrenamiento.
- El dataset de entrenamiento es pequeno (50 episodios, 6231 fotogramas), lo que aumenta el riesgo de sobreajuste a las condiciones de grabacion.
- No hay resultados de evaluacion publicados, por lo que no se conoce la tasa de exito real de la politica.
- Las entradas estan fijadas a tres camaras de 256x256 y un vector de estado de 6 dimensiones; cualquier cambio en la configuracion de sensores requiere reentrenamiento.
- No se documentan sesgos, comportamiento multilingue ni riesgos de alucinacion en el sentido de modelos de lenguaje, al tratarse de una politica de accion.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion publicada desaconseja su uso en produccion sin validacion propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristcopy_smolvla_b32
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristcopy
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Articulo SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristcopy

# SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristtrue_smolvla_b32

## Resumen

Este repositorio contiene una política de robotica entrenada mediante aprendizaje por imitacion sobre la arquitectura SmolVLA (vision-language-action), un modelo compacto disenado para ejecutar tareas manipulativas en hardware de consumo. Lo desarrolla el usuario SFAgen a partir del modelo base `lerobot/smolvla_base`, dentro del ecosistema LeRobot de Hugging Face, y esta especializado en una unica tarea: centrar un bol sobre un plato llano de color gris verdoso.

La política consume observaciones multimodales (estado del brazo robotico y tres camaras a 256x256) y produce un vector de accion de 14 dimensiones a 30 FPS. Con 450 millones de parametros y un repositorio de 0,9 GB, el modelo es lo bastante pequeno para desplegarse en GPU de consumo, lo que lo hace relevante para experimentos reproducibles de robotica de bajo coste.

Se trata de un fine-tuning acotado (50 episodios, 9573 frames) que sirve como ejemplo de flujo completo de extremo a extremo con LeRobot: grabacion del dataset, entrenamiento y despliegue mediante `lerobot-rollout`. No incluye evaluacion publicada ni soporte multilingue declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, transformer con codificador visual y experto de acciones) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (politica de imitacion por paso, sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action que combina un codificador visual con un transformer ligero para generar acciones a partir de observaciones de camara y estado del robot. La politica recibe `observation.state` de forma `(6,)` y tres imagenes de 256x256 (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y devuelve un tensor de accion de forma `(14,)`. El modelo base es `lerobot/smolvla_base`, descrito en el paper arXiv:2506.01844.

El fine-tuning se realizo sobre el dataset `SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristtrue`, con 50 episodios, 9573 frames, 30 FPS y la instruccion "Center the bowl on top of the greenish-gray flat dinner plate." La configuracion fue de 20000 pasos, batch size 32, optimizador AdamW, learning rate 0,0001, semilla 1000 y LeRobot 0.6.2. No se documenta en la model card si hubo RLHF, DPO o refuerzo adicional; el procedimiento es aprendizaje por imitacion supervisado.

## Capacidades

- Generacion de acciones para un brazo robotico a partir de tres camaras sincronizadas y estado propioceptivo de 6 dimensiones.
- Ejecucion de una tarea concreta de manipulacion: colocar o centrar un bol sobre un plato.
- Inferencia a 30 FPS en el bucle de control, compatible con `lerobot-rollout`.
- Comprension visual integrada en la politica (dos camaras de muneca y una cenital).
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades multilingues.
- Modelo reentrenable: puede servir como plantilla para nuevos datasets grabados con LeRobot.

## Casos de uso

- Automatizacion de tareas domesticas de manipulacion: la politica ejecuta el gesto de colocar un bol sobre un plato a partir de las tres camaras, lo que sirve para prototipar asistentes de cocina con un brazo fisico.
- Evaluacion reproducible de SmolVLA: sirve como punto de partida para comparar configuraciones de fine-tuning (pasos, batch, camaras) sobre una tarea acotada y medible.
- Generacion de datasets de imitacion: el flujo documentado con `lerobot-train` permite grabar nuevos episodios y refinar el modelo con la misma receta (20000 pasos, batch 32, lr 1e-4).
- Investigacion en robotica de bajo coste: al disponer de 450 millones de parametros y 0,9 GB de pesos, se puede experimentar en una sola GPU de consumo sin clúster.
- Prototipos de control visual en tiempo real: la combinacion de tres camaras y acciones de 14 dimensiones sirve para validar pipelines de inferencia a 30 FPS en un bucle de control.
- Pruebas de sim2real: el dataset proviene de entornos de robotica con grabacion a 30 FPS, util para validar transferencia de politicas entrenadas en simulacion al brazo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la seccion de evaluacion vacia ("No evaluation results have been provided for this policy yet"), por lo que no hay tasas de exito por tarea ni comparacion con lineas base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 450 millones de parametros y pesos en safetensors, el consumo en precision completa es del orden de pocos GB, pero no se documenta la precision de despliegue.
- GPU recomendadas: no especificadas por el autor. SmolVLA se presenta en el paper como desplegable en hardware de consumo.
- GPU de consumo: el tamano del modelo y el repo de 0,9 GB sugieren compatibilidad con GPU consumer, aunque no hay datos de latencia ni pruebas publicadas.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base`, mas entrenamiento con `lerobot-train`; el repositorio usa la libreria `lerobot` y el formato safetensors.
- Latencia y throughput: no disponibles. El dataset se grabo a 30 FPS, pero no se reporta el rendimiento de inferencia real del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristtrue_smolvla_b32 | 450.046.176 | no disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes) | Fine-tuning de SmolVLA para una tarea concreta |
| lerobot/smolvla_base | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face | Modelo base del que deriva el anterior |
| Otros checkpoints SmolVLA de LeRobot | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Entrenado para una unica tarea ("Center the bowl on top of the greenish-gray flat dinner plate"); fuera de ese dominio no se garantiza ningun comportamiento util.
- Dataset muy pequeno: 50 episodios y 9573 frames, lo que aumenta el riesgo de sobreajuste a posiciones, iluminacion y objetos concretos del entorno de grabacion.
- Sin evaluacion publicada: no hay tasas de exito ni comparacion con lineas base, por lo que el rendimiento real es desconocido.
- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: no aplica en el sentido textual, pero si hay riesgo de acciones erratica o seguras fuera de distribucion; no se documenta mecanismo de parada de seguridad.
- Idioma: la instruccion de tarea esta en ingles; no se declara soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos del modelo base `lerobot/smolvla_base` para usos derivados.
- Caveat de produccion: requiere coincidencia exacta de los nombres de camara (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y de la forma de `observation.state` (6,) y `action` (14,); un robot distinto o un calibrado distinto invalida la politica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristtrue_smolvla_b32
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristtrue
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristtrue

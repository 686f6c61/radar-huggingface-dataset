# wangxun1010/pi05_so101_red_cube

## Resumen

π₀.₅ (Pi05) es un modelo de visión-lenguaje-acción (VLA) desarrollado por Physical Intelligence, disenado para generalizar a entornos y situaciones completamente nuevos que no se vieron durante el entrenamiento. Esta ficha concreta, `wangxun1010/pi05_so101_red_cube`, es un fine-tuning del modelo base `lerobot/pi05_base` realizado por el usuario `wangxun1010` mediante la libreria LeRobot, orientado a una tarea robotica muy especifica: recoger un cubo rojo y colocarlo en una zona negra usando un robot SO-101 (tipo `so_follower`).

El modelo consume observaciones multimodales (estado del robot de 6 dimensiones y dos flujos de imagen de 480x640 procedentes de las camaras `wrist` y `top`) y produce acciones de 6 dimensiones. Con aproximadamente 4.143 millones de parametros y un tamano de repositorio de 9,4 GB, se distribuye en formato safetensors y se ejecuta mediante el stack LeRobot.

Es relevante ahora porque ejemplifica el flujo de trabajo actual de la robotica de codigo abierto: partir de un VLA fundacional (Pi05) y adaptarlo con imitacion supervisada a una tarea concreta con solo 50 episodios y 43.933 fotogramas a 30 FPS. Sirve como referencia practica para quien quiera replicar el pipeline de entrenamiento y despliegue con LeRobot sobre hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (Pi05), implementacion LeRobot adaptada de OpenPI |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | so_follower (SO-101) |
| Camaras | wrist, top (3, 480, 640) |
| Entrada de estado | observation.state (6,) |
| Salida de accion | action (6,) |
| Libreria | lerobot 0.7.1 |
| Tamano del repositorio | 9,4 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de π₀.₅ (Pi05), un VLA de Physical Intelligence que evoluciona π₀ para generalizar a entornos no vistos. La implementacion utilizada es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence. La arquitectura combina percepcion visual (dos camaras), estado proprioceptivo del robot y generacion de acciones, aunque la model card no detalla la composicion interna de capas, el mecanismo de atencion ni el esquema exacto de fusion multimodal.

El entrenamiento se realizo por imitacion supervisada sobre el dataset `wangxun1010/so101-red-cube_20261202_160251`, compuesto por 50 episodios y 43.933 fotogramas a 30 FPS, con una unica tarea: "Pick the red cube and place it to the black area". La configuracion fue de 30.000 pasos, batch size 8, optimizador AdamW, learning rate 2,5e-05 y semilla 1000, sobre LeRobot 0.7.1. No se documenta el uso de RLHF, DPO ni tecnicas de refinamiento por preferencias; se trata de aprendizaje por imitacion puro partiendo del modelo base preentrenado.

## Capacidades

- Control robotico visomotor: genera acciones de 6 dimensiones a partir de dos vistas de camara y del estado del robot.
- Manipulacion de objetos: entrenado especificamente para recoger un cubo rojo y depositarlo en una zona negra.
- Percepcion multimodal: procesa simultaneamente imagenes de muneca (`wrist`) y vista superior (`top`) a 480x640.
- Ejecucion de politicas en tiempo real mediante `lerobot-rollout` con estrategia base.
- Reentrenamiento y fine-tuning desde el mismo modelo base (`lerobot/pi05_base`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es una politica de accion, no un agente conversacional).
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no se documentan modos de pensamiento, vision general, audio ni otras funciones adicionales.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger el cubo rojo y colocarlo en la zona negra sobre un SO-101, adecuado para prototipos de manipulacion con hardware de bajo coste.
- Banco de pruebas de imitation learning: sirve como referencia reproducible para validar el pipeline `lerobot-train` + `lerobot-rollout` con 50 episodios y 30.000 pasos.
- Base para fine-tuning de nuevas tareas: partiendo de `lerobot/pi05_base`, se puede reentrenar con un dataset propio y comparar curvas de aprendizaje frente a este ejemplo.
- Investigacion en generalizacion VLA: permite estudiar como un modelo fundacional adaptado con pocos datos se comporta ante variaciones de posicion, iluminacion o distractores (aunque no hay evaluacion publicada).
- Demostraciones docentes de robotica de codigo abierto: util para cursos y talleres que ensenen a grabar datos, entrenar y desplegar politicas con LeRobot.
- Validacion de integracion de camaras y calibracion: el ejemplo concreto de dos camaras y estado de 6 dimensiones sirve para verificar la configuracion de hardware antes de escalar a tareas mas complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 4.143 millones de parametros, una estimacion orientativa en precision completa rondaria los 16 GB, y en cuantizacion de 8 bits unos 8 GB, aunque no hay dato oficial.
- GPU recomendadas: no disponibles; el entrenamiento se realizo con `--policy.device=cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; por tamano de parametros podria caber en GPUs de consumo con suficiente VRAM, pero no hay dato oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_so101_red_cube (este) | 4.143 M | no disponible | Pick-and-place cubo rojo | gemma | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | VLA generalista | no disponible | Hugging Face |
| π₀ (Pi0) original | no disponible | no disponible | VLA generalista | no disponible | OpenPI |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado para una unica tarea y un unico entorno: "Pick the red cube and place it to the black area"; no se espera generalizacion fuera de ese escenario.
- Dataset muy reducido (50 episodios, 43.933 fotogramas), lo que limita la robustez ante variaciones de posicion, iluminacion o distractores.
- Sin resultados de evaluacion publicados: no hay tasa de exito medida en robot real.
- Dependencia de la configuracion exacta de camaras (`wrist` y `top`) y del estado de 6 dimensiones; nombres e indices deben coincidir con los de entrenamiento.
- Licencia `gemma`: conviene revisar los terminos de la licencia Gemma antes de uso comercial, ya que impone condiciones especificas.
- Riesgo de sobreajuste al entorno de grabacion y de fallo ante objetos o zonas distintas a las entrenadas.
- No se documentan sesgos, capacidades multilingues ni comportamiento fuera de la tarea; no aplica el riesgo de alucinacion textual en el sentido habitual, pero si el riesgo de acciones erroneas en el robot.
- Requiere calibracion previa del robot y de las camaras segun la guia de hardware de LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangxun1010/pi05_so101_red_cube
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/wangxun1010/so101-red-cube_20261202_160251
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=wangxun1010/so101-red-cube_20261202_160251
- Blog de Pi05 (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia LeRobot pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference

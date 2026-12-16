# SamShumChun/lerobot_sayhi_pose_c_smolvla_1

## Resumen

`SamShumChun/lerobot_sayhi_pose_c_smolvla_1` es un policy de vision-lenguaje-accion (VLA) basado en SmolVLA y afinado por el usuario SamShumChun a partir del checkpoint base `lerobot/smolvla_base`. Su proposito concreto es ejecutar la tarea robotica "sayhi" sobre un robot `so_follower` (SO-100/SO-101 de bajo coste) con una camara frontal, consumiendo estado articular de 6 dimensiones e imagenes de 256x256 y produciendo comandos de accion de 6 dimensiones.

SmolVLA es un modelo VLA compacto disenado para imitacion robotica en hardware de consumo: combina un backbone de vision-lenguaje pequeno con un modulo de accion y un mecanismo de atencion entre flujos de tokens, lo que reduce el coste computacional frente a VLA de gran escala como OpenVLA o pi0. El paper asociado (arXiv:2506.01844) lo presenta como una alternativa eficiente para despliegue en GPUs consumer.

Este repositorio concreto es un fine-tune de investigacion con solo 16 episodios y 6973 frames a 30 FPS, sin resultados de evaluacion publicados. Es relevante como ejemplo reproducible del flujo de entrenamiento de LeRobot 0.7.2 y como policy de tarea unica, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, transformer con modulo de accion; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 450.046.176 (450 M, segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (policy de imitacion por paso, sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo recibe una instruccion textual de tarea, "sayhi", pero no se documenta cobertura multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |
| Tamano del repositorio | 23,3 GB |
| Modelo base | lerobot/smolvla_base (fine-tune) |
| Tipo de robot | so_follower |
| Camaras | front (3 entradas visuales de (3, 256, 256) en la configuracion de la model card) |
| Entrada de estado | `observation.state` de forma (6,) |
| Salida | `action` de forma (6,) |
| Dataset de entrenamiento | SamShumChun/lerobot_sayhi_dataset_a_20261114_124837 (16 episodios, 6973 frames, 30 FPS) |
| Pipeline | robotics |
| Descargas / likes | 60 / 0 |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action que toma observaciones multimodales (imagenes de camara y estado propioceptivo del robot) junto con una instruccion en lenguaje natural y predice acciones continuas para el efector. La model card enlaza el paper arXiv:2506.01844 y describe el modelo como "compact, efficient vision-language-action model" capaz de desplegarse en hardware de consumo; no se detallan en la informacion disponible el numero de capas, la dimension oculta ni el esquema exacto de fusion entre el backbone VLM y el modulo de accion.

El fine-tune se realizo con LeRobot 0.7.2 sobre el dataset `lerobot_sayhi_dataset_a_20261114_124837`, con 40.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-4 y semilla 1000. El dataset contiene 16 episodios y 6973 frames grabados a 30 FPS para la tarea "sayhi". No se documenta en la informacion proporcionada el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el entrenamiento es de imitacion supervisada (behavior cloning) sobre demostraciones.

## Capacidades

- Generacion de acciones roboticas continuas de 6 dimensiones a partir de observaciones visuales y de estado articular.
- Condicionamiento por instruccion textual de tarea ("sayhi") en el momento de la inferencia.
- Procesamiento de tres flujos de imagen de 256x256 (la model card declara `camera1`, `camera2` y `camera3`, aunque el campo "Cameras" indica `front`).
- Ejecucion en bucle cerrado sobre robot `so_follower` mediante `lerobot-rollout`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision general, audio ni modo de razonamiento extendido; es un policy de imitacion de tarea unica.
- Capacidades multilingues: no disponibles; la unica instruccion documentada es la cadena "sayhi".

## Casos de uso

- Demostracion de saludo robotico en laboratorio: el policy ejecuta la tarea "sayhi" sobre un SO-100/SO-101 con `lerobot-rollout --strategy.type=base`, util como ejemplo reproducible de un pipeline VLA completo en hardware de bajo coste.
- Prototipado de imitacion de una sola tarea: sirve como plantilla para validar el flujo `lerobot-train` con un dataset pequeno (16 episodios) antes de escalar a tareas mas complejas.
- Docencia y formacion en robotica: el modelo y su dataset asociado permiten mostrar de extremo a extremo la grabacion de teleoperacion, el entrenamiento de un policy y el despliegue en un robot real.
- Benchmark interno de infraestructura de inferencia: al tener 450 M de parametros, permite medir latencia de control a 30 FPS en GPUs consumer y comparar configuraciones de camaras y puertos.
- Base para fine-tuning posterior: al derivar de `lerobot/smolvla_base` con licencia Apache 2.0, puede reutilizarse como punto de partida para nuevas tareas de manipulacion en el mismo tipo de robot.
- Validacion de integracion LeRobot: util para comprobar compatibilidad de versiones de `lerobot` (0.7.2), nombres de claves de observacion y calibracion de camaras antes de entrenar policies mayores.
- No se recomienda su uso en atencion al cliente, generacion de codigo, analisis de documentos ni ninguna tarea de lenguaje general: el modelo no esta disenado ni entrenado para ello.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet." Tampoco se proporcionan tasas de exito en robot real, latencias medidas ni comparativas numericas con otros policies.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 450 M de parametros en safetensors, el peso en precision completa (fp32) ronda 1,8 GB y en bf16/fp16 alrededor de 0,9 GB; a ello hay que sumar el coste de los tres flujos de imagen de 256x256 y del backbone de vision. El repositorio ocupa 23,3 GB, lo que sugiere que incluye checkpoints intermedios y no solo los pesos finales.
- GPU recomendadas: no se especifican en la informacion proporcionada. El paper de SmolVLA lo describe como desplegable en hardware de consumo, por lo que una GPU consumer con al menos 4-8 GB de VRAM seria el objetivo razonable, aunque no hay cifras confirmadas.
- Cabe en GPU consumer: si, segun la descripcion del paper ("can be deployed on consumer-grade hardware"); no se detallan modelos concretos.
- Opciones de despliegue: `lerobot-rollout` (CLI de LeRobot) con `--policy.path=SamShumChun/lerobot_sayhi_pose_c_smolvla_1`; entrenamiento con `lerobot-train`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un policy VLA de robotica.
- Latencia y throughput: no disponibles. El dataset se grabo a 30 FPS, lo que sugiere que el bucle de control debe sostener esa frecuencia, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamShumChun/lerobot_sayhi_pose_c_smolvla_1 | 450 M | no disponible | sin evaluacion publicada | Apache 2.0 | Hub de Hugging Face (60 descargas) |
| lerobot/smolvla_base | no disponible en la informacion proporcionada | no disponible | descrito en arXiv:2506.01844 como competitivo a coste reducido | no disponible en la informacion proporcionada | Hub de Hugging Face |
| OpenVLA | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| pi0 | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

La comparacion cuantitativa con OpenVLA o pi0 no puede elaborarse con rigor porque la informacion proporcionada no incluye sus especificaciones ni resultados; se citan solo como alternativas de la misma categoria (VLA para robotica) y se marcan como no disponibles.

## Limitaciones y advertencias

- Entrenado con solo 16 episodios y 6973 frames para una unica tarea ("sayhi"); la generalizacion a posiciones, iluminacion, objetos o robots distintos es muy limitada y no ha sido evaluada.
- No hay resultados de evaluacion en robot real: se desconoce la tasa de exito.
- El modelo espera exactamente las claves de observacion con las que se entreno (`observation.state` de forma (6,), tres imagenes de 256x256); un desajuste en nombres de camaras o calibracion provoca fallos de inferencia.
- La model card declara `Cameras: front` pero lista tres entradas visuales (`camera1`, `camera2`, `camera3`); conviene verificar la configuracion real antes de desplegar.
- Riesgo de alucinacion en el sentido de acciones fuera de distribucion: al ser un policy de imitacion, puede producir comandos inseguros ante entradas no vistas; se recomienda supervisar el robot y aplicar limites de seguridad en el controlador.
- Sesgos: no evaluados; el dataset proviene de un unico operador y un unico entorno.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset asociado pueden tener condiciones adicionales no detalladas en la informacion proporcionada; conviene revisar sus respectivas model cards.
- El repositorio ocupa 23,3 GB, muy por encima de lo esperable para 450 M de parametros, lo que indica checkpoints intermedios; hay que descargar solo los ficheros necesarios.
- No es un modelo de lenguaje general: no debe usarse para generacion de texto, codigo ni conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamShumChun/lerobot_sayhi_pose_c_smolvla_1
- Dataset de entrenamiento: https://huggingface.co/datasets/SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamShumChun/lerobot_sayhi_dataset_a_20261114_124837
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference

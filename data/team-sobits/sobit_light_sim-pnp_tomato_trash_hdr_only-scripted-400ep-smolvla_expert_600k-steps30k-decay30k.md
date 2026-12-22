# team-sobits/sobit_light_sim-pnp_tomato_trash_hdr_only-scripted-400ep-smolvla_expert_600k-steps30k-decay30k

## Resumen

`team-sobits/sobit_light_sim-pnp_tomato_trash_hdr_only-scripted-400ep-smolvla_expert_600k-steps30k-decay30k` es un modelo de politica visiomotor entrenado con LeRobot sobre la arquitectura SmolVLA (vision-language-action). Lo publica el usuario `team-sobits` y es un ajuste fino de `lerobot/smolvla_base`, orientado a una unica tarea de manipulacion: lanzar una lata de tomate a una papelera. El modelo consume observaciones de estado del robot (11 dimensiones) y dos camaras (cabeza y mano) y produce un vector de accion de 11 dimensiones en cada paso de control.

Su relevancia practica reside en que demuestra el flujo completo de imitacion en robotica con un modelo compacto (alrededor de 450 millones de parametros) que puede ejecutarse en hardware de consumo, sin necesidad de grandes infraestructuras de inferencia. El repositorio incluye los comandos de LeRobot para desplegar la politica sobre un robot `mobile_manipulator` y para reentrenarla sobre nuevos conjuntos de datos.

La ficha refleja que se trata de un modelo especializado y de nicho: no es un modelo de lenguaje general, sino una politica de control entrenada sobre 400 episodios de simulacion a 10 FPS (157.031 fotogramas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, transformer multimodal con experto de accion) |
| Parametros totales | 450.046.176 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica como ventana de texto; politica por paso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Modelo base | lerobot/smolvla_base |
| Tamano del repositorio | 4.8 GB |
| Tipo de robot | mobile_manipulator |
| Camaras | head_camera, hand_camera |
| Entrada observation.state | shape (11,) |
| Entrada observation.images.head_camera | shape (3, 480, 640) |
| Entrada observation.images.hand_camera | shape (3, 480, 848) |
| Salida action | shape (11,) |
| Tarea | "Throw the tomato can into the trash bin" |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura vision-language-action compacta descrita en el articulo arXiv:2506.01844. Combina un codificador visual y un modelo de lenguaje pequeno con un modulo de accion que genera comandos motores continuos a partir de la observacion multimodal. El modelo aqui publicado es un ajuste fino del checkpoint base `lerobot/smolvla_base` sobre el conjunto de datos `team-sobits/sobit_light_sim-pnp_tomato_trash_mix_hdr_only-scripted-400ep`.

El entrenamiento se realizo con LeRobot 0.6.1 durante 30.000 pasos, con tamano de lote 20, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. El conjunto de datos contiene 400 episodios y 157.031 fotogramas a 10 FPS, generados en simulacion con guiones (scripted). El nombre del repositorio sugiere un regimen de decaimiento de la tasa de aprendizaje a partir de los 30.000 pasos, aunque la model card no detalla el esquema de decaimiento ni los datos de preentrenamiento del modelo base.

## Capacidades

- Control visiomotor de un robot manipulador movil a partir de dos camaras y del estado articular.
- Generacion de acciones continuas de 11 dimensiones por paso de control.
- Ejecucion de una tarea concreta: coger una lata de tomate y arrojarla a una papelera.
- Inferencia en bucle cerrado sobre el robot mediante `lerobot-rollout`.
- Reentrenamiento y ajuste fino sobre nuevos conjuntos de datos con `lerobot-train`.
- No dispone de capacidades de lenguaje natural, tool calling, agentes, razonamiento multi-paso ni generacion de texto.

## Casos de uso

- Manipulacion movil en simulacion: ejecutar la politica sobre un robot `mobile_manipulator` simulado para validar el pipeline de imitacion antes de pasar a hardware real, usando los comandos de `lerobot-rollout` incluidos en la model card.
- Recogida de residuos en entornos controlados: el modelo esta entrenado especificamente para depositar una lata en una papelera, lo que permite prototipar tareas de limpieza automatizada en laboratorio con dos camaras (cabeza y mano).
- Base para ajuste fino en nuevas tareas: al derivar de `lerobot/smolvla_base`, sirve como punto de partida para reentrenar con `lerobot-train` sobre otros objetos o contenedores modificando el dataset y el campo `--task`.
- Investigacion en aprendizaje por imitacion: permite reproducir el flujo completo de LeRobot (grabacion, entrenamiento, rollout) y comparar hiperparametros (pasos, lote, tasa de aprendizaje) sobre una tarea acotada y repetible.
- Evaluacion de robustez de politicas VLA: al ser una tarea sencilla y con guiones, es util para medir sensibilidad a cambios de posicion de objeto, iluminacion o distractores en simulacion.
- Docencia y formacion en robotica: el repositorio documenta instalacion, calibracion de hardware, grabacion de datos y despliegue, lo que lo convierte en un ejemplo didactico completo de politica visiomotora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 450 millones de parametros en safetensors (aproximadamente 1,8 GB en FP32 o 0,9 GB en FP16), la inferencia cabe holgadamente en GPUs de consumo, pero la model card no publica cifras de memoria.
- GPU recomendadas: no disponibles. SmolVLA se describe como desplegable en hardware de consumo; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: si, segun la descripcion general de SmolVLA ("can be deployed on consumer-grade hardware"); no se detalla que tarjetas concretas.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con `--policy.device=cuda` para entrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles. El dataset se graba a 10 FPS, pero no se publica la latencia de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SmolVLA fine-tuned) | 450.046.176 | no disponible | sin evaluacion publicada | Apache-2.0 | Hugging Face (team-sobits) |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face (lerobot) |
| Otros modelos VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas (por ejemplo, otros modelos VLA de robotica) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Entrenado para una unica tarea ("Throw the tomato can into the trash bin") y en simulacion con guiones; el rendimiento en el mundo real o con objetos distintos no esta validado.
- No hay resultados de evaluacion publicados (ni tasa de exito ni numero de ensayos), por lo que no se puede estimar su fiabilidad en produccion.
- Depende de la configuracion exacta de camaras y del robot: los nombres de camara (`head_camera`, `hand_camera`) y las dimensiones deben coincidir con las observaciones de entrenamiento.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, tool calling ni agentes.
- Riesgo de sobreajuste al dominio de simulacion y a las condiciones de iluminacion y posiciones del dataset de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `lerobot/smolvla_base` y los datos de entrenamiento deben verificarse por separado.
- No se documentan sesgos, idiomas ni cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/team-sobits/sobit_light_sim-pnp_tomato_trash_hdr_only-scripted-400ep-smolvla_expert_600k-steps30k-decay30k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/team-sobits/sobit_light_sim-pnp_tomato_trash_mix_hdr_only-scripted-400ep
- Articulo SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=team-sobits/sobit_light_sim-pnp_tomato_trash_mix_hdr_only-scripted-400ep

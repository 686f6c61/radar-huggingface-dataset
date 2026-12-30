# SFAgen/robotwin_place_empty_cup_recorded_50_3cam_smolvla_b32

## Resumen

`SFAgen/robotwin_place_empty_cup_recorded_50_3cam_smolvla_b32` es una politica de imitacion (vision-language-action, VLA) derivada de SmolVLA, el modelo compacto de accion visual-lenguaje publicado en el paper arXiv:2506.01844 y distribuido por Hugging Face dentro del ecosistema LeRobot. El autor del repositorio, SFAgen, ha realizado un fine-tuning de `lerobot/smolvla_base` sobre un conjunto de datos propio de 50 episodios y 8.691 fotogramas grabados a 30 FPS con tres camaras, centrado en una unica tarea de manipulacion: coger una taza azul de base redondeada y depositarla sobre un posavasos de madera gris.

El modelo no es un LLM de proposito general, sino un controlador de robot: consume el estado articular (vector de 6 dimensiones) y tres imagenes RGB de 256x256 (camaras `cam_high`, `cam_left_wrist` y `cam_right_wrist`) y emite un vector de accion de 14 dimensiones a cada paso de control. Su relevancia radica en que demuestra el flujo completo de entrenamiento de una politica VLA de bajo coste computacional con LeRobot 0.6.2, con pesos en safetensors (aproximadamente 450 millones de parametros, 0,9 GB de repositorio) y licencia Apache 2.0, lo que facilita su reproduccion y su despliegue en hardware de consumo.

Al estar entrenada sobre un dataset muy pequeno y altamente especializado, la ficha debe leerse como referencia tecnica de una politica concreta y no como un modelo generalista: no hay evaluacion publicada y su dominio de aplicacion se limita estrictamente a la tarea descrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action; modelo base `lerobot/smolvla_base`) |
| Parametros totales | 450.046.176 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje conversacional; recibe instrucciones textuales de tarea) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tipo de robot | `arm` |
| Camaras | `cam_high`, `cam_left_wrist`, `cam_right_wrist` |
| Entrada de estado | `observation.state`, shape `(6,)` |
| Entrada visual | tres imagenes `(3, 256, 256)` (`observation.images.camera1/2/3`) |
| Salida | `action`, vector `(14,)` |
| Tamano del repositorio | 0,9 GB |
| Modelo base | `lerobot/smolvla_base` |
| Dataset de entrenamiento | `SFAgen/robotwin_place_empty_cup_recorded_50_3cam` |

## Arquitectura y entrenamiento

La arquitectura corresponde a SmolVLA, un modelo vision-language-action disenado para ser compacto y ejecutable en hardware de consumo, segun la descripcion del paper asociado (arXiv:2506.01844). A partir de los metadatos del Hub, el checkpoint tiene aproximadamente 450 millones de parametros y se serializa en safetensors. La politica acepta simultaneamente observaciones visuales de tres camaras a 256x256 pizeles, el estado del robot en 6 dimensiones y una instruccion textual de tarea, y produce acciones continuas de 14 dimensiones. No se dispone de detalles adicionales sobre la composicion de la torre de vision, la codificacion del lenguaje ni la cabeza de accion en la informacion proporcionada.

El entrenamiento es un fine-tuning de `lerobot/smolvla_base` sobre `SFAgen/robotwin_place_empty_cup_recorded_50_3cam`, dataset de 50 episodios, 8.691 fotogramas y 30 FPS con la instruccion "Lift the rounded base blue cup up and drop it on the flat surface gray wooden coaster." La configuracion registrada es de 20.000 pasos de entrenamiento, batch size 32, optimizador AdamW, learning rate 0,0001 y semilla 1000, gestionada con LeRobot 0.6.2. No consta en la informacion disponible si hubo fases de refuerzo, DPO, data augmentation ni ajuste especifico de atencion o decodificacion.

## Capacidades

- Generacion de acciones motoras continuas de 14 dimensiones para un brazo robotico en tareas de manipulacion.
- Percepcion visual multimodal a partir de tres camaras RGB de 256x256 (vista central y dos vistas de muneca).
- Condicionamiento por instruccion en lenguaje natural para seleccionar la tarea a ejecutar.
- Política de imitacion entrenada para una tarea concreta: levantar una taza azul y colocarla en un posavasos de madera gris.
- Integracion nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No dispone de capacidades de tool calling, razonamiento multi-paso, vision generalista, audio ni generacion de texto conversacional.

## Casos de uso

- Despliegue de una tarea de pick-and-place en un brazo de laboratorio: la politica ejecuta `lerobot-rollout` con tres camaras sincronizadas y reproduce la secuencia de agarre y colocacion sobre el posavasos durante episodios de hasta 60 segundos.
- Banco de pruebas para experimentos de imitacion visual-lenguaje: sirve como referencia de fine-tuning de SmolVLA con un dataset pequeno (50 episodios), util para comparar hiperparametros, tasa de aprendizaje y numero de pasos.
- Validacion de hardware y calibracion de camaras: al requerir tres vistas concretas (`cam_high`, `cam_left_wrist`, `cam_right_wrist`), permite comprobar el pipeline de adquisicion de imagenes y la sincronizacion con el estado articular de 6 dimensiones.
- Prototipado en robótica educativa: el tamano del checkpoint (0,9 GB, ~450 M de parametros) y la licencia Apache 2.0 permiten ejecutarlo en estaciones con GPU de consumo para pruebas de agarre de objetos ligeros.
- Generacion de datos sinteticos o aumento de dataset: puede ejecutarse en bucle sobre el simulador o sobre el brazo fisico para registrar rollouts adicionales y ampliar el conjunto de entrenamiento.
- Referencia de pipeline de imitacion para replicar el flujo en nuevas tareas: la configuracion documentada (AdamW, lr 1e-4, batch 32, 20.000 pasos) sirve de plantilla para reentrenar la politica sobre tareas equivalentes en el mismo tipo de robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el paper describe SmolVLA como desplegable en hardware de consumo, y con ~450 M de parametros en safetensors el peso en memoria ronda el rango de 1 GB en float32 y menos en precision reducida (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. El autor no especifica GPU concretas; el comando de ejemplo usa `--policy.device=cuda`.
- Compatibilidad con GPU de consumo: plausible segun la descripcion del modelo base ("consumer-grade hardware"), sin cifras publicadas por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) y, para entrenamiento, `lerobot-train` con `--policy.path=SFAgen/robotwin_place_empty_cup_recorded_50_3cam_smolvla_b32`; no se menciona soporte verificado de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. El dataset esta a 30 FPS, pero no se publica la latencia real de inferencia de la politica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_place_empty_cup_recorded_50_3cam_smolvla_b32 | 450.046.176 | no disponible | Manipulacion (colocar taza en posavasos) | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | Modelo base VLA de proposito general para brazos | apache-2.0 | Hugging Face |
| Otros checkpoints de SmolVLA en LeRobot | no disponible | no disponible | Tareas de manipulacion concretas | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento (tasa de exito, latencia, benchmarks) entre esta politica y sus alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No hay evaluacion publicada: no se conoce la tasa de exito real de la politica en el robot objetivo.
- Entrenada sobre un dataset minimo (50 episodios, 8.691 fotogramas, una unica tarea), por lo que se espera una generalizacion muy limitada a cambios de posicion de la taza, iluminacion, distractores u otros objetos.
- Requiere exactamente las tres camaras y el estado articular de 6 dimensiones con los que fue entrenada; cualquier cambio en la configuracion de sensores invalida la politica.
- El vector de accion tiene 14 dimensiones y depende de la morfologia del brazo; no es portable sin reentrenamiento a otro robot.
- La instruccion de tarea debe proporcionarse en el formato utilizado durante el entrenamiento; no se documenta soporte multilingue ni sensibilidad a variaciones de esa instruccion.
- Riesgo de alucinacion en sentido estricto bajo (no es un modelo generativo de texto), pero la politica puede ejecutar movimientos incorrectos cuando la escena difiere del dominio de entrenamiento.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero el repositorio no incluye garantias ni informacion sobre sesgos, seguridad fisica o protocolos de parada de emergencia del robot.
- El autor advierte que las etiquetas o secciones de evaluacion de la model card son plantillas sin completar; cualquier cifra ausente debe tratarse como no disponible.
- No se especifican requisitos de cuantizacion ni versiones minimas de CUDA/LeRobot mas alla de 0.6.2.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SFAgen/robotwin_place_empty_cup_recorded_50_3cam_smolvla_b32
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_place_empty_cup_recorded_50_3cam
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_place_empty_cup_recorded_50_3cam
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA (arXiv:2506.01844): https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference

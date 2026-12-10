# sdadasdaga/act_pick_cube

## Resumen

`sdadasdaga/act_pick_cube` es una politica de aprendizaje por imitacion basada en el metodo Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. La desarrolla el usuario sdadasdaga y se distribuye a traves de LeRobot, la libreria de Hugging Face para aprendizaje automatico en robotica real. No es un modelo de lenguaje: es una politica visomotora que mapea observaciones (estado articular de 6 dimensiones y dos imagenes de camara) a acciones de 6 dimensiones para un brazo robotico SO-101 (tipo `so_follower`).

El modelo resuelve una tarea concreta y acotada: recoger un cubo verde y devolverlo a su posicion original. Se entreno con 50 episodios de teleoperacion (17.950 fotogramas a 30 FPS) del dataset `sdadasdaga/so101_green_cube_50ep`. Con 51.668.614 parametros y un repositorio de 0,4 GB, es un modelo pequeno orientado a inferencia en tiempo real sobre hardware de robotica de bajo coste.

Su relevancia es practica: demuestra el flujo completo de LeRobot para entrenar y desplegar politicas ACT en robots SO-101, y sirve como referencia reproducible para quien quiera replicar el pipeline con su propio dataset. La licencia Apache 2.0 permite reutilizacion comercial y modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural como entrada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` (SO-101) |
| Camaras de entrada | `overhead`, `wrist` (3, 480, 640) |
| Estado de entrada | `observation.state` (6,) |
| Salida | `action` (6,) |
| Tamano del repositorio | 0,4 GB |
| Libreria | lerobot 0.6.0 |
| Dataset de entrenamiento | sdadasdaga/so101_green_cube_50ep (50 episodios, 17.950 fotogramas, 30 FPS) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion que predice chunks de acciones cortos en lugar de pasos individuales, lo que reduce el error de acumulacion y mejora la estabilidad en tareas de manipulacion. La arquitectura combina un codificador de imagenes (para las dos camaras, `overhead` y `wrist`) con un transformer que fusiona las representaciones visuales con el estado articular y genera una secuencia de acciones de 6 dimensiones. El modelo consume `observation.state` de forma (6,) y dos imagenes RGB de 480x640, y produce `action` de forma (6,).

El entrenamiento se realizo con LeRobot 0.6.0 sobre 50 episodios teleoperados (17.950 fotogramas a 30 FPS) de la tarea "Pick up the green cube and place it back in its original position". La configuracion documentada es: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el uso de RLHF, DPO ni tecnicas de refuerzo; es aprendizaje supervisado puro a partir de demostraciones. No se especifica el numero de tokens ni la composicion del dataset mas alla de los episodios y fotogramas indicados.

## Capacidades

- Manipulacion robotica visomotora: recoger un cubo verde y devolverlo a su posicion original, segun la tarea de entrenamiento.
- Fusion de dos vistas de camara (`overhead` y `wrist`) con el estado articular del robot para generar acciones.
- Prediccion de chunks de acciones, lo que aporta suavidad y robustez frente a errores acumulados.
- Control de un brazo SO-101 (`so_follower`) con acciones de 6 dimensiones.
- Ejecucion en tiempo real a 30 FPS mediante `lerobot-rollout`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbolico ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: usar la politica para recoger y recolocar un cubo verde en un banco de pruebas con SO-101, sirviendo como base para tareas de manipulacion repetitivas.
- Prototipado rapido de politicas ACT: el modelo sirve como referencia funcional para validar el pipeline de LeRobot (grabacion, entrenamiento, rollout) antes de escalar a tareas propias.
- Docencia e investigacion en aprendizaje por imitacion: permite demostrar el ciclo completo de teleoperacion a despliegue con un coste de hardware bajo y un modelo de 51,7 M de parametros.
- Benchmark interno de hardware: al ser una tarea acotada y reproducible, se puede usar para comparar latencias y tasas de exito entre configuraciones de camaras, GPUs o brazos SO-101.
- Base para fine-tuning con nuevos objetos: partir de estos pesos y reentrenar con un dataset propio para tareas de recogida de otros objetos o posiciones.
- Validacion de calibracion de camaras y robot: la dependencia de las vistas `overhead` y `wrist` permite verificar que la calibracion y la sincronizacion de sensores son correctas antes de entrenar tareas mas complejas.
- Demostracion de despliegue en el borde: con 0,4 GB de pesos, es viable ejecutar la inferencia en un equipo con GPU de consumo junto al robot, sin infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion en robot real para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parametros en safetensors (aproximadamente 0,2 GB en FP32) la huella es muy reducida y cabe en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA es suficiente; una RTX 3060, RTX 4090 o superior permite inferencia holgada. Tambien es viable en CPU para pruebas, aunque la latencia a 30 FPS puede no cumplirse.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con al menos 4 GB de VRAM; el cuello de botella real es el procesamiento de las dos imagenes de 480x640.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial de LeRobot); el modelo no esta pensado para vLLM, llama.cpp, Ollama ni TGI, que son servidores de modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. La model card no reporta latencia; el sistema esta disenado para operar a 30 FPS junto con el robot y las camaras.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sdadasdaga/act_pick_cube | 51,7 M | ACT | Pick-and-place de cubo verde en SO-101 | no aplica | Apache 2.0 | Hugging Face (LeRobot) |
| Politicas ACT genericas de LeRobot | variable | ACT | Manipulacion segun dataset | no aplica | Apache 2.0 (tipico) | Hugging Face / LeRobot |
| Diffusion Policy (referencia del ecosistema LeRobot) | variable | Diffusion | Manipulacion visomotora | no aplica | variable | Repositorios de investigacion |
| VLA de proposito general (p. ej. familias tipo RT/OpenVLA) | cientos de millones a miles de millones | Transformer VLA | Manipulacion guiada por lenguaje | no disponible | variable | Hugging Face / GitHub |

La comparacion directa con modelos de lenguaje no aplica: este modelo es una politica robotica especializada. Frente a un VLA de proposito general, ACT es mucho mas pequeno y ligero, pero solo funciona en la tarea y el robot para los que fue entrenado. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: solo esta entrenado para la tarea "Pick up the green cube and place it back in its original position" con un robot SO-101; no generaliza a otros objetos, posiciones o tareas.
- Sin evaluacion publicada: no hay tasas de exito en robot real, por lo que se desconoce su robustez ante cambios de iluminacion, distracciones o posiciones nuevas.
- Dependencia de calibracion: requiere que las camaras `overhead` y `wrist` esten en la misma configuracion y que el robot este calibrado como en el entrenamiento; pequenas variaciones pueden degradar el comportamiento.
- Dataset pequeno: 50 episodios y 17.950 fotogramas son una base limitada; el modelo puede sobreajustar a las condiciones exactas de recogida de datos.
- Sin capacidades de lenguaje: no procesa instrucciones en lenguaje natural, no soporta tool calling ni agentes; no debe presentarse como un LLM.
- Riesgo de alucinacion en sentido figurado: como politica de imitacion, puede generar acciones incorrectas o inseguras ante observaciones fuera de distribucion; requiere supervision y paradas de seguridad en produccion.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; conviene citar el paper de ACT y LeRobot segun la model card.
- Idiomas: no disponible; no aplica al no tratar texto.
- Sin cuantizaciones documentadas: no se ofrecen variantes GGUF ni INT8/INT4, por lo que el despliegue debe hacerse con los pesos safetensors originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdadasdaga/act_pick_cube
- Dataset de entrenamiento: https://huggingface.co/datasets/sdadasdaga/so101_green_cube_50ep
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=sdadasdaga/so101_green_cube_50ep

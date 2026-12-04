# SteveNguyen/simgen-pilot-v12-500-pi05_step20000

## Resumen

`SteveNguyen/simgen-pilot-v12-500-pi05_step20000` es un fine-tuning del modelo vision-lenguaje-accion (VLA) pi05 de Physical Intelligence, adaptado a la libreria LeRobot de Hugging Face. Lo desarrolla el usuario SteveNguyen y esta especializado en una unica tarea robotica de manipulacion: "put the red cube in the green box" (introducir el cubo rojo en la caja verde). El modelo parte de `lerobot/pi05_base` y se ha entrenado sobre un dataset simulado de 500 episodios y 146.363 frames a 30 FPS.

La relevancia de esta ficha es doble. Por un lado, documenta el flujo tipico de LeRobot para politicas de imitacion: un modelo base grande preentrenado y un fine-tuning ligero sobre un dataset propio de un solo robot (`grabette`) con una sola camara (`cam0`). Por otro, sirve de caso real de como se publica un checkpoint intermedio (paso 20.000) en el Hub, con 4.143.404.816 parametros y 9,4 GB de pesos en safetensors.

No es un modelo de proposito general ni un LLM: es una politica de control que mapea observaciones visuales y de estado a acciones de 8 dimensiones. Su utilidad practica esta acotada al robot, la camara y la tarea con los que se entreno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) pi05 (evolucion de pi0, implementacion LeRobot/OpenPI) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica como contexto de texto; ventana de observacion visual de 360x480 y estado de 2 dimensiones) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de robotica; las instrucciones de tarea se pasan como texto, pero no se documenta cobertura multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un VLA basado en pi05, la evolucion de pi0 de Physical Intelligence orientada a generalizacion en entornos abiertos. La implementacion procede del repositorio OpenPI y se ha integrado en LeRobot. La politica consume una imagen de camara de forma `(3, 360, 480)` y un vector de estado de forma `(2,)`, y produce un vector de accion de forma `(8,)`. No se detalla en la informacion disponible la composicion interna del backbone (numero de capas, atencion, fusion vision-lenguaje), mas alla de que se trata de la arquitectura pi05.

El entrenamiento es un fine-tuning supervisado (imitacion) sobre el dataset `SteveNguyen/simgen-pilot-v12-500-pi05`: 500 episodios, 146.363 frames a 30 FPS, una unica tarea. La configuracion reportada es de 20.000 pasos, batch size 32, optimizador AdamW, learning rate 2,5e-05 y semilla 1000, con LeRobot 0.6.1. No se documenta el numero de tokens de entrenamiento ni si hubo RLHF o DPO; en el contexto de politicas de imitacion, el objetivo es la prediccion de acciones a partir de demostraciones, no el ajuste por preferencias.

## Capacidades

- Control robotico de manipulacion: genera acciones de 8 dimensiones a partir de imagen y estado para la tarea de colocar un cubo rojo en una caja verde.
- Percepcion visual: procesa una unica camara (`cam0`) a resolucion 360x480.
- Condicionamiento por instruccion de tarea: la tarea se pasa como texto (`--task="put the red cube in the green box"`).
- Ejecucion en bucle cerrado sobre el robot mediante `lerobot-rollout`.
- Entrenamiento y reentrenamiento con `lerobot-train` partiendo de `lerobot/pi05_base`.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, tool calling, agentes multi-paso, vision general ni audio.

## Casos de uso

- Manipulacion pick-and-place en simulacion: el modelo ejecuta la tarea de recoger el cubo rojo y depositarlo en la caja verde sobre el robot `grabette`, adecuado para validar el pipeline de LeRobot antes de pasar a hardware real.
- Prototipado de politicas de imitacion: sirve como referencia de fine-tuning de pi05 sobre un dataset pequeno (500 episodios) para equipos que quieran replicar el flujo con sus propios datos.
- Evaluacion de infraestructura de robotica: al ser un checkpoint intermedio del paso 20.000, permite medir el efecto del numero de pasos y del batch en la calidad de la politica.
- Benchmark interno de VLA: util para comparar el rendimiento de pi05 frente a otras politicas de LeRobot en una tarea controlada y reproducible.
- Demostraciones y docencia: ejemplo didactico de como se publica y se ejecuta una politica VLA con `lerobot-rollout` y una instruccion de tarea.
- Base para transferencia a tareas similares: punto de partida para fine-tuning sobre variaciones de la misma tarea (posiciones, iluminacion, distractores) en el mismo robot y camara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.143.404.816 parametros, en FP16 los pesos ocupan aproximadamente 8,3 GB, y en FP32 unos 16,6 GB, antes de overhead de activaciones y del codificador visual.
- GPU recomendadas: no documentadas por el autor. Por tamano, cabria esperar GPUs con 16 GB o mas para FP16; una RTX 4090 (24 GB) o A100/H100 serian adecuadas, pero no hay confirmacion oficial.
- Cabe en GPU de consumo: probablemente en GPUs de 24 GB en FP16, aunque no esta verificado en la informacion disponible.
- Opciones de despliegue: `lerobot-rollout` para ejecucion en robot y `lerobot-train` para entrenamiento; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a una politica VLA de robotica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simgen-pilot-v12-500-pi05_step20000 | 4.143.404.816 | imagen 360x480 + estado (2,) | pick-and-place de una tarea | apache-2.0 | Hugging Face (LeRobot) |
| lerobot/pi05_base | no disponible | VLA pi05 | base preentrenada para fine-tuning | no disponible en la informacion | Hugging Face (LeRobot) |
| pi0 (Physical Intelligence) | no disponible | VLA | control robotico general | no disponible en la informacion | OpenPI |

Las alternativas comparables de la misma categoria (otras politicas VLA de LeRobot) no se detallan en la informacion proporcionada; los datos de parametros y contexto de `pi05_base` y `pi0` no estan disponibles en esta busqueda.

## Limitaciones y advertencias

- Especializacion extrema: entrenado para una unica tarea ("put the red cube in the green box"), un unico robot (`grabette`) y una unica camara (`cam0`); no generaliza a otras tareas, robots o configuraciones de camara sin reentrenamiento.
- Sin resultados de evaluacion: la model card no reporta tasas de exito, por lo que no hay evidencia publicada de rendimiento real.
- Checkpoint intermedio: corresponde al paso 20.000, no necesariamente al mejor checkpoint de la curva de entrenamiento.
- Datos simulados: el dataset es de simulacion (`simgen`), lo que puede provocar una brecha de sim a real (sim-to-real gap) al desplegar en hardware fisico.
- Riesgo de alucinacion de acciones: como politica de imitacion, puede producir acciones fuera de distribucion ante observaciones no vistas.
- Sesgos: no documentados; al entrenarse en un entorno simulado concreto, hereda los sesgos de posiciones, iluminacion y objetos de ese dataset.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `lerobot/pi05_base` y de los datos de origen.
- Idiomas: no se documenta cobertura multilingue de las instrucciones de tarea; el condicionamiento por texto esta pensado para la tarea concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SteveNguyen/simgen-pilot-v12-500-pi05_step20000
- Dataset de entrenamiento: https://huggingface.co/datasets/SteveNguyen/simgen-pilot-v12-500-pi05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Blog de pi05 (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guia de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SteveNguyen/simgen-pilot-v12-500-pi05

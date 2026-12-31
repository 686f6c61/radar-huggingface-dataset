# SFAgen/robotwin_lift_pot_recorded_1_3cam_smolvla_b32

## Resumen

`SFAgen/robotwin_lift_pot_recorded_1_3cam_smolvla_b32` es una politica de vision-lenguaje-accion (VLA) basada en SmolVLA, un modelo compacto de control roboticos disenado para ejecutarse en hardware de consumo. El modelo ha sido ajustado por el usuario SFAgen a partir del checkpoint base `lerobot/smolvla_base` mediante la libreria LeRobot, y esta especializado en una unica tarea de manipulacion bimanual: levantar una olla redonda de cocina con asas usando ambos brazos.

A diferencia de los modelos de lenguaje convencionales, esta politica consume observaciones multimodales (el estado articular del robot y tres imagenes de camaras: alta, muneca izquierda y muneca derecha) y produce directamente un vector de 14 dimensiones correspondiente a las acciones de control. El entrenamiento se realizo sobre un unico episodio de 112 frames grabados a 30 FPS en el entorno de simulacion RoboTwin, con 20.000 pasos de optimizacion y tamano de lote 32.

Su relevancia radica en dos factores: por un lado, demuestra el flujo completo de ajuste fino de SmolVLA con LeRobot sobre un dataset muy pequeno, lo que facilita reproducir el experimento; por otro, el modelo completo ocupa unos 450 millones de parametros y 0,9 GB en el repositorio, lo que permite desplegarlo en GPU de consumo. No obstante, al haberse entrenado con un solo episodio, su generalizacion fuera de las condiciones exactas de grabacion es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA, ajustada con LeRobot 0.6.2 |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (politica de control por pasos, sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que combina un codificador visual, un modelo de lenguaje compacto y un cabezal de acciones que genera comandos motores a partir de la instruccion en lenguaje natural y de las observaciones. La politica aqui publicada toma como entrada `observation.state` con forma `(6,)` y tres imagenes de `(3, 256, 256)` procedentes de las camaras `cam_high`, `cam_left_wrist` y `cam_right_wrist`, y devuelve una accion de forma `(14,)` correspondiente a los grados de libertad de un robot de tipo brazo bimanual.

El ajuste fino se realizo desde `lerobot/smolvla_base` sobre el dataset `SFAgen/robotwin_lift_pot_recorded_1_3cam`, compuesto por un unico episodio de 112 frames a 30 FPS en el que se ejecuta la tarea "Raise the round kitchenpot with handles using both arms". La configuracion de entrenamiento fue de 20.000 pasos, lote de 32, optimizador AdamW, tasa de aprendizaje 1e-4 y semilla 1000, todo gestionado con LeRobot 0.6.2. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de aprendizaje por imitacion puro supervisado sobre demostraciones.

## Capacidades

- Generacion de acciones de control roboticos a partir de observaciones visuales y del estado articular.
- Control bimanual de un brazo robotico con 14 dimensiones de accion.
- Fusion de tres vistas de camara (alta y dos muñecas) para estimar la pose y el agarre.
- Interpretacion de la instruccion en lenguaje natural asociada a la tarea entrenada.
- Ejecucion en bucle cerrado mediante `lerobot-rollout` con estrategia `base`.
- Compatibilidad con el ecosistema LeRobot para grabacion, entrenamiento e inferencia.
- No dispone de tool calling, razonamiento multi-paso, modo de pensamiento ni capacidades de audio o vision general fuera del bucle de control.

## Casos de uso

- Replicacion del experimento de SmolVLA: sirve como referencia reproducible del ajuste fino de una politica VLA sobre un dataset minimo, util para validar instalaciones de LeRobot y pipelines de entrenamiento.
- Manipulacion bimanual de objetos con asas en simulacion: el modelo ejecuta la tarea de levantar la olla en el entorno RoboTwin bajo las condiciones de grabacion, sirviendo de punto de partida para estudios de agarre.
- Evaluacion de politicas con pocos datos: permite medir hasta que punto un unico episodio de 112 frames basta para aprender una trayectoria de control, como caso de estudio de sobreajuste en imitation learning.
- Banco de pruebas de hardware de consumo: con 450 millones de parametros y 0,9 GB, se puede desplegar en una GPU de gama media para medir latencia y throughput de inferencia en robots de bajo coste.
- Integracion en pipelines de investigacion con LeRobot: el comando `lerobot-rollout` permite conectar la politica a un brazo real o simulado y comparar curvas de exito frente a otros checkpoints.
- Generacion de datos sinteticos de demostracion: la politica puede ejecutar la tarea en simulacion para producir trayectorias adicionales que alimenten un dataset mayor antes de un nuevo ajuste fino.
- Docencia y formacion en robotica: ejemplo completo y ligero de un flujo VLA de principio a fin, desde la grabacion del dataset hasta el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 a 2 GB en precision completa (0,9 GB de pesos safetensors mas activaciones de las tres imagenes de 256x256); no se dispone de cifras de cuantizacion porque no se publican variantes GGUF ni int8.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se espera buen rendimiento en RTX 3060, RTX 4070, RTX 4090, A100 o H100, aunque no hay mediciones publicadas.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas desde 4 GB de VRAM; no hay datos confirmados de latencia.
- Opciones de despliegue: `lerobot-rollout` con estrategia `base`, integrado en el ecosistema LeRobot; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponible. La politica esta pensada para ejecutarse a 30 FPS, la frecuencia de grabacion del dataset, pero no se reportan tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_lift_pot_recorded_1_3cam_smolvla_b32 | 450.046.176 | no disponible | sin evaluacion publicada | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros checkpoints SmolVLA de LeRobot | no disponible | no disponible | no disponible | Apache 2.0 (segun modelo base) | Hugging Face |

No se dispone de datos suficientes para comparar metricas de exito frente a otras politicas VLA como OpenVLA o pi0, ya que esta ficha no incluye resultados de evaluacion ni especificaciones de esos modelos.

## Limitaciones y advertencias

- Entrenado con un unico episodio de 112 frames: la generalizacion a nuevas posiciones de objeto, iluminacion, distractores o robots distintos es muy dudosa.
- La tarea esta restringida a "Raise the round kitchenpot with handles using both arms"; cualquier otra instruccion queda fuera del dominio de entrenamiento.
- No hay resultados de evaluacion publicados, por lo que no se conoce la tasa de exito real.
- Riesgo alto de sobreajuste a las condiciones exactas de grabacion y a la configuracion de camaras del dataset.
- La salida depende de que los nombres de camara (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y las dimensiones de imagen coincidan con las de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset de origen deben verificarse por separado.
- No es un modelo de lenguaje: no responde a preguntas generales, no razona y no genera texto libre.
- No se documentan sesgos ni comportamiento multilingue porque el modelo no procesa lenguaje natural de forma generativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_lift_pot_recorded_1_3cam_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_lift_pot_recorded_1_3cam
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_lift_pot_recorded_1_3cam
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

# Szymon-Ilnicki/track_v8

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots mediante imitacion a partir de observaciones visuales y de estado. Este repositorio concreto, `Szymon-Ilnicki/track_v8`, es un ajuste fino de `lerobot/smolvla_base` sobre un dataset local de conduccion de un vehiculo a escala `f1tenth` en circuito, con 2622 episodios y 126964 frames grabados a 10 FPS.

El modelo resuelve el problema de generar acciones de control de bajo nivel (2 dimensiones) a partir de dos camaras (240x424 RGB) y un vector de estado de 2 dimensiones, aprendiendo tareas como completar vueltas en sentido horario o antihorario y esquivar conos por izquierda o derecha. Su relevancia radica en que demuestra que un VLA de ~450 millones de parametros puede ejecutarse en hardware de consumo, lo que abarata la experimentacion en robotica de imitacion.

La arquitectura subyacente es SmolVLA, presentada en el paper arXiv:2506.01844, que combina un codificador visual-lenguaje compacto con un decodificador de acciones. El ajuste fino se realizo con LeRobot 0.7.0 durante 20000 pasos con batch de 8 y learning rate 1e-4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-lenguaje-accion, transformer compacto) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (las instrucciones de tarea estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | f1tenth |
| Camaras | camera1, camera2 |
| Entradas | observation.images.camera1 (3,240,424), observation.images.camera2 (3,240,424), observation.state (2,) |
| Salidas | action (2,) |
| Tamano del repo | 1.2 GB |
| Libreria | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion compacto que procesa dos flujos de imagen RGB de 240x424 pixeles junto con un vector de estado de 2 dimensiones, y emite un vector de accion de 2 dimensiones. La arquitectura combina un backbone visual-lenguaje con un cabezal de prediccion de acciones, siguiendo el diseno descrito en el paper arXiv:2506.01844, orientado a reducir el coste computacional frente a VLA de mayor tamano manteniendo un rendimiento competitivo en tareas de manipulacion y conduccion.

El ajuste fino se realizo sobre `lerobot/smolvla_base` con el dataset `local/track_v8`, compuesto por 2622 episodios y 126964 frames a 10 FPS. Las tareas incluyen completar vueltas en sentido horario y antihorario a baja velocidad, con variantes de paso de cono por izquierda o derecha. La configuracion de entrenamiento fue de 20000 pasos, batch size 8, optimizador AdamW, learning rate 0.0001 y semilla 1000, usando LeRobot 0.7.0. No se especifica en la informacion disponible si hubo RLHF, DPO ni la composicion exacta del dataset mas alla de los episodios y frames indicados.

## Capacidades

- Generacion de acciones de control de bajo nivel (2 dimensiones) para un vehiculo `f1tenth` a partir de dos camaras y estado.
- Seguimiento de instrucciones de tarea en lenguaje natural en ingles (por ejemplo, "complete laps anticlockwise slowly").
- Conduccion autonoma en circuito con variantes de paso de cono por izquierda o derecha.
- Fusion de dos vistas de camara (camera1 y camera2) con un vector de estado de 2 dimensiones.
- Politica de imitacion entrenada end-to-end, sin necesidad de planificacion simbolica.
- Ejecucion en hardware de consumo gracias a su tamano compacto (~450 M de parametros).
- Integracion con el ecosistema LeRobot para rollout y reentrenamiento.
- No se dispone de informacion sobre soporte de tool calling, agentes multi-paso, vision general, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Conduccion autonoma en circuito a escala: el modelo genera acciones de direccion y aceleracion para un `f1tenth` completando vueltas en sentido horario o antihorario, usando las dos camaras como unica percepcion y el estado de 2 dimensiones como contexto.
- Esquiva de obstaculos con conos: las variantes de tarea "pass cone on left" y "pass cone on right" permiten evaluar la capacidad del modelo de seguir instrucciones condicionales de trayectoria en tiempo real.
- Banco de pruebas de imitation learning: sirve como referencia reproducible para comparar tecnicas de VLA en robotica a escala, dado que el dataset y la configuracion de entrenamiento estan documentados.
- Prototipado rapido en robotica de bajo coste: al ejecutarse en hardware de consumo, permite iterar sobre politicas de conduccion sin acceso a GPUs de datacenter.
- Investigacion en generalizacion de politicas: las seis tareas distintas del dataset permiten estudiar como un mismo modelo condiciona su comportamiento segun la instruccion.
- Base para ajuste fino en otros circuitos o vehiculos: al derivar de `lerobot/smolvla_base`, se puede reentrenar con `lerobot-train` sobre nuevos datasets manteniendo el mismo pipeline.
- Docencia y demos de VLA: el comando `lerobot-rollout` permite ejecutar la politica en un robot real con una sola linea de CLI, util para talleres y demostraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M de parametros en safetensors (1.2 GB de repo), la inferencia en precision completa requiere aproximadamente 2-3 GB de VRAM, y menos con cuantizacion, aunque no se publican variantes cuantizadas.
- GPU recomendadas: no disponible; el paper de SmolVLA indica despliegue en hardware de consumo, pero no se especifican modelos concretos en la informacion proporcionada.
- Cabe en GPU de consumo: si, segun la descripcion del paper ("consumer-grade hardware"), aunque no se detallan modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion, `lerobot-train` para reentrenamiento); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica robotica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Szymon-Ilnicki/track_v8 (este) | 450 M | no disponible | VLA para f1tenth en circuito | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA base para imitacion robotica | apache-2.0 | Hugging Face |
| Otros VLA de mayor tamano (p. ej. OpenVLA) | no disponible en la informacion | no disponible | VLA generalista | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de evaluacion (tasas de exito, trials) para esta politica, por lo que su rendimiento real en robot no esta cuantificado.
- El modelo esta especializado en un robot `f1tenth` con dos camaras concretas y un estado de 2 dimensiones; no es transferible directamente a otras morfologias sin reentrenamiento.
- Las instrucciones de tarea estan en ingles y limitadas a las seis variantes del dataset; no se documenta soporte multilingue.
- Riesgo de sobreajuste al circuito y condiciones de iluminacion del dataset `local/track_v8`; la generalizacion a nuevos entornos no esta validada.
- No se dispone de informacion sobre sesgos, alucinacion en el sentido linguistico ni comportamiento fuera de distribucion.
- La licencia apache-2.0 permite uso comercial, pero el modelo depende de `lerobot/smolvla_base`, cuya licencia tambien es apache-2.0 segun la informacion disponible.
- El dataset referenciado es `local/track_v8`, lo que sugiere que no esta publicado publicamente en el Hub, dificultando la reproducibilidad completa.
- No se ofrecen variantes cuantizadas ni formatos alternativos a safetensors, lo que limita el despliegue en entornos con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Szymon-Ilnicki/track_v8
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Dataset (referencia local): https://huggingface.co/datasets/local/track_v8
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=local/track_v8

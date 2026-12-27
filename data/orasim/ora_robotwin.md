# OraSim/ora_robotwin

## Resumen

OraSim/ora_robotwin es un checkpoint de politica vision-language-action (VLA) para robotica bimanual, derivado por fine-tuning completo de lerobot/ora (un modelo de 9B parametros de Amazon FAR construido sobre Qwen3.5-9B) sobre las 50 tareas de dos brazos del benchmark RoboTwin 2.0 con el robot aloha-agilex. El modelo toma como entrada tres camaras (head, left-wrist y right-wrist, redimensionadas a 320x256) mas un estado articular de 14 dimensiones de ambos brazos, y devuelve objetivos articulares de 14 dimensiones en forma de chunks de accion.

Es relevante porque demuestra que un unico checkpoint generalista de 9B, sin entrenamiento especifico por tarea, alcanza un 54.6 % de tasa de exito medio en las 50 tareas de RoboTwin 2.0 (54.8 % en condiciones clean y 54.4 % en randomized), frente a 1 de 100 episodios resueltos por Ora sin fine-tuning. El modelo se distribuye como checkpoint estandar de LeRobot (`ora` policy) con pesos safetensors, configuracion, procesadores y tokenizador, y se publica bajo licencia Apache-2.0.

El checkpoint corresponde al paso 15.000 de entrenamiento, entrenado con todos los parametros de los 9B activos sobre 27.500 episodios y 6,08 millones de frames de lerobot/robotwin_unified.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en Qwen3.5-9B, politica LeRobot `ora` con codec de acciones propio |
| Parametros totales | 9.466.649.912 (9,47B, segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrenado con un paso por conversacion (`n_history_steps: 1`) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint LeRobot con weights, config, processors y tokenizer) |

## Arquitectura y entrenamiento

El modelo parte de lerobot/ora, un VLA de 9B parametros de Amazon FAR construido sobre Qwen3.5-9B, y se hace fine-tuning completo de todos los parametros. La entrada visual son tres camaras (head, left-wrist y right-wrist) redimensionadas a 320x256, junto con el estado articular de 14 dimensiones de ambos brazos. La salida son 14 objetivos articulares (por brazo, seis articulaciones relativas al estado del paso y una pinza absoluta con 1 = abierto), generados como chunks de 5 acciones. Las acciones se codifican con el codec OraSim/ora_robotwin_codec, entrenado sobre estas acciones (5 frames en 10 tokens), cuyos pesos ya vienen incluidos en el checkpoint.

El entrenamiento usa lerobot/robotwin_unified: por cada una de las 50 tareas, 50 demostraciones clean y 500 aleatorias, lo que suma 27.500 episodios y 6,08 millones de frames. Se aplico aumento de imagen de openpi, ruido de accion de 1 mrad, un paso por conversacion (`n_history_steps: 1`), batch global de 384 sobre 8 GPU B200 con FSDP2, 15.000 pasos (aproximadamente una pasada sobre los datos), learning rate de 2,5e-5 con 500 pasos de warm-up y decaimiento coseno hasta 2,5e-6. El entrenamiento completo duro unas 18 horas. El autor documenta en su repositorio que no ayudaron el espacio de acciones end-effector propio de Ora, entrenar el doble de tiempo ni el uso de LoRA.

## Capacidades

- Prediccion de acciones bimanuales de 14 dimensiones (6 articulaciones por brazo mas pinza) para el robot aloha-agilex en tareas de RoboTwin 2.0.
- Consumo de observaciones visuales multi-camara: head, left-wrist y right-wrist.
- Generacion de chunks de accion de 5 pasos a partir de una unica observacion (con la estrategia de ensamblado de 8 chunks del autor, se ejecuta la primera accion de la media).
- Seguimiento de instrucciones en lenguaje natural no vistas durante el entrenamiento.
- Ejecucion en entornos con randomizacion de condiciones (54.4 % de exito frente a 54.8 % en condiciones clean).
- Integracion con LeRobot mediante `lerobot.policies.ora.modeling_ora.OraPolicy`.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision generalista, audio ni modo de razonamiento; el modelo es un checkpoint de politica robotica, no un asistente de texto general.

## Casos de uso

- Evaluacion reproducible de VLA en RoboTwin 2.0: usar el checkpoint como referencia para medir nuevas tecnicas (codecs de accion, aumentos de imagen, estrategias de ensamblado de chunks) sobre las 50 tareas del benchmark con los evaluadores de OraSim.
- Investigacion en politicas bimanuales de un solo modelo: entrenar y evaluar un unico checkpoint generalista que cubra 50 tareas de dos brazos, en lugar de 50 politicas especializadas, reduciendo coste de entrenamiento y mantenimiento de checkpoints.
- Simulacion de manipulacion bimanual en aloha-agilex: ejecutar politicas dentro del simulador RoboTwin 2.0 para prototipar tareas como ensamblaje, recogida y colocacion o manipulacion de herramientas con dos brazos antes de transferir a hardware real.
- Linea base para estudio de robustez: comparar el rendimiento en condiciones clean (54.8 %) y randomized (54.4 %) para cuantificar la sensibilidad a la randomizacion de texturas, iluminacion y posiciones.
- Anclaje para fine-tuning especifico de tarea: partir de este checkpoint (o del codec asociado) y adaptarlo a un subconjunto de tareas o a una variante de robot, aprovechando que ya ha visto las 50 tareas de RoboTwin 2.0.
- Generacion de datos sinteticos y evaluacion de estrategias de muestreo: usar las 8 muestras con temperatura 1.0 y el ensamblado adaptativo del autor para estudiar el efecto de la ensembling en la tasa de exito sin reentrenar.
- Investigacion sobre codecs de acciones: el codec OraSim/ora_robotwin_codec (5 frames en 10 tokens) puede reutilizarse o compararse con alternativas para evaluar el impacto de la tokenizacion de acciones en VLA.

## Benchmarks y rendimiento

| RoboTwin 2.0, 50 tareas | Clean (%) | Randomized (%) | Media (%) |
|---|---|---|---|
| OraSim/ora_robotwin | 54.8 | 54.4 | 54.6 |
| Ora sin fine-tuning | — | — | 1 de 100 episodios |

Detalles de la evaluacion: tasa de exito en % sobre 1.034 episodios clean y 2.256 episodios randomized a lo largo de las 50 tareas, con intervalos de confianza al 95 % de 51.8 a 57.8 (clean) y de 52.4 a 56.5 (randomized). Semillas que el experto scripted de RoboTwin puede resolver, instrucciones no vistas por el modelo y limites de pasos oficiales. Inferencia: en cada paso se muestrean 8 chunks de accion con temperatura 1.0 y se promedian; se ejecuta la primera accion, que es la media sobre todos los chunks previos que cubren su paso (`--samples 8 --temperature 1.0 --adaptive 0 --execute 1 --ensemble 0`). Los resultados por tarea estan en el repositorio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. Con 9,47B parametros, en BF16 son unos 19 GB de pesos (el repositorio ocupa 19,0 GB); en cuantizacion de 8 bits rondaria los 10 GB y en 4 bits unos 5-6 GB, aunque el autor no publica configuraciones cuantizadas ni su impacto en el rendimiento.
- GPU recomendadas: no especificadas para inferencia. El entrenamiento se realizo sobre 8 GPU B200 con FSDP2. Para inferencia se requiere al menos una GPU con memoria suficiente para los pesos en precision de entrenamiento; no se documentan pruebas en A100, H100 ni RTX 4090.
- Uso en GPU de consumo: no confirmado. El modelo completo en BF16 supera los 16 GB de VRAM, por lo que no cabe en GPUs de consumo de 16 GB o menos sin cuantizacion; el comportamiento y la tasa de exito con cuantizacion no estan documentados.
- Opciones de despliegue: LeRobot (`OraPolicy.from_pretrained("OraSim/ora_robotwin")`), evaluadores y scripts de OraSim (benchmarks/robotwin/run.sh) sobre un checkout de RoboTwin 2.0 con su entorno Python. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un checkpoint de politica robotica con codec de acciones.
- Latencia y throughput estimados: no disponibles. El procedimiento de inferencia documentado (8 chunks por paso con temperatura 1.0) implica 8 pasadas por paso de politica, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en RoboTwin 2.0 (50 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OraSim/ora_robotwin | 9,47B | no disponible (`n_history_steps: 1`) | 54.6 % media (54.8 clean, 54.4 randomized) | Apache-2.0 | Hugging Face (`OraSim/ora_robotwin`) |
| lerobot/ora (base) | no disponible en esta ficha | no disponible | 1 de 100 episodios sin fine-tuning | Apache-2.0 segun la model card | Hugging Face (`lerobot/ora`) |
| Otros VLA bimanuales de RoboTwin 2.0 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de comparacion con otros checkpoints VLA en las 50 tareas de RoboTwin 2.0 en la informacion proporcionada; el unico punto de comparacion documentado es el modelo base sin fine-tuning.

## Limitaciones y advertencias

- Rendimiento modesto: la tasa de exito media es del 54.6 %, de modo que cerca de uno de cada dos episodios falla; no es adecuado como politica de produccion sin adaptacion o verificacion adicional.
- Evaluacion limitada al simulador RoboTwin 2.0 y al robot aloha-agilex; no se documenta transferencia a hardware real ni a otros robots.
- Requisito estricto de un paso por conversacion (`n_history_steps: 1`): cada paso debe iniciar una conversacion nueva, como hacen los evaluadores de OraSim. LeRobot `OraPolicy` mantiene una conversacion por episodio y extrae un unico chunk, lo que puede degradar el rendimiento frente a la evaluacion publicada; el procedimiento de inferencia usado (8 muestras, temperatura 1.0, promediado) es parte de las cifras reportadas.
- Entrenado sobre instrucciones no vistas en la evaluacion, pero el espacio de tareas se limita a las 50 tareas de RoboTwin 2.0 con el experto scripted y los limites de pasos oficiales; el comportamiento fuera de esa distribucion (nuevas tareas, otros objetos, otras instrucciones) no esta caracterizado.
- No hay informacion sobre sesgos, idiomas (el campo de idiomas esta vacio en el Hub) ni riesgos de alucinacion en el sentido textual, ya que el modelo genera acciones y no texto libre.
- No se publican resultados con cuantizacion ni requisitos minimos de VRAM verificados; cualquier despliegue en GPU de consumo debe validarse experimentalmente.
- El repositorio pesa 19,0 GB; conviene verificar espacio en disco antes de descargarlo y confirmar que la copia incluya config, processors y tokenizer, necesarios para `OraPolicy.from_pretrained`.
- Licencia Apache-2.0 (coherente con Ora y LeRobot), sin restricciones comerciales adicionales documentadas; revisar igualmente las licencias del modelo base (Qwen3.5-9B) y del dataset lerobot/robotwin_unified por si imponen condiciones adicionales.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/OraSim/ora_robotwin
- Modelo base: https://huggingface.co/lerobot/ora
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/robotwin_unified
- Codec de acciones: https://huggingface.co/OraSim/ora_robotwin_codec
- Codigo OraSim: https://github.com/yunbeiz/OraSim
- Resultados por tarea: https://github.com/yunbeiz/OraSim/tree/main/benchmarks/robotwin
- Config de entrenamiento: https://github.com/yunbeiz/OraSim/blob/main/benchmarks/robotwin/configs/full_joint14_h1_aug.yaml
- Articulo tecnico: https://yunbeizhang.github.io/orasim/#robotwin
- Plataforma RoboTwin 2.0: https://robotwin-platform.github.io
- Repositorio Ora (Amazon FAR): https://github.com/amazon-far/Ora

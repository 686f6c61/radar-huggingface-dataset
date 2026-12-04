# schronn/policy_lab_test_v3_merged_subtasks_smolvla

## Resumen

SmolVLA es un modelo compacto de tipo vision-language-action (VLA) desarrollado por Hugging Face, disenado para controlar robots manipuladores a partir de observaciones visuales y del estado de las articulaciones. Este repositorio concreto, `schronn/policy_lab_test_v3_merged_subtasks_smolvla`, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un dataset propio de tareas de laboratorio (manipulacion de tubos Falcon, agitadores magneticos y recipientes de vidrio). El modelo resuelve el problema de la politica de imitacion end-to-end: dado un estado de 6 dimensiones y hasta tres camaras de 256x256, predice acciones de 6 dimensiones para un robot `so_follower` (SO-100/SO-101 de LeRobot).

Con 450 millones de parametros, SmolVLA esta pensado para ejecutarse en hardware de consumo, a diferencia de los VLA de gran escala que requieren GPUs de datacenter. La relevancia actual reside en que permite a un laboratorio o aficionado entrenar y desplegar politicas roboticas con un coste computacional bajo, usando el ecosistema LeRobot (version 0.6.1 en este ajuste). El modelo se distribuye bajo licencia Apache 2.0 y formato safetensors, con un tamano de repositorio de 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, basada en SmolVLA (paper arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica de imitacion, no modelo de lenguaje general) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; LeRobot no documenta cuantizaciones en esta ficha) |
| Idiomas soportados | no disponible (las tareas se especifican en ingles en el dataset) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` |
| Camaras de entrada | `front`, `side` (hasta 3 canales visuales de 3x256x256) |
| Dimension de estado | 6 |
| Dimension de accion | 6 |
| Frecuencia de datos | 30 FPS |
| Version de LeRobot | 0.6.1 |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones, siguiendo el diseno descrito en el paper arXiv:2506.01844. El modelo consume tres flujos de observacion: el estado de las articulaciones (`observation.state`, vector de 6 dimensiones) y hasta tres imagenes de camara de 256x256 pixeles. La salida es un vector de accion de 6 dimensiones que se ejecuta en el robot `so_follower`. La model card no detalla la composicion interna del transformer ni el numero de tokens de entrenamiento del modelo base; esa informacion corresponde al paper de SmolVLA, no a este ajuste fino.

Este repositorio concreto se entreno mediante imitacion supervisada sobre el dataset `schronn/lab_test_v3_merged_subtasks`, compuesto por 25 episodios, 34.658 frames a 30 FPS y siete tareas de laboratorio (retirar la tapa del tubo Falcon, recoger el tubo, verter su contenido, colocarlo en el soporte azul, recoger la barra agitadora, depositarla en el recipiente y girar el mando del agitador magnetico). La configuracion de entrenamiento fue: 30.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-4, semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de refinamiento por preferencias; se trata de un ajuste por imitacion estandar de LeRobot.

## Capacidades

- Control robotico end-to-end: genera acciones de 6 dimensiones para un robot `so_follower` a partir de observaciones visuales y de estado.
- Percepcion visual multi-camara: procesa hasta tres imagenes de 256x256 (en este ajuste, camaras `front` y `side`).
- Ejecucion de tareas de manipulacion de laboratorio: las siete subtareas documentadas (manipulacion de tubos Falcon, vertido, colocacion en soporte, manejo de barra agitadora y ajuste de mando).
- Condicionamiento por instruccion en lenguaje natural: la tarea se pasa como cadena de texto (`--task="..."`) en el comando de rollout.
- Despliegue en hardware de consumo: el modelo esta disenado para ejecutarse en GPUs de gama consumer.
- Integracion con el ecosistema LeRobot: entrenamiento, rollout y publicacion en el Hub mediante las herramientas `lerobot-train` y `lerobot-rollout`.
- No soporta tool calling, function calling, agentes multi-paso, vision general, audio ni modos de razonamiento tipo thinking; es una politica de imitacion, no un modelo de lenguaje general.

## Casos de uso

- Automatizacion de laboratorio quimico: el modelo ejecuta secuencias como retirar la tapa de un tubo Falcon y verter su contenido en un recipiente de vidrio, adecuado para protocolos repetitivos donde la variabilidad visual es baja.
- Prototipado rapido de politicas roboticas: un equipo puede ajustar `lerobot/smolvla_base` con su propio dataset de 25-50 episodios y desplegar el resultado en un SO-100/SO-101 en pocas horas, gracias al bajo coste de 30.000 pasos de entrenamiento.
- Investigacion en imitation learning: sirve como baseline reproducible para comparar tecnicas de aumento de datos, variaciones de camaras o configuraciones de entrenamiento sobre tareas de manipulacion fina.
- Demostraciones educativas de VLA: el modelo cabe en una GPU consumer y se ejecuta con `lerobot-rollout`, lo que lo hace util para cursos y talleres de robotica.
- Manipulacion de objetos pequenos: las tareas de recogida de barra agitadora y colocacion en soporte demuestran capacidad para agarres de precision en entornos controlados.
- Control de instrumentacion de laboratorio: la tarea de girar el mando de un agitador magnetico ilustra el uso del modelo para interactuar con paneles y mandos fisicos.
- Validacion de pipelines de datos: al estar entrenado sobre un dataset publico concreto, permite verificar de extremo a extremo el flujo de grabacion, entrenamiento y rollout de LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de exito por tarea, ni de comparaciones con otras politicas en el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 450 millones de parametros en safetensors (aproximadamente 1,8 GB en fp32, 0,9 GB en fp16). Cabe holgadamente en GPUs consumer de 8 GB o mas.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 8 GB de VRAM para inferencia (RTX 3060, RTX 4060, RTX 4090). Para entrenamiento, se recomienda al menos 16-24 GB (RTX 4090, A5000, A100) segun el batch size y la resolucion de las camaras.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas de gama media y alta.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es la via documentada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. La frecuencia de control del dataset es de 30 FPS, pero no se especifica la latencia de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `schronn/policy_lab_test_v3_merged_subtasks_smolvla` | 450 M | VLA (politica de imitacion) | Estado 6D + hasta 3 camaras 256x256 | Apache 2.0 | Hugging Face (0 descargas) |
| `lerobot/smolvla_base` | no disponible en la informacion | VLA base | no disponible | no disponible | Hugging Face |
| `lerobot/pi0` (referencia del ecosistema LeRobot) | no disponible en la informacion | VLA | no disponible | no disponible | Hugging Face |
| `openvla/openvla-7b` (referencia de la categoria) | 7 B | VLA | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparacion se limita a parametros y disponibilidad; los datos de contexto, licencia y rendimiento de los alternativos no estan confirmados en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al ser una politica de imitacion entrenada sobre 25 episodios de un unico laboratorio, hereda los sesgos de posicion, iluminacion y configuracion fisica del dataset.
- Riesgo de alucinacion: en el contexto de una politica de acciones, el equivalente es la generacion de acciones fuera de distribucion cuando el entorno difiere del de entrenamiento; no hay evaluacion que cuantifique este riesgo.
- Limitaciones de contexto e idioma: el modelo no es un LLM; las instrucciones de tarea se limitan a las siete cadenas documentadas y no hay soporte multilingue verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset pueden tener condiciones adicionales no detalladas en esta ficha.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes, y no se han publicado evaluaciones de tasa de exito. No se recomienda su uso en produccion sin una validacion propia en el robot objetivo.
- Dependencia del hardware: el modelo asume un robot `so_follower` y camaras con los nombres `front` y `side`; cambiar la configuracion requiere reentrenamiento o ajuste.
- Generalizacion limitada: 25 episodios es un volumen bajo para robustez ante variaciones de posicion, iluminacion o distractores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schronn/policy_lab_test_v3_merged_subtasks_smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/schronn/lab_test_v3_merged_subtasks
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=schronn/lab_test_v3_merged_subtasks

# SathyarajMedipalli/smolvla_merged_v2

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face, disenado para controlar robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural. Esta ficha concreta, `SathyarajMedipalli/smolvla_merged_v2`, es un fine-tuning del modelo base `lerobot/smolvla_base` realizado por un autor individual para una tarea especifica de manipulacion: agarrar un llavero y colocarlo en una caja negra.

El modelo resuelve el problema de la generalizacion en aprendizaje por imitacion con pocos datos. El autor lo entrena sobre un dataset fusionado de 212 episodios (89.842 frames a 30 FPS) que mezcla 162 episodios con baja variacion en la posicion del objeto y 50 con alta variacion, para estudiar como afecta esa variabilidad a la capacidad de navegar hacia el objeto. La conclusion principal documentada es que introducir alta variacion en la posicion del objeto al inicio del entrenamiento no mejora la generalizacion, y que aumentar los pasos de entrenamiento no compensa la escasez de datos.

Con 450 millones de parametros, SmolVLA esta pensado para desplegarse en hardware de consumo, lo que lo hace accesible para laboratorios y aficionados a la robotica que no disponen de GPUs de datacenter. Se distribuye bajo licencia Apache 2.0 y se integra en el ecosistema LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, tipo transformer multimodal |
| Parametros totales | 450.046.176 (450 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |
| Entrada | `observation.state` (6), 3 camaras visuales (3, 256, 256), 1 camara `empty_camera_0` (3, 480, 640) |
| Salida | `action` (6) |
| Tipo de robot | `so_follower` (SO-101) |
| Camaras | `arm`, `overview` |

## Arquitectura y entrenamiento

SmolVLA es una politica VLA que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones en una arquitectura compacta de 450 M de parametros. El modelo consume el estado del robot (vector de 6 dimensiones), multiples vistas de camara y una instruccion de tarea en lenguaje natural, y produce un vector de accion de 6 dimensiones que se ejecuta en el robot a 30 FPS. La model card no detalla la composicion interna exacta del transformer ni el numero de tokens de entrenamiento del modelo base.

Este fine-tuning se entreno durante 100.000 pasos con batch size 32, optimizador AdamW y learning rate 1e-4, semilla 1000, sobre LeRobot 0.6.0. El dataset `SathyarajMedipalli/keychain_merged_v2` fusiona tres datasets con 212 episodios y 89.842 frames, con tareas "grab keychain and place in the black box" y "test_grab_object". No se documenta el uso de RLHF ni DPO; se trata de aprendizaje por imitacion supervisado clasico. La innovacion principal del trabajo es metodologica: estudiar el efecto de la variacion en la posicion del objeto sobre la generalizacion, concluyendo que la alta variacion temprana no ayuda y que 212 episodios resultan insuficientes para una generalizacion robusta.

## Capacidades

- Control de robot manipulador SO-101 (`so_follower`) mediante imitacion visual.
- Percepcion multimodal: procesa tres vistas de camara a 256x256 y una vista adicional a 480x640.
- Seguimiento de instrucciones de tarea en lenguaje natural (por ejemplo, "grab keychain and place in the black box").
- Generacion de acciones continuas de 6 dimensiones a 30 FPS.
- Ejecucion de politicas de un solo paso (no se documenta razonamiento multi-paso ni planificacion explicita).
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- Capacidades multilingues: no disponible (la instruccion de tarea es en ingles en el ejemplo).
- No se documenta modo thinking, vision general, audio ni generacion de texto libre.

## Casos de uso

- Manipulacion pick-and-place de laboratorio: el modelo ejecuta la tarea de agarrar un llavero y depositarlo en una caja negra, sirviendo como referencia reproducible para experimentos de aprendizaje por imitacion con SO-101.
- Estudio de generalizacion con pocos datos: investigadores pueden usar este checkpoint como linea base para medir como la variacion en la posicion del objeto y el numero de episodios afectan al exito de la politica.
- Prototipado rapido en robotica de bajo coste: al caber en hardware de consumo, permite iterar sobre politicas VLA sin acceso a GPUs de datacenter.
- Docencia y formacion en VLA: el flujo `lerobot-rollout` y `lerobot-train` documentado facilita demostraciones practicas de entrenamiento y despliegue de politicas visuales.
- Benchmark de recoleccion de datos: las notas del autor sobre evitar vacilaciones y movimientos rapidos al grabar episodios son utiles como guia para disenar protocolos de captura de datos.
- Base para fine-tuning en tareas similares: al derivar de `lerobot/smolvla_base`, puede reentrenarse con nuevos datasets de manipulacion manteniendo la arquitectura y el pipeline de LeRobot.
- Evaluacion comparativa de estrategias de mezcla de datasets: el modelo materializa la comparacion entre episodios de baja y alta variacion, util para disenar futuros datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion con metadatos del experimento (`experiment_id: so101_smolvla_merged_v2`, `image_resolution: 640x480`, `fps: 30`, `camera_views: arm`) pero no presenta tasas de exito, MMLU, HumanEval ni metricas cuantitativas de la politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M de parametros en fp32 el peso ronda 1,8 GB, por lo que en fp16 o cuantizado cabria en GPUs de consumo con 4-8 GB.
- GPU recomendadas: no especificadas en la model card; por tamano, una RTX 3060/4060 o superior seria suficiente para inferencia.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 6 GB o mas, aunque el dato no esta confirmado en la informacion.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de CUDA via `--policy.device=cuda`. No se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica VLA.
- Latencia y throughput: el modelo opera a 30 FPS segun la configuracion de entrenamiento y evaluacion; no se publican latencias por paso ni throughput medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_merged_v2 (este) | 450 M | no disponible | VLA robotica SO-101 | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA robotica (base) | Apache 2.0 | Hugging Face |
| Otros VLA de referencia (OpenVLA, pi0) | no disponible en la informacion | no disponible | VLA robotica | no disponible | no disponible |

Solo se dispone de datos del modelo base `lerobot/smolvla_base`, del que este checkpoint es un fine-tuning. No se han proporcionado especificaciones de alternativas como OpenVLA o pi0 en la informacion disponible, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Dataset pequeno: 212 episodios resultan insuficientes para una generalizacion robusta, segun el propio autor.
- La alta variacion en la posicion del objeto al inicio del entrenamiento no mejora la navegacion hacia el objeto, lo que limita la robustez ante cambios de posicion.
- Aumentar los pasos de entrenamiento (hasta 100.000) no compensa la escasez de datos.
- Sensibilidad a la calidad de los datos: el autor advierte que se deben evitar vacilaciones y movimientos rapidos al grabar episodios.
- Especifico de una tarea y un robot: entrenado para `so_follower` y la tarea "grab keychain and place in the black box"; no es un modelo general.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la politica puede producir acciones incorrectas fuera de la distribucion de entrenamiento.
- Idiomas: no disponible; la instruccion de tarea se documenta en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un fine-tuning de un base con la misma licencia; conviene verificar la procedencia del dataset `keychain_merged_v2`.
- Solo 8 descargas y 0 likes: checkpoint de investigacion con poca validacion comunitaria.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SathyarajMedipalli/smolvla_merged_v2
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SathyarajMedipalli/keychain_merged_v2
- Paper SmolVLA (arXiv 2506.01844): https://huggingface.co/papers/2506.01844
- Guia LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalacion LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SathyarajMedipalli/keychain_merged_v2

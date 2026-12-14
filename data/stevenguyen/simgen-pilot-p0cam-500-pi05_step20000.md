# SteveNguyen/simgen-pilot-p0cam-500-pi05_step20000

## Resumen

`simgen-pilot-p0cam-500-pi05_step20000` es un checkpoint de politica robotica de tipo Vision-Language-Action (VLA) publicado por el usuario SteveNguyen en Hugging Face, obtenido mediante ajuste fino del modelo base `lerobot/pi05_base`. La arquitectura subyacente es π₀.₅ (Pi05), desarrollada por Physical Intelligence y adaptada a la libreria LeRobot de Hugging Face, disenada para generalizar a entornos y situaciones no vistas durante el entrenamiento.

El modelo consume una imagen de camara (`observation.images.cam0`, 3x360x480) y un vector de estado del robot de dos dimensiones, y produce un vector de accion de ocho dimensiones. Se ha entrenado sobre el dataset `SteveNguyen/simgen-pilot-p0cam-500-pi05`, compuesto por 500 episodios y 146.125 fotogramas a 30 FPS para la tarea "put the red cube in the green box" sobre un robot de tipo `grabette`.

Es relevante como ejemplo de flujo de trabajo de imitacion robotica reproducible con LeRobot: parte de un modelo base preentrenado de 4.143.404.816 parametros y se ajusta con 20.000 pasos, batch de 32, optimizador AdamW y tasa de aprendizaje 2,5e-05. El repositorio ocupa 9,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) π₀.₅ (Pi05), adaptada de OpenPI a LeRobot |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | grabette |
| Camaras | cam0 |
| Entrada visual | observation.images.cam0, forma (3, 360, 480) |
| Entrada de estado | observation.state, forma (2,) |
| Salida | action, forma (8,) |
| Dataset de entrenamiento | SteveNguyen/simgen-pilot-p0cam-500-pi05 (500 episodios, 146.125 fotogramas, 30 FPS) |
| Tarea | "put the red cube in the green box" |
| Pasos de entrenamiento | 20.000 |
| Batch size | 32 |
| Optimizador | AdamW |
| Tasa de aprendizaje | 2,5e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.1 |
| Tamano del repositorio | 9,4 GB |

## Arquitectura y entrenamiento

El modelo es una politica Vision-Language-Action basada en π₀.₅ (Pi05) de Physical Intelligence, cuya implementacion en LeRobot deriva del repositorio open source OpenPI. Este tipo de arquitectura combina un codificador visual, un componente de lenguaje y un cabezal de acciones que mapea observaciones multimodales (imagen y estado propioceptivo) a comandos motores continuos. La model card no detalla la composicion interna exacta de capas, el mecanismo de atencion ni el numero de tokens de contexto.

El entrenamiento es un ajuste fino supervisado de imitacion sobre `lerobot/pi05_base`, con 20.000 pasos, batch de 32, optimizador AdamW, tasa de aprendizaje 2,5e-05 y semilla 1000, ejecutado con LeRobot 0.6.1. El dataset contiene 500 episodios y 146.125 fotogramas a 30 FPS de una unica tarea de manipulacion ("put the red cube in the green box") sobre el robot `grabette` con una sola camara (`cam0`). No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion, ni el numero total de tokens o composicion del dataset de preentrenamiento del modelo base.

## Capacidades

- Generacion de acciones motoras continuas de 8 dimensiones a partir de una imagen de camara y un estado de 2 dimensiones.
- Control de politica de imitacion para el robot `grabette` en la tarea especifica "put the red cube in the green box".
- Percepcion visual a traves de una unica camara con resolucion de entrada 3x360x480.
- Ejecucion en bucle cerrado mediante `lerobot-rollout` con estrategia `base`, sin grabacion de episodios.
- Capacidad de generalizacion a entornos nuevos heredada del modelo base π₀.₅, segun la descripcion de Physical Intelligence (no verificada en este checkpoint).
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes, razonamiento multi-paso ni multilingues, al tratarse de un modelo de robotica.

## Casos de uso

- Manipulacion robotica de pick-and-place en simulacion o laboratorio: el modelo ejecuta la tarea "put the red cube in the green box" sobre el robot `grabette` recibiendo imagenes de `cam0` y el estado del robot, y emitiendo acciones de 8 dimensiones a traves de `lerobot-rollout`.
- Reproduccion de experimentos de imitacion: sirve como referencia para validar el pipeline de entrenamiento de LeRobot 0.6.1 con 20.000 pasos, batch 32 y tasa 2,5e-05 sobre 500 episodios.
- Punto de partida para ajuste fino adicional: al derivar de `lerobot/pi05_base`, puede reentrenarse con `lerobot-train` sobre nuevos datasets de la misma familia de tareas para adaptar la politica a otra configuracion de camara o robot.
- Evaluacion comparativa de politicas VLA: permite medir el efecto de 20.000 pasos de ajuste fino frente al modelo base en una tarea controlada y con un dataset pequeno y bien definido.
- Prototipado de flujos de datos de robotica: el dataset asociado (500 episodios, 146.125 fotogramas a 30 FPS) puede visualizarse con la herramienta de LeRobot para inspeccionar la calidad de las demostraciones antes de reentrenar.
- Docencia y formacion en aprendizaje por imitacion: el repositorio incluye comandos completos de rollout y entrenamiento que ilustran el ciclo completo de captura de datos, ajuste y despliegue en un robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que todavia no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 4.143.404.816 parametros en precision completa (FP32) serian aproximadamente 16,6 GB solo de pesos, y en BF16/FP16 unos 8,3 GB, sin contar activaciones ni el codificador visual.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que implica GPU NVIDIA, pero no se especifica modelo concreto.
- Cabe en GPU de consumo: no confirmado; por tamano de pesos en BF16 (unos 8,3 GB) podria caber en GPU de 12 GB o superiores, pero no hay datos oficiales de consumo real.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para entrenamiento), con soporte de CUDA. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `SteveNguyen/simgen-pilot-p0cam-500-pi05_step20000` | 4.143.404.816 | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | Ajuste fino de pi05_base sobre 500 episodios, robot grabette, tarea unica |
| `lerobot/pi05_base` | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face | Modelo base preentrenado del que deriva este checkpoint |
| π₀.₅ (Pi05) de Physical Intelligence | no disponible en la informacion | no disponible | no disponible en la informacion | Blog y repositorio OpenPI | Arquitectura original VLA para generalizacion abierta |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado para una unica tarea ("put the red cube in the green box") y un unico robot (`grabette`); su uso fuera de ese dominio no esta validado.
- Requiere que los nombres e indices de camara coincidan exactamente con las claves de observacion del entrenamiento (`observation.images.cam0`); cualquier discrepancia invalida la inferencia.
- No hay resultados de evaluacion publicados, por lo que se desconoce la tasa de exito real de la politica.
- El dataset de entrenamiento es pequeno (500 episodios, 146.125 fotogramas), lo que limita la generalizacion a variaciones de posicion, iluminacion, distractores o robots distintos.
- Riesgo de alucinacion en el sentido de acciones mal calibradas o fuera de distribucion cuando la escena difiere de las demostraciones; no se documentan mecanismos de seguridad.
- No se documentan sesgos conocidos ni limitaciones de idioma, al no ser un modelo de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `lerobot/pi05_base` y la arquitectura π₀.₅ pueden tener condiciones adicionales no detalladas en la model card; conviene revisar las licencias de los componentes originales antes de produccion.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- El checkpoint corresponde al paso 20.000; no se documenta si es el mejor checkpoint ni su comparacion con otros pasos intermedios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SteveNguyen/simgen-pilot-p0cam-500-pi05_step20000
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SteveNguyen/simgen-pilot-p0cam-500-pi05
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SteveNguyen/simgen-pilot-p0cam-500-pi05
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de LeRobot para pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference

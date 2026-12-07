# schronn/policy_lab_test_v3_merged_v2_smolvla

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural. Esta ficha concreta, `schronn/policy_lab_test_v3_merged_v2_smolvla`, es un fine-tuning del modelo base `lerobot/smolvla_base` sobre un dataset propio de tareas de laboratorio, y no un modelo de proposito general.

El modelo resuelve el problema de la imitation learning end-to-end en robotica: dado un estado articular de 6 dimensiones y tres camaras RGB de 256x256, predice una accion de 6 dimensiones. Su relevancia radica en que SmolVLA esta disenado para ejecutarse en hardware de consumo, lo que democratiza el entrenamiento y despliegue de politicas roboticas sin necesidad de clusters de GPU.

Con 450 millones de parametros y un repositorio de 0,9 GB en safetensors, se trata de un modelo pequeno orientado a inferencia en tiempo real (30 FPS) sobre un robot tipo `so_follower` (SO-100/SO-101 de LeRobot). La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, base SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en ingles en el dataset) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot 0.6.1 |
| Tipo de robot | so_follower |
| Camaras | front, side (3 entradas visuales de 3x256x256) |
| Entrada de estado | observation.state (6,) |
| Salida de accion | action (6,) |
| Tamano del repositorio | 0,9 GB |
| Modelo base | lerobot/smolvla_base |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones, segun el paper arXiv:2506.01844. El modelo consume tres flujos visuales de 256x256 junto con el estado articular de 6 dimensiones y una instruccion en lenguaje natural, y emite un vector de accion de 6 dimensiones. El diseno prioriza la eficiencia computacional para permitir inferencia en hardware de consumo.

Este checkpoint concreto se ha fine-tuneado desde `lerobot/smolvla_base` sobre el dataset `schronn/lab_test_v3_merged_v2`, compuesto por 40 episodios y 56.979 frames a 30 FPS. La tarea descrita incluye una secuencia larga de manipulacion de laboratorio: retirar la tapa azul de un tubo Falcon, verter canicas en un recipiente de vidrio sobre un agitador magnetico, colocar el tubo en un soporte, insertar el iman y girar la rueda del agitador hasta unas 300 rpm. La configuracion de entrenamiento fue de 30.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-4 y semilla 1000. No se especifica si hubo RLHF, DPO ni el numero total de tokens de entrenamiento.

## Capacidades

- Control robotico end-to-end por imitacion: genera acciones de 6 grados de libertad a partir de observaciones visuales y estado articular.
- Percepcion visual multi-camara: procesa tres flujos RGB simultaneos de 256x256 (frontal y lateral, segun la model card).
- Seguimiento de instrucciones en lenguaje natural: la tarea se pasa como prompt de texto en el comando de rollout.
- Ejecucion de secuencias largas de manipulacion: el dataset incluye una tarea compuesta de multiples subtareas encadenadas.
- Inferencia en tiempo real a 30 FPS, compatible con hardware de consumo.
- Integracion con el ecosistema LeRobot: entrenamiento y rollout mediante CLI (`lerobot-train`, `lerobot-rollout`).
- No soporta tool calling, agentes multi-paso en el sentido de LLM, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatizacion de tareas de laboratorio: el modelo esta entrenado especificamente para manipular tubos Falcon, vertir canicas y operar un agitador magnetico, por lo que puede reproducir esa secuencia en un banco de laboratorio con robot SO-100.
- Prototipado rapido de politicas roboticas: sirve como punto de partida para fine-tuning sobre nuevos datasets de 40-100 episodios en tareas de pick-and-place.
- Investigacion en imitation learning: permite comparar configuraciones de entrenamiento (pasos, batch size, learning rate) sobre una base reproducible con LeRobot 0.6.1.
- Educacion y formacion en robotica: su tamano (450 M parametros, 0,9 GB) permite entrenar y desplegar en una unica GPU de consumo, ideal para cursos y talleres.
- Benchmarking de hardware robotico: al ejecutarse a 30 FPS sobre `so_follower`, sirve para medir latencia y estabilidad de control en distintas configuraciones de camaras y puertos.
- Demostraciones de VLA en ferias o laboratorios: la tarea encadenada (verter, colocar, girar rueda) es un ejemplo visualmente atractivo para mostrar capacidades de manipulacion.
- Base para tareas de ensamblaje con multiples camaras: el uso de tres vistas permite adaptar el modelo a escenarios donde la oclusion requiere percepcion desde varios angulos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion vacia, con la plantilla de tabla de exitos por tarea sin rellenar. No se dispone de tasas de exito en robot real, MMLU, HumanEval ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M parametros en fp32 el peso ronda 1,8 GB, y en fp16/bf16 alrededor de 0,9 GB, mas overhead de activaciones para tres imagenes de 256x256.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente en la practica; se espera compatibilidad con RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPUs modernas con 6 GB o mas.
- Opciones de despliegue: LeRobot CLI (`lerobot-rollout`) como via principal; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: el dataset y el rollout estan configurados a 30 FPS, lo que sugiere que el modelo puede ejecutarse en tiempo real, pero no se publican mediciones de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| schronn/policy_lab_test_v3_merged_v2_smolvla | 450 M | no disponible | VLA robotico | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible (base SmolVLA) | no disponible | VLA robotico | Apache 2.0 | Hugging Face |
| OpenVLA | 7 B | no disponible | VLA robotico | no disponible en la informacion | Hugging Face |
| pi0 (Physical Intelligence) | no disponible | no disponible | VLA robotico | no disponible en la informacion | no disponible en la informacion |

SmolVLA se posiciona como una alternativa mucho mas ligera que OpenVLA (7 B), orientada a hardware de consumo. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para una unica tarea de laboratorio y un robot concreto (`so_follower`); no generaliza a otras tareas sin fine-tuning.
- Dataset pequeno: 40 episodios y 56.979 frames, lo que limita la robustez ante variaciones de iluminacion, posicion de objetos o configuracion de camaras.
- Dependencia de la configuracion de camaras: los nombres e indices de camara deben coincidir con las claves de observacion del entrenamiento (`observation.images.camera1`, `camera2`, `camera3`).
- Sin evaluacion publicada: no hay tasas de exito en robot real, por lo que se desconoce la fiabilidad en produccion.
- Riesgo de sobreajuste a la disposicion fisica del banco de pruebas original.
- Idiomas: la instruccion de tarea esta en ingles y no se documenta soporte multilingue.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento fisico del robot recae en el integrador.
- No apto para tareas de vision general, texto, codigo ni razonamiento: es exclusivamente una politica robotica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schronn/policy_lab_test_v3_merged_v2_smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/schronn/lab_test_v3_merged_v2
- Paper SmolVLA (arXiv:2506.01844): https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=schronn/lab_test_v3_merged_v2

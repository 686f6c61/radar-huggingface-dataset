# SamShumChun/lerobot_grab_sync_test_smolvla

## Resumen

`SamShumChun/lerobot_grab_sync_test_smolvla` es una política vision-language-action (VLA) compacta obtenida por ajuste fino de `lerobot/smolvla_base`, el modelo SmolVLA publicado en el paper arXiv:2506.01844. Está orientada a control robótico de imitación: recibe el estado articular de un robot y tres cámaras de 256x256 píxeles, y devuelve un vector de acción de dimensión 6. El autor es SamShumChun y el artefacto se ha generado y publicado con LeRobot 0.7.2.

El modelo resuelve una tarea concreta: "Grab the drink and put it on the shelf", entrenada sobre 20 episodios y 10.499 fotogramas a 30 FPS grabados con un robot `so_follower` (SO-100/SO-101 follower de la familia LeRobot). Con 450.046.176 parámetros en pesos safetensors y un repositorio de 0,9 GB, su interés radica en que demuestra el flujo completo de ajuste fino de políticas VLA en hardware de consumo, sin necesidad de clústeres GPU, y sirve como plantilla reproducible para entrenar y desplegar políticas de manipulación en brazos robóticos de bajo coste.

Es relevante ahora porque SmolVLA reduce el coste computacional de las políticas VLA hasta hacerlas viables en GPUs consumer, y este repositorio es un ejemplo práctico de fine-tuning corto (200 pasos, batch 2) sobre un conjunto de datos pequeño. No obstante, se trata de un artefacto de prueba sin evaluación publicada en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de SmolVLA; backbone transformer para texto/vision mas experto de acciones (flujo de accion) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la politica opera por paso de observacion; no se documenta ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos safetensors; no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible (las instrucciones de tarea se aportan en ingles: "Grab the drink and put it on the shelf") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SmolVLA descrita en arXiv:2506.01844: un modelo vision-language compacto acoplado a un experto de acciones que genera comandos continuos a partir de observaciones visuales y del estado del robot, pensado para ejecutarse en hardware de consumo. La política consume tres imágenes RGB de 256x256 (`front`, `side`, `top`), un vector `observation.state` de forma `(6,)` y una instrucción de tarea, y emite una acción de forma `(6,)` por paso.

El ajuste fino se realizó con LeRobot 0.7.2 sobre el dataset `SamShumChun/lerobot_grab_a_20261221_171650`: 20 episodios, 10.499 fotogramas a 30 FPS, tarea "Grab the drink and put it on the shelf". La configuración de entrenamiento fue de 200 pasos, batch size 2, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. Se parte de `lerobot/smolvla_base` y se trabaja con el tipo de robot `so_follower`. No se documenta el número de tokens de entrenamiento del modelo base, la composición del dataset original ni el uso de RLHF o DPO.

## Capacidades

- Control robótico por imitación: traduce observaciones multimodales (tres cámaras y estado articular) en acciones continuas de 6 dimensiones para un brazo `so_follower`.
- Seguimiento de instrucciones de tarea en lenguaje natural en ingles, condicionando la política a la tarea indicada en `--task`.
- Fusión vision-language-accion: procesa simultáneamente imágenes de tres puntos de vista y texto.
- Ejecución en bucle cerrado a la frecuencia del flujo de observación (dataset a 30 FPS).
- Integración nativa con el ecosistema LeRobot: rollouts con `lerobot-rollout` y reentrenamiento con `lerobot-train`.
- Capacidad de reajuste fino desde `lerobot/smolvla_base` para nuevas tareas y datasets.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, matemáticas, generación de texto general, visión descriptiva, audio ni modo de pensamiento.

## Casos de uso

- Manipulación robótica de laboratorio: recoger un objeto y colocarlo en una estantería con un brazo `so_follower`, usando las tres cámaras para estimar la posición del objeto y la del soporte y emitiendo comandos articulares de 6 dimensiones.
- Prototipado rápido de políticas de imitación: sirve como punto de partida para validar el pipeline completo de LeRobot (calibración, grabación de datos a 30 FPS, entrenamiento corto de 200 pasos y despliegue) antes de invertir en datasets mayores.
- Pruebas de reproducibilidad en entornos académicos: con licencia Apache 2.0 y pesos safetensors de 0,9 GB, se puede versionar, inspeccionar y reproducir el entrenamiento con los hiperparámetros documentados (AdamW, lr 1e-4, seed 1000, batch 2).
- Automatización de tareas de recogida y colocación en almacenes de pequeño tamaño: la política está condicionada a una instrucción de tarea concreta y puede invocarse con `--strategy.type=base` para ejecuciones en tiempo real sin grabación.
- Benchmarking de hardware de bajo coste: al derivar de un modelo diseñado para GPUs consumer, permite medir latencia y viabilidad de ejecución en placas domésticas dentro de un brazo robótico de escritorio.
- Base para aprendizaje por imitación con múltiples vistas: el formato de entrada de tres cámaras (`front`, `side`, `top`) a 256x256 sirve como plantilla para nuevas tareas que requieran cobertura visual redundante.
- Integración en bucles de evaluación automatizada: los episodios de 30 FPS y la salida de acción `(6,)` son compatibles con simuladores y con scripts de recuento de éxitos externos, aunque el autor no ha publicado métricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

| Metrica | Valor |
|---|---|
| Tasa de exito en tarea | no disponible |
| Evaluacion en robot real | no disponible |
| Benchmarks de lenguaje/vision del backbone | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; con 450 millones de parámetros en safetensors (entorno de 0,9 GB para el repositorio), una ejecución en precisión nativa necesita aproximadamente 2 GB de memoria, y en fp16/bf16 alrededor de 1 GB, más el coste de codificar tres imágenes de 256x256.
- GPU recomendadas: el paper de SmolVLA está orientado a hardware de consumo; no se publica una lista de GPU verificada para este repositorio concreto.
- Compatibilidad con GPU consumer: previsiblemente sí en GPUs domésticas con al menos 4-8 GB de VRAM, dado el tamaño del modelo, aunque no hay mediciones publicadas.
- Opciones de despliegue: `lerobot-rollout` (CLI de LeRobot) con backend CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de acción continua.
- Latencia y throughput estimados: no disponibles; la política se entrena y ejecuta sobre datos a 30 FPS, lo que sugiere un objetivo de inferencia inferior a 33 ms por paso, pero no hay cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Evaluacion publicada | Disponibilidad |
|---|---|---|---|---|---|
| SamShumChun/lerobot_grab_sync_test_smolvla | 450.046.176 | 3 imagenes 256x256 + estado (6,) + tarea | apache-2.0 | no | Hugging Face (0 descargas, 0 likes) |
| lerobot/smolvla_base | no disponible | no disponible | apache-2.0 | no disponible | Hugging Face (modelo base de este ajuste) |
| Politicas ACT / diffusion policy de LeRobot | no disponible | no disponible | no disponible | no disponible | Hugging Face / GitHub LeRobot |

Los modelos comparables directos son el propio `lerobot/smolvla_base` y otras políticas de imitación del ecosistema LeRobot. No se han encontrado en la información proporcionada datos de parámetros, contexto o benchmarks de esas alternativas para una comparación cuantitativa.

## Limitaciones y advertencias

- No existe ninguna evaluación publicada en robot real: la tasa de éxito de la tarea "Grab the drink and put it on the shelf" es desconocida.
- El conjunto de datos de ajuste fino es muy pequeño (20 episodios, 10.499 fotogramas) y el entrenamiento muy corto (200 pasos, batch 2), lo que limita la generalización a posiciones nuevas de objetos, iluminación distinta o distractores.
- El repositorio tiene 0 descargas y 0 likes y el nombre incluye "test": es un artefacto de prueba, no una política validada para producción.
- La política está ligada a un robot concreto (`so_follower`) y a un esquema de observaciones fijo: tres cámaras denominadas `front`, `side` y `top` (en los ejemplos de `lerobot-rollout` se usan nombres genéricos `camera_1`/`camera_2`, que deben coincidir con las claves de observación usadas en el entrenamiento) y un estado de dimensión 6. Cambiar de robot o de cámaras invalida el modelo.
- La instrucción de tarea está en inglés; no se documentan idiomas soportados ni comportamiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución y citarse el método SmolVLA (arXiv:2506.01844) y LeRobot.
- Riesgo de alucinación entendido como ejecución errónea de acciones: al ser una política de control continuo, los fallos se manifiestan como movimientos incorrectos del brazo, con el riesgo físico asociado; conviene limitar velocidad, par y espacio de trabajo durante las pruebas.
- No hay información sobre sesgos del backbone vision-language subyacente ni sobre robustez frente a objetos no vistos.
- El uso de `--strategy.type=base` sin duración hace que la política se ejecute indefinidamente; debe controlarse el tiempo de ejecución en entornos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamShumChun/lerobot_grab_sync_test_smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SamShumChun/lerobot_grab_a_20261221_171650
- Visualizador de dataset de LeRobot: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamShumChun/lerobot_grab_a_20261221_171650
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento de politicas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rapida de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference

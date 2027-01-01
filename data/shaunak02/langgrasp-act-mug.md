# Shaunak02/langgrasp-act-mug

## Resumen

`Shaunak02/langgrasp-act-mug` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación que predice bloques cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario Shaunak02 en el Hub de Hugging Face y se distribuye a través de la librería LeRobot, el framework de robótica del mundo real de Hugging Face.

La política está especializada en una única tarea: "pick up the yellow mug" (coger la taza amarilla), entrenada sobre el dataset `Shaunak02/langgrasp-pick-mug` con 200 episodios, 30.000 fotogramas y una frecuencia de 20 FPS. El entorno de destino es un robot Franka Panda con dos cámaras (`front` y `wrist`) y un vector de estado de 8 dimensiones.

Su relevancia es acotada: no es un modelo de propósito general, sino un ejemplo reproducible de extremo a extremo del flujo de trabajo de LeRobot (grabación de datos teleoperados, entrenamiento de una política ACT y despliegue con `lerobot-rollout`). Resulta útil como referencia técnica para quien quiera entender el pipeline de imitación en robótica o replicar el entrenamiento con sus propios datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | no disponible (el recuento del Hub no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers, paper arXiv:2304.13705) es un método de aprendizaje por imitación que, en lugar de predecir una acción por paso, predice un bloque de acciones futuras. Esta formulacion reduce el error de composicion acumulado en tareas de manipulacion de horizonte largo y suele mejorar las tasas de exito frente a politicas paso a paso. La entrada combina dos imagenes de camara de forma `(3, 168, 224)` —`observation.images.front` y `observation.images.wrist`— con un vector de estado de 8 dimensiones; la salida es un vector de accion tambien de 8 dimensiones.

El entrenamiento se realizo con LeRobot 0.7.1 sobre el dataset `Shaunak02/langgrasp-pick-mug` (200 episodios, 30.000 fotogramas, 20 FPS, tarea unica "pick up the yellow mug"). La configuracion reportada es de 30.000 pasos de entrenamiento, batch size 16, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni ninguna otra etapa de ajuste posterior; el procedimiento es aprendizaje por imitacion supervisado sobre demostraciones teleoperadas.

## Capacidades

- Generacion de acciones de manipulacion robotica en bloques (action chunking), no de texto ni de codigo.
- Control de un robot Franka Panda a partir de dos camaras RGB (`front` y `wrist`) y un vector de estado de 8 dimensiones.
- Ejecucion de una unica tarea especializada: "pick up the yellow mug".
- Integracion directa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni vision generalista fuera del par de camaras especificado.

## Casos de uso

- Replicacion del pipeline de LeRobot: el modelo sirve como ejemplo funcional de entrenamiento ACT desde la grabacion del dataset hasta el despliegue con `lerobot-rollout`, con todos los hiperparametros documentados.
- Investigacion en aprendizaje por imitacion: punto de partida para comparar action chunking frente a politicas paso a paso en una tarea de manipulacion concreta con un numero controlado de episodios (200).
- Docencia y formacion en robotica: caso practico acotado para explicar la calibracion de camaras, la definicion de features de observacion y la generacion de acciones de 8 grados de libertad.
- Pruebas de integracion de hardware: validar la comunicacion con el puerto del Franka Panda, la sincronizacion de las camaras `front` y `wrist` y la tasa de ejecucion a 20 FPS antes de entrenar una politica propia.
- Benchmark interno de una tarea sencilla de picking: medir tasas de exito de una politica ACT base sobre "pick up the yellow mug" para usar como referencia frente a nuevas checkpoints.
- Desarrollo de variantes: reentrenar con `lerobot-train --policy.type=act` sobre el mismo dataset cambiando semilla, learning rate o numero de pasos para estudiar la sensibilidad de ACT a los hiperparametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye explicitamente la frase "No evaluation results have been provided for this policy yet", es decir, el autor no ha reportado tasas de exito en robot real ni en simulacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (la model card no indica numero de parametros ni la arquitectura concreta de la red que usa ACT para este dataset).
- GPU recomendadas: no disponibles. La instruccion de entrenamiento de la model card usa `--policy.device=cuda`, lo que implica que se recomienda al menos una GPU NVIDIA.
- Encaje en GPU de consumo: no confirmado; no se dispone de datos de VRAM para determinarlo.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=Shaunak02/langgrasp-act-mug`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. El dataset de entrenamiento se grabo a 20 FPS, pero no se reporta la tasa de ejecucion en inferencia.
- Tamano del repositorio: 3,7 GB, lo que da una cota superior muy grosera del almacenamiento necesario para descargar los pesos.

## Comparativa con modelos similares

| Modelo | Categoria | Contexto / Entradas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Shaunak02/langgrasp-act-mug` | Politica ACT para tarea "pick up the yellow mug" | 2 camaras (3,168,224) + estado (8,) -> accion (8,) | no disponible | Hub HF via LeRobot |
| Politicas ACT de referencia de LeRobot | Politicas de imitacion generales con ACT | Depende del dataset | no disponible | Hub HF via LeRobot |
| Otros modelos ACT del Hub | Politicas de imitacion especializadas | Depende del dataset | varia | Hub HF via LeRobot |
| `Pi0` (Physical Intelligence) | Politica generalista vision-language-action | Entradas multimodales generales | no disponible en esta ficha | no disponible en la informacion proporcionada |

La comparativa detallada con modelos concretos no esta disponible en la informacion proporcionada; no se han aportado resultados de benchmarks ni de tasas de exito que permitan situar esta politica frente a alternativas.

## Limitaciones y advertencias

- Alcance muy restringido: la politica solo ha sido entrenada para la tarea "pick up the yellow mug" y para un robot Franka Panda con dos camaras concretas (`front` y `wrist`). No se espera generalizacion a otros objetos, posiciones, iluminacion o robot.
- Sin evaluacion publicada: el autor no reporta tasa de exito, numero de ensayos ni condiciones de evaluacion, por lo que el rendimiento real es desconocido.
- Licencia no disponible: no se indica licencia en la model card ni en los metadatos, lo que impide asumir derechos de uso comercial o redistribucion.
- Recuento de parametros no verificado: el Hub advierte de que el conteo de parametros no esta verificado, por lo que no se deben inferir tamanos de pesos ni requisitos de VRAM a partir de el.
- Dependencia de datos y entorno: el procedimiento de imitacion reproduce sesgos y condiciones de las 200 demostraciones teleoperadas (30.000 fotogramas, 20 FPS); cualquier desviacion en la calibracion de camaras o en la colocacion del objeto puede degradar el comportamiento.
- Riesgo de sobreajuste: no se documentan validacion, episodios de test ni analisis de prediccion fuera de distribucion.
- Requisito de integracion: el modelo requiere LeRobot 0.7.1 o compatible y la libreria `lerobot` instalada; no es un modelo de lenguaje y no puede servirse con infraestructura de LLM generica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shaunak02/langgrasp-act-mug
- Dataset de entrenamiento: https://huggingface.co/datasets/Shaunak02/langgrasp-pick-mug
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Shaunak02/langgrasp-pick-mug
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Aprendizaje por imitacion en LeRobot: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference

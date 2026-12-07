# wolfL/bimanual_act_v3

## Resumen

wolfL/bimanual_act_v3 es una politica de imitacion (policy) para robotica real entrenada con el metodo Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. No es un modelo de lenguaje: es una red neuronal que mapea observaciones sensoriales de un robot bimanual (estado de las articulaciones e imagenes de tres camaras) directamente a comandos de accion de 12 dimensiones. El autor, wolfL, la ha entrenado y publicado mediante el framework LeRobot de Hugging Face, con 51.680.908 parametros en formato safetensors y un repositorio de 0,2 GB.

El modelo resuelve una tarea concreta de manipulacion bimanual: colocar un bloque delante y apilar otro encima. Se entreno sobre el dataset wolfL/bimanual_block_stacking_v2_clean, compuesto por 61 episodios y 22.824 fotogramas grabados a 30 FPS mediante teleoperacion. Su relevancia es la de un ejemplo reproducible de aprendizaje por imitacion en robotica de bajo coste: cualquiera con un robot bi_so_follower y el hardware de camaras adecuado puede desplegarlo con el comando `lerobot-rollout`.

Se trata de un artefacto de investigacion y experimentacion, no de un modelo de proposito general. No tiene capacidades de texto, vision general ni razonamiento simbolico; su unico cometido es generar trayectorias de accion para la tarea entrenada. La licencia no esta declarada y no se han publicado resultados de evaluacion en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.680.908 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tipo de robot | bi_so_follower (bimanual) |
| Camaras de entrada | left_wrist, top, right_wrist |
| Entrada de estado | observation.state, shape (12,) |
| Salida de accion | action, shape (12,) |
| Resolucion de imagen | 640x480 (left_wrist y right_wrist), 480x640 (top) |
| Framework | LeRobot 0.7.0 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un metodo de aprendizaje por imitacion que predice trozos (chunks) cortos de acciones futuras en lugar de un unico paso, lo que reduce el error de acumulacion y suaviza el control. La arquitectura combina un backbone transformer con un encoder visual que procesa las tres camaras (left_wrist, top, right_wrist) y un decoder que genera la secuencia de acciones de 12 dimensiones a partir del estado de las articulaciones y de las representaciones visuales. La implementacion concreta es la de LeRobot, que envuelve el modelo en un pipeline de robotica con normalizacion de observaciones y acciones.

El entrenamiento se realizo durante 20.000 pasos con batch size 4, optimizador AdamW, learning rate 1e-05 y semilla 1000, sobre el dataset wolfL/bimanual_block_stacking_v2_clean (61 episodios, 22.824 fotogramas a 30 FPS, tarea "Place a block in front, then stack another block on top of it"). No se especifica en la informacion disponible si hubo aumento de datos, regularizacion adicional ni composicion detallada del dataset mas alla del numero de episodios y fotogramas. No consta RLHF, DPO ni tecnicas de alineacion, algo esperable en una policy de imitacion.

## Capacidades

- Generacion de acciones de control bimanual de 12 dimensiones a partir de estado articular e imagenes de tres camaras.
- Aprendizaje por imitacion a partir de datos de teleoperacion; no requiere recompensa ni entorno simulado.
- Prediccion de chunks de acciones, lo que aporta estabilidad temporal en el control.
- Ejecucion de la tarea especifica de apilado de bloques ("Place a block in front, then stack another block on top of it").
- Despliegue mediante LeRobot con el comando `lerobot-rollout` y la estrategia `base`.
- Reentrenamiento posible con `lerobot-train` sobre otros datasets compatibles con la interfaz de observaciones.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No tiene modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Investigacion en aprendizaje por imitacion: sirve como referencia reproducible de ACT sobre un robot bimanual, con configuracion de entrenamiento y dataset publicados, para comparar variantes del metodo.
- Prototipado de tareas de apilado en laboratorio: el modelo ejecuta la secuencia de colocar y apilar bloques sobre un robot bi_so_follower, lo que permite validar el pipeline de hardware y camaras antes de escalar a tareas mas complejas.
- Docencia y formacion en robotica: al estar integrado en LeRobot y requerir solo un comando de rollout, es util para demostrar el ciclo completo de grabacion de datos, entrenamiento y despliegue.
- Benchmark interno de control bimanual: se puede usar como linea base frente a politicas propias (por ejemplo, variantes de ACT o diffusion policies) midiendo tasa de exito en la misma tarea.
- Pruebas de robustez sensorial: al depender de tres camaras, permite estudiar como afectan cambios de iluminacion, oclusiones o recolocacion de camaras al exito de la tarea.
- Generacion de datos sinteticos de trayectorias: las predicciones de chunks de accion pueden registrarse y analizarse para estudiar la dinamica del robot o para aumentar datasets de imitacion.
- Integracion en pipelines de investigacion con LeRobot: el formato safetensors y la libreria lerobot permiten cargarlo en scripts de evaluacion automatizada sin conversion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion en robot real para esta policy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 51,68 millones de parametros en safetensors (unos 0,2 GB en precision de entrenamiento), la huella de pesos es pequena y cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 3060 o superior es suficiente para la inferencia; para reentrenamiento conviene una GPU con al menos 8-12 GB de VRAM por el batch de imagenes a 640x480 y tres camaras.
- Cabe en GPU consumer: si, dado el tamano del modelo; el cuello de botella real es el coste de procesar tres flujos de video a 30 FPS.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=wolfL/bimanual_act_v3`), y carga directa del checkpoint safetensors en scripts propios con la libreria lerobot. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El control se ejecuta a 30 FPS segun la frecuencia del dataset de entrenamiento, pero no se publican mediciones de latencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| wolfL/bimanual_act_v3 | ACT (LeRobot) | 51,68 M | chunks de accion, 30 FPS | Apilado bimanual de bloques | no disponible | Hugging Face |
| Lerobot ACT (implementacion base) | ACT (LeRobot) | variable segun configuracion | chunks de accion | Generico de imitacion | Apache 2.0 (LeRobot) | GitHub / docs |
| Diffusion Policy | Policy de difusion | variable | chunks de accion | Generico de imitacion | segun implementacion | Repos de investigacion |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada; la comparacion se limita a tipo de metodo, tamano y disponibilidad.

## Limitaciones y advertencias

- Especifico de una unica tarea: solo se entreno para "Place a block in front, then stack another block on top of it"; no generaliza a otras tareas sin reentrenamiento.
- Dependencia del hardware: requiere un robot bi_so_follower y tres camaras con los nombres y resoluciones exactos del entrenamiento (left_wrist, top, right_wrist); cambios de camara o de calibracion pueden degradar el comportamiento.
- Sin evaluacion publicada: no hay tasa de exito medida en robot real, por lo que se desconoce su robustez fuera de las condiciones de recogida de datos.
- Dataset pequeno: 61 episodios y 22.824 fotogramas son una base limitada, lo que aumenta el riesgo de sobreajuste a posiciones, iluminacion y objetos concretos.
- Licencia no declarada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier explotacion.
- Riesgo de alucinacion en el sentido de acciones incorrectas o inseguras: como toda policy de imitacion, puede generar trayectorias no validas ante observaciones fuera de distribucion; requiere supervision y limites de seguridad en el robot.
- Sin soporte de lenguaje ni de instrucciones textuales mas alla del campo `--task` usado como condicionamiento.
- Sin garantias de mantenimiento: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia, lo que sugiere un artefacto experimental sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolfL/bimanual_act_v3
- Dataset de entrenamiento: https://huggingface.co/datasets/wolfL/bimanual_block_stacking_v2_clean
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de datasets de LeRobot: https://huggingface.co/spaces/lerobot/visualize_dataset?path=wolfL/bimanual_block_stacking_v2_clean

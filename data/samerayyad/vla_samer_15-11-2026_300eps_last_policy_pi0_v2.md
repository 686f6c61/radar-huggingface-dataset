# SamerAyyad/VLA_Samer_15.11.2026_300eps_Last_policy_Pi0_v2

## Resumen

Este repositorio contiene una politica Vision-Language-Action (VLA) de tipo π₀ (Pi0) ajustada mediante aprendizaje por imitacion con la libreria LeRobot. El modelo parte del checkpoint base `lerobot/pi0_base`, desarrollado originalmente por Physical Intelligence, y ha sido especializado por el usuario SamerAyyad para una tarea robotica concreta: recoger una CPU con una ventosa y depositarla en una caja, sobre un brazo robotico UR5 equipado con una camara.

La politica consume una imagen RGB de 480x640 y un vector de estado de 7 dimensiones, y produce un vector de accion de 7 dimensiones. Se entreno sobre un dataset propio de 300 episodios y 191.275 fotogramas a 30 FPS, durante 20.000 pasos con un batch de 32 y tasa de aprendizaje 2,5e-5. El modelo tiene 4.028.019.472 parametros y un tamaño de repositorio de 8,9 GB en formato safetensors.

Su relevancia es acotada: se trata de una politica de investigacion de un solo autor, con cero descargas y sin resultados de evaluacion publicados, pensada para reproducir un flujo de trabajo de imitation learning con LeRobot sobre un robot fisico concreto. No es un modelo de proposito general ni un VLA entrenado con datos masivos, sino un ajuste fino de tarea unica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (π₀ / Pi0), implementacion LeRobot adaptada de OpenPI |
| Parametros totales | 4.028.019.472 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo es una politica VLA π₀ (Pi0) de Physical Intelligence, en su implementacion para LeRobot derivada del repositorio OpenPI. Segun la model card, π₀ es una politica generalista que entiende entradas visuales, interpreta instrucciones en lenguaje natural y controla distintos robots en tareas diversas. La model card no detalla la arquitectura interna (numero de capas, mecanismo de atencion, componente de flujo o difusion, etc.), por lo que esos datos figuran como no disponibles.

El ajuste fino se realizo con LeRobot 0.6.2 sobre el dataset `SamerAyyad/VLA_Samer_15.11.2026_300eps_Last`, de 300 episodios y 191.275 fotogramas a 30 FPS, con una unica tarea: "Pick up the CPU with the suction gripper and place it in the box". La configuracion de entrenamiento fue de 20.000 pasos, batch size 32, optimizador AdamW, learning rate 2,5e-5 y semilla 1000. No se menciona el uso de RLHF, DPO ni tecnicas de refuerzo; el procedimiento es aprendizaje por imitacion supervisado sobre demostraciones.

## Capacidades

- Control robotico de tarea unica: genera acciones de 7 dimensiones para un brazo UR5 con ventosa.
- Percepcion visual: procesa imagenes RGB de 3x480x640 procedentes de una camara.
- Condicionamiento por instruccion en lenguaje natural: la tarea se especifica mediante un texto ("Pick up the CPU with the suction gripper and place it in the box").
- Entrada de estado propioceptivo de 7 dimensiones (`observation.state`).
- Ejecucion en bucle cerrado sobre el robot fisico mediante `lerobot-rollout`.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes multi-paso, vision general ni audio. No se menciona modo de razonamiento ni etiquetas think.

## Casos de uso

- Recogida y colocacion automatizada en laboratorio: la politica ejecuta la tarea de coger una CPU con ventosa y dejarla en una caja sobre un UR5, util para validar cadenas de montaje o clasificacion de piezas pequenas en un entorno controlado.
- Reproduccion de experimentos de imitation learning: sirve como referencia para comprobar el flujo completo de LeRobot (grabacion de datos, entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`) con un caso real y un dataset publico.
- Punto de partida para ajuste fino adicional: al derivar de `lerobot/pi0_base`, puede reentrenarse con nuevos episodios para tareas de pick-and-place similares cambiando el dataset y la instruccion.
- Evaluacion de politicas VLA en robotica de escritorio: permite medir tiempos de inferencia, estabilidad de la accion y comportamiento ante variaciones de iluminacion o posicion de objetos en un UR5.
- Docencia y formacion en robotica: el repositorio incluye comandos completos de despliegue y entrenamiento, lo que facilita usarlo como ejemplo practico en cursos de aprendizaje por imitacion.
- Integracion en pipelines de investigacion con LeRobot: puede cargarse como politica dentro de scripts propios que usen la API de LeRobot para comparar contra otras politicas (ACT, Diffusion Policy, etc.) sobre el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet." No hay tasas de exito en robot real, ni metricas de perdida, ni comparaciones con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 4.028 millones de parametros, una carga en precision completa (fp32) rondaria los 16 GB de pesos, y en fp16/bf16 unos 8 GB, pero son estimaciones derivadas del numero de parametros, no datos publicados.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, sin especificar modelo de GPU.
- Cabe en GPU de consumo: no confirmado; por tamano de pesos (8,9 GB en repositorio), encajes en tarjetas de 16 GB o mas en fp16 serian plausibles, pero no esta verificado en la documentacion.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion en robot, `lerobot-train` para reentrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamerAyyad/VLA_Samer_15.11.2026_300eps_Last_policy_Pi0_v2 | 4.028.019.472 | no disponible | sin evaluacion | apache-2.0 | Hugging Face (0 descargas) |
| lerobot/pi0_base | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otras politicas LeRobot (ACT, Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | Hugging Face / LeRobot |

La unica comparacion directa posible es con el modelo base `lerobot/pi0_base`, del que este checkpoint es un ajuste fino: comparte arquitectura π₀ y licencia del ecosistema LeRobot, pero se especializa en una tarea y un robot concretos. No se dispone de datos de rendimiento de ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al entrenarse con 300 episodios de una unica tarea y un unico robot, la politica probablemente no generalice a otras tareas, objetos o configuraciones de camara, aunque esto no esta cuantificado.
- Riesgo de alucinacion: no aplica en el sentido de texto; en robotica el riesgo equivalente es generar acciones erroneas o inestables fuera de la distribucion de entrenamiento, sin evaluacion publicada que lo mida.
- Limitaciones de contexto o idioma: el modelo no es linguistico; la instruccion de tarea es fija y en ingles. No se documenta soporte multilingue.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion; conviene revisar tambien la licencia del modelo base `lerobot/pi0_base` y del dataset utilizado.
- Caveats para produccion: no hay resultados de evaluacion en robot real, el repositorio tiene cero descargas y cero likes, y la fecha de creacion indicada (2026-12-18) es posterior a la fecha del nombre del dataset (15.11.2026), lo que sugiere un artefacto de investigacion reciente y no validado. No se recomienda su uso en produccion sin una evaluacion propia.
- Los nombres de camara del comando de despliegue deben coincidir exactamente con las claves de observacion del entrenamiento (`observation.images.camera`), segun advierte la propia model card.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/SamerAyyad/VLA_Samer_15.11.2026_300eps_Last_policy_Pi0_v2
- Dataset de entrenamiento: https://huggingface.co/datasets/SamerAyyad/VLA_Samer_15.11.2026_300eps_Last
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Blog de π₀ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi0
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de π₀ en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi0
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamerAyyad/VLA_Samer_15.11.2026_300eps_Last

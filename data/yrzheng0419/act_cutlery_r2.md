# yrzheng0419/act_cutlery_r2

## Resumen

act_cutlery_r2 es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado originalmente en el paper arXiv:2304.13705. El modelo lo ha entrenado y subido al Hub el usuario yrzheng0419 mediante LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica. Su propósito es controlar un brazo robótico (concretamente el formato so100_follower que aparece en los comandos de evaluación de la model card) para manipular cubertería, a partir de demostraciones teleoperadas recogidas en el dataset yrzheng0419/cutlery_r2.

ACT resuelve el problema del error de composición que aparece cuando una política de imitación predice acciones paso a paso: al predecir fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, reduce la acumulación de errores y consigue tasas de éxito altas con datos teleoperados relativamente modestos. Es relevante porque ejemplifica el flujo completo de LeRobot: entrenamiento desde un dataset propio, publicación en el Hub y evaluación directa sobre un robot real.

El modelo tiene 51.673.736 parámetros (unos 51,7 millones) y un tamaño de repositorio de 0,2 GB en formato safetensors. No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto en el sentido habitual, sino que mapea observaciones (imágenes de cámara y estado de las articulaciones) a secuencias de acciones motoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones con chunking |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política robótica; el "contexto" es la observación actual y el chunk de acciones predicho) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación. Un codificador visual (típicamente ResNet preentrenado) procesa las imágenes de las cámaras del robot; un codificador transformer fusiona esas características visuales con el estado de las articulaciones y un token latente de estilo (z), y un decodificador transformer genera un chunk de k acciones futuras de forma paralela. La predicción por chunks, junto con el mecanismo de temporal ensembling en inferencia, es la innovación central del método: suaviza las trayectorias y mitiga el error de composición de las políticas paso a paso.

El entrenamiento se realizó con LeRobot sobre el dataset yrzheng0419/cutlery_r2, compuesto por episodios de teleoperación. La model card no detalla el número de episodios, la composición exacta del dataset, el número de tokens ni si hubo etapas de refinamiento tipo RLHF o DPO (no aplicables en este dominio). Tampoco se documentan aumentos de datos, resolución de cámara ni configuración de hiperparámetros más allá de los comandos genéricos de entrenamiento.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones articulares (chunks) para manipular cubertería a partir de observaciones visuales y propioceptivas.
- Manipulación de objetos: entrenado específicamente en la tarea de recoger y colocar cubertería según las demostraciones del dataset cutlery_r2.
- Predicción de acciones en bloque: emite k acciones por inferencia, lo que permite control a mayor frecuencia efectiva y trayectorias más suaves.
- Integración con LeRobot: entrenamiento con `lerobot-train`, evaluación con `lerobot-record` y carga directa desde el Hub.
- Compatible con el robot so100_follower (el que aparece en los comandos de evaluación de la model card).
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.

## Casos de uso

- Automatización de tareas de recogida y colocación de cubertería: el modelo ejecuta la política aprendida sobre un brazo so100 para ordenar cubiertos en un entorno controlado, usando las imágenes de cámara como única entrada perceptiva.
- Base para fine-tuning en tareas de manipulación similares: sirve como punto de partida (o referencia de pipeline) para entrenar políticas ACT sobre otros datasets de LeRobot con objetos de cocina.
- Evaluación de pipelines de aprendizaje por imitación: útil para reproducir el flujo completo de LeRobot (dataset, entrenamiento, `lerobot-record`, métricas de éxito por episodio) en un caso real y pequeño.
- Prototipado de robótica de bajo coste: con 51,7 millones de parámetros y 0,2 GB de pesos, se puede ejecutar en una GPU de consumo junto al robot so100, lo que facilita laboratorios docentes y prototipos.
- Investigación en chunking de acciones: permite experimentar con el tamaño del chunk, el temporal ensembling y la fusión de modalidades sobre una política ya entrenada.
- Demostraciones y docencia: ejemplo mínimo y reproducible de cómo publicar y consumir una política robótica en el Hub de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, número de episodios de evaluación ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 51,7 millones de parámetros; en la práctica el cuello de botella es el codificador visual y el búfer de imágenes, por lo que se recomienda al menos 4-8 GB de VRAM para operar con comodidad.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA, incluida una RTX 3060 o superior; para entrenamiento se recomienda RTX 4090, A100 o H100 según el tamaño del dataset y el número de cámaras.
- Cabe en GPU de consumo: sí, con holgura; una RTX 4090 o incluso una RTX 3060 puede ejecutar la política en tiempo real.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), carga directa de safetensors con PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a políticas robóticas).
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware, del número de cámaras y del tamaño del chunk de acciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_cutlery_r2 (este) | 51,7 M | no aplica | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | variable (decenas de millones) | no aplica | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| Diffusion Policy (visuomotor) | variable | no aplica | no disponible | según implementación | Repositorios de investigación |
| VQ-BeT / otras políticas de imitación | variable | no aplica | no disponible | según implementación | Repositorios de investigación |

No se dispone de datos cuantitativos para comparar el rendimiento de este checkpoint concreto con alternativas; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Política específica de tarea: entrenada solo para manipular cubertería en el entorno del dataset cutlery_r2; no generaliza a otras tareas, objetos ni disposiciones sin reentrenamiento o fine-tuning.
- Dependencia del hardware: asume el robot so100_follower y la configuración de cámaras del dataset; cambios de cámara, iluminación o calibración degradan el rendimiento.
- Sin datos de evaluación publicados: no hay tasas de éxito ni métricas que permitan estimar su fiabilidad en producción.
- Riesgo de sobreajuste al operador: al provenir de teleoperación, puede reproducir sesgos de estilo del demostrador (velocidad, trayectorias, posiciones preferidas).
- Licencia apache-2.0: permite uso comercial y modificación, pero no hay garantías del autor ni soporte; conviene citar el paper original de ACT.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de uso externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrzheng0419/act_cutlery_r2
- Dataset de entrenamiento: https://huggingface.co/datasets/yrzheng0419/cutlery_r2
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot

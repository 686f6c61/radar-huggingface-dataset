# seyarizumu/grab_conn_v1_track_film

## Resumen

`grab_conn_v1_track_film` es una política robótica entrenada con LeRobot y publicada en Hugging Face por el usuario seyarizumu. No es un modelo de lenguaje: es una política de imitación (imitation learning) del tipo ACT/FACT que mapea observaciones visuales y de estado del robot a acciones de control, orientada a una tarea concreta de agarre y manipulación de un conector. El identificador del dataset asociado, `seyarizumu/grab_conn_v1_track`, sugiere un conjunto de demostraciones teleoperadas de la tarea de agarrar un conector y colocarlo en una guía o carril.

El modelo tiene 63.351.060 parámetros (unos 63,4 millones) en formato safetensors, con un tamaño de repositorio de 0,3 GB y licencia Apache 2.0. Está etiquetado con `model_name: fact`, lo que apunta a la variante FACT (Fine-tuned ACT, con backbone preentrenado) de la familia ACT implementada en LeRobot. La model card es la plantilla por defecto de LeRobot sin cumplimentar, por lo que no aporta detalles sobre arquitectura, datos de entrenamiento ni métricas de éxito.

Su relevancia es acotada y práctica: sirve como ejemplo reproducible de un pipeline completo de entrenamiento y evaluación de políticas robóticas con LeRobot, y como punto de partida para quien quiera reentrenar o adaptar una política de manipulación de precisión sobre un robot tipo SO-100. No debe confundirse con un modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de imitación tipo ACT/FACT (transformer con encoder visual y decoder de acciones), según LeRobot; detalles no disponibles en la model card |
| Parametros totales | 63.351.060 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política robótica; no procesa secuencias de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio LeRobot, 0,3 GB) |

## Arquitectura y entrenamiento

La información disponible indica `library_name: lerobot` y `model_name: fact`, lo que sitúa el modelo en la familia de políticas ACT (Action Chunking with Transformers) de LeRobot, en su variante FACT con backbone preentrenado. ACT predice trozos de acciones (action chunks) a partir de observaciones multimodales (imágenes de cámaras y estado de las articulaciones), usando un transformer con encoder visual y un decoder que genera secuencias de comandos motores. La model card, sin embargo, no confirma la configuración exacta (número de cámaras, dimensión de la acción, horizonte de predicción, backbone concreto).

No se dispone de información sobre el número de episodios de demostración, la composición del dataset `seyarizumu/grab_conn_v1_track`, el número de pasos de entrenamiento, ni si se aplicaron técnicas de aumento de datos o regularización. La plantilla de la model card incluye el comando de entrenamiento con `--policy.type=act`, pero no registra los hiperparámetros efectivamente usados. Tampoco hay evidencia de RLHF, DPO ni decodificación especulativa, que no aplican a este tipo de política.

## Capacidades

- Control robótico por imitación: genera comandos de acción a partir de observaciones visuales y de estado para ejecutar la tarea de agarre y colocación de un conector.
- Manipulación de precisión: el nombre de la tarea (`grab_conn_v1_track`) sugiere agarre de un objeto pequeño y alineación en un carril o guía.
- Predicción de secuencias de acciones (action chunking), típica de ACT, que reduce la acumulación de error frente a políticas paso a paso.
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- Compatibilidad con robots tipo SO-100 (`so100_follower` aparece en el comando de evaluación de la model card).
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de una celda de ensamblaje: la política ejecuta el agarre y la inserción de un conector en una guía, replicando las demostraciones teleoperadas del dataset; adecuada porque está entrenada específicamente para esa tarea y ese robot.
- Prototipado rápido de manipulación con SO-100: sirve como checkpoint de referencia para validar el pipeline `lerobot-train` + `lerobot-record` antes de escalar a tareas propias.
- Base para fine-tuning con datos propios: al ser una política FACT con backbone preentrenado, puede reentrenarse con un dataset nuevo de la misma familia de tareas con menos episodios.
- Evaluación comparativa de políticas: útil como línea base ACT/FACT frente a otras políticas de LeRobot (Diffusion Policy, VQ-BeT) en la misma tarea de agarre.
- Docencia y formación en imitation learning: ejemplo completo y ligero (0,3 GB) para explicar action chunking, teleoperación y evaluación en robot real.
- Investigación en robustez de agarre: permite estudiar la sensibilidad de la política a cambios de iluminación, posición inicial del objeto o calibración del robot, comparando tasas de éxito en episodios de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasa de éxito, número de episodios de evaluación ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 63,4 millones de parámetros en fp32 los pesos ocupan aproximadamente 0,25 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060, RTX 4090, A100, H100); el cuello de botella real es la latencia del bucle de control del robot, no la GPU.
- Cabe en GPU consumer: sí, en todas las GPU modernas de NVIDIA, e incluso en CPU para evaluación offline.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), PyTorch con safetensors; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles; dependen del hardware, del número de cámaras y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grab_conn_v1_track_film (este) | 63,4 M | ACT/FACT (LeRobot) | No aplica | Apache 2.0 | Hugging Face, 30 descargas |
| Políticas ACT de LeRobot (referencia) | ~50-80 M según configuración | ACT | No aplica | Apache 2.0 | Hugging Face / repo LeRobot |
| Diffusion Policy (LeRobot) | No disponible | Política por difusión | No aplica | MIT/Apache 2.0 según implementación | Hugging Face / repo LeRobot |
| VQ-BeT (LeRobot) | No disponible | Política discretizada | No aplica | Apache 2.0 según implementación | Hugging Face / repo LeRobot |

No hay datos públicos de rendimiento de este checkpoint que permitan una comparación cuantitativa con las alternativas.

## Limitaciones y advertencias

- La model card es la plantilla por defecto sin cumplimentar: no documenta arquitectura exacta, dataset, hiperparámetros ni resultados, lo que dificulta la reproducibilidad.
- Política específica de tarea: no generaliza a otras tareas, objetos o robots distintos de los usados en el dataset de entrenamiento.
- Riesgo de sobreajuste al entorno de demostración: cambios de iluminación, fondo, posición inicial del objeto o calibración del robot pueden degradar la tasa de éxito.
- Sin datos de sesgos: no aplica el concepto de sesgo lingüístico, pero sí el sesgo de distribución del dataset de demostraciones (un único operador, una única configuración de cámara).
- Riesgo de alucinación no aplica; el riesgo equivalente es la ejecución de acciones inseguras fuera de distribución, por lo que se recomienda supervisión humana y límites de par/velocidad en el robot.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no obstante, el autor no ofrece garantías ni soporte.
- Sin variantes cuantizadas publicadas ni herramientas de despliegue más allá de LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seyarizumu/grab_conn_v1_track_film
- Dataset asociado: https://huggingface.co/datasets/seyarizumu/grab_conn_v1_track
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy

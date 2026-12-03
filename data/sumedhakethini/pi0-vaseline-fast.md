# sumedhakethini/pi0-vaseline-fast

## Resumen

pi0-vaseline-fast es un modelo de política visión-lenguaje-acción (VLA) para robótica, resultado del ajuste fino del modelo base lerobot/pi0_base (π₀ de Physical Intelligence) sobre el conjunto de datos sumedhakethini/so101-vaseline-pi0. Lo publica el usuario sumedhakethini mediante la librería LeRobot de Hugging Face y está especializado en una única tarea de manipulación: coger un tarro de vaselina y colocarlo sobre un libro, con un robot de tipo so_follower (SO-101) equipado con tres cámaras.

El modelo consume tres flujos visuales de 224x224 píxeles (cámara base y dos cámaras de muñeca) más un vector de estado de 32 dimensiones, y produce una acción de 6 dimensiones. Con 4.028.019.472 parámetros y un repositorio de 8,9 GB en formato safetensors, hereda la arquitectura VLA de π₀ y la licencia gemma del modelo base.

Su relevancia es acotada: no es un modelo generalista, sino un artefacto de reproducción de un experimento de imitación con 48 episodios y 24.488 fotogramas a 30 FPS. Resulta útil como referencia para quien quiera replicar el pipeline de entrenamiento de LeRobot con π₀ o comparar variantes de ajuste fino sobre el mismo dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀ de Physical Intelligence; implementación LeRobot adaptada de OpenPI |
| Parametros totales | 4.028.019.472 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de imitación; no aplica contexto textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Entradas | observation.images.base_0_rgb (3,224,224); observation.images.left_wrist_0_rgb (3,224,224); observation.images.right_wrist_0_rgb (3,224,224); observation.state (32,) |
| Salidas | action (6,) |
| Tipo de robot | so_follower |
| Camaras | front (segun model card; las claves de observación incluyen tres vistas) |
| Libreria | lerobot 0.7.1 |
| Tamano del repositorio | 8,9 GB |
| Modelo base | lerobot/pi0_base |
| Dataset de ajuste | sumedhakethini/so101-vaseline-pi0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del π₀ base de Physical Intelligence, un policy generalista visión-lenguaje-acción que combina un codificador visual con un modelo de lenguaje y un cabezal de acciones para generar comandos motores a partir de observaciones multimodales e instrucciones en lenguaje natural. La implementación utilizada es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence. La model card no detalla la composición interna (número de capas, dimensión oculta, mecanismo de atención) ni el número de tokens de preentrenamiento del modelo base.

El ajuste fino se realizó sobre el dataset sumedhakethini/so101-vaseline-pi0, compuesto por 48 episodios y 24.488 fotogramas a 30 FPS de una única tarea: "Pick up the Vaseline and place it on the book". La configuración de entrenamiento reportada es de 20.000 pasos, batch size 16, optimizador AdamW, learning rate 2,5e-05 y semilla 1000, ejecutada con LeRobot 0.7.1. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales; se trata de aprendizaje por imitación supervisado. Tampoco se especifican innovaciones técnicas adicionales más allá de las heredadas del π₀ base.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un robot so_follower a partir de observaciones visuales y de estado.
- Percepción visual multivista: procesa simultáneamente tres cámaras RGB de 224x224 (base y dos muñecas).
- Ejecución de una instrucción en lenguaje natural concreta: "Pick up the Vaseline and place it on the book".
- Política de imitación entrenada de extremo a extremo sobre demostraciones humanas.
- Integración con el ecosistema LeRobot para rollout y reentrenamiento mediante CLI (lerobot-rollout, lerobot-train).
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual general, matemáticas ni generación de código; el modelo está especializado exclusivamente en control motor.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducción de experimentos de imitación: sirve como referencia para replicar el pipeline de ajuste fino de π₀ con LeRobot sobre un dataset propio de 48 episodios y comparar resultados.
- Benchmark de políticas VLA en robots de bajo coste: permite evaluar el comportamiento de π₀ ajustado sobre una plataforma SO-101 en una tarea de pick-and-place concreta.
- Docencia y formación en robótica: útil para demostrar el flujo completo de grabación de datos, entrenamiento y despliegue con LeRobot en un caso acotado y reproducible.
- Prueba de infraestructura de inferencia robótica: al ser un checkpoint de 4.000 millones de parámetros, permite medir latencia y throughput de π₀ en hardware concreto antes de escalar a modelos mayores.
- Punto de partida para ajustes finos adicionales: el checkpoint puede reentrenarse con lerobot-train sobre nuevos datasets que compartan el mismo esquema de observaciones y acciones.
- Validación de pipelines de datos: el dataset asociado y el modelo permiten verificar herramientas de visualización y curación de episodios de LeRobot.
- Comparación de variantes de ajuste fino: al existir un modelo base común (lerobot/pi0_base), este checkpoint puede contrastarse con otras variantes publicadas sobre el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y que la tabla de evaluación está pendiente de completar por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.028 millones de parámetros en safetensors, los pesos en FP32 ocupan aproximadamente 16 GB; en BF16/FP16, unos 8 GB; en cuantización de 8 bits, unos 4 GB. No se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU con 16-24 GB de VRAM (RTX 4090, A100 40 GB, L40S) permite cargar los pesos en BF16; para FP32 se requiere al menos 24 GB.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) en BF16, y en GPUs de 16 GB con cuantización. No confirmado por el autor.
- Opciones de despliegue: LeRobot (lerobot-rollout) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un policy de control motor.
- Latencia y throughput estimados: no disponibles. La tarea se ejecuta a 30 FPS en el dataset, pero no se reportan métricas de inferencia en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sumedhakethini/pi0-vaseline-fast | 4.028 M | no aplica | Pick-and-place de vaselina sobre libro (SO-101) | gemma | Hugging Face, 36 descargas |
| lerobot/pi0_base | no disponible | no aplica | Policy VLA generalista π₀ | gemma | Hugging Face (modelo base) |
| Otras variantes de LeRobot sobre π₀_base | no disponible | no aplica | Distintas tareas de manipulación | gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea ("Pick up the Vaseline and place it on the book") y un único tipo de robot (so_follower); no generaliza a otras tareas sin reentrenamiento.
- Dataset muy reducido: 48 episodios y 24.488 fotogramas, lo que limita la robustez ante variaciones de posición, iluminación, objetos distractores o cambios de robot.
- Sin evaluación publicada: no hay tasas de éxito ni resultados de benchmarks, por lo que no puede afirmarse su fiabilidad en producción.
- Dependencia de las cámaras: las claves de observación deben coincidir exactamente con las usadas en entrenamiento (base_0_rgb, left_wrist_0_rgb, right_wrist_0_rgb); un montaje distinto invalida la política.
- Licencia gemma: hereda las restricciones de la licencia Gemma del modelo base, que condiciona el uso comercial y exige cumplir sus términos; conviene revisarla antes de cualquier despliegue productivo.
- Idiomas y contexto textual: no disponibles; el modelo no está pensado para generación de texto ni conversación.
- Riesgo de alucinación motora: como policy de imitación, puede ejecutar acciones incorrectas o inseguras fuera de la distribución de entrenamiento; requiere supervisión y paradas de seguridad en entornos reales.
- Sesgos: no documentados, pero el dataset refleja las condiciones concretas de grabación del autor (posiciones, iluminación, objetos), lo que introduce sesgo de dominio.
- Fecha de creación futura en el repositorio (2026-11-30), dato que conviene verificar en la fuente original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sumedhakethini/pi0-vaseline-fast
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Dataset de entrenamiento: https://huggingface.co/datasets/sumedhakethini/so101-vaseline-pi0
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=sumedhakethini/so101-vaseline-pi0
- Blog de π₀ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi0
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de π₀ en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi0
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference

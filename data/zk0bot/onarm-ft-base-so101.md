# zk0bot/onarm-ft-base-so101

## Resumen

On-arm 2x2 — FT-base es un checkpoint de ajuste fino (fine-tune) del modelo `lerobot/smolvla_base`, publicado por el usuario zk0bot en Hugging Face. Se trata de un artefacto de estudio y respaldo de checkpoint, no de un modelo destinado a producción: el propio autor indica explícitamente que el modelo "enviado" (shipped) vive en otro repositorio (`ivelin/zk0-smolvla-fl`) y que este repo no lo modifica. El modelo se entrenó sobre el dataset `lerobot/svla_so101_pickplace` (50 episodios) durante 10.000 pasos, con finalización el 19 de noviembre de 2026, como parte de una celda de una preregistración experimental (BENCH-003 REAL-1/REAL-2) para calibración.

SmolVLA es un modelo de visión-lenguaje-acción (VLA) compacto orientado a robótica, integrado en la librería LeRobot de Hugging Face. Este checkpoint concreto cuenta con 450.046.176 parámetros (unos 450 millones) y un tamaño de repo de 0,9 GB, lo que lo sitúa en la gama de modelos VLA ligeros ejecutables en hardware de consumo o en estaciones de trabajo con GPU única. Su relevancia es acotada: sirve como evidencia reproducible de un experimento de ajuste fino sobre una tarea de manipulación concreta (pick-and-place) con un brazo SO-101, y como respaldo de seguridad del checkpoint.

La licencia es Apache 2.0, lo que permite uso comercial y modificación, aunque la naturaleza de artefacto de estudio aconseja tratarlo con cautela en entornos productivos. No se dispone de información sobre idiomas soportados ni pipeline declarado en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-lenguaje-accion, base `lerobot/smolvla_base`) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 906.712.552 bytes) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `lerobot/smolvla_base`, un modelo de visión-lenguaje-acción de la familia SmolVLA integrado en la librería LeRobot. SmolVLA combina un codificador visual y un modelo de lenguaje compacto para generar acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural, orientado a control robótico de bajo coste computacional. No se dispone de detalles adicionales sobre la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención) en la información proporcionada.

El entrenamiento se realizó sobre el dataset `lerobot/svla_so101_pickplace`, compuesto por 50 episodios de una tarea de recogida y colocación (pick-and-place) con el brazo robótico SO-101. Se ejecutaron 10.000 pasos de entrenamiento, completados el 19 de noviembre de 2026, en una estación DGX Spark. No se especifica si hubo RLHF, DPO u otras fases de alineación, ni el número total de tokens o frames procesados. El checkpoint se respaldó el 22 de noviembre de 2026 bajo la regla de que los checkpoints significativos deben residir en repos remotos de Hugging Face para evitar puntos únicos de fallo. El hash SHA-256 del `model.safetensors` local antes de la subida es `aa520f20b488f6e927187022bbe17cef92201a42318235396bfcddb40fc6a7c4`.

## Capacidades

- Generación de acciones motoras para robótica de manipulación a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control de un brazo robótico SO-101 en tareas de pick-and-place (recogida y colocación de objetos).
- Procesamiento de entrada multimodal: imágenes (observaciones de cámara) y texto (instrucciones de tarea).
- Ajuste específico para la tarea `svla_so101_pickplace`, lo que limita su generalización a esa tarea concreta.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües, modo thinking, visión general, audio ni otras capacidades especiales en la información disponible.

## Casos de uso

- Reproducción de experimentos de ajuste fino en robótica: el checkpoint sirve como referencia reproducible para validar la celda de la preregistración BENCH-003 REAL-1/REAL-2, permitiendo a otros investigadores comparar resultados con la misma configuración de entrenamiento (50 episodios, 10.000 pasos).
- Calibración de pipelines de evaluación VLA: al ser un artefacto de estudio con hash verificado, se puede usar para comprobar la integridad de pipelines de evaluación en LeRobot antes de desplegar modelos en producción.
- Docencia e investigación en manipulación robótica: el modelo permite a estudiantes e investigadores experimentar con un VLA compacto de 450M de parámetros en tareas de pick-and-place sin requerir grandes clústeres de GPU.
- Respaldo y auditoría de checkpoints: el repo cumple la función de backup remoto del checkpoint, útil para auditorías de reproducibilidad y para evitar la pérdida de artefactos experimentales.
- Pruebas de integración con LeRobot: sirve para validar la carga de checkpoints SmolVLA en la librería LeRobot y comprobar la compatibilidad de versiones.
- Comparación de estrategias de fine-tuning: al ser un fine-tune de base sobre un dataset pequeño, permite comparar contra otras variantes (por ejemplo, el modelo enviado en `ivelin/zk0-smolvla-fl`) para evaluar el impacto de distintos regímenes de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450M de parámetros en safetensors (aproximadamente 0,9 GB en precisión original), la inferencia en FP32 requeriría unos 1,8 GB de VRAM; en FP16/BF16, unos 0,9 GB; en cuantización de 8 bits, aproximadamente 0,45 GB. Estas estimaciones son orientativas y no están confirmadas por el autor.
- GPU recomendadas: el modelo se entrenó en una DGX Spark; para inferencia, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente, incluyendo NVIDIA RTX 3060, RTX 4060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con 4 GB o más de VRAM, dado el tamaño reducido del modelo.
- Opciones de despliegue: LeRobot (librería nativa), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se documenta soporte oficial. No se confirma compatibilidad con vLLM o TGI para modelos VLA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zk0bot/onarm-ft-base-so101 | 450M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| ivelin/zk0-smolvla-fl | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Artefacto de estudio, no modelo de producción: el autor indica explícitamente que este no es el modelo enviado (shipped) y que el modelo operativo vive en `ivelin/zk0-smolvla-fl`.
- Entrenado sobre un dataset muy reducido (50 episodios) y una única tarea (pick-and-place con SO-101), por lo que su generalización es muy limitada y no debe esperarse un rendimiento robusto fuera de ese dominio.
- Riesgo de sobreajuste a las condiciones específicas del dataset de entrenamiento (iluminación, posiciones de cámara, objetos concretos).
- No se documentan sesgos conocidos ni evaluaciones de alucinación; al ser un modelo de acción robótica, el riesgo principal es la ejecución de acciones incorrectas en entornos físicos.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No se dispone de información sobre idiomas soportados, contexto máximo ni cuantizaciones validadas, lo que dificulta su integración en pipelines estándar.
- El checkpoint se respaldó como copia de seguridad; su hash SHA-256 permite verificar integridad, pero no se garantiza que coincida con el artefacto final del estudio.

## Enlaces

- Hugging Face: https://huggingface.co/zk0bot/onarm-ft-base-so101
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Modelo enviado (shipped): https://huggingface.co/ivelin/zk0-smolvla-fl
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/svla_so101_pickplace
- Librería LeRobot: https://github.com/huggingface/lerobot

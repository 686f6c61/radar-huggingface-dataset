# zhouqh/PRIME-27B

## Resumen

PRIME-27B es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario zhouqh, obtenido mediante ajuste fino de Qwen/Qwen3.8-27B con aprendizaje por refuerzo multi-turno (RL) en 512 entornos de simulación procedimental. Su propósito es controlar robots escribiendo código Python a lo largo de varios turnos de interacción, empleando únicamente recompensas binarias de éxito como señal de entrenamiento.

El modelo parte de una arquitectura Qwen3.5 (según los tags del repositorio) con 27.356.728.560 parámetros totales, lo que lo sitúa en la categoría de modelos de ~27B con capacidad de procesamiento de imagen y texto. Se distribuye en formato safetensors bajo licencia Apache 2.0, con un tamaño de repositorio de 55,6 GB.

Su relevancia radica en el enfoque de entrenamiento: en lugar de imitación supervisada clásica, utiliza RL en mundos físicos programables para que el agente aprenda a resolver tareas robóticas mediante razonamiento multi-paso y generación de código. Está pensado para usarse junto con el system prompt y la interfaz de robot del código de PRIME, por lo que su uso fuera de ese ecosistema requiere adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PRIME-27B es un ajuste fino (finetune) de Qwen/Qwen3.8-27B, un modelo multimodal image-text-to-text de la familia Qwen3.5. El entrenamiento se realizó con RL multi-turno en 512 entornos de simulación procedimental, utilizando exclusivamente recompensas binarias de éxito (sin modelos de recompensa densos ni datos de demostración detallados en la información disponible). El agente aprende a emitir código Python turno a turno para controlar robots dentro de esos mundos programables.

La innovación técnica principal es el paradigma de "programmable physical worlds": entornos simulados y procedurales que generan tareas diversas, combinados con RL multi-turno para que el modelo desarrolle razonamiento de agente (planificación, ejecución, corrección de errores) sobre código. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO, ni innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Control robótico mediante generación de código Python a lo largo de múltiples turnos.
- Razonamiento multi-paso y uso de herramientas (el modelo escribe y ejecuta código como acción).
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto, según el pipeline declarado).
- Aprendizaje por refuerzo orientado a tareas con recompensas binarias de éxito.
- Capacidades conversacionales (tag `conversational`).
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo de razonamiento extendido, visión, audio u otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Control de brazos robóticos en simulación: el modelo genera secuencias de Python que invocan la interfaz de robot de PRIME para ejecutar tareas de manipulación en entornos procedimentales, aprovechando su entrenamiento RL en 512 mundos simulados.
- Automatización de tareas de pick-and-place: el agente planifica, escribe código de control y corrige errores a lo largo de varios turnos, usando la recompensa binaria de éxito como criterio de aprendizaje.
- Investigación en agentes robóticos: sirve como punto de partida para experimentos de RL multi-turno en mundos físicos programables, comparando políticas emergentes frente a baselines de imitación.
- Evaluación de razonamiento agéntico: al requerir código ejecutable turno a turno, es útil para medir planificación de largo horizonte y recuperación de errores en pipelines de investigación.
- Prototipado de pipelines de percepción-acción: su naturaleza image-text-to-text permite integrar observaciones visuales del entorno simulado junto con el estado del robot en el bucle de decisión.
- Generación de código de control en entornos de laboratorio: para pruebas de concepto de control basado en lenguaje en plataformas simuladas antes de transferir políticas a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de ~27B parámetros en safetensors (55,6 GB de repo), la inferencia en precisión completa requiere del orden de 55-60 GB de VRAM, y en cuantizaciones de 8/4 bits aproximadamente 30 GB / 15-18 GB; estos valores son estimaciones genéricas, no datos publicados del modelo.
- GPU recomendadas: no disponibles. Por tamaño, encajaría en A100 80GB, H100 80GB o configuraciones multi-GPU; en consumer GPU solo con cuantización agresiva.
- Cabe en consumer GPU: no disponible de forma confirmada; probablemente solo con cuantización de 4 bits en GPUs de 24 GB (RTX 4090), sin datos oficiales.
- Opciones de despliegue: no disponibles. El repo solo contiene safetensors; no se listan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PRIME-27B | 27,36B | no disponible | RL multi-turno para control robótico vía código Python | Apache 2.0 | Hugging Face (zhouqh/PRIME-27B) |
| Qwen/Qwen3.8-27B (base) | ~27B (según nombre) | no disponible | Modelo multimodal generalista image-text-to-text | no disponible | Hugging Face |
| Alternativas robóticas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos de la misma categoría (agentes robóticos entrenados con RL en simulación) en los datos proporcionados, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen3.8-27B hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinación: no evaluado; en tareas de generación de código de control, errores en el código pueden traducirse en acciones inválidas sobre el robot.
- Limitaciones de contexto o idioma: no se especifican ni la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está diseñado para usarse con el system prompt y la interfaz de robot del código de PRIME; el uso fuera de ese ecosistema puede degradar el rendimiento.
- Caveat para producción: el modelo está entrenado exclusivamente en simulación (512 entornos procedimentales) con recompensas binarias; no hay evidencia publicada de transferencia a robots reales ni de robustez fuera de los entornos de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni resultados de benchmarks publicados.
- No se listan cuantizaciones ni formatos alternativos a safetensors, lo que dificulta el despliegue en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/zhouqh/PRIME-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper citado en la model card: *Scaling Robotic Problem Solving Agents through RL in Programmable Physical Worlds* (sin enlace disponible en la información proporcionada)
- Código de PRIME (system prompt e interfaz de robot): no disponible en la información proporcionada

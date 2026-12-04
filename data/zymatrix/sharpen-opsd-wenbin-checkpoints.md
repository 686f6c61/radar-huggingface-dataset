# zymatrix/Sharpen-OPSD-Wenbin-Checkpoints

## Resumen

Sharpen-OPSD Wenbin checkpoints es una colección de puntos de control (checkpoints) publicada por el usuario zymatrix en Hugging Face. No se trata de un modelo entrenado de forma convencional para uso general, sino del conjunto de pesos resultantes de una serie de experimentos de destilación denominados Sharpen-OPSD, realizados sobre la familia Qwen3. Los checkpoints derivan de dos modelos base: Qwen3-1.7B-Base y Qwen3-4B-Base, ambos de Alibaba.

El interés de este repositorio es fundamentalmente de investigación: documenta configuraciones de destilación con distinto número de prompts, escalado de profesor (teacher) y valores de alpha, incluyendo un caso cruzado en el que un estudiante de 1.700 millones de parámetros aprende de un profesor de 4.000 millones. Cada carpeta de estudiante incluye los pesos en Safetensors y el tokenizador original, junto con un manifiesto que registra tamaño y hash SHA-256 de cada fichero.

Por su naturaleza, es un artefacto experimental y no un modelo listo para producción. El repositorio ocupa 141,3 GB, no registra descargas ni interacciones, y la model card no ofrece datos de evaluación, idiomas ni instrucciones de uso más allá de cómo cargar las carpetas en Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-Base); detalles de la destilación no disponibles |
| Parametros totales | 1.700 millones (estudiante 1.7B) y 4.000 millones (estudiante 4B), según checkpoint |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos nativos en Safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (nativo de Transformers), con tokenizador incluido y checkpoint_manifest.json con SHA-256 |

## Arquitectura y entrenamiento

Los checkpoints son pesos nativos de Transformers organizados por grupo de experimento, identificador de ejecución (run ID) y paso del optimizador. La model card describe cinco configuraciones: qwen3_4b_analysis con e10_n8 (estudiante Qwen3-4B-Base, N=8) y e13_p1000 (estudiante Qwen3-4B-Base con 1.000 prompts de entrenamiento); qwen3_1p7b_teacher_scaling con e15_s1p7b_t1p7b_a4 (estudiante y profesor de 1.7B, alpha=4) y e15_s1p7b_t4b_a4 (estudiante de 1.7B, profesor de 4B, alpha=4); y qwen3_1p7b_teacher_scaling_smoke con stage4_s1p7b_t4b_1update, una ejecución de prueba con una sola actualización.

La técnica subyacente parece ser una variante de destilación de conocimiento (el nombre OPSD sugiere on-policy self-distillation u on-policy distillation) con un parámetro de mezcla alpha y un número de prompts de entrenamiento configurable. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla ninguna innovación de arquitectura propia: los checkpoints heredan la arquitectura de los modelos Qwen3-Base sobre los que se construyen.

## Capacidades

- Generación de texto y modelado de lenguaje: al derivar de Qwen3-Base, los checkpoints conservan las capacidades base de generación, aunque no hay evaluación publicada que las cuantifique.
- Razonamiento y matemáticas: capacidad esperada por herencia del modelo base, sin datos de validación en la información disponible.
- Generación de código: capacidad esperada por herencia del modelo base, sin datos de validación.
- Tool calling / function calling: no disponible; al ser checkpoints base sin ajuste de instrucciones documentado, no se garantiza soporte.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Carga en Transformers: sí, mediante el parámetro `subfolder` o descargando la carpeta del checkpoint y cargándola localmente.

## Casos de uso

- Reproducción de experimentos de destilación: cargar cada carpeta student_stepNNN en Transformers para replicar o auditar los resultados de Sharpen-OPSD, verificando la integridad de los ficheros con los SHA-256 del manifiesto.
- Investigación sobre escalado profesor-estudiante: comparar e15_s1p7b_t1p7b_a4 frente a e15_s1p7b_t4b_a4 permite estudiar el efecto de usar un profesor de mayor tamaño (4B) sobre un estudiante de 1.7B con alpha=4.
- Estudio del efecto del número de prompts: la pareja e10_n8 y e13_p1000 sobre estudiante de 4B permite analizar cómo varía el resultado con N=8 frente a 1.000 prompts de entrenamiento.
- Análisis de convergencia temprana: el checkpoint stage4_s1p7b_t4b_1update, con una sola actualización, sirve como referencia de línea base para medir la contribución de pasos posteriores.
- Punto de partida para ajuste fino propio: los pesos Safetensors pueden inicializar un fine-tuning posterior sobre tareas concretas, partiendo de un modelo de 1.7B o 4B con licencia Apache 2.0.
- Docencia y formación: ilustrar un pipeline completo de destilación con checkpoints intermedios y manifiestos de integridad en un curso de aprendizaje automático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 1.7B en FP16 requiere aproximadamente 3,4 GB de pesos; en BF16, similar. Un modelo de 4B en FP16 requiere unos 8 GB. No se dispone de datos oficiales de cuantización para estos checkpoints.
- GPU recomendadas: para el estudiante de 1.7B basta una GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070). Para el de 4B se recomienda 12-16 GB (RTX 4070 Ti Super, RTX 4080, RTX 4090) o GPUs de datacenter (A100, H100) si se busca throughput.
- Cabe en GPU consumer: sí, ambos tamaños, siempre que se disponga de suficiente VRAM para el contexto elegido.
- Opciones de despliegue: Transformers (carga nativa mediante `subfolder`), y potencialmente vLLM o TGI si los checkpoints son compatibles con la arquitectura Qwen3; llama.cpp y Ollama requerirían conversión a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sharpen-OPSD Wenbin (este) | 1.7B / 4B | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Checkpoints experimentales de destilación |
| Qwen3-1.7B-Base | 1.7B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base original del estudiante pequeño |
| Qwen3-4B-Base | 4B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base del estudiante grande y profesor en e15_s1p7b_t4b_a4 |
| Destilaciones tipo DistilBERT / TinyLlama | Variable | Variable | Variable | Hugging Face | Categoría comparable de modelos destilados; sin datos cruzados con este repositorio |

## Limitaciones y advertencias

- Artefacto experimental: no es un modelo listo para producción; la model card lo presenta como checkpoints de experimentos completados, sin guía de uso más allá de la carga en Transformers.
- Sin evaluación publicada: no hay benchmarks, métricas de calidad ni comparaciones con los modelos base, por lo que se desconoce si la destilación mejora o degrada el rendimiento.
- Idiomas no declarados: no se especifica qué lenguas cubren los checkpoints; se asume la cobertura del modelo base, sin confirmación.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay datos específicos sobre la tasa en estos checkpoints.
- Sesgos: no documentados; se heredan los del corpus de entrenamiento de Qwen3-Base, no auditados en esta publicación.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3 conviene revisar las condiciones del modelo base original.
- Tamaño del repositorio: 141,3 GB, lo que exige espacio de almacenamiento considerable y descargas selectivas por carpeta.
- Integridad: se recomienda verificar los SHA-256 del checkpoint_manifest.json antes de usar los pesos.
- Sin soporte de cuantización oficial: no se publican versiones GGUF ni AWQ/GPTQ, lo que limita el despliegue en entornos de bajos recursos sin trabajo adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zymatrix/Sharpen-OPSD-Wenbin-Checkpoints
- Modelo base Qwen3-1.7B-Base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.

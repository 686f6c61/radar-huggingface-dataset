# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step363

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step363 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo mistralai/Ministral-3-8B-Reasoning-2512. Lo desarrolla el usuario thkim0305-SNU y su objetivo es el ajuste de seguridad y razonamiento mediante trayectorias generadas por un modelo profesor (Mistral-Small-4) sobre un conjunto de datos denominado newmix. Se trata de un checkpoint de investigación, no de un modelo final, correspondiente al paso 363 de 968 de un entrenamiento de dos épocas.

El modelo conserva la arquitectura Mistral 3, con cerca de 8.900 millones de parámetros (8.918.026.240 según los metadatos del Hub) y una torre de visión heredada del modelo base sin modificar. El entrenamiento se realizó con una longitud máxima de secuencia de 16.000 tokens, learning rate de 1e-5 y el prompt de sistema de razonamiento propio de la model card original.

Su relevancia es acotada: al ser un checkpoint intermedio con cero descargas y sin resultados de evaluación publicados, su interés principal es documental y metodológico, para quienes investigan técnicas de safety tuning sobre modelos de razonamiento con destilación de trayectorias de un profesor de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral 3 (Mistral3ForConditionalGeneration), con torre de visión |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.000 tokens de secuencia máxima en entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (consolidated.safetensors, model-base-extra.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512 (revisión f92c85ca) y mantiene su arquitectura transformer con torre de visión y proyector, cuyos tensores permanecen sin cambios respecto al modelo base (fichero model-base-extra.safetensors). El ajuste se realizó con SFT sobre el conjunto de datos newmix, compuesto por trayectorias de razonamiento de seguridad generadas por Mistral-Small-4 como modelo profesor. La infraestructura de entrenamiento fue slime Megatron, con learning rate de 1e-5, dos épocas y longitud máxima de secuencia de 16.000 tokens.

El checkpoint corresponde al paso 363 de 968 (iteración 362 de Megatron, época 0,75 de 2) y se entrenó usando el prompt de sistema de razonamiento de la model card original del modelo base (SYSTEM_PROMPT.txt). No se documentan detalles sobre el volumen total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas posteriores de RLHF o DPO. La evaluación se realizó sirviendo el modelo en formato nativo de Mistral, con un consolidated.safetensors convertido a partir de la exportación.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base de razonamiento.
- Razonamiento orientado a seguridad, objeto específico del ajuste SFT.
- Procesamiento de imágenes mediante la torre de visión heredada del modelo base, sin modificar.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: presumiblemente heredadas del modelo base, sin confirmación explícita.
- Capacidades multilingües: no disponible.
- Modo de razonamiento con prompt de sistema específico (SYSTEM_PROMPT.txt del modelo base).

## Casos de uso

- Investigación en safety tuning: sirve como punto de comparación frente al checkpoint final (...-2ep-step968) para analizar la evolución de comportamientos de seguridad a lo largo del entrenamiento.
- Estudio de destilación de trayectorias: permite analizar cómo influyen las trayectorias de un profesor como Mistral-Small-4 en el comportamiento de un modelo de 8B parámetros.
- Reproducción de experimentos: con hiperparámetros documentados (lr 1e-5, 2 épocas, secuencia de 16.000 tokens, slime Megatron), facilita la replicación de la metodología.
- Evaluación de robustez en razonamiento: útil para medir la degradación o mejora del razonamiento en checkpoints intermedios frente al modelo base.
- Análisis de prompts de sistema: permite estudiar el efecto del prompt de razonamiento de la model card original sobre las respuestas del modelo ajustado.
- Base para experimentos de continuación de entrenamiento: al ser un checkpoint intermedio, puede servir como punto de partida para ajustes posteriores en investigación académica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): en torno a 18 GB solo para pesos, más overhead de activaciones y caché KV, lo que sitúa el requisito práctico por encima de 20-24 GB.
- GPU profesionales recomendadas: A100 (40/80 GB), H100, L40S.
- GPU de consumo: posible en RTX 4090 (24 GB) con cuantización a 8 bits o 4 bits; en RTX 3090 (24 GB) con cuantización; ajustado en GPUs de 16 GB solo con cuantización agresiva.
- Opciones de despliegue: vLLM y TGI para serving en producción; llama.cpp y Ollama para cuantización GGUF en local; transformers con Mistral3ForConditionalGeneration para evaluación directa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step363 | 8,9B | 16.000 tokens (entrenamiento) | apache-2.0 | Hugging Face, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 (modelo base) | ~8,9B | no disponible | apache-2.0 | Hugging Face, modelo oficial |
| Checkpoint final ...-2ep-step968 (mismo run) | ~8,9B | 16.000 tokens (entrenamiento) | apache-2.0 | Hugging Face, mismo autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio de investigación: no es un modelo final ni ha pasado por una evaluación de calidad publicada.
- Sin resultados de benchmarks: no hay evidencia publicada sobre su rendimiento en tareas estándar.
- Cero descargas y cero likes: sin validación por parte de la comunidad.
- Sesgos conocidos: no documentados; al derivar de un ajuste SFT con trayectorias de un profesor, puede heredar sesgos de este y del dataset newmix.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento multilingüe fiable.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero al ser un checkpoint de investigación sin evaluación, su uso en producción no está recomendado.
- La torre de visión y el proyector no fueron ajustados, por lo que las capacidades multimodales son las del modelo base sin cambios.
- Requiere el prompt de sistema de razonamiento específico (SYSTEM_PROMPT.txt) para reproducir el comportamiento de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step363
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Checkpoint final del mismo run: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-SFT-Newmix-Small4-lr1e-5-2ep-step968

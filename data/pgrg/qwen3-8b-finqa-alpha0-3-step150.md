# PGRG/Qwen3-8B-FinQA-Alpha0.3-step150

## Resumen

Qwen3-8B-FinQA-Alpha0.3-step150 es un ajuste fino (finetune) del modelo base Qwen/Qwen3-8B, publicado por el usuario PGRG en Hugging Face. El modelo está orientado a la generación de texto conversacional y ha sido entrenado específicamente sobre el conjunto de datos MMOPD Finance, con evaluación en la tarea FinQA (razonamiento numérico sobre informes financieros).

El ajuste se realizó durante 150 pasos con una tasa de aprendizaje de 1e-6 y semilla 42, mezclando direcciones Adam de prompt y respuesta con un peso de prompt de 0.3 (de ahí el sufijo "Alpha0.3"). El autor reporta una precisión in-domain del 71,67% en validación de entrenamiento promediada sobre tres semillas.

Con 8.190.735.360 parámetros en pesos completos (aproximadamente 8,19 mil millones), el modelo se presenta en formato safetensors y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial e integración en pipelines de inferencia. Su relevancia radica en ser un ejemplo de especialización de bajo coste (150 pasos) de un modelo generalista en un dominio financiero concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B; detalles específicos de capas no disponibles) |
| Parametros totales | 8.190.735.360 (~8,19 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 para inferencia) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-8B, un transformer decoder-only de aproximadamente 8,19 mil millones de parámetros. No se dispone de información detallada en la model card sobre el número de capas, dimensión de atención, mecanismos de atención o posibles innovaciones del modelo base.

El entrenamiento de ajuste consistió en 150 pasos sobre MMOPD Finance, con evaluación FinQA. La técnica empleada mezcla direcciones Adam de prompt y respuesta con un peso de prompt de 0.3 (denominado "Alpha0.3"), una tasa de aprendizaje de 1e-6 y semilla 42. La precisión in-domain reportada por el autor en validación de entrenamiento es del 71,67% promediada sobre tres semillas. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato instruct/conversacional (pipeline text-generation).
- Razonamiento numérico y financiero orientado a la tarea FinQA (preguntas y respuestas sobre informes financieros).
- Capacidad de ajuste fino de bajo coste sobre un modelo generalista (150 pasos).
- Soporte de tool calling / function calling: no disponible en la información proporcionada (aunque Qwen3-8B base suele incluirlo, no se confirma en esta ficha).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible (idiomas no listados).
- Vision y audio: no disponibles.

## Casos de uso

- Preguntas y respuestas sobre informes financieros: el modelo puede responder consultas tipo FinQA extrayendo y razonando sobre cifras de estados financieros, aprovechando su ajuste específico en MMOPD Finance.
- Asistencia en análisis financiero automatizado: integrado en herramientas de extracción de métricas (ratios, variaciones interanuales) a partir de documentos contables.
- Validación de pipelines de razonamiento numérico: como referencia de finetune de bajo coste (150 pasos) para experimentos académicos sobre adaptación de dominio.
- Generación de resúmenes financieros conversacionales: en chat multi-turno sobre resultados trimestrales, aunque limitado por la falta de datos de contexto declarados.
- Investigación en metodologías de mezcla Adam prompt/respuesta: al ser un modelo reproducible (semilla 42, LR 1e-6), sirve como punto de partida para replicar experimentos de ajuste fino de dominio.
- Despliegue en entornos con recursos moderados: al ser de 8,19 mil millones de parámetros en BF16, cabe en una GPU de 24 GB (por ejemplo RTX 4090) con cuantización o en GPUs de mayor VRAM sin cuantizar.

## Benchmarks y rendimiento

La model card solo reporta la precisión in-domain en validación de entrenamiento (tres semillas):

| Metrica | Resultado |
|---|---|
| Precisión in-domain (validación, media de 3 semillas) | 71,67% |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16,4 GB en BF16 para los pesos (8,19 B × 2 bytes); con cuantización a 8 bits ~8,2 GB y a 4 bits ~4,1 GB (estimaciones teóricas, no reportadas por el autor).
- GPU recomendadas: A100, H100, L40S para despliegue de producción sin cuantizar; GPUs de 24 GB (RTX 4090, A6000) para BF16 con margen ajustado.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) sin cuantizar con batch pequeño; en GPUs de 12-16 GB mediante cuantización (no confirmada en la card).
- Opciones de despliegue: transformers (según el ejemplo de carga proporcionado). vLLM, llama.cpp, Ollama o TGI no están confirmados en la model card, aunque el formato safetensors permite convertirlo a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-8B-FinQA-Alpha0.3-step150 (este modelo) | 8,19 B | no disponible | Apache 2.0 | Hugging Face (33 descargas) |
| Qwen/Qwen3-8B (base) | ~8 B | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros finetunes FinQA sobre Qwen3-8B | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible alternativas comparables específicas de otros autores; la comparación directa más fiable es con el modelo base Qwen/Qwen3-8B, cuyo rendimiento en FinQA no se ha publicado en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se ha publicado análisis de sesgo del ajuste fine-tuning.
- Riesgo de alucinación: relevante en tareas financieras numéricas; el modelo puede generar cifras plausibles pero incorrectas.
- Limitaciones de contexto: la longitud de contexto no está documentada en la model card.
- Limitaciones de idioma: los idiomas soportados no están declarados; el ajuste FinQA es en inglés previsiblemente, aunque no se confirma.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, siempre que se mantenga la licencia y los avisos de atribución; el modelo base Qwen3-8B tiene también licencia Apache 2.0, pero conviene verificar los términos upstream.
- Producción: solo 33 descargas y 0 likes, con escasa validación externa; precisión reportada por el autor sin evaluación independiente. No se ofrecen datos de latencia ni de robustez fuera de dominio.
- Advertencia de reproducibilidad: el autor publica checksums SHA256 en `checksums.json`, pero la métrica de 71,67% es sobre validación de entrenamiento (posible sobreajuste).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-FinQA-Alpha0.3-step150
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B

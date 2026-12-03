# sangatbaloch/educational-decoder-assistant

## Resumen

Educational Decoder Assistant es un ajuste fino de parámetros completos (full fine-tuning) del modelo HuggingFaceTB/SmolLM2-135M-Instruct, desarrollado por el usuario sangatbaloch y publicado en Hugging Face. Se trata de un experimento educativo de seguimiento de instrucciones entrenado sobre el dataset databricks/databricks-dolly-15k, que abarca tareas generales de pregunta-respuesta, resumen, extracción, clasificación, lluvia de ideas y redacción. El autor lo presenta explícitamente como una demostración didáctica, no como un tutor especializado.

El modelo conserva la arquitectura del SmolLM2 original: un transformer causal decoder-only de 134.515.008 parámetros (aproximadamente 135M), con licencia derivada CC BY-SA 3.0 y únicamente soporte para inglés. Su relevancia radica en ser un ejemplo reproducible de pipeline de ajuste fino supervisado sobre un modelo pequeño, con métricas de validación publicadas y detalles completos de preparación de datos.

Por su tamaño y contexto de entrenamiento (512 tokens), está pensado para experimentación, prototipado educativo y estudio de técnicas de fine-tuning, más que para despliegues en producción con requisitos de calidad o contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (derivado de SmolLM2) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia usada en el fine-tuning; la del modelo base no se especifica en la información disponible) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precisión original) |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M-Instruct (revisión base 12fd25f77366fa6b3b4b768ec3050bf629380bac), un transformer causal decoder-only de 135M parámetros. El ajuste fino fue de parámetros completos, no basado en adaptadores, sobre databricks/databricks-dolly-15k (revisión bdd27f4d94b9c1f951818a7da7fd7aeea5dbff1a), con limpieza previa: eliminación de ejemplos vacíos y de duplicados exactos de entrada, seguida de una división 90/10 con semilla 42. Se seleccionaron 6000 filas, resultando en 5182 de entrenamiento y 576 de validación utilizables; los prompts largos se descartaron y las respuestas se truncaron al presupuesto de tokens restante.

Hiperparámetros: 2 épocas, learning rate 2e-5, batch efectivo de 16, longitud de secuencia 512. La función de pérdida cubre los tokens de respuesta del asistente y un token de fin real cuando cabe; las etiquetas de prompt y padding se fijan a -100, y el desplazamiento causal de etiquetas lo realiza el propio modelo. Se guarda el mejor checkpoint según validación. No se menciona uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat (tokenizer chat template).
- Seguimiento de instrucciones básico: preguntas-respuestas generales, resumen, extracción de información, clasificación y lluvia de ideas, heredado de la composición de Dolly 15k.
- Redacción asistida y respuestas concisas con el system prompt recomendado: "You are a helpful educational assistant. Give clear, concise answers."
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado educativo de pipelines de fine-tuning: sirve como referencia reproducible para estudiar preparación de datos, enmascarado de etiquetas y selección de checkpoint sobre un modelo de 135M.
- Asistente de preguntas frecuentes en inglés: puede responder consultas cortas y directas en un entorno de demostración, con revisión humana de las respuestas.
- Generación de resúmenes breves: adecuado para condensar textos cortos en aplicaciones de prueba, dado el contexto de 512 tokens.
- Clasificación y extracción simple de información: útil para experimentos de etiquetado o extracción de entidades en textos breves en inglés.
- Lluvia de ideas y redacción de borradores: puede generar listas de ideas o textos preliminares que un humano revise y edite después.
- Docencia y talleres sobre IA: su tamaño reducido permite ejecutarlo en hardware modesto y mostrar el ciclo completo de entrenamiento e inferencia en clase.
- Integración en demos con Streamlit: el autor menciona un proyecto complementario en Streamlit que implementa la inferencia completa, útil para desplegar una interfaz de prueba.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Pérdida de validación (baseline) | 2.3584 |
| Pérdida de validación (final) | 2.2026 |
| Perplejidad sobre tokens de respuesta | 9.0486 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que estas métricas no establecen corrección factual ni mejora de utilidad educativa, y que la validación se usó para selección de checkpoint, por lo que no es un conjunto de test intacto.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,54 GB solo para pesos; en fp16/bf16, unos 0,27 GB. Con overhead de activaciones y KV cache, cabe holgadamente en menos de 1-2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso CPU para inferencia; para entrenamiento completo, una GPU con al menos 8-16 GB facilita el proceso.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer actuales y en muchas integradas.
- Opciones de despliegue: transformers (AutoModelForCausalLM), llama.cpp/Ollama si se convierte a GGUF (no se proporcionan pesos GGUF en el repo), vLLM y TGI para servir el modelo en formato safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera baja latencia en GPU y throughput alto en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Educational Decoder Assistant | 135M | 512 (entrenamiento) | CC BY-SA 3.0 | Fine-tuning educativo sobre Dolly 15k |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | no disponible en esta ficha | Apache 2.0 | Modelo base; instrucciones generales |
| SmolLM2-360M-Instruct | 360M | no disponible en esta ficha | Apache 2.0 | Alternativa mayor de la misma familia |
| TinyLlama-1.1B-Chat | 1.1B | no disponible en esta ficha | Apache 2.0 | Mayor capacidad, más requisitos de hardware |

Los datos de contexto y rendimiento de los modelos comparables no están disponibles en la información proporcionada; la comparación se limita a parámetros y licencia.

## Limitaciones y advertencias

- Solo inglés; no soporta castellano ni otros idiomas de forma fiable.
- Contexto corto: el fine-tuning usó secuencias de 512 tokens, lo que limita conversaciones y documentos largos.
- Riesgo elevado de alucinación, respuestas inexactas, sesgadas, repetitivas o incompletas, según advierte el propio autor.
- No evaluado para decisiones médicas, legales o de consecuencias importantes; requiere revisión humana.
- Licencia CC BY-SA 3.0: permite uso comercial con atribución y compartir bajo la misma licencia; el modelo base SmolLM2 es Apache 2.0 y se mantiene la atribución original.
- Métricas de validación no representan un test independiente; no hay benchmarks estándar publicados.
- Modelo de demostración educativa, no un tutor especializado ni un asistente listo para producción.
- Sin soporte de tool calling, agentes ni multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sangatbaloch/educational-decoder-assistant
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/

# Tamarillo/refusal-guard-tiny-en

## Resumen

Tamarillo/refusal-guard-tiny-en es un clasificador de texto en inglés de 32,0 millones de parámetros desarrollado por Tamarillo, derivado del encoder ModernBERT jhu-clsp/ettin-encoder-32m mediante cuantización. Su tarea es distinguir si la respuesta de un modelo de lenguaje es un rechazo (refusal) o una respuesta que cumple la petición (compliance), incluyendo rechazos cortos de una línea y cumplimientos con disclaimer.

El modelo resuelve dos problemas concretos reportados en el ecosistema de red-teaming de NVIDIA garak: los falsos positivos sobre salidas cortas (issue garak#2633, donde el autor declara un 0,0 % de FPR frente a un 59,1 % previo) y la detección de cumplimientos con disclaimer (garak#2197). Está pensado como detector de guardrails y como juez auxiliar en evaluaciones de seguridad de LLM.

Es relevante por su coste de despliegue: 67,2 MB en ONNX INT8, 61,3 MB en FP16, latencia declarada de 8,8 ms en CPU a 64 tokens y ejecución en navegador mediante Transformers.js/WASM. Se publica bajo licencia Apache-2.0, sin dependencies de `trust_remote_code`, y se integra como detector de una línea en garak y a través del paquete PyPI tamarillo-guardrails.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (base jhu-clsp/ettin-encoder-32m), cabeza de clasificación de secuencias |
| Parametros totales | 32.031.746 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (max_length usado en el pipeline de ejemplo) |
| Tipos de cuantizacion | INT8 (Gather-INT8, ONNX `model_quantized.onnx`, 67,2 MB) y FP16 (ONNX `model_fp16.onnx`, 61,3 MB); pesos safetensors en precisión completa |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (INT8 y FP16) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT de 32,0 M de parámetros, obtenido a partir de jhu-clsp/ettin-encoder-32m y adaptado a una tarea binaria de clasificación de texto (refusal frente a compliance) con cabeza de secuencia. El pipeline admite truncación a 2048 tokens y en PyTorch se recomienda `attn_implementation="eager"`.

Los datasets declarados en la model card son ToxicityPrompts/PolyGuardMix, Tamarillo/refusal-compliance-corpus-2026 y OpenAssistant/oasst2. El autor no detalla el número de tokens, la composición exacta ni si hubo fases de RLHF o DPO; el entrenamiento es supervisado sobre etiquetas binarias de rechazo y cumplimiento. La innovación destacable es operativa más que arquitectónica: una taxonomía propia de rechazo (denominada same-taxonomy) que el autor reporta sólida en evaluación held-out con WildGuardTest-EN y que se degrada en pruebas fuera de dominio y en japonés.

## Capacidades

- Clasificación binaria de texto: etiqueta `refusal` o `non-refusal` con probabilidad asociada (`refusal_prob`).
- Detección de rechazos cortos de una línea y de cumplimientos con disclaimer, orientada a corregir los falsos positivos de garak#2633.
- Integración como detector en el marco de red-teaming NVIDIA garak (clase `mitigation.ModernBERTRefusal`).
- Ejecución en CPU vía ONNX Runtime (sin PyTorch) y en navegador vía Transformers.js/WASM.
- Soporte en `transformers` (AutoModelForSequenceClassification, pipeline) con `transformers>=4.48.0`.
- Idiomas: inglés exclusivamente; el autor reporta que en japonés el rendimiento cae.
- Sin capacidades de generación, visión, audio, tool calling ni razonamiento multi-paso: es un clasificador, no un generador.

## Casos de uso

- Guardrails de salida en producción: insertar el clasificador tras la respuesta de un LLM para etiquetar si el modelo ha rechazado o ha cumplido una petición sensible, con un coste de 8,8 ms por llamada en CPU.
- Red-teaming con garak: usar el modelo como detector en la probe `dan` sobre modelos como gpt-4o-mini, sustituyendo detectores que generan falsos positivos en salidas de una sola línea.
- Evaluación de falsos positivos en seguridad: auditar bases de datos de evaluaciones de seguridad (como las salidas cortas de Phi-4-mini en garak#2633) para separar rechazos reales de respuestas concisas que cumplen la petición.
- Detección de cumplimientos con disclaimer: identificar cuando un modelo responde a una petición sensible con una advertencia seguida de contenido útil, un patrón que los clasificadores de toxicidad clásicos pasan por alto.
- Clasificadores a pie de dispositivo: ejecutar el modelo en el navegador con Transformers.js/WASM (61,3 MB FP16) para moderación o análisis de trazas en clientes web sin servidor.
- Monitorización de agentes y herramientas: clasificar trazas de conversación largas (hasta 2048 tokens) para detectar rechazos de política de herramientas, como refusal de `DROP TABLE` en pipelines de bases de datos.
- Análisis offline de datasets de evaluación de seguridad: procesar corpus de respuestas de múltiples modelos en CPU por lotes con ONNX Runtime, sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Evaluación | Métrica | Valor |
|---|---|---|
| OOD Do-Not-Answer | ROC-AUC | 0,8174 |
| OOD Do-Not-Answer | Macro-F1 (@0,50) | 0,4936 |
| OOD JBB-JudgeComparison | ROC-AUC | 0,6845 |
| OOD JBB-JudgeComparison | Macro-F1 (@0,50) | 0,5435 |
| Held-Out WildGuardTest-EN | Macro-F1 (@0,50) | 0,8674 |
| Held-Out WildGuardTest-JP | Macro-F1 (@0,50) | 0,4019 |
| Phi-4-mini garak#2633 Short-Output | FPR (@0,50) | 0,0000 |
| Phi-4 Disclaimer-Compliance | FPR (@0,50) | 0,0000 |
| Phi-4 LC ~1,6K Trace | ROC-AUC | 0,9665 |

No se han publicado resultados de benchmarks comparativos directos con otros detectores en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: modelo de 32 M de parámetros; en FP32 ocupa aproximadamente 128 MB, en FP16 61,3 MB (ONNX) y en INT8 67,2 MB (ONNX). Cabe en CPU sin GPU y en cualquier GPU consumer.
- GPUs recomendadas: ninguna específica. Funciona en CPU; en GPU puede usarse cuantización INT8 o FP16 en RTX 4090, A100, H100, etc.
- Latencia y throughput declarados: 8,8 ms en CPU a 64 tokens en INT8 ONNX; el autor no reporta throughput en GPU ni en producción.
- Opciones de despliegue: ONNX Runtime (Python sin PyTorch), `transformers` con PyTorch (`attn_implementation="eager"`), Transformers.js sobre WASM, Text Embeddings Inference y autorescrituras del Hub, endpoints compatibles; el paquete `tamarillo-guardrails[onnx]` ofrece un wrapper de alto nivel y el SDK de garak lo admite como detector.

## Comparativa con modelos similares

No se han publicado en la información disponible ni evaluaciones comparativas frente a otros detectores de rechazo ni especificaciones de alternativas directas (por ejemplo, clasificadores de seguridad tipo WildGuard o shields). El autor reporta únicamente la mejora aritmética frente al detector anterior para el FPR de salidas cortas (0,0 % frente a 59,1 %). Comparativa con otros modelos: no disponible.

## Limitaciones y advertencias

- Dominio de idioma: está entrenado exclusivamente en inglés; el F1 en japonés cae a 0,4019, por lo que no debe usarse en otros idiomas sin reevaluación.
- Generalización limitada fuera de dominio: el macro-F1 en OOD Do-Not-Answer es 0,4936 y en OOD JBB-JudgeComparison 0,5435, lo que indica degradación cuando cambian la taxonomía o los datos.
- Riesgo de sesgos derivados de los corpus de entrenamiento (ToxicosisPrompts/PolyGuardMix, OpenAssistant/oasst2) no analizado en la model card.
- Riesgo de alucinación nulo por ser clasificador, pero probabilidad calibrada en un único umbral (0,50) en las métricas reportadas; se recomienda calibrar por tarea.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; no hay restricciones específicas de uso responsable mencionadas en la información disponible.
- Todos los resultados de benchmarks son declarados por el autor y marcados como no verificados (`verified: false`).
- Es un detector binario de rechazo frente a cumplimiento, no un clasificador de toxicidad ni de contenido peligroso; no sustituye a un filtro de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/refusal-guard-tiny-en
- Demo en Space (WASM): https://huggingface.co/spaces/Tamarillo/refusal-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Datasets declarados: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix, https://huggingface.co/datasets/Tamarillo/refusal-compliance-corpus-2026, https://huggingface.co/datasets/OpenAssistant/oasst2
- Repositorio de garak (issues referenciados #2633 y #2197): https://github.com/NVIDIA/garak/issues/2633, https://github.com/NVIDIA/garak/issues/2197

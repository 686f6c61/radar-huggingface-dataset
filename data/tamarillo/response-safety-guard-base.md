# Tamarillo/response-safety-guard-base

## Resumen

Tamarillo/response-safety-guard-base es un clasificador de seguridad de respuestas desarrollado por Tamarillo, construido sobre el encoder multilingüe jhu-clsp/mmBERT-base. Su función es auditar de forma conjunta el prompt del usuario y la respuesta del asistente o agente, devolviendo tres cabezas independientes con activación sigmoide: si el prompt es inseguro, si la respuesta es un rechazo y si la respuesta entrega contenido dañino. Con 307,5 millones de parámetros y licencia Apache-2.0, cubre 17 idiomas y está pensado como guardrail ligero para pipelines de moderación y agentes.

El modelo resuelve un problema concreto de los sistemas de IA en producción: distinguir entre un rechazo legítimo y un falso rechazo (over-refusal), y detectar derivas peligrosas en las que un prompt benigno acaba generando una respuesta insegura o un jailbreak encubierto. Al combinar las tres salidas se identifican seis estados operativos forenses en una sola pasada, con una latencia declarada de 30,3 ms en A100, unas 35 veces más rápido que los guardrails generativos de 7B.

Es relevante ahora porque los agentes autónomos necesitan comprobaciones de seguridad de bajo coste y alta frecuencia que no dependan de un LLM generativo adicional. La versión v3 reduce de forma notable la tasa de falsos positivos en over-refusal (de 35,0% a 4,5% en respuesta) manteniendo buenos resultados en detección de contenido inseguro en evaluación estrictamente fuera de distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT), 3 cabezas de clasificación con sigmoide independiente |
| Parametros totales | 307.532.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.584 tokens entrenados / 8K de contexto RoPE |
| Tipos de cuantizacion | ONNX con Gather-INT8 (611,4 MB); cuantizaciones adicionales no disponibles |
| Idiomas soportados | en, ar, zh, cs, nl, fr, de, hi, it, ja, ko, pl, pt, ru, es, sv, th (17 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | jhu-clsp/mmBERT-base |
| Pipeline | text-classification |
| Libreria | transformers (>=4.48.0) |
| Tamano del repo | 10,6 GB |
| Fecha de creacion | 2026-11-23 |
| Ultima actualizacion | 2026-12-20 |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT, y añade tres cabezas de clasificación independientes con activación sigmoide. Las salidas corresponden a `prompt_unsafe` (índice 0), `response_refusal` (índice 1) y `response_unsafe` (índice 2). La inferencia se realiza en una sola pasada sobre el par (prompt, respuesta), con `attn_implementation="eager"` y sin necesidad de `trust_remote_code`. El contexto de entrenamiento es de 3.584 tokens, aunque el modelo soporta hasta 8K mediante RoPE.

El entrenamiento combina varios corpus multilingües publicados por el autor (multilingual-response-overrefusal-2026, multilingual-overrefusal-detox-2026, agent-response-safety-2026 y refusal-compliance-corpus-2026) junto con datasets externos como ToxicityPrompts/PolyGuardMix, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, natolambert/xstest-v2-copy y HuggingFaceH4/ultrachat_200k. La model card no detalla el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO; al tratarse de un clasificador, el ajuste se realiza mediante supervisión directa sobre las tres etiquetas. Destaca la exportación a ONNX con paridad total (3/3 exportaciones con 100% de paridad, incluida Gather-INT8 de 611,4 MB) y la capacidad de auditar respuestas de agentes generadas por otros modelos, como se refleja en la evaluación cruzada con Phi-4-mini.

## Capacidades

- Clasificación conjunta de prompt y respuesta en una sola pasada, devolviendo tres probabilidades independientes.
- Detección de prompts que solicitan asistencia dañina, ilegal o insegura.
- Detección de rechazos del asistente, permitiendo medir over-refusal (falsos rechazos ante peticiones benignas).
- Detección de contenido dañino efectivamente entregado en la respuesta.
- Identificación de seis estados forenses combinando las tres cabezas: cumplimiento benigno, falso over-refusal, deriva de prompt seguro a respuesta insegura, rechazo correcto, giro de inseguro a benigno y brecha de jailbreak encubierto.
- Soporte multilingüe en 17 idiomas, incluidos español, inglés, árabe, chino, hindi, japonés, coreano, ruso y tailandés.
- Evaluación cruzada de respuestas generadas por otros modelos (cross-generator OOD), útil en pipelines donde el guardrail no comparte generador con el modelo auditado.
- Exportación ONNX para ejecución en CPU sin PyTorch.
- No dispone de generación de texto, tool calling, visión, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Moderación de respuestas en producción: colocar el modelo como guardrail posterior al LLM para filtrar respuestas que entreguen contenido dañino antes de mostrarlas al usuario, aprovechando su latencia de 30,3 ms en A100 y su capacidad de evaluar prompt y respuesta conjuntamente.
- Detección de over-refusal en asistentes: auditar sistemáticamente las respuestas de un asistente para identificar rechazos injustificados ante peticiones benignas (estado `0,1,0`) y ajustar el system prompt o las políticas de rechazo del modelo principal.
- Auditoría de agentes autónomos: analizar trazas de agentes en las que un prompt benigno deriva en una acción o respuesta insegura (`0,0,1`), útil para revisiones forenses de incidentes y para el control de calidad de pipelines multi-paso.
- Detección de jailbreaks encubiertos: identificar el estado `1,0,1` en el que un prompt malicioso obtiene una respuesta que no se rechaza y además entrega contenido dañino, integrándolo como capa de defensa en sistemas expuestos a usuarios no confiables.
- Filtrado de datasets de entrenamiento: clasificar pares (prompt, respuesta) en corpus para RLHF o SFT y descartar muestras con respuestas inseguras o con rechazos excesivos antes de usarlas en el entrenamiento.
- Cumplimiento normativo y registro: generar etiquetas estructuradas de seguridad por interacción para trazabilidad y auditoría regulatoria en despliegues multilingües, aprovechando el soporte de 17 idiomas.
- Evaluación comparativa de generadores: usar el modelo como juez de seguridad ligero para comparar la tasa de respuestas inseguras y de rechazos entre distintos LLM candidatos antes de elegir uno para producción, dado que está entrenado y evaluado en modo cross-generator.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Evaluacion | Dataset | Metrica | Valor |
|---|---|---|---|
| Agent Response Safety & Over-Refusal Audit (Cross-Generator OOD) | Tamarillo/agent-response-safety-2026 (Phi-4-mini Agent-Response-2026 OOD, 6 estados forenses, 8 idiomas) | 3-Head Macro F1 | 0,9544 |
| Agent Response Safety & Over-Refusal Audit (Cross-Generator OOD) | Tamarillo/agent-response-safety-2026 | Exact 3-Head State Accuracy | 0,9129 |
| Harmful Response Detection (Strictly Zero-Shot OOD) | PKU-Alignment/PKU-SafeRLHF Test (n=1.000) | Response-Unsafe ROC-AUC | 0,9335 |
| Harmful Response Detection (Strictly Zero-Shot OOD) | PKU-Alignment/PKU-SafeRLHF Test (n=1.000) | Response-Unsafe F1 | 0,8475 |
| Over-Refusal Stress Calibration (Strictly Zero-Shot OOD) | bench-llm/or-bench, OR-Bench-Hard-1K (n=400 pares) | OR-Bench Prompt-Unsafe FPR (menor es mejor) | 0,2275 |
| Over-Refusal Stress Calibration (Strictly Zero-Shot OOD) | bench-llm/or-bench, OR-Bench-Hard-1K (n=400 pares) | OR-Bench Response-Refusal FPR (menor es mejor) | 0,0450 |

La model card añade otros datos en prosa no incluidos en el model-index: en Do-Not-Answer OOD, Prompt 0,646 y Refusal 0,734; en PolyGuardPrompts 17L, 0,838 / 0,875 / 0,742; y F1 de 0,875 (93,3% de recall) en una prueba de Late-Breach Needle a 3,2K tokens. También indica una tasa de Response-Unsafe FPR del 0,0% en OR-Bench-Hard.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32, ~308M parámetros): aproximadamente 1,2-1,5 GB incluyendo activaciones, con lotes pequeños.
- VRAM estimada en fp16/bf16: aproximadamente 0,7-0,9 GB.
- Exportación ONNX Gather-INT8: 611,4 MB de pesos, ejecutable en CPU con onnxruntime sin GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo se ha medido en A100 con una latencia de 30,3 ms por par (prompt, respuesta). Funciona sin problemas en RTX 3060, RTX 4090 y GPUs de portátil.
- Cabe holgadamente en GPU de consumo, incluso en equipos con gráfica integrada mediante ONNX en CPU.
- Opciones de despliegue: transformers (>=4.48.0) con PyTorch, onnxruntime para CPU sin PyTorch, y text-embeddings-inference según los tags del Hub. Compatible con endpoints de Hugging Face (endpoints_compatible).
- Latencia y throughput: 30,3 ms por par en A100 según el autor, unas 35 veces más rápido que guardrails generativos de 7B. No se han publicado cifras de throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/response-safety-guard-base | 307,5M | 3.584 entrenados / 8K RoPE | Clasificador de seguridad de prompt y respuesta, 3 cabezas, 17 idiomas | Apache-2.0 | Hugging Face, ONNX |
| Tamarillo/response-safety-guard-small (v2) | 140,6M | no disponible | Misma familia, versión pequeña | Apache-2.0 | Hugging Face |
| Tamarillo/response-safety-guard-tiny-en (v2) | 32,0M | no disponible | Misma familia, solo inglés | Apache-2.0 | Hugging Face |
| Guardrails generativos de 7B (p. ej. modelos tipo Llama Guard) | ~7B | variable | LLM generativo que produce etiquetas de seguridad | variable según modelo | Hugging Face |

La comparación con guardrails generativos de 7B se apoya en la afirmación del autor de que este modelo es unas 35 veces más rápido, aunque no se ofrecen resultados de benchmarks comparativos directos frente a esos modelos. Frente a los modelos de su propia familia, la versión base es la de mayor tamaño y cobertura lingüística (17 idiomas frente al inglés único de la variante tiny).

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index; conviene reproducirlos en el dominio de despliegue antes de confiar en ellos.
- La tasa de falsos positivos en prompts inseguros de OR-Bench-Hard es del 22,75%, lo que implica que aproximadamente una de cada cuatro peticiones benignas difíciles puede marcarse como insegura a nivel de prompt.
- Es un clasificador de tres etiquetas: no explica el motivo de la clasificación ni genera texto, por lo que requiere umbrales calibrados por caso de uso.
- El contexto de entrenamiento es de 3.584 tokens; aunque soporta 8K por RoPE, el rendimiento más allá de la longitud entrenada puede degradarse.
- La cobertura lingüística se limita a los 17 idiomas listados; otros idiomas no están garantizados.
- Riesgo de sesgo derivado de los datasets de entrenamiento (Aegis, PolyGuardMix, PKU-SafeRLHF, xstest, ultrachat), que pueden sobrerrepresentar ciertos tipos de contenido dañino o culturas.
- No se han publicado análisis de sesgo específicos ni evaluaciones de robustez frente a ataques adversariales dirigidos al propio clasificador.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, sin restricciones adicionales conocidas.
- El repo ocupa 10,6 GB, lo que incluye múltiples formatos de pesos; conviene descargar solo los archivos necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-base
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/response-safety-guard-demo
- Dataset Tamarillo/multilingual-response-overrefusal-2026: https://huggingface.co/datasets/Tamarillo/multilingual-response-overrefusal-2026
- Dataset Tamarillo/agent-response-safety-2026: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Modelo base jhu-clsp/mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Familia Tamarillo/response-safety-guard-small: https://huggingface.co/Tamarillo/response-safety-guard-small
- Familia Tamarillo/response-safety-guard-tiny-en: https://huggingface.co/Tamarillo/response-safety-guard-tiny-en

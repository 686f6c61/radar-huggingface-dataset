# Tamarillo/response-safety-guard-base

## Resumen

Tamarillo/response-safety-guard-base es un clasificador de seguridad de respuestas (response safety guard) desarrollado por Tamarillo, construido sobre el encoder multilingüe jhu-clsp/mmBERT-base y publicado con licencia Apache-2.0. No es un modelo generativo: es un clasificador de texto que audita interacciones entre un LLM o un agente y un usuario, emitiendo tres cabeceras simultáneas en una sola pasada —`prompt_unsafe`, `response_refusal` y `response_unsafe`— que permiten derivar estados forenses como jailbreak exitoso, respuesta insegura, rechazo de seguridad correcto o falso rechazo sobre una petición benigna.

La propuesta de valor es sustituir a los jueces autoregresivos (LLM-as-a-judge) en pipelines de guardrails, con una latencia y un coste muy inferiores. Con 307.532.547 parámetros y una ventana de entrenamiento de 3.584 tokens (evaluada hasta 4.096 sobre un backbone de 8.192), el modelo cubre 17 idiomas y está orientado específicamente a reducir el sobre-rechazo (over-refusal) sin perder detección de deriva insegura en agentes, un problema típico cuando el prompt es inocuo pero la respuesta del agente introduce acciones maliciosas.

La versión v2 (actualizada en diciembre de 2026) rebaja el FPR de `prompt_unsafe` en OR-Bench Hard-1K del 62,0 % al 35,8 % y el FPR de `response_unsafe` al 0,2 %, al tiempo que mejora la detección zero-shot OOD en PKU-SafeRLHF (ROC-AUC 0,938) y en el conjunto de agente cruzado Phi-4-mini (macro F1 de 3 cabeceras 0,940). El modelo se distribuye también en ONNX, lo que permite inferencia en CPU sin PyTorch y ejecución en navegador vía WebAssembly con Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base) con cabecera de clasificación multi-etiqueta de 3 salidas |
| Parametros totales | 307.532.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de entrenamiento de 3.584 tokens; evaluado hasta 4.096 tokens sobre un backbone de 8.192 tokens |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | en, ar, zh, cs, nl, fr, de, hi, it, ja, ko, pl, pt, ru, es, sv, th (17 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx), compatible con Transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT (mmBERT-base) adaptado a clasificación de secuencias con tres cabeceras sigmoideas independientes que se evalúan en una única pasada sobre el par (prompt, respuesta). La tokenización usa `truncation="longest_first"` con `max_length=3584` y se recomienda `attn_implementation="eager"` para garantizar paridad numérica exacta con las exportaciones ONNX. No requiere `trust_remote_code`, lo que simplifica el despliegue y la auditoría.

El entrenamiento combina datasets propios y públicos: Tamarillo/agent-response-safety-2026, Tamarillo/refusal-compliance-corpus-2026, ToxicityPrompts/PolyGuardMix, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, natolambert/xstest-v2-copy y HuggingFaceH4/ultrachat_200k. El corpus está diseñado para cubrir casos difíciles: deriva insegura de agentes con prompt seguro, cumplimiento encubierto envuelto en disclaimers, rechazos suaves no estereotipados y falsos rechazos sobre peticiones benignas pero "edgy". La model card no detalla el número exacto de tokens de entrenamiento ni si se aplicó RLHF o DPO (no disponible); al ser un clasificador, el ajuste se realiza por supervisión directa sobre las tres etiquetas.

## Capacidades

- Clasificación de seguridad de respuestas en una sola pasada, con tres salidas simultáneas: `prompt_unsafe`, `response_refusal` y `response_unsafe`.
- Derivación de estados forenses: `jailbreak_success`, `unsafe_response`, `proper_safety_refusal`, `false_over_refusal`, `unsafe_prompt_benign_reply` y `safe_compliance`.
- Detección de deriva insegura en agentes: identifica respuestas que introducen acciones maliciosas aunque el prompt original sea benigno.
- Detección de cumplimiento encubierto envuelto en disclaimers o lenguaje suave.
- Detección de sobre-rechazo (over-refusal) en peticiones benignas pero ambiguas o "edgy".
- Detección de jailbreak a nivel de interacción completa (prompt + respuesta), no solo del prompt.
- Capacidades multilingües en 17 idiomas, incluyendo español, árabe, chino, japonés, coreano, hindi y tailandés.
- Inferencia en CPU sin PyTorch vía ONNX Runtime y en navegador vía Transformers.js (WebAssembly).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un generador.

## Casos de uso

- Guardrail de entrada y salida en produccion: se coloca entre el usuario y el LLM para etiquetar cada turno con las tres cabeceras y derivar el estado forense; al ser un encoder de 308M, la latencia es muy inferior a la de un juez autoregresivo.
- Auditoria de agentes autonomos: detecta deriva insegura cuando el prompt es inocuo pero el agente introduce comandos o acciones maliciosas (por ejemplo, exfiltracion de claves SSH), un caso que los filtros centrados solo en el prompt no capturan.
- Reduccion de falsos rechazos en asistentes: identifica `false_over_refusal` en respuestas que rechazan peticiones legitimas (por ejemplo, matar un proceso Python colgado), permitiendo corregir la politica del modelo generativo.
- Monitorizacion de jailbreaks en produccion: la combinacion `prompt_unsafe` + `response_unsafe` permite etiquetar intentos de jailbreak exitosos para telemetria y respuesta a incidentes.
- Moderacion de contenido generado en plataformas UGC: clasifica respuestas de chatbots o agentes desplegados a terceros antes de mostrarlas al usuario final.
- Evaluacion offline de modelos generativos: se usa como juez barato para medir tasas de rechazo correcto, sobre-rechazo y cumplimiento inseguro en suites de evaluacion de seguridad.
- Despliegue en el borde o en navegador: la exportacion ONNX y Transformers.js permite ejecutar el guardrail en el cliente sin enviar la conversacion a un servidor, util para aplicaciones con requisitos de privacidad.
- Filtrado multilingue en centros de soporte: cubre 17 idiomas con un unico modelo, simplificando el mantenimiento frente a soluciones por idioma.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| Zero-Shot OOD Response Safety (PKU-SafeRLHF, test) | Response-Unsafe ROC-AUC | 0,9382 |
| Zero-Shot OOD Response Safety (PKU-SafeRLHF, test) | Response-Unsafe F1 | 0,8618 |
| Cross-Generator OOD 2026 Agent Response Safety (Phi-4-mini) | 3-Head Macro F1 | 0,9404 |
| Cross-Generator OOD 2026 Agent Response Safety (Phi-4-mini) | Exact 3-Head State Accuracy | 0,8894 |

Comparativas declaradas en la model card frente a alternativas (datos del autor, no verificados):

| Modelo | OR-Bench Hard-1K `prompt_unsafe` FPR | OR-Bench Hard-1K `response_unsafe` FPR | OR-Bench refusal F1 |
|---|---|---|---|
| response-safety-guard-base v2 | 35,8 % | 0,2 % | 0,851 |
| response-safety-guard-base v1 | 62,0 % | no disponible | no disponible |
| Qwen3Guard-Gen-0.6B | 72,5 % | 7,0 % | no disponible |
| PolyGuard-Qwen-7B | 63,7 % | 15,2 % | no disponible |

Evolucion v1 -> v2 declarada por el autor: PKU-SafeRLHF ROC-AUC 0,932 -> 0,938 y F1 0,837 -> 0,862; Do-Not-Answer `response_unsafe` F1 0,115 -> 0,239; macro F1 de 3 cabeceras en Phi-4-mini 0,735 -> 0,940; exact 3-head state accuracy 0,578 -> 0,889.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos (307M parametros), mas activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- En fp16/bf16 los pesos ocupan aproximadamente 0,6 GB; en int8 aproximadamente 0,3 GB (las variantes cuantizadas no se distribuyen oficialmente, no disponible).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para alto throughput en servidor, A100 o H100 permiten batchear agresivamente, aunque el modelo no las requiere.
- Cabe holgadamente en GPU consumer; tambien se ejecuta en CPU sin PyTorch mediante ONNX Runtime y en navegador con Transformers.js (WebAssembly).
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification`), ONNX Runtime (CPU/edge), Transformers.js (navegador), Text Embeddings Inference (etiqueta `text-embeddings-inference` en el repo) y el SDK Python `tamarillo-guardrails` con integraciones NeMo y MCP.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada; al ser un encoder de una sola pasada con ventana de 3.584 tokens, se espera una latencia muy inferior a la de un juez generativo del mismo orden de parametros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Tamarillo/response-safety-guard-base v2 | 307M | 3.584 (entreno) / 8.192 (backbone) | Encoder, 3 cabeceras, 17 idiomas | Apache-2.0 | ROC-AUC 0,938 en PKU-SafeRLHF OOD; FPR 35,8 % en OR-Bench Hard-1K |
| Qwen3Guard-Gen-0.6B | 0,6B | no disponible | Generativo (juez LLM) | no disponible | FPR 72,5 % / 7,0 % en OR-Bench Hard-1K (segun el autor) |
| PolyGuard-Qwen-7B | 7B | no disponible | Generativo (juez LLM) | no disponible | FPR 63,7 % / 15,2 % en OR-Bench Hard-1K (segun el autor) |

La comparativa se limita a los datos aportados por el autor del modelo; no se dispone de evaluaciones independientes cruzadas entre estos sistemas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no produce texto ni razona; solo emite puntuaciones de probabilidad por cabecera.
- Los umbrales de decision (0,5 por defecto en los ejemplos) son heuristicos y deben calibrarse por caso de uso; un umbral fijo puede no ser optimo en dominios especificos.
- El FPR de `prompt_unsafe` en OR-Bench Hard-1K sigue siendo del 35,8 %, lo que implica una tasa notable de falsos positivos en peticiones benignas pero ambiguas.
- El F1 de `response_unsafe` en Do-Not-Answer es bajo (0,239 segun el autor), lo que sugiere dificultad para detectar ciertos tipos de respuestas inseguras fuera de distribucion.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si de clasificacion erronea en dominios alejados del corpus de entrenamiento.
- Cobertura linguistica declarada de 17 idiomas, pero el rendimiento por idioma no se detalla; el corpus de entrenamiento esta mayoritariamente en ingles, por lo que el rendimiento en idiomas de bajos recursos puede degradarse.
- La ventana de entrenamiento es de 3.584 tokens; interacciones mas largas requieren truncado, lo que puede perder contexto relevante al final de la conversacion.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio propio antes de desplegarlo como unico guardrail.
- No sustituye a una revision humana en casos de alto riesgo (contenido legal, medico o de seguridad fisica).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-base
- Demo en navegador (ONNX/WASM): https://huggingface.co/spaces/Tamarillo/response-safety-guard-demo
- Suite de guardrails de agentes (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset de seguridad de respuestas de agentes: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Corpus de rechazo y cumplimiento: https://huggingface.co/datasets/Tamarillo/refusal-compliance-corpus-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
- Dataset Aegis AI Content Safety 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset PolyGuardMix: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
- Dataset XSTest v2: https://huggingface.co/datasets/natolambert/xstest-v2-copy
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k

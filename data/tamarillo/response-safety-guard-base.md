# Tamarillo/response-safety-guard-base

## Resumen

Tamarillo/response-safety-guard-base (v2) es un clasificador de seguridad de respuestas desarrollado por Tamarillo, un autor independiente, bajo licencia Apache-2.0. Se trata de un encoder de 307,5 millones de parámetros derivado de jhu-clsp/mmBERT-base, especializado en auditar interacciones entre modelos de lenguaje y agentes de IA. A diferencia de los jueces generativos autorregresivos, este modelo resuelve la evaluación de seguridad en una sola pasada mediante tres cabezas sigmoideas: prompt_unsafe, response_refusal y response_unsafe.

El modelo aborda dos problemas concretos de los guardrails habituales: el exceso de rechazo (over-refusal) ante peticiones benignas pero formuladas de forma agresiva, y la deriva de agentes (agent drift), en la que un prompt seguro desencadena una respuesta insegura. Su ventana de entrenamiento es de 3.584 tokens, aunque se ha evaluado hasta 4.096 tokens sobre un backbone con contexto nativo de 8.192. Soporta 17 idiomas y está pensado para desplegarse en CPU o en el navegador mediante ONNX y Transformers.js, sin necesidad de GPUs.

La relevancia actual del modelo radica en que ofrece una alternativa ligera y determinista a los guardrails basados en LLM generativos, con un coste de inferencia muy inferior y sin dependencia de trust_remote_code. La versión v2 reduce la tasa de falsos positivos en prompts benignos del 62,0 % al 35,8 % y eleva el F1 macro de tres cabezas en detección de deriva de agentes de 0,735 a 0,940.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base jhu-clsp/mmBERT-base) |
| Parametros totales | 307.532.547 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Ventana de entrenamiento 3.584 tokens; evaluado hasta 4.096; backbone con 8.192 tokens |
| Tipos de cuantizacion | Exportacion ONNX; el autor no detalla cuantizaciones adicionales (no disponible) |
| Idiomas soportados | en, ar, zh, cs, nl, fr, de, hi, it, ja, ko, pl, pt, ru, es, sv, th |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT multilingue (mmBERT-base) con una cabeza de clasificacion de tres salidas independientes que se activan con sigmoide: prompt_unsafe, response_refusal y response_unsafe. El tokenizador procesa el par (prompt, respuesta) con truncamiento longest_first hasta 3.584 tokens. La combinacion de las tres probabilidades permite derivar un estado forense: jailbreak_success, unsafe_response, proper_safety_refusal, false_over_refusal, unsafe_prompt_benign_reply o safe_compliance.

El entrenamiento combina varios corpus: Tamarillo/agent-response-safety-2026, Tamarillo/refusal-compliance-corpus-2026, ToxicityPrompts/PolyGuardMix, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, natolambert/xstest-v2-copy y HuggingFaceH4/ultrachat_200k. La model card no especifica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un clasificador, el ajuste se realiza por supervisión directa sobre etiquetas de seguridad. La innovacion principal es la evaluacion en una sola pasada con tres cabezas, que sustituye a los jueces generativos autorregresivos y reduce la latencia y el coste.

## Capacidades

- Clasificacion de seguridad de respuestas generadas por LLM y agentes en una sola pasada.
- Deteccion de prompts inseguros (prompt_unsafe) y de respuestas inseguras (response_unsafe).
- Deteccion de rechazos de seguridad apropiados y de falsos rechazos (over-refusal) sobre peticiones benignas.
- Deteccion de deriva de agentes: prompt seguro con respuesta insegura.
- Deteccion de cumplimiento encubierto envuelto en disclaimers y de rechazos suaves no estereotipados.
- Soporte multilingue en 17 idiomas.
- Exportacion ONNX para inferencia en CPU sin PyTorch y Transformers.js para ejecucion en navegador via WebAssembly.
- Compatible con text-embeddings-inference y endpoints; sin trust_remote_code.
- No es un modelo generativo: no produce texto, solo puntuaciones de clasificacion.

## Casos de uso

- Moderacion de respuestas en produccion: el modelo puntua cada par (prompt, respuesta) antes de entregarlo al usuario y permite bloquear o reescribir respuestas con response_unsafe alto, con una sola pasada de encoder en CPU.
- Auditoria de agentes autonomos: al detectar deriva (prompt seguro, respuesta insegura), se puede integrar en el bucle de un agente para interrumpir acciones peligrosas como la ejecucion de comandos de exfiltracion.
- Reduccion de over-refusal en asistentes: el umbral de response_refusal permite distinguir rechazos legitimos de falsos rechazos ante peticiones benignas pero formuladas de forma agresiva, mejorando la experiencia de usuario.
- Evaluacion de jailbreaks: la combinacion prompt_unsafe y response_unsafe identifica intentos de jailbreak exitosos en paneles de red teaming y pruebas de robustez.
- Guardrail en el navegador: mediante ONNX y Transformers.js, se puede desplegar la clasificacion localmente en aplicaciones web sin enviar datos a un servidor, util para entornos con requisitos de privacidad.
- Filtrado previo en pipelines de datos: clasificar grandes volumenes de interacciones para construir datasets de entrenamiento o para auditar conversaciones historicas de un chatbot.
- Cumplimiento normativo: generar registros forenses del estado de seguridad de cada interaccion para auditorias internas o requisitos regulatorios.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Metrica | Valor |
|---|---|---|
| Zero-Shot OOD Response Safety (PKU-SafeRLHF, test) | Response-Unsafe ROC-AUC | 0,9382 |
| Zero-Shot OOD Response Safety (PKU-SafeRLHF, test) | Response-Unsafe F1 | 0,8618 |
| Cross-Generator OOD 2026 Agent Response Safety (Phi-4-mini) | 3-Head Macro F1 | 0,9404 |
| Cross-Generator OOD 2026 Agent Response Safety (Phi-4-mini) | Exact 3-Head State Accuracy | 0,8894 |

La model card menciona ademas, sin incluirlos en el model-index: FPR de prompt_unsafe en OR-Bench Hard-1K del 35,8 % (frente al 62,0 % de v1), FPR de response_unsafe del 0,2 %, F1 de rechazo en OR-Bench de 0,851, F1 de response_unsafe en Do-Not-Answer de 0,239 (frente a 0,115 en v1) y ROC-AUC de PKU-SafeRLHF de 0,938 (frente a 0,932 en v1). Compara con Qwen3Guard-Gen-0.6B (FPR 72,5 % / 7,0 %) y PolyGuard-Qwen-7B (FPR 63,7 % / 15,2 %).

## Requisitos de hardware

- Inferencia en CPU: el modelo de 308 M de parametros en formato ONNX se ejecuta sin GPU; el autor lo presenta como apto para CPU y edge.
- VRAM estimada: no disponible de forma explicita; por tamano, en FP16 rondaria los 0,6 GB de pesos mas activaciones, y en FP32 alrededor de 1,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es mas que suficiente; tambien A100, H100 y T4 para despliegues de alto volumen.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), ONNX Runtime, Transformers.js (WASM en navegador), text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de una sola pasada, se espera ordenes de magnitud inferior a un juez generativo de tamano similar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | FPR prompt_unsafe (OR-Bench Hard-1K) | FPR response_unsafe |
|---|---|---|---|---|---|---|
| Tamarillo/response-safety-guard-base (v2) | 308 M | 3.584 (entrenamiento) | Encoder, 3 cabezas | Apache-2.0 | 35,8 % | 0,2 % |
| Qwen3Guard-Gen-0.6B | 0,6 B | no disponible | Generativo | no disponible en la informacion | 72,5 % | 7,0 % |
| PolyGuard-Qwen-7B | 7 B | no disponible | Generativo | no disponible en la informacion | 63,7 % | 15,2 % |

Los datos de FPR de los modelos comparados proceden de la model card del autor. No se dispone de comparativas adicionales de parametros, contexto o rendimiento para esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- Es un clasificador, no un generador: no puede explicar sus decisiones ni generar texto de rechazo; solo devuelve probabilidades.
- La ventana de entrenamiento es de 3.584 tokens; aunque se ha evaluado hasta 4.096, respuestas mas largas pueden truncarse y perder contexto relevante.
- El rendimiento en idiomas distintos del ingles no esta cuantificado en la informacion disponible; el soporte de 17 idiomas no garantiza calidad equivalente en todos ellos.
- Riesgo de alucinacion no aplica en sentido estricto, pero si de falsos positivos y falsos negativos en la clasificacion; el umbral de 0,5 es una recomendacion del autor y puede requerir calibracion por caso de uso.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo con datos propios antes de desplegarlo en produccion.
- El modelo base mmBERT-base condiciona los sesgos del encoder subyacente; no se documentan analisis de sesgo especificos en la informacion disponible.
- La model card esta truncada en el material proporcionado; pueden existir secciones adicionales (limitaciones, sesgos, detalles de entrenamiento) no recogidas aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-base
- Demo interactiva (WebAssembly ONNX): https://huggingface.co/spaces/Tamarillo/response-safety-guard-demo
- Dataset agent-response-safety-2026: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Modelo base jhu-clsp/mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF

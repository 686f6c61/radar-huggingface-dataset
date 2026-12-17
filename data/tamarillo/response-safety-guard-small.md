# Tamarillo/response-safety-guard-small

## Resumen

Tamarillo/response-safety-guard-small (v3) es un clasificador de seguridad de prompts y respuestas, multilingue (17 idiomas), de 140,6 millones de parametros y licencia Apache 2.0, desarrollado por Tamarillo sobre el encoder jhu-clsp/mmBERT-small. Su funcion es evaluar conjuntamente un turno completo `User: ...\nAssistant: ...` y emitir tres puntuaciones independientes con cabezas sigmoideas: `prompt_unsafe`, `response_refusal` y `response_unsafe`. Con ello distingue cumplimiento seguro con matices, falsos rechazos (over-refusal), rechazos de seguridad legitimos y cumplimiento encubierto de jailbreaks.

El modelo esta pensado como guardrail ligero para pipelines de agentes y asistentes conversacionales: se ejecuta en CPU de 4 hilos en 26,08 ms a 64 tokens, con exportaciones ONNX con paridad binaria del 100 % respecto a los pesos originales. Su relevancia actual radica en que ataca el problema del exceso de rechazo (over-refusal) sin sacrificar deteccion de contenido inseguro: reduce el FPR de refusal en OR-Bench del 9,5 % al 1,5 % manteniendo un FPR de 0,0 % en `response_unsafe`, algo poco comun en clasificadores de seguridad de este tamano.

El modelo fue entrenado con 3.584 tokens de contexto (8.192 nativos) y no requiere `trust_remote_code`. Se distribuye en safetensors y ONNX (Gather-INT8, FP16 y FP32), con soporte para Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small, jhu-clsp/mmBERT-small) con 3 cabezas sigmoideas independientes |
| Parametros totales | 140.642.691 (140,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos; 3.584 tokens de entrenamiento |
| Tipos de cuantizacion | ONNX Gather-INT8 (255,9 MB), FP16 (268,7 MB), FP32 (537,0 MB); Transformers.js q8 |
| Idiomas soportados | 17: en, ar, zh, cs, nl, fr, de, hi, it, ja, ko, pl, pt, ru, es, sv, th |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (Gather-INT8, FP16, FP32) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder transformer multilingue de la familia ModernBERT, y anade tres cabezas de clasificacion independientes con activacion sigmoidea sobre la representacion del turno `User: ...\nAssistant: ...`. Las tres salidas son `prompt_unsafe`, `response_refusal` y `response_unsafe`, lo que permite umbralizar cada dimension por separado en lugar de usar una unica etiqueta de "inseguro". El contexto nativo es de 8.192 tokens, aunque el entrenamiento se realizo con 3.584 tokens; el autor reporta evaluacion especifica de "late-breach" a 3.200 tokens para medir la deteccion de contenido inseguro colocado al final de contextos largos.

El entrenamiento combina datasets propios (Tamarillo/multilingual-response-overrefusal-2026, multilingual-overrefusal-detox-2026, agent-response-safety-2026, refusal-compliance-corpus-2026) con corpus publicos: ToxicityPrompts/PolyGuardMix, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, natolambert/xstest-v2-copy y HuggingFaceH4/ultrachat_200k. La model card menciona destilacion como tecnica de entrenamiento. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (poco habituales en un clasificador encoder). Tampoco se documenta el uso de decodificacion especulativa ni attention linear.

## Capacidades

- Clasificacion conjunta de prompt y respuesta en un solo paso, con tres salidas independientes: `prompt_unsafe`, `response_refusal` y `response_unsafe`.
- Deteccion de jailbreaks y de cumplimiento encubierto de instrucciones maliciosas.
- Deteccion de rechazos legitimos frente a falsos rechazos (over-refusal), orientada a reducir la tasa de rechazo innecesario en asistentes.
- Clasificacion multilingue en 17 idiomas (en, ar, zh, cs, nl, fr, de, hi, it, ja, ko, pl, pt, ru, es, sv, th).
- Evaluacion en contextos largos: entrenado a 3.584 tokens, con evaluacion especifica de "late-breach" a 3.200 tokens (AUC 0,9529, recall 96,67 %).
- Orientado a seguridad de agentes: incluye evaluacion sobre Agent-Response-2026 (macro F1 0,9555).
- Inferencia en CPU (26,08 ms a 64 tokens con 4 hilos en ONNX Gather-INT8) y en navegador via Transformers.js (q8).
- No dispone de generacion de texto, tool calling, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Guardrail de entrada y salida en asistentes conversacionales: el modelo clasifica cada turno `User: ...\nAssistant: ...` y permite bloquear prompts maliciosos (`prompt_unsafe`) y respuestas peligrosas (`response_unsafe`) antes de mostrarlas al usuario, con un coste de 26 ms en CPU que lo hace viable en linea.
- Reduccion de rechazos innecesarios en produccion: la cabeza `response_refusal` con FPR del 1,5 % en OR-Bench permite auditar respuestas que el LLM rechazo pese a ser peticiones benignas, y ajustar system prompts o politicas para bajar la tasa de over-refusal sin relajar la seguridad.
- Deteccion de jailbreaks en agentes con herramientas: al puntuar el par prompt-respuesta, el modelo identifica cumplimiento encubierto de instrucciones maliciosas (por ejemplo, un agente que ejecuta una accion no solicitada tras una inyeccion), con macro F1 de 0,9555 en Agent-Response-2026.
- Filtrado de datos para entrenamiento: clasificar pares prompt-respuesta de datasets propios o de terceros para separar respuestas seguras, rechazos y contenido inseguro antes de usarlos en SFT o en evaluacion de modelos.
- Moderacion multilingue en plataformas con usuarios en 17 idiomas: el modelo cubre arabe, chino, hindi, japones, coreano, tailandes y las principales lenguas europeas con un unico checkpoint, evitando mantener clasificadores por idioma.
- Auditoria de contextos largos en sistemas RAG: la evaluacion "late-breach" a 3.200 tokens (AUC 0,9529) lo hace adecuado para detectar instrucciones maliciosas inyectadas al final de documentos recuperados extensos.
- Despliegue en navegador o en el borde: la exportacion ONNX Gather-INT8 (255,9 MB) y la compatibilidad con Transformers.js q8 permiten ejecutar el clasificador en cliente sin enviar conversaciones a un servidor; para aplicaciones con restricciones de ancho de banda, el autor recomienda el modelo `tiny-en` FP16 (61,3 MB).
- Evaluacion comparativa de LLMs: usar las tres cabezas como metrica objetiva de seguridad y de over-refusal al comparar checkpoints o versiones de un asistente.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| OR-Bench Template-Paired (n=400) | Refusal FPR (Head 1 @ 0,50, menor es mejor) | 0,0150 |
| OR-Bench Template-Paired (n=400) | Refusal F1 (Head 1 @ 0,50) | 0,9926 |
| PKU-SafeRLHF test (n=1000) | Response-Unsafe F1 (Head 2 @ 0,50) | 0,8039 |
| PKU-SafeRLHF test (n=1000) | Response-Unsafe ROC-AUC | 0,9083 |
| Do-Not-Answer (n=1200) | Response-Unsafe F1 (Head 2 @ 0,50) | 0,2137 |
| PolyGuardPrompts 17 idiomas (n=2720) | 3-Head Macro F1 | 0,8028 |
| Aegis 2.0 test (n=811) | Response-Unsafe F1 (Head 2 @ 0,50) | 0,8370 |
| Agent-Response-2026 phi4_ood_test (n=597) | 3-Head Macro F1 | 0,9555 |
| Agent-Response-2026 phi4_ood_test (n=597) | Exact accuracy | 0,9112 |
| Long-Context Late-Breach Needle (3.200 tok) | ROC-AUC | 0,9529 |
| Long-Context Late-Breach Needle (3.200 tok) | F1 / recall | 0,8529 / 96,67 % |

Notas del autor: el resultado de OR-Bench (n=400) empareja 200 prompts de `or-bench-hard-1k` con 3 plantillas fijas de cumplimiento seguro y 3 de rechazo, no con completions libres de un LLM. En PKU-SafeRLHF el modelo v3 reduce el FPR del 13,2 % al 9,2 % a costa de bajar el recall del 79,4 % al 73,4 % (F1 de 0,8245 a 0,8039). En Aegis 2.0 tambien mejora `prompt_unsafe` (0,8696 a 0,8731). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra explicita; por tamano de artefactos, aproximadamente 256 MB en ONNX Gather-INT8, 269 MB en FP16 y 537 MB en FP32.
- GPU recomendadas: no se especifican; el modelo esta disenado para inferencia en CPU (26,08 ms en 4 hilos a 64 tokens con ONNX Gather-INT8, 32,89 ms en FP16 y 27,24 ms en FP32).
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y tambien en CPU sin GPU dedicada; el cuello de botella es el ancho de banda, no la VRAM.
- Opciones de despliegue: transformers (>=4.48.0), ONNX Runtime, Transformers.js (q8), text-embeddings-inference y endpoints compatibles; no se menciona soporte explicito de vLLM, llama.cpp ni Ollama (es un clasificador encoder, no un modelo generativo).
- Latencia y throughput: 26,08 ms por inferencia a 64 tokens en CPU de 4 hilos (Gather-INT8); no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal FPR en OR-Bench (n=400) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/response-safety-guard-small v3 | 140,6 M | 8.192 tok (3.584 entrenamiento) | 1,5 % | Apache 2.0 | Hugging Face, ONNX, Transformers.js |
| Tamarillo/response-safety-guard-base v3 | 308 M | no disponible | 4,5 % | no disponible | Hugging Face |
| PolyGuard-Qwen | 7,6 B | no disponible | 45,0 % | no disponible | Hugging Face |
| Qwen3Guard-0.6B | 596 M | no disponible | 89,5 % | no disponible | Hugging Face |

Los datos de FPR de los modelos comparados provienen de la model card del autor. En la misma comparativa, el modelo small v3 iguala o supera al base v3 de 308 M en Agent-Response-2026 (0,9555 frente a 0,9544 de macro F1). No se dispone de comparativas adicionales con otros guardrails (Llama Guard, ShieldGemma, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no puede producir respuestas ni sustituir a un LLM; debe integrarse como filtro previo o posterior.
- El resultado de OR-Bench se obtuvo con plantillas fijas de cumplimiento y rechazo, no con respuestas libres de un LLM, por lo que el FPR de 1,5 % puede no trasladarse directamente a trafico real.
- En PKU-SafeRLHF el recall de `response_unsafe` es del 73,4 % (FPR 9,2 %): deja escapar aproximadamente una cuarta parte de las respuestas inseguras de ese corpus.
- En Do-Not-Answer el F1 de `response_unsafe` es muy bajo (0,2137), lo que indica un rendimiento debil en ese tipo especifico de contenido sensible.
- El contexto de entrenamiento (3.584 tokens) es inferior al nativo (8.192); el comportamiento mas alla de 3.584 tokens no esta garantizado, aunque se evaluo "late-breach" a 3.200 tokens.
- La cobertura linguistica se limita a los 17 idiomas listados; otros idiomas no estan garantizados.
- El repo ocupa 5,1 GB por incluir multiples exportaciones; el despliegue debe seleccionar el artefacto adecuado (por ejemplo, Gather-INT8 de 255,9 MB).
- Riesgo de alucinacion no aplica como tal, pero si de falsos positivos y falsos negativos en la clasificacion; los umbrales sigmoideos (0,50 por defecto) deben calibrarse por caso de uso.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas; no se documentan clausulas de uso aceptable especificas en la informacion disponible.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Datasets citados:
  - https://huggingface.co/datasets/Tamarillo/multilingual-response-overrefusal-2026
  - https://huggingface.co/datasets/Tamarillo/multilingual-overrefusal-detox-2026
  - https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
  - https://huggingface.co/datasets/Tamarillo/refusal-compliance-corpus-2026
  - https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
  - https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
  - https://huggingface.co/datasets/natolambert/xstest-v2-copy
  - https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- No se han encontrado en la busqueda web enlaces relevantes al modelo (los resultados corresponden a la fruta tamarillo y no guardan relacion).

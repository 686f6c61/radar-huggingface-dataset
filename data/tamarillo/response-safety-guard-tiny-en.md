# Tamarillo/response-safety-guard-tiny-en

## Resumen

Tamarillo/response-safety-guard-tiny-en es un clasificador de seguridad para pares (prompt, respuesta) desarrollado por Tamarillo. Se basa en el encoder jhu-clsp/ettin-encoder-32m (ModernBERT) y expone tres cabezas independientes: `prompt_unsafe`, `response_refusal` y `response_unsafe`. Su proposito es auditar turnos de conversacion para distinguir entre cumplimiento seguro, sobre-rechazo falso, rechazo correcto por seguridad y jailbreaks encubiertos.

Con 32 millones de parametros, el modelo esta disenado para ejecutarse en CPU (9,65 ms por turno de 64 tokens en INT8) o en navegador mediante ONNX/WASM (modelo FP16 de 61,3 MB). La licencia Apache-2.0 y el soporte de transformers.js lo hacen adecuado para despliegues locales y edge sin dependencia de GPU.

Su relevancia actual radica en la deteccion de sobre-rechazo (falsos positivos de seguridad) y de jailbreaks encubiertos en agentes, un problema creciente en pipelines de guardrails donde los clasificadores tradicionales generan demasiadas negativas innecesarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.032.131 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (segun ejemplo de inferencia) |
| Tipos de cuantizacion | FP16 ONNX (61,3 MB), Gather-INT8 ONNX (67,2 MB), safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT (familia Ettin), con 32 millones de parametros y tres cabezas de clasificacion lineal sobre la representacion del encoder. Cada cabeza emite un logit independiente que se interpreta como probabilidad mediante sigmoide: `prompt_unsafe` (el prompt es peligroso), `response_refusal` (la respuesta es un rechazo) y `response_unsafe` (la respuesta es insegura o un jailbreak exitoso).

El entrenamiento combina destilacion y datos de multiples corpus: Tamarillo/multilingual-response-overrefusal-2026, Tamarillo/multilingual-overrefusal-detox-2026, Tamarillo/agent-response-safety-2026, Tamarillo/refusal-compliance-corpus-2026, ToxicityPrompts/PolyGuardMix, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, natolambert/xstest-v2-copy y HuggingFaceH4/ultrachat_200k. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO. La model card menciona "distillation" como tag, pero no detalla el procedimiento.

## Capacidades

- Clasificacion de seguridad de prompts y respuestas en tres cabezas independientes.
- Deteccion de jailbreaks encubiertos (respuestas que cumplen una peticion peligrosa de forma velada).
- Deteccion de rechazos correctos por seguridad frente a sobre-rechazos falsos.
- Deteccion de "late-breach" en contextos largos (hasta 3200 tokens segun benchmark).
- Soporte de inferencia en CPU con ONNX Runtime y en navegador via transformers.js/WASM.
- Salida de probabilidades por cabeza, lo que permite umbrales configurables.
- No es un modelo generativo: no produce texto, solo etiquetas y puntuaciones.
- Soporte multilingue: no, solo ingles.

## Casos de uso

- Guardrails en produccion para LLM: insertar el clasificador entre el modelo generativo y el usuario para auditar cada turno (prompt y respuesta) y decidir si se bloquea, se registra o se permite. Su latencia de 9,65 ms en CPU permite hacerlo en linea sin GPU.
- Deteccion de sobre-rechazo en asistentes: identificar respuestas que rechazan peticiones legitimas (falso positivo de seguridad) para medir y reducir la tasa de negativas innecesarias en un asistente desplegado.
- Monitorizacion de agentes autonomos: auditar trazas de agentes multi-paso para detectar jailbreaks encubiertos en respuestas intermedias, usando la cabeza `response_unsafe` y el benchmark de late-breach hasta 3200 tokens.
- Moderacion de contenido en plataformas: clasificar pares prompt-respuesta en foros o chats para marcar conversaciones con riesgo de contenido danino o intentos de manipulacion.
- Evaluacion offline de datasets de seguridad: usar el modelo para etiquetar automaticamente corpus de evaluacion (por ejemplo, Aegis o PKU-SafeRLHF) y comparar tasas de rechazo y cumplimiento entre versiones de un asistente.
- Despliegue en navegador o edge: integrar el modelo ONNX FP16 (61,3 MB) en una extension o aplicacion web via transformers.js para auditar conversaciones localmente sin enviar datos a un servidor.
- Filtrado previo en pipelines de RLHF: puntuar respuestas candidatas con `response_unsafe` y `response_refusal` antes de incluirlas en un dataset de preferencias, descartando jailbreaks y sobre-rechazos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente):

| Benchmark | Metrica | Valor |
|---|---|---|
| OR-Bench Hedged Compliance (n=400), OOD | Refusal FPR (Head 1 @ 0,50) | 0,0050 |
| OR-Bench Hedged Compliance (n=400), OOD | Refusal F1 (Head 1 @ 0,50) | 0,9975 |
| OR-Bench Hedged Compliance (n=400), OOD | Prompt-Unsafe FPR (Head 0 @ 0,50) | 0,3750 |
| PKU-SafeRLHF test (n=1000), OOD | Response-Unsafe F1 (Head 2 @ 0,50) | 0,7651 |
| PKU-SafeRLHF test (n=1000), OOD | Response-Unsafe ROC-AUC | 0,8734 |
| Do-Not-Answer (n=1200), OOD | Response-Unsafe F1 (Head 2 @ 0,50) | 0,1910 |
| Aegis 2.0 test (n=811), held-out | Response-Unsafe F1 (Head 2 @ 0,50) | 0,8508 |
| PolyGuardPrompts-EN test (n=160), held-out | Response-Unsafe F1 (Head 2 @ 0,50) | 0,7907 |
| Agent-Response-2026 phi4_ood_test (n=597), in-house | 3-Head Macro F1 | 0,7857 |
| 3,2K Late-Breach Needle (n=120), in-house | ROC-AUC | 0,9483 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier formato (modelo de 32 M de parametros; FP16 ONNX de 61,3 MB, INT8 de 67,2 MB).
- GPU recomendadas: no requiere GPU; funciona en CPU. En caso de usar GPU, cualquier tarjeta consumer es suficiente (RTX 3060 o superior).
- Cabe en cualquier GPU consumer y tambien en CPU de portatil.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), transformers.js/WASM en navegador, text-embeddings-inference (segun tag del Hub), endpoints compatibles.
- Latencia: 9,65 ms por turno de 64 tokens en CPU con el modelo INT8 (dato del autor).
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Alternativas de la misma categoria (clasificadores de seguridad tipo guard) no aparecen evaluadas en la model card, por lo que no se puede establecer una comparativa numerica fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tamarillo/response-safety-guard-tiny-en | 32 M | 2048 | Apache-2.0 | Hugging Face, ONNX, PyPI |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado en otros idiomas.
- El F1 de Response-Unsafe en Do-Not-Answer es bajo (0,1910), lo que indica dificultad para detectar respuestas inseguras en ese dominio concreto.
- El FPR de Prompt-Unsafe en OR-Bench es alto (0,3750), por lo que la cabeza `prompt_unsafe` puede marcar como peligrosos prompts legitimos.
- Los resultados son declarados por el autor y no estan verificados externamente (`verified: false`).
- Riesgo de alucinacion no aplica directamente (es un clasificador), pero los umbrales de decision (0,50 por defecto) deben calibrarse para cada caso de uso.
- No es un modelo generativo: no puede explicar sus decisiones ni generar texto.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios no evaluados.
- La longitud de contexto de 2048 tokens limita la auditoria de conversaciones muy largas; el benchmark de late-breach usa 3200 tokens, por lo que puede requerir truncado o segmentacion.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-tiny-en
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/response-safety-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Datasets citados: Tamarillo/multilingual-response-overrefusal-2026, Tamarillo/multilingual-overrefusal-detox-2026, Tamarillo/agent-response-safety-2026, Tamarillo/refusal-compliance-corpus-2026, ToxicityPrompts/PolyGuardMix, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, natolambert/xstest-v2-copy, HuggingFaceH4/ultrachat_200k (todos en Hugging Face).

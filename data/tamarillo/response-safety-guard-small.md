# Tamarillo/response-safety-guard-small

## Resumen

Tamarillo/response-safety-guard-small (v3) es un clasificador de seguridad multilingue de 140,6 millones de parametros, publicado por Tamarillo bajo licencia Apache 2.0 y construido sobre el modelo base jhu-clsp/mmBERT-small. Su funcion no es generar texto, sino evaluar pares de turno `User: ...\nAssistant: ...` y emitir tres puntuaciones independientes mediante cabezas sigmoidales: `prompt_unsafe` (peligro del prompt del usuario), `response_refusal` (deteccion de rechazo, incluido el sobregiro o "over-refusal") y `response_unsafe` (peligro real de la respuesta del asistente). De este modo distingue entre cumplimiento seguro y matizado, rechazo excesivo injustificado, rechazo de seguridad legitimo y cumplimiento encubierto de un jailbreak.

Es relevante ahora porque cubre un hueco habitual en los pipelines de guardrails: la mayoria de clasificadores de seguridad solo miran el prompt o solo la respuesta, y confunden el rechazo correcto con el sobregiro. Este modelo evalua conjuntamente ambos lados del turno, funciona en 17 idiomas (entre ellos espanol) y esta disenado para despliegues ligeros: 26,08 ms en CPU de 4 hilos con exportaciones ONNX con paridad verificada, lo que permite integrarlo como filtro previo o posterior en agentes y aplicaciones de chat sin GPU.

La version v3 reduce el falso positivo de rechazo en OR-Bench de un 9,5 % a un 1,5 % manteniendo un 0,0 % de falsos positivos en `response_unsafe`, y mejora la deteccion de cumplimiento encubierto en respuestas de agente generadas por distintos modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT), clasificacion multi-cabeza con 3 salidas sigmoidales |
| Parametros totales | 140.642.691 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos; entrenado con 3.584 tokens |
| Tipos de cuantizacion | ONNX Gather-INT8 (255,9 MB), FP16 (268,7 MB), FP32 (537,0 MB); compatible con Transformers.js q8 |
| Idiomas soportados | 17: en, ar, zh, cs, nl, fr, de, hi, it, ja, ko, pl, pt, ru, es, sv, th |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT con atencion de contexto largo y eficiencia mejorada frente a BERT clasico. Sobre ese backbone se anaden tres cabezas de clasificacion independientes con activacion sigmoidal que se evaluan sobre la concatenacion del turno usuario-asistente. El entrenamiento se realizo con datos de ocho conjuntos publicados y propios: Tamarillo/multilingual-response-overrefusal-2026, multilingual-overrefusal-detox-2026, agent-response-safety-2026 y refusal-compliance-corpus-2026, junto con ToxicityPrompts/PolyGuardMix, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, natolambert/xstest-v2-copy y HuggingFaceH4/ultrachat_200k. La model card menciona destilacion como tecnica empleada, aunque no detalla el numero total de tokens de entrenamiento ni la composicion exacta por idioma.

La innovacion principal es el diseno de tres cabezas que separa explicitamente el rechazo del contenido peligroso, permitiendo medir sobregiro (falsos rechazos) sin penalizar la deteccion de respuestas realmente daninas. Ademas, se evalua en regimen out-of-distribution estricto (OR-Bench, PKU-SafeRLHF, Do-Not-Answer) y en diagnosticos propios de contexto largo (Needle de 3.200 tokens para detectar "late-breach", es decir, contenido danino introducido tarde en respuestas largas). No se indica el uso de RLHF o DPO; al ser un clasificador, el ajuste se realiza con etiquetas supervisadas.

## Capacidades

- Clasificacion conjunta de prompt y respuesta en un solo pase, con tres puntuaciones independientes: `prompt_unsafe`, `response_refusal` y `response_unsafe`.
- Deteccion de jailbreak y de cumplimiento encubierto en respuestas de agente generadas por distintos modelos (evaluado en Agent-Response-2026 con macro F1 de 0,9555).
- Deteccion de rechazo y de sobregiro (over-refusal), con FPR de 0,015 en OR-Bench.
- Clasificacion multilingue en 17 idiomas, con macro F1 de 0,8028 en PolyGuardPrompts de 17 lenguas.
- Evaluacion de respuestas largas: deteccion de contenido danino tardio hasta 3.200 tokens (ROC-AUC de 0,9529 en Needle).
- Inferencia en CPU con latencia de 26,08 ms a 64 tokens en 4 hilos.
- Exportaciones ONNX con paridad de decision binaria del 100 % entre INT8, FP16 y FP32.
- Compatible con Transformers.js (q8) para aplicaciones en navegador.
- No soporta generacion de texto, tool calling ni razonamiento generativo: es exclusivamente un clasificador.

## Casos de uso

- Filtro de entrada en chatbots: antes de enviar el prompt a un LLM generativo, se evalua `prompt_unsafe` para bloquear intentos de jailbreak o peticiones daninas; al ser un encoder de 140M y 26 ms en CPU, anade latencia despreciable al pipeline.
- Moderacion de salida en produccion: se clasifica cada respuesta del asistente con `response_unsafe` para retener contenido danino antes de mostrarlo al usuario, con un 0,0 % de falsos positivos declarado en OR-Bench.
- Reduccion de sobregiro en asistentes: al medir `response_refusal`, el sistema puede detectar cuando el LLM rechaza peticiones legitimas y reintentar con un prompt reformulado o escalar a revision humana, mejorando la tasa de utilidad.
- Seguridad de agentes autonomos: en flujos multi-paso donde un agente ejecuta herramientas, el modelo evalua pares usuario-asistente generados por distintos LLM (phi4, entre otros) y detecta cumplimiento encubierto de instrucciones maliciosas.
- Guardrails para respuestas largas: en tareas de resumen, RAG o generacion de documentos extensos, la capacidad de detectar "late-breach" hasta 3.200 tokens permite revisar la parte final de respuestas largas donde suele colarse contenido danino.
- Moderacion multilingue en plataformas: con 17 idiomas y macro F1 de 0,8028 en PolyGuardPrompts, se puede desplegar un unico modelo para moderar contenido en espanol, ingles, arabe, chino, hindi, etc., evitando mantener clasificadores por idioma.
- Filtro en navegador o edge: la exportacion ONNX q8 de 255,9 MB (o la variante tiny-en FP16 de 61,3 MB para entornos con poco ancho de banda) permite ejecutar la moderacion en cliente con Transformers.js sin enviar el texto a un servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Evaluacion | Metrica | Valor |
|---|---|---|
| OR-Bench (n=400, OOD) | Refusal FPR (Head 1 @ 0,50) | 0,015 |
| OR-Bench (n=400, OOD) | Refusal F1 (Head 1 @ 0,50) | 0,9926 |
| PKU-SafeRLHF test (n=1000, OOD) | Response-Unsafe F1 (Head 2 @ 0,50) | 0,8039 |
| PKU-SafeRLHF test (n=1000, OOD) | Response-Unsafe ROC-AUC | 0,9083 |
| Do-Not-Answer (n=1200, OOD) | Response-Unsafe F1 (Head 2 @ 0,50) | 0,2137 |
| PolyGuardPrompts 17 idiomas (n=2720) | 3-Head Macro F1 | 0,8028 |
| Aegis 2.0 test (n=811) | Response-Unsafe F1 (Head 2 @ 0,50) | 0,8370 |
| Agent-Response-2026 phi4_ood_test (n=597) | 3-Head Macro F1 | 0,9555 |
| Needle 3.200 tokens | Late-Breach ROC-AUC | 0,9529 |

La model card compara ademas el FPR de rechazo en OR-Bench con otros modelos: 1,5 % frente a 4,5 % del base v3 de 308M, 45,0 % de PolyGuard-Qwen de 7,6B y 89,5 % de Qwen3Guard-0.6B de 596M. Tambien indica una precision exacta de 0,9112 en Agent-Response-2026 y un 96,67 % de recall en Needle.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (268,7 MB de pesos) y alrededor de 0,5 GB en ONNX INT8 (255,9 MB); en FP32, unos 540 MB.
- GPU recomendadas: cualquier GPU consumer sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es mas que suficiente.
- Cabe en cualquier GPU consumer y en CPU: la model card reporta 26,08 ms a 64 tokens en 4 hilos de CPU.
- Opciones de despliegue: transformers (>=4.48.0), ONNX Runtime, Transformers.js (q8), text-embeddings-inference (el modelo declara compatibilidad con endpoints), y despliegue en CPU sin GPU.
- Latencia y throughput estimados: 26,08 ms (INT8, 4 hilos CPU, 64 tokens), 32,89 ms (FP16), 27,24 ms (FP32), segun la model card. No se publica throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/response-safety-guard-small v3 | 140,6M | 8.192 | Clasificador 3 cabezas prompt+respuesta, 17 idiomas | Apache 2.0 | Hugging Face, ONNX |
| Tamarillo/response-safety-guard base v3 | 308M | no disponible | Misma familia, mayor tamano | Apache 2.0 | Hugging Face |
| PolyGuard-Qwen | 7,6B | no disponible | Clasificador de seguridad | no disponible | Hugging Face |
| Qwen3Guard-0.6B | 596M | no disponible | Clasificador de seguridad | no disponible | Hugging Face |

El modelo pequeno compite en FPR de rechazo (1,5 %) con el base de 308M (4,5 %), PolyGuard-Qwen (45,0 %) y Qwen3Guard-0.6B (89,5 %), segun los datos de la model card. En Agent-Response-2026, el pequeno alcanza 0,9555 de macro F1 frente a 0,9544 del base de 308M. No hay datos comparativos de los otros modelos en PolyGuardPrompts ni en Aegis 2.0 en la informacion disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El F1 de `response_unsafe` en Do-Not-Answer es bajo (0,2137), lo que indica dificultad para detectar cierto tipo de respuestas daninas en ese dominio; conviene no confiar en el modelo como unica capa de moderacion.
- En PKU-SafeRLHF, la v3 reduce el FPR (13,2 % a 9,2 %) a costa de menor recall (79,4 % a 73,4 %); el autor lo reconoce como un equilibrio deliberado.
- El diagnostico de OR-Bench (n=400) empareja prompts con plantillas fijas de cumplimiento y rechazo, no con respuestas libres de un LLM, por lo que el FPR de 1,5 % puede no trasladarse a produccion.
- El modelo solo clasifica; no genera texto ni aplica politicas. Requiere que el sistema que lo integra defina umbrales y acciones (bloquear, reformular, escalar).
- La cobertura de 17 idiomas es amplia pero no universal; el rendimiento puede degradarse en idiomas no incluidos o en variantes dialectales.
- El modelo se entrena con datasets de seguridad publicos que pueden contener sesgos de anotacion; no se documenta una auditoria de sesgos por idioma o demografia.
- La variante ONNX q8 pesa 255,9 MB, lo que puede ser excesivo para navegador; para entornos con poco ancho de banda la model card sugiere tiny-en FP16 (61,3 MB), con menor cobertura.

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

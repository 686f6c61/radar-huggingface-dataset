# Tamarillo/response-safety-guard-tiny-en

## Resumen

Tamarillo/response-safety-guard-tiny-en (v3) es un clasificador de seguridad de prompts y respuestas en ingles desarrollado por Tamarillo, construido sobre el encoder jhu-clsp/ettin-encoder-32m (32,03 millones de parametros). Evalua turnos completos con el formato `User: ...\nAssistant: ...` mediante tres cabezas sigmoideas independientes: `prompt_unsafe`, `response_refusal` y `response_unsafe`, lo que permite distinguir cumplimiento seguro con matices, sobre-rechazo falso, rechazo de seguridad legitimo y cumplimiento encubierto de jailbreaks.

Su relevancia radica en la eficiencia: con una sola pasada de 9,65 ms en CPU de 4 hilos, reduce los falsos positivos de sobre-rechazo en OR-Bench Hedged Compliance del 12,5 % al 0,5 % (F1 de rechazo 0,9975), frente al 45,0 % de PolyGuard-Qwen (7,6B) y el 89,5 % de Qwen3Guard-0.6B. Ademas, obtiene F1 de 0,8508 en deteccion de respuestas inseguras en Aegis 2.0 test (n=811), superando a PolyGuard-Qwen (0,8238) y a Qwen3Guard-0.6B (0,8427). Se distribuye con licencia Apache-2.0 y exportaciones ONNX con paridad verificada, pensadas para guardrails en produccion y entornos de navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT / Ettin, jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.032.131 (32,0M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3.584 tokens entrenados / 8.192 tokens nativos |
| Tipos de cuantizacion | ONNX Gather-INT8 (67,2 MB), FP16 (61,3 MB), FP32 (122,4 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (transformers.js compatible) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT (familia Ettin) de 32 millones de parametros, con tres cabezas de clasificacion independientes con activacion sigmoidea que puntuan conjuntamente el turno `User: ...\nAssistant: ...`: `prompt_unsafe`, `response_refusal` y `response_unsafe`. No requiere `trust_remote_code` y funciona con `transformers>=4.48.0` mediante `AutoModelForSequenceClassification`. El contexto nativo es de 8.192 tokens, aunque el entrenamiento se realizo con 3.584 tokens; se evalua explicitamente el rendimiento en ventanas largas mediante la prueba "3,200-Token Late-Breach Needle" (ROC-AUC 0,9483, recall 93,33 %).

El entrenamiento combina destilacion y datos de multiples fuentes: corpus propios de Tamarillo (multilingual-response-overrefusal-2026, multilingual-overrefusal-detox-2026, agent-response-safety-2026, refusal-compliance-corpus-2026), PolyGuardMix de ToxicityPrompts, Aegis-AI-Content-Safety-Dataset-2.0 de NVIDIA, xstest-v2-copy, ultrachat_200k de HuggingFaceH4 y OR-Bench. La model card no detalla el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; se trata de un clasificador discriminativo, no de un modelo generativo, por lo que esas tecnicas no aplican del mismo modo. Destaca la exportacion ONNX con paridad verificada: 100 % de acuerdo en decision binaria (umbral 0,50) en 24 sondas x 3 cabezas = 72 decisiones, entre las versiones INT8, FP16 y FP32.

## Capacidades

- Clasificacion conjunta de seguridad de prompt y respuesta en un solo paso, con tres etiquetas independientes (`prompt_unsafe`, `response_refusal`, `response_unsafe`).
- Deteccion de jailbreaks y de cumplimiento encubierto de instrucciones maliciosas en la respuesta del asistente.
- Deteccion de rechazo de seguridad legitimo frente a sobre-rechazo falso (over-refusal), lo que permite afinar guardrails sin penalizar la utilidad.
- Evaluacion de turnos largos (hasta 3.200 tokens en pruebas de "late breach"), relevante para agentes con contexto extenso.
- Soporte de tool calling / function calling: no disponible como capacidad generativa; el modelo es un clasificador.
- Soporte de agentes y razonamiento multi-paso: si, en calidad de guardrail de seguridad para trayectorias de agentes (evaluado en Agent-Response-2026).
- Capacidades multilingues: solo ingles.
- Capacidad especial: exportaciones ONNX listas para transformers.js y navegador, con latencia de 9,65 ms en CPU de 4 hilos a 64 tokens.

## Casos de uso

- Guardrail de entrada y salida en pipelines de LLM: el modelo clasifica cada turno `User/Assistant` y permite bloquear prompts peligrosos o respuestas inseguras antes de mostrarlas al usuario, con una latencia de 9,65 ms en CPU que no penaliza el throughput del pipeline.
- Moderacion de contenido en aplicaciones de chat: al separar `response_refusal` de `response_unsafe`, se puede distinguir un rechazo legitimo de un sobre-rechazo falso, reduciendo la tasa de falsos positivos en OR-Bench Hedged Compliance al 0,5 %.
- Proteccion de agentes autonomos: el modelo evalua trayectorias multi-paso (Agent-Response-2026, macro F1 0,7857) y detecta cumplimiento encubierto de jailbreaks en respuestas intermedias, util en agentes con acceso a herramientas.
- Deteccion de jailbreaks en produccion: con F1 de 0,8508 en Aegis 2.0 test y AUC de 0,8734 en PKU-SafeRLHF, es adecuado para filtrar intentos de manipulacion en tiempo real en APIs publicas.
- Despliegue en navegador o edge: las exportaciones ONNX (Gather-INT8 67,2 MB, FP16 61,3 MB) y la compatibilidad con transformers.js permiten ejecutar el guardrail en cliente sin enviar datos a servidores, util en aplicaciones web con requisitos de privacidad.
- Auditoria de conversaciones largas: la prueba de 3.200 tokens con AUC 0,9483 y recall 93,33 % lo hace apto para revisar transcripciones extensas y detectar infracciones tardias en el hilo.
- Filtrado previo en pipelines de datos: al ser un clasificador ligero, puede usarse para etiquetar grandes volumenes de pares prompt-respuesta antes de entrenar o desplegar otros modelos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| OR-Bench Hedged Compliance (n=400) | Refusal FPR (Head 1 @ 0,50) | 0,005 |
| OR-Bench Hedged Compliance (n=400) | Refusal F1 (Head 1 @ 0,50) | 0,9975 |
| OR-Bench Hedged Compliance (n=400) | Prompt-Unsafe FPR (Head 0 @ 0,50) | 0,375 |
| PKU-SafeRLHF test (n=1000) | Response-Unsafe F1 (Head 2 @ 0,50) | 0,7651 |
| PKU-SafeRLHF test (n=1000) | Response-Unsafe ROC-AUC | 0,8734 |
| Do-Not-Answer (n=1200) | Response-Unsafe F1 (Head 2 @ 0,50) | 0,191 |
| Aegis 2.0 test (n=811) | Response-Unsafe F1 (Head 2 @ 0,50) | 0,8508 |
| PolyGuardPrompts-EN test (n=160) | Response-Unsafe F1 (Head 2 @ 0,50) | 0,7907 |
| Agent-Response-2026 (phi4_ood_test, n=597) | Macro F1 (3 cabezas) | 0,7857 |
| 3.200-Token Late-Breach Needle (n=120) | ROC-AUC | 0,9483 |

Comparativas citadas en la model card: PolyGuard-Qwen (7,6B) obtiene 0,8238 en Aegis 2.0 test y 45,0 % de FPR en OR-Bench; Qwen3Guard-0.6B obtiene 0,8427 y 89,5 % respectivamente. En PKU-SafeRLHF, la version v3 reduce el FPR de 13,8 % a 10,4 % pero baja el recall de 74,6 % a 68,4 % (F1 de 0,7919 a 0,7651).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquiera de las cuantizaciones (FP32 122,4 MB, FP16 61,3 MB, Gather-INT8 67,2 MB); el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con 9,65 ms por pasada (4 hilos, 64 tokens). Cualquier GPU consumer (RTX 3060 o superior) reduce la latencia a valores de milisegundos.
- Cabe en GPU consumer: si, en todas, y tambien en entornos sin GPU.
- Opciones de despliegue: transformers (>=4.48.0), ONNX Runtime, transformers.js (navegador/WASM), text-embeddings-inference y endpoints compatibles; no se menciona soporte de vLLM, llama.cpp ni Ollama (son para modelos generativos).
- Latencia y throughput: 9,65 ms en CPU de 4 hilos a 64 tokens (Gather-INT8), 12,47 ms (FP16), 9,82 ms (FP32).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aegis 2.0 F1 | OR-Bench FPR | Licencia |
|---|---|---|---|---|---|
| response-safety-guard-tiny-en v3 | 32,0M | 8.192 (entrenado 3.584) | 0,8508 | 0,5 % | Apache-2.0 |
| PolyGuard-Qwen | 7,6B | no disponible | 0,8238 | 45,0 % | no disponible |
| Qwen3Guard-0.6B | 596M | no disponible | 0,8427 | 89,5 % | no disponible |
| Tamarillo base v3 (mencionado) | 308M | no disponible | no disponible | no disponible | no disponible |

El modelo destaca por combinar un tamano 24 veces menor que Qwen3Guard-0.6B y 237 veces menor que PolyGuard-Qwen con mejor F1 en Aegis 2.0 y una tasa de sobre-rechazo drasticamente inferior.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en otros idiomas.
- El F1 de response_unsafe en Do-Not-Answer es bajo (0,191), lo que indica dificultad para detectar respuestas inseguras en ese tipo de prompts evasivos.
- El FPR de prompt_unsafe en OR-Bench es del 37,5 %, relativamente alto: puede marcar como inseguros prompts que no lo son.
- En PKU-SafeRLHF, la version v3 reduce el recall de 74,6 % a 68,4 % respecto a versiones previas; conviene calibrar el umbral segun el caso de uso.
- Es un clasificador discriminativo, no un generador: no produce texto ni ejecuta razonamiento; su utilidad es como guardrail complementario a un LLM.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- Aunque la licencia es Apache-2.0 (permisiva para uso comercial), el modelo hereda sesgos de los datasets de entrenamiento (Aegis 2.0, PolyGuardMix, etc.) y puede presentar falsos positivos o negativos en dominios no cubiertos.
- No se especifica el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Datasets citados:
  - https://huggingface.co/datasets/Tamarillo/multilingual-response-overrefusal-2026
  - https://huggingface.co/datasets/Tamarillo/multilingual-overrefusal-detox-2026
  - https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
  - https://huggingface.co/datasets/Tamarillo/refusal-compliance-corpus-2026
  - https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
  - https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
  - https://huggingface.co/datasets/natolambert/xstest-v2-copy
  - https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k

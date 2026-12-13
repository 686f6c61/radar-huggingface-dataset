# Tamarillo/factcheck-gate-guard-small

## Resumen

Tamarillo/factcheck-gate-guard-small es un clasificador binario de texto disenado como puerta de enrutamiento ("gate") para decidir si una consulta dirigida a un LLM requiere verificacion factual o puede saltarse la recuperacion y verificacion costosas. Lo desarrolla el usuario Tamarillo y se publica bajo licencia Apache-2.0. El modelo resuelve un problema concreto en pipelines RAG y agentes: evitar que el sistema lance busquedas o comprobaciones de hechos ante prompts de matematicas, codigo o creatividad, donde la verificacion externa es innecesaria, manteniendo a la vez una alta tasa de deteccion en consultas factuales.

Tecnicamente es un encoder ModernBERT multilingue (base jhu-clsp/mmBERT-small) con 140.642.306 parametros, contexto de 2.048 tokens y dos etiquetas de salida: NO_FACT_CHECK_NEEDED y FACT_CHECK_NEEDED. Se distribuye como un reemplazo directo de una linea para clasificadores previos del ecosistema vllm-sr, sin necesidad de trust_remote_code, y con pesos en safetensors, ONNX FP32, ONNX FP16 e INT8 selectivo. La version v2 que documenta esta ficha se presenta como equilibrada en multilingue y con latencia de 21 ms en CPU para INT8 a 64 tokens.

Su relevancia actual radica en que actua como guardrail barato en arquitecturas de agentes: un clasificador de 141M que filtra peticiones antes de invocar modelos mayores o servicios de retrieval reduce coste y latencia. El modelo cubre 14 idiomas y se acompana de un corpus de entrenamiento abierto (factcheck-gate-boundary-2026) y de una suite de integracion (tamarillo-guardrails).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), ModernBertForSequenceClassification |
| Parametros totales | 140.642.306 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32, FP16 (268,7 MB), INT8 selectivo (417,1 MB) |
| Idiomas soportados | en, es, fr, de, pt, it, ja, zh, ru, ko, ar, pl, nl, tr |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32, FP16, INT8) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT multilingue, y anade una cabeza de clasificacion de secuencias estandar. No emplea atencion lineal ni decodificacion especulativa: es un clasificador discriminativo, no generativo. La innovacion practica esta en el diseno del corpus de enrutamiento y en la calibracion de temperatura (0,9566 en calibration.json) para convertir logits en probabilidades utilizables con umbral 0,50.

El entrenamiento combina varios datasets: Tamarillo/factcheck-gate-boundary-2026 (30.006 ejemplos de entrenamiento y 4.868 de validacion, prompts de enrutamiento comercialmente permisivos), vllm-sr/fact-check-classification-dataset, OpenAssistant/oasst1, nvidia/HelpSteer2, microsoft/orca-math-word-problems-200k e ise-uiuc/Magicoder-OSS-Instruct-75K. La composicion busca separar consultas factuales de prompts matematicos, de codigo y creativos, con evaluacion out-of-distribution sobre conjuntos disjuntos al entrenamiento. No se detalla el volumen total de tokens ni si hubo RLHF o DPO, que no aplican a un clasificador de este tipo.

## Capacidades

- Clasificacion binaria de intencion factual: devuelve FACT_CHECK_NEEDED o NO_FACT_CHECK_NEEDED con una probabilidad calibrada.
- Enrutamiento semantico multilingue en 14 idiomas, con AUC de 0,9964 y Macro-F1 de 0,9443 en 9 idiomas no ingleses de TyDiQA frente a prompts creativos de Aya.
- Deteccion de consultas factuales con aproximadamente 99,17% de recall sobre SimpleQA + FRAMES.
- Filtrado de falsos positivos en matematicas y codigo: 0,83% de FPR en prompts puros de math/coding en v2.
- Soporte de payloads multi-turno de agente: Macro-F1 de 1,0000 en payloads sinteticos de 2.048 tokens (n=300).
- Inferencia en CPU y edge mediante ONNX Runtime, con variantes FP32, FP16 e INT8.
- Integracion directa con transformers (pipeline de text-classification) y con el SDK tamarillo-guardrails (ONNX, NeMo, MCP).
- No genera texto, no hace tool calling ni razonamiento multi-paso: su funcion es exclusivamente de guardrail y enrutamiento.

## Casos de uso

- Enrutamiento previo a RAG: colocar el gate antes del pipeline de retrieval para que solo las consultas factuales disparen busquedas vectoriales y verificacion; los prompts de codigo o matematicas se responden directamente, reduciendo coste y latencia.
- Guardrail de agentes multi-paso: interceptar cada turno de un agente y decidir si el payload acumulado (hasta 2.048 tokens) necesita comprobacion externa, con el modelo entrenado para payloads multi-turno.
- Atencion al cliente automatizada: clasificar las preguntas de usuarios en varios idiomas antes de decidir si se consulta una base de conocimiento o se responde de forma generativa.
- Moderacion de pipelines de codigo: descartar consultas de programacion (por ejemplo, peticiones sobre complejidad algoritmica) del flujo de verificacion factual, evitando verificaciones innecesarias en CI/CD de asistentes de codigo.
- Filtrado en asistentes de investigacion: separar preguntas de conocimiento (premios, fechas, datos cientificos) de tareas creativas o de calculo, derivando las primeras a fuentes verificadas.
- Despliegue en edge o navegador: usar la variante INT8 (21 ms en CPU a 64 tokens) o la demo WASM de la familia para ejecutar el gate localmente sin GPU.
- Reduccion de costes en produccion LLM: actuar como primera etapa de un clasificador en cascada que solo invoca modelos mayores o servicios de fact-checking cuando la probabilidad supera 0,50.

## Benchmarks y rendimiento

Los datos publicados en la model card (v2) se resumen a continuacion. No se incluyen MMLU, HumanEval ni GSM8K porque el modelo no es generativo.

| Metrica | factcheck-gate-guard-small (v2) | Referencia v1 | vllm-sr/mmbert32k |
|---|---|---|---|
| OOD-2 Mean ROC-AUC | 0,9979 | 0,9900 | 0,9596 |
| Real Mixed OOD Macro-F1 | 0,9894 | 0,8869 | no disponible |
| Math/Code FPR | 0,83% | 14,25% | no disponible |
| Recall SimpleQA + FRAMES | 99,17% | no disponible | no disponible |
| AUC multilingue (9 idiomas) | 0,9964 | no disponible | no disponible |
| Macro-F1 multilingue | 0,9443 | no disponible | 0,8250 |
| Macro-F1 payload 2.048 tokens | 1,0000 | no disponible | no disponible |
| Latencia CPU INT8 @ 64 tok | 21,00 ms | no disponible | no disponible |
| Latencia CPU FP32 @ 64 tok | 27,29 ms | no disponible | no disponible |

La model card indica que el modelo es el primero de 9 modelos comparados en OOD-2 Mean ROC-AUC y en AUC de enrutamiento multilingue. La diferencia maxima de probabilidad entre ONNX y PyTorch es de 0,00615 en secuencias cortas y 0,01530 a 2.048 tokens.

## Requisitos de hardware

- VRAM estimada: el modelo completo en FP32 ocupa aproximadamente 560 MB de pesos; FP16 unos 280 MB; INT8 unos 417 MB en disco. En GPU, la inferencia cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para alto throughput se puede usar cualquier GPU consumer (RTX 3060 en adelante) o profesional (A100, H100) con ONNX Runtime o transformers.
- Cabe en GPU consumer: si, en cualquier RTX o incluso en iGPU; tambien en navegador mediante la demo WASM de la familia (variante tiny-en).
- Opciones de despliegue: transformers (pipeline), ONNX Runtime (CPU/edge/GPU), SDK tamarillo-guardrails, integraciones NeMo y MCP. La model card menciona compatibilidad con text-embeddings-inference y endpoints.
- Latencia y throughput: 21,00 ms en CPU a 64 tokens con INT8 (1,30x mas rapido que FP32 a 27,29 ms). No se publican cifras de throughput por lote ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Idiomas | Real Mixed OOD F1 | FPR math/code | Latencia CPU @ 64 tok | Licencia |
|---|---|---|---|---|---|---|---|
| factcheck-gate-guard-small (este) | mmBERT-small | 140,6M | 14+ | 0,9894 | 0,83% | 21,0 ms (INT8) | Apache-2.0 |
| factcheck-gate-guard-tiny-en | ettin-encoder-32m | 32,0M | Ingles | 0,9906 | 0,42% | 7,6 ms (INT8) | Apache-2.0 |
| factcheck-gate-guard-base | mmBERT-base | 307,5M | 14+ | 0,9906 | 0,83% | 53,6 ms (FP32) | Apache-2.0 |
| vllm-sr/mmbert32k-factcheck-classifier-merged | mmBERT 32k | mayor | multilingue | no disponible | no disponible | no disponible | no disponible |

El modelo tiny-en es mas rapido y con menor FPR en math/code, pero solo cubre ingles. El base mejora ligeramente el F1 a costa de mas del doble de parametros y mayor latencia. El small es el punto intermedio para despliegues multilingues con restricciones de latencia en CPU.

## Limitaciones y advertencias

- Es un clasificador binario, no un generador: no responde preguntas ni verifica hechos por si mismo; solo decide si hace falta verificacion.
- Riesgo de falsos negativos: aunque el recall es alto (99,17% en SimpleQA + FRAMES), un 0,83% de prompts factuales podria clasificarse como NO_FACT_CHECK_NEEDED y saltarse la verificacion.
- Falsos positivos residuales en math/code (0,83%): algunos prompts tecnicos pueden disparar el pipeline de verificacion innecesariamente.
- Contexto limitado a 2.048 tokens: payloads de agente mas largos deben truncarse, lo que puede degradar la clasificacion en conversaciones muy extensas.
- Sesgos de los datos de entrenamiento: el corpus combina oasst1, HelpSteer2 y datasets de codigo y matematicas; la distribucion de dominios puede no reflejar dominios de nicho (legal, medico, financiero).
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias; la calibracion de temperatura (0,9566) es especifica de este checkpoint y debe revalidarse si se reentrena o se ajusta el umbral.
- Las cifras de benchmark provienen de la propia model card y de conjuntos OOD definidos por el autor; no hay evaluacion independiente publicada.
- La busqueda web no devuelve informacion tecnica adicional sobre el modelo: los resultados se refieren al fruto tamarillo, no al proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/factcheck-gate-guard-small
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/factcheck-gate-boundary-2026
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo
- Suite de guardrails (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo tiny-en de la familia: https://huggingface.co/Tamarillo/factcheck-gate-guard-tiny-en
- Modelo base de la familia: https://huggingface.co/Tamarillo/factcheck-gate-guard-base
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small

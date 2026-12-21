# Tamarillo/factcheck-gate-guard-tiny-en

## Resumen

Tamarillo/factcheck-gate-guard-tiny-en es un clasificador binario de texto en ingles disenado como puerta de enrutamiento ("gate") para decidir si una consulta o prompt requiere verificacion factual antes de invocar un pipeline de retrieval y comprobacion. Lo desarrolla el usuario Tamarillo y se construye sobre el backbone ModernBERT jhu-clsp/ettin-encoder-32m, con 32.031.746 parametros totales y una ventana de contexto de 2.048 tokens. Su tarea es separar prompts que necesitan fact-checking (preguntas factuales, afirmaciones verificables) de aquellos que no (matematicas puras, generacion de codigo, creatividad), evitando costes innecesarios de recuperacion y verificacion.

La relevancia actual radica en que se presenta como sustituto directo en una linea de vllm-sr/mmbert32k-factcheck-classifier-merged y vllm-sr/halugate-sentinel, con un tamano 9,6 veces menor (32,0M frente a 307,5M) y sin necesidad de trust_remote_code. El modelo se distribuye con pesos en safetensors y variantes ONNX (FP32, FP16 e INT8), lo que permite ejecucion en CPU de borde y en navegador mediante transformers.js. La licencia Apache-2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, ModernBertForSequenceClassification) |
| Parametros totales | 32.031.746 (32,0M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32, FP16 (61,3 MB), INT8 (86,8 MB) en ONNX; pesos safetensors en el repo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 millones de parametros derivado de jhu-clsp/ettin-encoder-32m, adaptado como clasificador de secuencias con dos etiquetas: id2label = {0: "NO_FACT_CHECK_NEEDED", 1: "FACT_CHECK_NEEDED"}. No emplea trust_remote_code ni requiere PEFT, y funciona con transformers>=4.48.0. La salida es una distribucion softmax sobre las dos clases, con un factor de calibracion de temperatura documentado (1.0010) en calibration.json.

El entrenamiento combina varios datasets: Tamarillo/factcheck-gate-boundary-2026 (30.006 ejemplos de entrenamiento y 4.868 de validacion), vllm-sr/fact-check-classification-dataset, OpenAssistant/oasst1, nvidia/HelpSteer2, microsoft/orca-math-word-problems-200k e ise-uiuc/Magicoder-OSS-Instruct-75K. La model card no detalla el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles. La innovacion principal es el diseno como gate de enrutamiento de muy baja latencia (7,6 ms en CPU a 64 tokens con INT8) con paridad argmax verificada frente a FP32.

## Capacidades

- Clasificacion binaria de prompts en dos clases: FACT_CHECK_NEEDED y NO_FACT_CHECK_NEEDED.
- Deteccion de afirmaciones verificables y preguntas factuales (claim detection, fact-checking).
- Enrutamiento semantico para decidir si se lanza un pipeline de retrieval y verificacion.
- Guardrails para agentes: filtrado previo de consultas antes de invocar herramientas costosas.
- Inmunidad a prompts multi-turno largos: la model card reporta Macro-F1 de 0,9900 en payloads sinteticos de 1.400-1.900 tokens (n=300).
- Ejecucion en navegador via transformers.js y en CPU de borde mediante ONNX Runtime.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo emite una etiqueta y una probabilidad.

## Casos de uso

- Enrutamiento previo a RAG: el modelo decide si una consulta del usuario requiere recuperacion documental y verificacion; las consultas de codigo o matematicas se derivan directamente al LLM generador, ahorrando latencia y coste de retrieval.
- Guardrails de agentes: antes de que un agente ejecute una herramienta de busqueda o fact-checking, este gate filtra las peticiones que no lo necesitan, reduciendo llamadas innecesarias en pipelines multi-paso.
- Atencion al cliente automatizada: en un chatbot con base de conocimiento, el gate identifica preguntas factuales sobre productos o politicas que deben contrastarse contra la documentacion oficial antes de responder.
- Verificacion de contenido generado: integrado en un pipeline post-generacion, marca las respuestas del LLM que contienen afirmaciones que conviene comprobar contra fuentes externas.
- Despliegue en navegador o edge: con la variante ONNX FP16 (61,3 MB) o INT8 (86,8 MB) y 7,6 ms en CPU, se puede ejecutar localmente en el cliente para decidir si se envia la consulta a un servicio de fact-checking en la nube.
- Clasificacion de datasets para curacion: filtrar grandes corpus de prompts para separar los que contienen afirmaciones verificables de los que son puramente creativos o de codigo, antes de anotarlos o entrenar otros modelos.
- Moderacion de flujos de investigacion: en asistentes de analisis, derivar automaticamente las preguntas factuales a un modulo de verificacion con fuentes citadas.

## Benchmarks y rendimiento

Datos publicados en la model card (v2):

| Metrica | tiny-en (este modelo) | vllm-sr/mmbert32k | v1 tiny-en |
|---|---|---|---|
| OOD real mixed Macro-F1 | 0,9906 | 0,9519 | 0,8991 |
| OOD real mixed AUC | 0,9997 | 0,9839 | no disponible |
| Recall SimpleQA + FRAMES | 98,92% | 93,17% | no disponible |
| FPR en math/code | 0,42% | 1,83% | 12,92% |
| Macro-F1 multi-turno 1.400-1.900 tok | 0,9900 | 0,5015 | no disponible |
| OOD-2 Mean AUC | 0,9748 | no disponible | 0,9642 |
| Latencia CPU @ 64 tok (INT8) | 7,64 ms | no disponible | no disponible |

Paridad ONNX verificada: FP16 con max Δp = 0,00002; INT8 con max Δp = 0,01445 en secuencias cortas y 0,02215 a 2.048 tokens, con 100,0% de paridad argmax.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 32M parametros, la inferencia en FP32 ocupa aproximadamente 128 MB de pesos; FP16 unos 64 MB; INT8 unos 32 MB. No requiere GPU dedicada.
- GPU recomendadas: no necesita GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior) ejecuta la inferencia con latencia despreciable.
- Cabe en cualquier GPU consumer y en CPU de borde; la model card reporta 7,64 ms en CPU a 64 tokens con INT8.
- Opciones de despliegue: transformers (pipeline), ONNX Runtime (CPU/edge/GPU), transformers.js (navegador), text-embeddings-inference y endpoints compatibles segun los tags del Hub.
- Latencia y throughput: 7,64 ms en CPU a 64 tokens (INT8); 61,3 MB en FP16 para despliegue en navegador. No se publican cifras de throughput para lotes grandes.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Idiomas | OOD real mixed F1 | FPR math/code | Licencia |
|---|---|---|---|---|---|---|
| Tamarillo/factcheck-gate-guard-tiny-en | ettin-encoder-32m | 32,0M | Ingles | 0,9906 | 0,42% | Apache-2.0 |
| Tamarillo/factcheck-gate-guard-small | mmBERT-small | 140,6M | Multilingue (14+) | 0,9894 | 0,83% | no disponible en la informacion |
| Tamarillo/factcheck-gate-guard-base | mmBERT-base | 307,5M | Multilingue (14+) | 0,9906 | 0,83% | no disponible en la informacion |
| vllm-sr/mmbert32k-factcheck-classifier-merged | no disponible | 307,5M | no disponible | 0,9519 | 1,83% | no disponible |

La version tiny-en ofrece el mejor equilibrio entre tamano, latencia y FPR en codigo/matematicas dentro de la familia, a costa de soportar solo ingles. Las variantes small y base anaden multilingue con mayor coste computacional.

## Limitaciones y advertencias

- Solo soporta ingles; no esta entrenado ni validado para otros idiomas.
- Es un clasificador binario, no un verificador: no comprueba la veracidad de una afirmacion, solo decide si conviene verificarla.
- La ventana de contexto es de 2.048 tokens; prompts mas largos se truncan, lo que puede degradar la decision en conversaciones extensas.
- El umbral de decision (0,50 por defecto) y la temperatura de calibracion (1,0010) deben ajustarse al caso de uso; la model card no garantiza el rendimiento fuera de las distribuciones evaluadas.
- Riesgo de falsos positivos y negativos en dominios muy alejados de los datos de entrenamiento; la evaluacion OOD reportada es limitada a los conjuntos descritos.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a prompt injection o manipulacion adversarial.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base jhu-clsp/ettin-encoder-32m tiene su propia licencia que conviene revisar antes de redistribuir.
- No se han publicado datos sobre consumo de memoria en produccion ni sobre comportamiento con lotes grandes.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/factcheck-gate-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo
- Suite de guardrails (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset companion: https://huggingface.co/datasets/Tamarillo/factcheck-gate-boundary-2026
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo comparable vllm-sr/mmbert32k-factcheck-classifier-merged: https://huggingface.co/vllm-sr/mmbert32k-factcheck-classifier-merged
- Modelo comparable vllm-sr/halugate-sentinel: https://huggingface.co/vllm-sr/halugate-sentinel

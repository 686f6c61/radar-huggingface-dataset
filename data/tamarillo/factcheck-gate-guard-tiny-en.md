# Tamarillo/factcheck-gate-guard-tiny-en

## Resumen

Tamarillo/factcheck-gate-guard-tiny-en es un clasificador binario de texto en ingles disenado como puerta de enrutamiento ("gate") para decidir si una consulta dirigida a un LLM requiere verificacion factual o puede saltarse la recuperacion y verificacion. Lo desarrolla el autor independiente Tamarillo y se publica bajo licencia Apache-2.0. El modelo resuelve un problema concreto de coste en pipelines RAG y de agentes: evitar llamadas caras a retrieval y verificacion en prompts de matematicas, codigo o creatividad, manteniendo una alta tasa de deteccion en consultas factuales.

Tecnicamente es un encoder ModernBERT de 32.031.746 parametros (base jhu-clsp/ettin-encoder-32m) con cabeza de clasificacion de secuencias estandar, contexto de 2.048 tokens y etiquetas `NO_FACT_CHECK_NEEDED` / `FACT_CHECK_NEEDED`. Se distribuye con pesos safetensors, ONNX en FP32, FP16 e INT8, y es compatible con transformers.js y ONNX Runtime, lo que permite ejecucion en navegador y en CPU de borde.

Su relevancia actual radica en el coste: con 32M de parametros y una latencia declarada de 7,64 ms en CPU con INT8 a 64 tokens, ofrece una alternativa mucho mas ligera que clasificadores de 307M como vllm-sr/mmbert32k, con resultados declarados superiores en las suites del autor. Es, por tanto, una pieza de guardrail barata para produccion, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (base jhu-clsp/ettin-encoder-32m) con cabeza de clasificacion de secuencias |
| Parametros totales | 32.031.746 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32, FP16 (ONNX) e INT8 (ONNX); pesos PyTorch en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32, FP16, INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32M de parametros con una cabeza lineal de clasificacion binaria (`ModernBertForSequenceClassification`), sin `trust_remote_code` ni dependencias PEFT. Trabaja sobre secuencias de hasta 2.048 tokens, lo que le permite clasificar payloads multi-turno largos sin truncar el contexto relevante.

El autor declara entrenamiento sobre una mezcla de datasets: Tamarillo/factcheck-gate-boundary-2026 (30.006 ejemplos de entrenamiento y 4.868 de validacion, prompts de enrutamiento con permisos comerciales), vllm-sr/fact-check-classification-dataset, OpenAssistant/oasst1, nvidia/HelpSteer2, microsoft/orca-math-word-problems-200k e ise-uiuc/Magicoder-OSS-Instruct-75K. La combinacion busca separar consultas factuales de prompts de matematicas, codigo y creatividad. No se detalla en la informacion disponible el numero total de tokens, la composicion exacta por fuente ni si hubo RLHF o DPO; al ser un clasificador, el ajuste es supervisado sobre etiquetas binarias. El autor publica un `calibration.json` con temperatura de calibracion (1.0010 en el ejemplo de la model card).

## Capacidades

- Clasificacion binaria de texto: decide entre `NO_FACT_CHECK_NEEDED` y `FACT_CHECK_NEEDED`.
- Deteccion de consultas factuales con recall declarado del 98,92 % en SimpleQA + FRAMES.
- Supresion de falsos positivos en prompts de matematicas y codigo (tasa declarada del 0,42 %).
- Clasificacion de payloads multi-turno largos de 1.400 a 1.900 tokens con Macro-F1 declarado de 0,9900.
- Enrutamiento semantico para pipelines de agentes y guardrails.
- Ejecucion en CPU y navegador mediante ONNX (FP32, FP16, INT8) y transformers.js.
- Integracion como sustituto directo de vllm-sr/mmbert32k-factcheck-classifier-merged y vllm-sr/halugate-sentinel.
- No genera texto, no razona, no hace tool calling ni soporta vision o audio: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento previo a RAG: el gate clasifica cada consulta entrante y solo dispara retrieval y verificacion cuando la etiqueta es `FACT_CHECK_NEEDED`, reduciendo coste y latencia en prompts de codigo o matematicas.
- Guardrail en agentes multi-turno: al clasificar payloads de hasta 2.048 tokens, puede evaluar conversaciones acumuladas y decidir si el siguiente turno exige verificacion antes de responder.
- Filtrado en asistentes de codigo: descarta consultas de programacion y matematicas del pipeline de fact-checking con una tasa de falsos positivos declarada del 0,42 %, evitando verificaciones innecesarias.
- Despliegue en el navegador: con el ONNX FP16 de 61,3 MB y transformers.js, puede ejecutarse integramente en el cliente para moderar o enrutar consultas sin enviar datos a un servidor.
- Edge computing y dispositivos de bajos recursos: el INT8 de 86,8 MB y 7,64 ms en CPU a 64 tokens permite integrarlo en gateways o servicios con CPU sin GPU.
- Deteccion de alucinaciones en pipelines de verificacion: como primera etapa, marca las respuestas o consultas que requieren contraste con fuentes antes de publicarse.
- Control de calidad en generacion de contenido: clasifica borradores o preguntas de usuarios para decidir si necesitan revision factual antes de su publicacion.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Suite / metrica | Este modelo | vllm-sr/mmbert32k | v1 (referencia del autor) |
|---|---|---|---|
| Recall SimpleQA + FRAMES | 98,92 % | 93,17 % | no disponible |
| Falsos positivos en math/code | 0,42 % | 1,83 % | 12,92 % |
| Macro-F1 ood_real_mixed | 0,9906 | 0,9519 | 0,8991 |
| AUC ood_real_mixed | 0,9997 | 0,9839 | no disponible |
| Macro-F1 payloads multi-turno 1.400-1.900 tokens (n=300) | 0,9900 | 0,5015 | no disponible |
| OOD-2 Mean (F1 / AUC) | 0,9246 / 0,9748 | no disponible | 0,9642 (AUC) |
| Latencia CPU a 64 tokens | 7,64 ms (INT8) | no disponible | no disponible |

Paridad ONNX declarada: INT8 con 100 % de paridad de argmax y delta maximo de probabilidad de 0,01445 en secuencias cortas y 0,02215 a 2.048 tokens; FP16 con delta maximo de 0,00002.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (32M de parametros); aproximadamente 64 MB en FP16 y 87 MB en INT8 para el grafo ONNX.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo esta pensado para CPU. En GPU, una RTX 4090 o A100 lo ejecutan con latencia despreciable, pero no es su objetivo.
- Cabe en cualquier GPU consumer, e incluso en CPU y en navegador mediante WebAssembly.
- Opciones de despliegue: transformers (>=4.48.0), ONNX Runtime, transformers.js, Text Embeddings Inference (tag del repo) y el SDK `tamarillo-guardrails` con integraciones NeMo y MCP.
- Latencia declarada: 7,64 ms en CPU a 64 tokens en INT8; 61,3 MB en FP16 para navegador. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Idiomas | F1 OOD real mixto | FPR math/code | CPU a 64 tokens | Licencia |
|---|---|---|---|---|---|---|---|
| factcheck-gate-guard-tiny-en (este) | ettin-encoder-32m | 32,0M | Ingles | 0,9906 | 0,42 % | 7,6 ms (INT8) | Apache-2.0 |
| Tamarillo/factcheck-gate-guard-small | mmBERT-small | 140,6M | Multilingue (14+ idiomas) | 0,9894 | 0,83 % | 21,0 ms (INT8) | Apache-2.0 |
| Tamarillo/factcheck-gate-guard-base | mmBERT-base | 307,5M | Multilingue (14+ idiomas) | 0,9906 | 0,83 % | 53,6 ms (FP32) | Apache-2.0 |
| vllm-sr/mmbert32k-factcheck-classifier-merged | mmBERT | 307,5M | Multilingue | 0,9519 | 1,83 % | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; las consultas en castellano u otros idiomas no estan cubiertas y el rendimiento fuera del ingles no esta garantizado.
- Es un clasificador binario, no un verificador: indica si hace falta verificar, no si una afirmacion es verdadera.
- Los benchmarks son declarados por el autor y no constan evaluaciones independientes; conviene validarlos en el dominio propio antes de produccion.
- Riesgo de falsos negativos en consultas factuales formuladas de forma ambigua o conversacional, lo que implicaria saltarse la verificacion.
- Contexto limitado a 2.048 tokens: payloads mas largos se truncan y pueden perder la parte factual.
- La calibracion de probabilidades depende de la temperatura publicada (1.0010); sin aplicarla, los umbrales pueden desviarse.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos de los datasets de entrenamiento citados.
- El modelo esta fechado en 2026 y su ecosistema (transformers >=4.48.0) debe verificarse en el momento del despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/factcheck-gate-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo
- Suite de guardrails (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset de enrutamiento: https://huggingface.co/datasets/Tamarillo/factcheck-gate-boundary-2026
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Variante small: https://huggingface.co/Tamarillo/factcheck-gate-guard-small
- Variante base: https://huggingface.co/Tamarillo/factcheck-gate-guard-base
- Clasificador de referencia: https://huggingface.co/vllm-sr/mmbert32k-factcheck-classifier-merged

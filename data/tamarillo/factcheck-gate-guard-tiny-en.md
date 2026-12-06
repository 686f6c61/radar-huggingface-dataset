# Tamarillo/factcheck-gate-guard-tiny-en

## Resumen

Tamarillo/factcheck-gate-guard-tiny-en es un clasificador binario de texto disenado como puerta de enrutamiento ("gate") para decidir si una consulta enviada a un LLM requiere verificacion factual o no. Lo desarrolla el usuario independiente Tamarillo y se publica bajo licencia Apache-2.0. Su funcion es actuar como filtro previo: si la consulta es de tipo factual, se activa la recuperacion o verificacion (RAG, fact-checking); si es matematica pura, codigo o creativa, se omite ese coste. Devuelve dos etiquetas: `NO_FACT_CHECK_NEEDED` y `FACT_CHECK_NEEDED`.

El modelo es un encoder ModernBERT muy pequeno (32,0 M de parametros) construido sobre el backbone jhu-clsp/ettin-encoder-32m, con una ventana de contexto de 2.048 tokens. Su interes actual reside en su eficiencia: segun la model card, alcanza 7,6 ms por inferencia en CPU con cuantizacion INT8 ONNX y ofrece paridad de argumento maximo del 100 % frente a FP32. Esta pensado para entornos de borde y navegador (transformers.js, WASM), sin `trust_remote_code`.

Se presenta como sustituto directo de clasificadores mas grandes como vllm-sr/mmbert32k-factcheck-classifier-merged (307,5 M de parametros), con la promesa de reducir falsos positivos en consultas de codigo y matematicas. Solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (ModernBertForSequenceClassification), encoder transformer |
| Parametros totales | 32.031.746 (32,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32, FP16 (ONNX, 61,3 MB) e INT8 (ONNX, 86,8 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (model.onnx, model_fp16.onnx, model_int8.onnx) |

## Arquitectura y entrenamiento

El modelo parte del encoder jhu-clsp/ettin-encoder-32m, una variante ultraligera de la familia ModernBERT, y anade una cabeza de clasificacion de secuencias estandar. No requiere codigo remoto ni PEFT: es un `ModernBertForSequenceClassification` convencional cargable con `transformers>=4.48.0`. Tiene un contexto maximo de 2.048 tokens, suficiente para prompts multi-turno de longitud moderada.

El entrenamiento se realizo sobre una mezcla de datasets publicos y uno propio: Tamarillo/factcheck-gate-boundary-2026 (30.006 ejemplos de entrenamiento y 4.868 de validacion, prompts de enrutamiento con permisos comerciales), vllm-sr/fact-check-classification-dataset, OpenAssistant/oasst1, nvidia/HelpSteer2, microsoft/orca-math-word-problems-200k e ise-uiuc/Magicoder-OSS-Instruct-75K. La model card no detalla el numero total de tokens ni si hubo RLHF o DPO; se trata de un clasificador supervisado, no de un modelo generativo. Incluye un fichero `calibration.json` con temperatura de calibracion (1,0010 en el ejemplo) para ajustar las probabilidades.

## Capacidades

- Clasificacion binaria de intencion: distingue si una consulta requiere verificacion factual (`FACT_CHECK_NEEDED`) o no (`NO_FACT_CHECK_NEEDED`).
- Deteccion de consultas de codigo y matematicas para evitar verificaciones innecesarias (falsos positivos del 0,42 % segun la model card).
- Enrutamiento semantico previo a pipelines RAG o de fact-checking.
- Guardarrail para agentes: evita activar recuperacion costosa en pasos que no la necesitan.
- Resistencia a prompts multi-turno largos (hasta 1.400-1.900 tokens evaluados con Macro-F1 de 0,9900).
- Inferencia en navegador mediante transformers.js y WASM.
- No soporta tool calling, generacion de texto, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento previo a RAG: colocar el gate delante de un pipeline de recuperacion para que solo las consultas factuales disparen busquedas vectoriales, reduciendo coste y latencia en produccion.
- Guardarrail de agentes: en un bucle de agente multi-paso, decidir en cada paso si hace falta verificar un dato antes de responder, evitando llamadas a herramientas de verificacion en pasos de calculo o codigo.
- Atencion al cliente automatizada: filtrar consultas de usuarios para derivar solo las que contienen afirmaciones verificables al modulo de comprobacion, manteniendo respuestas rapidas en el resto.
- Asistente de programacion: descartar rapidamente prompts de generacion de codigo del flujo de fact-checking, gracias a su baja tasa de falsos positivos en codigo y matematicas.
- Ejecucion en el borde o navegador: integrar el modelo INT8 ONNX (7,6 ms en CPU) en una extension o web app que clasifique localmente sin enviar el prompt a un servidor.
- Moderacion y control de calidad de respuestas: clasificar afirmaciones generadas por un LLM antes de publicarlas, marcando las que requieren verificacion humana o automatica.
- Sustitucion de clasificadores pesados: reemplazar un gate de 307 M de parametros por este de 32 M en entornos con restricciones de memoria o latencia.

## Benchmarks y rendimiento

Resultados publicados en la model card (no verificados de forma independiente):

| Metrica | tiny-en v2 | vllm-sr/mmbert32k (referencia) |
|---|---|---|
| Recall en SimpleQA + FRAMES | 98,92 % | 93,17 % |
| Macro-F1 en multi-turno sintetico (1.400-1.900 tokens) | 0,9900 | 0,5015 |
| Macro-F1 en ood_real_mixed | 0,9906 | 0,9519 |
| AUC en ood_real_mixed | 0,9997 | 0,9839 |
| Falsos positivos en matematicas/codigo | 0,42 % | 1,83 % |
| OOD-2 Mean AUC | 0,9748 | no disponible |
| Latencia CPU @ 64 tokens (INT8) | 7,64 ms | no disponible |
| Parametros | 32,0 M | 307,5 M |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32; el modelo completo ocupa unos 0,8 GB en el repositorio y el ONNX INT8 pesa 86,8 MB.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna; tambien funciona en CPU sin GPU.
- GPU recomendadas: no requiere GPU dedicada; para lotes grandes, una RTX 4090 o A100 aportan margen de sobra.
- Opciones de despliegue: transformers (pipeline), ONNX Runtime (CPU/GPU), transformers.js en navegador, text-embeddings-inference (segun tags), vLLM no aplica por ser clasificador.
- Latencia: 7,64 ms por inferencia en CPU con INT8 a 64 tokens; 21,0 ms para la variante small y 53,6 ms para la base en FP32, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | F1 OOD real | FPR mate/codigo | Licencia |
|---|---|---|---|---|---|---|
| factcheck-gate-guard-tiny-en (este) | 32,0 M | 2.048 | Ingles | 0,9906 | 0,42 % | Apache-2.0 |
| Tamarillo/factcheck-gate-guard-small | 140,6 M | no disponible | 14+ idiomas | 0,9894 | 0,83 % | Apache-2.0 |
| Tamarillo/factcheck-gate-guard-base | 307,5 M | no disponible | 14+ idiomas | 0,9906 | 0,83 % | Apache-2.0 |
| vllm-sr/mmbert32k-factcheck-classifier-merged | 307,5 M | 32K (segun nombre) | no disponible | 0,9519 | 1,83 % | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; las consultas en otros idiomas pueden clasificarse de forma incorrecta.
- Es un clasificador binario, no genera respuestas ni verifica hechos por si mismo: solo decide si conviene verificar.
- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente.
- Ventana de contexto limitada a 2.048 tokens; prompts mas largos se truncan y pueden perder informacion relevante.
- Riesgo de sesgo heredado de los datasets de entrenamiento (oasst1, HelpSteer2, etc.), no cuantificado en la model card.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene validar el rendimiento en el dominio propio antes de desplegarlo en produccion.
- El umbral de decision (0,50 en el ejemplo) puede requerir calibracion con `calibration.json` segun el caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/factcheck-gate-guard-tiny-en
- Dataset propio: https://huggingface.co/datasets/Tamarillo/factcheck-gate-boundary-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo
- Variante small: https://huggingface.co/Tamarillo/factcheck-gate-guard-small
- Variante base: https://huggingface.co/Tamarillo/factcheck-gate-guard-base
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Clasificador de referencia: https://huggingface.co/vllm-sr/mmbert32k-factcheck-classifier-merged

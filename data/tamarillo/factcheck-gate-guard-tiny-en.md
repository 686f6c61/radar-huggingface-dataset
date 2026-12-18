# Tamarillo/factcheck-gate-guard-tiny-en

## Resumen

Tamarillo/factcheck-gate-guard-tiny-en es un clasificador binario de texto en inglés, con arquitectura ModernBERT y 32 millones de parámetros, desarrollado por Tamarillo. Su función es actuar como puerta de enrutamiento ("gate") en pipelines de agentes y sistemas RAG: decide si un prompt requiere verificación factual (`FACT_CHECK_NEEDED`) o si puede saltarse la recuperación y comprobación (`NO_FACT_CHECK_NEEDED`), evitando costes innecesarios en consultas de matemáticas, código o creatividad.

El modelo se presenta como sustituto directo de clasificadores como `vllm-sr/mmbert32k-factcheck-classifier-merged` y `vllm-sr/halugate-sentinel`, con una ventana de contexto de 2.048 tokens y licencia Apache-2.0. Su relevancia actual radica en que ofrece un equilibrio poco habitual entre tamaño reducido (32M, unas 9,6 veces menos parámetros que su alternativa de referencia de 307,5M), latencia muy baja (7,6 ms en CPU con ONNX INT8) y una tasa de falsos positivos en prompts de código y matemáticas del 0,42 %.

Se distribuye en formatos PyTorch (safetensors) y ONNX (FP32, FP16 e INT8), con soporte para `transformers.js` y despliegue en navegador vía WASM, lo que facilita su integración en entornos de borde y en guardarraíles de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), clase `ModernBertForSequenceClassification` |
| Parametros totales | 32.031.746 (32,0M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32, FP16 (61,3 MB) e INT8 (86,8 MB en ONNX) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (FP32, FP16, INT8) |

## Arquitectura y entrenamiento

El modelo parte del backbone `jhu-clsp/ettin-encoder-32m`, un encoder ModernBERT de 32 millones de parámetros, y se ajusta como clasificador binario de secuencias con dos etiquetas: `0: NO_FACT_CHECK_NEEDED` y `1: FACT_CHECK_NEEDED`. No requiere `trust_remote_code` ni PEFT, y funciona con `transformers>=4.48.0` de forma estándar.

El entrenamiento utiliza varios conjuntos de datos: el corpus propio `Tamarillo/factcheck-gate-boundary-2026` (30.006 ejemplos de entrenamiento y 4.868 de validación), `vllm-sr/fact-check-classification-dataset`, y datos de instrucciones y razonamiento como `OpenAssistant/oasst1`, `nvidia/HelpSteer2`, `microsoft/orca-math-word-problems-200k` e `ise-uiuc/Magicoder-OSS-Instruct-75K`, orientados a enseñar al modelo a distinguir consultas factuales de prompts de código, matemáticas o creatividad. La model card menciona una calibración de temperatura con factor 1,0010 (`calibration.json`) para ajustar las probabilidades de salida. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación binaria de prompts en inglés: determina si una consulta requiere verificación factual o no.
- Detección de consultas factuales con alta sensibilidad (recall del 98,92 % en SimpleQA + FRAMES según la model card).
- Filtrado de prompts de código, matemáticas y creatividad para evitar recuperación innecesaria (tasa de falsos positivos del 0,42 % en código y matemáticas).
- Inmunidad a payloads multi-turno largos: mantiene un Macro-F1 de 0,9900 en entradas sintéticas de 1.400 a 1.900 tokens.
- Integración como guardarraíl en agentes y routers semánticos (`agent-guardrails`, `semantic-router`, `llm-routing`).
- Despliegue en navegador mediante `transformers.js` y ONNX WASM.
- No dispone de capacidades generativas, de visión, audio ni tool calling: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento previo en pipelines RAG: antes de lanzar una búsqueda vectorial o una llamada a un verificador externo, el modelo decide si el prompt es factual; si no lo es, se ahorra la recuperación y la latencia asociada.
- Guardarraíl de agentes LLM: integrado como paso previo en un agente, evita que consultas de código o matemáticas disparen herramientas de búsqueda web o verificación, reduciendo costes de API y tiempo de respuesta.
- Filtrado en sistemas de atención al cliente automatizada: clasifica las consultas entrantes para derivar solo las que contienen afirmaciones verificables a un módulo de comprobación de hechos, manteniendo el resto en el flujo conversacional normal.
- Detección de alucinaciones en producción: como primera etapa de un pipeline de verificación, marca las respuestas o consultas que requieren contraste con fuentes antes de mostrarlas al usuario.
- Ejecución en el navegador con `transformers.js`: el modelo ONNX FP16 de 61,3 MB puede ejecutarse íntegramente en el cliente para clasificar prompts antes de enviarlos a un backend, útil en aplicaciones web con requisitos de privacidad.
- Despliegue en dispositivos de borde: con 7,6 ms por inferencia en CPU (INT8, 64 tokens), es adecuado para gateways en Raspberry Pi o contenedores ligeros que necesiten filtrar tráfico antes de escalar a modelos mayores.
- Sustitución directa de clasificadores más pesados: reemplaza a `vllm-sr/mmbert32k-factcheck-classifier-merged` (307,5M) en infraestructuras con restricciones de memoria o latencia, manteniendo o mejorando métricas de recall y F1 según la model card.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (no verificados de forma independiente):

| Metrica | tiny-en v2 | vllm-sr/mmbert32k | small (140,6M) | base (307,5M) |
|---|---|---|---|---|
| Real Mixed OOD F1 | 0,9906 | 0,9519 | 0,9894 | 0,9906 |
| Math/Code FPR | 0,42 % | 1,83 % | 0,83 % | 0,83 % |
| OOD-2 Mean F1 | 0,9246 | no disponible | 0,9668 | 0,9739 |
| OOD-2 Mean AUC | 0,9748 | 0,9839 | 0,9979 | 0,9972 |
| Recall SimpleQA + FRAMES | 98,92 % | 93,17 % | no disponible | no disponible |
| Macro-F1 multi-turno (1.400–1.900 tok) | 0,9900 | 0,5015 | no disponible | no disponible |
| Latencia CPU @ 64 tok | 7,6 ms (INT8) | no disponible | 21,0 ms (INT8) | 53,6 ms (FP32) |

La model card también indica una paridad de argmax del 100 % entre las versiones ONNX FP32, FP16 e INT8, con una diferencia máxima de probabilidad de 0,01445 en entradas cortas y 0,02215 a 2.048 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (32M parámetros, aproximadamente 128 MB de pesos más activaciones); en FP16 alrededor de 61,3 MB de pesos; en INT8 ONNX 86,8 MB de fichero.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo no está pensado para GPUs de gran formato como A100 o H100, sino para CPU y dispositivos de borde.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, integradas) y en CPU sin aceleración dedicada.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (CPU, edge, GPU), `transformers.js` para navegador, Text Embeddings Inference (etiqueta `text-embeddings-inference`), y el SDK Python `tamarillo-guardrails` con integraciones NeMo/MCP.
- Latencia y throughput estimados: 7,64 ms por inferencia en CPU con ONNX INT8 a 64 tokens; 21,0 ms para la variante small y 53,6 ms para la base en FP32, según la model card.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Contexto | Idiomas | Licencia | OOD F1 | FPR math/code |
|---|---|---|---|---|---|---|---|
| Tamarillo/factcheck-gate-guard-tiny-en | ettin-encoder-32m | 32,0M | 2.048 | Inglés | Apache-2.0 | 0,9906 | 0,42 % |
| Tamarillo/factcheck-gate-guard-small | mmBERT-small | 140,6M | no disponible | 14+ idiomas | Apache-2.0 | 0,9894 | 0,83 % |
| Tamarillo/factcheck-gate-guard-base | mmBERT-base | 307,5M | no disponible | 14+ idiomas | Apache-2.0 | 0,9906 | 0,83 % |
| vllm-sr/mmbert32k-factcheck-classifier-merged | mmBERT | 307,5M | no disponible | no disponible | no disponible | 0,9519 | 1,83 % |

El modelo tiny-en sacrifica cobertura multilingüe y algo de rendimiento OOD-2 frente a las variantes small y base de la misma familia, a cambio de un tamaño 4,4 veces menor que small y 9,6 veces menor que base, y de una latencia en CPU notablemente inferior.

## Limitaciones y advertencias

- Solo soporta inglés: los prompts en otros idiomas pueden clasificarse incorrectamente o con menor fiabilidad.
- Ventana de contexto limitada a 2.048 tokens; entradas más largas se truncan, lo que puede degradar la clasificación en conversaciones extensas.
- Es un clasificador binario, no un verificador de hechos: no comprueba la veracidad de una afirmación, solo decide si conviene verificarla.
- Riesgo de falsos negativos en consultas factuales formuladas de forma indirecta o ambigua, lo que podría saltarse verificaciones necesarias.
- Los benchmarks y métricas proceden exclusivamente de la model card del autor y no se han validado de forma independiente.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo base `jhu-clsp/ettin-encoder-32m` debe revisarse por si impone condiciones adicionales.
- El modelo tiene un uso muy especializado: no debe emplearse para tareas generativas ni como sustituto de un LLM.
- La calibración de probabilidades depende de aplicar el factor de temperatura indicado (1,0010); sin él, los umbrales de decisión pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/factcheck-gate-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo
- Suite de guardarraíles (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Corpus de entrenamiento: https://huggingface.co/datasets/Tamarillo/factcheck-gate-boundary-2026
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m

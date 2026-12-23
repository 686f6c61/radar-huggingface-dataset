# Tamarillo/factcheck-gate-guard-small

## Resumen

Tamarillo/factcheck-gate-guard-small es un clasificador binario de texto basado en ModernBERT (backbone `jhu-clsp/mmBERT-small`) que decide si un prompt requiere verificacion factual o puede saltarse ese paso. Su etiqueta de salida es `FACT_CHECK_NEEDED` frente a `NO_FACT_CHECK_NEEDED`, y esta pensado como puerta de enrutamiento en pipelines de agentes y sistemas RAG: evita lanzar recuperacion o verificacion costosa en prompts de matematicas, codigo o creacion, manteniendo un recall alto sobre consultas factuales.

Lo desarrolla Tamarillo y se distribuye bajo licencia Apache 2.0, sin necesidad de `trust_remote_code`. El modelo tiene 140,6 millones de parametros, una ventana de 2.048 tokens y soporte para 14 idiomas (en, es, fr, de, pt, it, ja, zh, ru, ko, ar, pl, nl, tr). Se publica como `ModernBertForSequenceClassification` estandar en `transformers` (>= 4.48.0), con pesos safetensors y variantes ONNX en FP32, FP16 e INT8 selectivo.

Su relevancia actual radica en que propone un reemplazo directo de una linea para `vllm-sr/mmbert32k-factcheck-classifier-merged` y `vllm-sr/halugate-sentinel`, con un coste de inferencia en CPU de 21 ms por prompt de 64 tokens en INT8, lo que permite filtrar trafico a gran escala antes de invocar modelos generativos o motores de recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para clasificacion de secuencias |
| Parametros totales | 140.642.306 (~140,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32, FP16, INT8 selectivo (ONNX) |
| Idiomas soportados | en, es, fr, de, pt, it, ja, zh, ru, ko, ar, pl, nl, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (FP32, FP16, INT8) |
| Modelo base | jhu-clsp/mmBERT-small |
| Pipeline | text-classification |
| Etiquetas | `0: NO_FACT_CHECK_NEEDED`, `1: FACT_CHECK_NEEDED` |
| Tamano del repositorio | 3,7 GB |
| Dependencias | `transformers>=4.48.0`, sin `trust_remote_code` |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de la familia `mmBERT-small` (140,6 M de parametros) adaptado a clasificacion binaria mediante una cabeza de `ModernBertForSequenceClassification` con dos clases. La ventana de contexto es de 2.048 tokens, suficiente para prompts multi-turno de agentes y payloads sinteticos de routing. No se trata de un modelo generativo: no produce texto, solo una probabilidad de que el prompt necesite verificacion factual.

El entrenamiento combina varios datasets publicos y propios: `Tamarillo/factcheck-gate-boundary-2026` (30.006 ejemplos de entrenamiento y 4.868 de validacion), `vllm-sr/fact-check-classification-dataset`, `OpenAssistant/oasst1`, `nvidia/HelpSteer2`, `microsoft/orca-math-word-problems-200k` e `ise-uiuc/Magicoder-OSS-Instruct-75K`. La model card menciona una calibracion de temperatura con `calibration.json` (valor 0,9566) para ajustar las probabilidades de salida. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO.

Entre las innovaciones destacables, la model card cita tres variantes ONNX verificadas en paridad (FP32, FP16 de 268,7 MB e INT8 selectivo de 417,1 MB) con una diferencia maxima de probabilidad de 0,00615 en prompts cortos y 0,01530 a 2.048 tokens. El INT8 alcanza 21,00 ms en CPU a 64 tokens, 1,30 veces mas rapido que FP32 (27,29 ms).

## Capacidades

- Clasificacion binaria de prompts: decide entre `FACT_CHECK_NEEDED` y `NO_FACT_CHECK_NEEDED`.
- Deteccion de afirmaciones verificables (claim detection) y enrutamiento semantico.
- Guardrail para agentes: filtra prompts antes de invocar retrieval o verificacion.
- Soporte multilingue en 14 idiomas, con evaluacion especifica en 9 idiomas no ingleses de TyDiQA.
- Manejo de payloads multi-turno de agente de hasta 2.048 tokens (Macro-F1 de 1,0000 en un conjunto sintetico de 300 ejemplos).
- No genera texto, no razona, no ejecuta tool calling ni tiene modo de pensamiento; su unica salida es una etiqueta y una puntuacion.
- No tiene capacidades de vision, audio ni codigo generativo.

## Casos de uso

- Enrutamiento previo en pipelines RAG: el modelo decide si un prompt del usuario requiere recuperacion documental antes de invocar el LLM generativo, ahorrando llamadas al retriever en consultas de codigo o matematicas.
- Guardrail de agentes en produccion: integrado como paso previo a herramientas de busqueda o verificacion, evita que el agente gaste presupuesto en comprobar hechos en prompts puramente creativos o de calculo.
- Filtrado de trafico en API de LLM: al ejecutarse en 21 ms en CPU con INT8, puede desplegarse delante de un endpoint para clasificar peticiones a gran volumen sin consumir GPU.
- Moderacion de consultas factuales en atencion al cliente: detecta preguntas sobre datos verificables (politicas, cifras, normativa) para derivarlas a un flujo con verificacion frente a respuestas libres.
- Deteccion de alucinaciones en cadenas de agentes: aplicado a las afirmaciones intermedias de un agente multi-paso, marca que pasos requieren comprobacion externa.
- Clasificacion multilingue en entornos internacionales: con 14 idiomas soportados, enruta consultas en espanol, frances, aleman, japones, arabe, etc. con la misma puerta.
- Demo en navegador y edge: la variante `tiny-en` corre en WASM local; la `small` puede ejecutarse en CPU de servidor o dispositivos edge con ONNX Runtime.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| OOD-2 Mean ROC-AUC | 0,9979 |
| OOD-2 Mean Macro-F1 | 0,9668 |
| ood_real_mixed Macro-F1 | 0,9894 |
| ood_real_mixed ROC-AUC | 0,9994 |
| Falsos positivos en math/code | 0,83 % |
| Recall en SimpleQA + FRAMES | 99,17 % |
| AUC multilingue (9 idiomas TyDiQA vs Aya) | 0,9964 |
| Macro-F1 multilingue | 0,9443 |
| Macro-F1 en payloads multi-turno de 2.048 tokens | 1,0000 |
| Latencia CPU INT8 @ 64 tokens | 21,00 ms |
| Latencia CPU FP32 @ 64 tokens | 27,29 ms |
| Delta maximo de probabilidad INT8 vs FP32 | 0,00615 (corto) / 0,01530 (2.048 tok) |

Comparacion con modelos de la misma familia y con el modelo al que sustituye:

| Modelo | Parametros | Idiomas | Real Mixed OOD F1 | Math/Code FPR | OOD-2 Mean (F1 / AUC) | CPU @ 64 tok |
|---|---|---|---|---|---|---|
| Tamarillo/factcheck-gate-guard-tiny-en | 32,0 M | Ingles | 0,9906 | 0,42 % | 0,9246 / 0,9748 | 7,6 ms (INT8) |
| Tamarillo/factcheck-gate-guard-small | 140,6 M | 14+ | 0,9894 | 0,83 % | 0,9668 / 0,9979 | 21,0 ms (INT8) |
| Tamarillo/factcheck-gate-guard-base | 307,5 M | 14+ | 0,9906 | 0,83 % | 0,9739 / 0,9972 | 53,6 ms (FP32) |
| vllm-sr/mmbert32k-factcheck-classifier-merged | no disponible | no disponible | no disponible | no disponible | AUC 0,9596 | no disponible |

## Requisitos de hardware

- VRAM estimada: el modelo completo en FP32 ocupa aproximadamente 560 MB de pesos; en FP16 unos 280 MB; el ONNX INT8 selectivo pesa 417,1 MB en disco.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100). El modelo es lo bastante pequeno para ejecutarse tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; tambien en CPU de servidor con ONNX Runtime.
- Opciones de despliegue: `transformers` (pipeline y `AutoModelForSequenceClassification`), ONNX Runtime (CPU, edge y GPU), Text Embeddings Inference (segun los tags del Hub), y el SDK Python `tamarillo-guardrails` con integraciones NeMo y MCP.
- Latencia y throughput: 21,00 ms por prompt de 64 tokens en CPU con INT8; 27,29 ms en FP32. No se han publicado cifras de throughput en GPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tamarillo/factcheck-gate-guard-small | 140,6 M | 2.048 | 14 | Apache 2.0 | Clasificador binario de fact-check routing |
| Tamarillo/factcheck-gate-guard-tiny-en | 32,0 M | no disponible | Ingles | Apache 2.0 | Version reducida, solo ingles |
| Tamarillo/factcheck-gate-guard-base | 307,5 M | no disponible | 14+ | Apache 2.0 | Version base, mayor coste en CPU |
| vllm-sr/mmbert32k-factcheck-classifier-merged | no disponible | no disponible | no disponible | no disponible | Clasificador al que reemplaza (AUC 0,9596 segun la model card) |
| vllm-sr/halugate-sentinel | no disponible | no disponible | no disponible | no disponible | Clasificador al que reemplaza |

La model card posiciona a `small` como el punto medio de la familia: mas preciso que `tiny-en` en multilingue (OOD-2 Mean AUC 0,9979 frente a 0,9748) y mas rapido que `base` en CPU (21,0 ms frente a 53,6 ms), con F1 comparable en `ood_real_mixed` (0,9894 frente a 0,9906).

## Limitaciones y advertencias

- El modelo solo clasifica; no verifica hechos ni genera texto. Su salida es una probabilidad, y un falso positivo implica gasto innecesario en retrieval, mientras que un falso negativo deja pasar una consulta factual sin comprobacion.
- La model card reporta un 0,83 % de falsos positivos en prompts de matematicas y codigo; en produccion conviene ajustar el umbral (0,50 por defecto) segun el coste relativo de cada error.
- La evaluacion multilingue se basa en 9 idiomas de TyDiQA; el rendimiento en los 14 idiomas declarados puede variar y no se detalla por idioma.
- La ventana de 2.048 tokens limita el analisis de prompts muy largos; los payloads por encima de esa longitud se truncan.
- No se documentan sesgos especificos ni analisis de robustez frente a prompt injection o adversariales.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar los terminos de los datasets de entrenamiento (algunos como `OpenAssistant/oasst1` o `nvidia/HelpSteer2` tienen condiciones propias que pueden afectar a la redistribucion de datos derivados).
- No se han publicado datos de calibracion fuera del valor de temperatura (0,9566); la fiabilidad de las probabilidades en dominios muy distintos al de entrenamiento no esta garantizada.
- El repositorio ocupa 3,7 GB, principalmente por las variantes ONNX; en despliegues con poco espacio conviene descargar solo el formato necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/factcheck-gate-guard-small
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo
- Suite de guardrails (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset propio: https://huggingface.co/datasets/Tamarillo/factcheck-gate-boundary-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Variante tiny-en: https://huggingface.co/Tamarillo/factcheck-gate-guard-tiny-en
- Variante base: https://huggingface.co/Tamarillo/factcheck-gate-guard-base

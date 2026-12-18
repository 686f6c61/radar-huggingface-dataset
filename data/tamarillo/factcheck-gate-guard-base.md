# Tamarillo/factcheck-gate-guard-base

## Resumen

Tamarillo/factcheck-gate-guard-base es un clasificador binario de texto basado en ModernBERT, desarrollado por Tamarillo, que decide si un prompt requiere verificacion factual ("FACT_CHECK_NEEDED") o si puede responderse sin recuperacion externa ("NO_FACT_CHECK_NEEDED"). Su proposito es actuar como puerta de enrutamiento (gate) en pipelines de LLM y agentes: evita lanzar costosos pasos de retrieval o verificacion en prompts de matematicas, codigo o creatividad, manteniendo una alta tasa de deteccion en consultas factuales.

El modelo deriva de jhu-clsp/mmBERT-base, cuenta con 307,5 millones de parametros y una ventana de contexto de 2.048 tokens. Soporta 14 idiomas (ingles, espanol, frances, aleman, portugues, italiano, japones, chino, ruso, coreano, arabe, polaco, neerlandes y turco) y se distribuye bajo licencia Apache-2.0, con pesos en safetensors y ONNX (FP32 y FP16), sin requerir `trust_remote_code`.

Su relevancia actual radica en que funciona como sustituto directo en una linea de clasificadores previos como `vllm-sr/mmbert32k-factcheck-classifier-merged` y `vllm-sr/halugate-sentinel`, reduciendo falsos disparos en prompts de codigo y matematicas y ofreciendo un rendimiento equilibrado en entornos multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para clasificacion de secuencias |
| Parametros totales | 307.531.778 (~307,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32 y FP16 en ONNX; INT8 no incluido (descartado por deriva de paridad a 2.048 tokens) |
| Idiomas soportados | 14: en, es, fr, de, pt, it, ja, zh, ru, ko, ar, pl, nl, tr |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 307,5 millones de parametros, inicializado desde `jhu-clsp/mmBERT-base` y adaptado como clasificador binario mediante `ModernBertForSequenceClassification`. La etiqueta 0 corresponde a `NO_FACT_CHECK_NEEDED` y la 1 a `FACT_CHECK_NEEDED`. No emplea parametros LoRA ni requiere PEFT en inferencia; funciona con `transformers>=4.48.0` de forma estandar.

El entrenamiento se realizo sobre una mezcla de datasets publicos y propios: `Tamarillo/factcheck-gate-boundary-2026` (30.006 ejemplos de entrenamiento y 4.868 de validacion), `vllm-sr/fact-check-classification-dataset`, `OpenAssistant/oasst1`, `nvidia/HelpSteer2`, `microsoft/orca-math-word-problems-200k` e `ise-uiuc/Magicoder-OSS-Instruct-75K`. La model card no detalla el numero total de tokens vistos ni si se aplico RLHF o DPO. Si se publica una calibracion de temperatura (`calibration.json`, T=1,0206) para ajustar las probabilidades de salida, y se reporta un ECE de validacion de 0,0122.

## Capacidades

- Clasificacion binaria de prompts en dos etiquetas: `FACT_CHECK_NEEDED` y `NO_FACT_CHECK_NEEDED`.
- Deteccion de consultas factuales que requieren verificacion o recuperacion externa, con un recall reportado del 99,42 % en consultas factuales dificiles.
- Enrutamiento semantico para reducir falsos positivos en prompts de codigo, matematicas y generacion creativa (tasa de falsos disparos del 0,83 % en codigo y matematicas).
- Soporte multilingue en 14 idiomas con un Macro-F1 de 0,9572 y AUC de 0,9955 en el conjunto multilingue de enrutamiento.
- Funciona como guardrail de agentes y routers de LLM dentro de pipelines de orquestacion.
- No genera texto, no razona ni ejecuta tool calling: es un clasificador puro de entrada.
- Inferencia en CPU y GPU mediante PyTorch o ONNX Runtime, con paridad numerica verificada entre FP32 y FP16.

## Casos de uso

- Enrutamiento previo a RAG en asistentes conversacionales: el gate clasifica cada prompt y, si devuelve `NO_FACT_CHECK_NEEDED`, omite el paso de recuperacion vectorial y la verificacion, ahorrando latencia y coste de API en consultas de codigo o matematicas.
- Guardrail en agentes autonomos: antes de ejecutar una herramienta de busqueda o verificacion, el agente consulta al gate para decidir si la accion es necesaria, reduciendo llamadas innecesarias en cadenas multi-paso.
- Moderacion de pipelines de generacion de codigo: integrado en un CI/CD o asistente de programacion, evita que el sistema lance comprobaciones factuales sobre prompts como "escribe una funcion en Python", gracias a su baja tasa de falsos disparos en codigo.
- Clasificacion de consultas en atencion al cliente: con 2.048 tokens de contexto y soporte para 14 idiomas, puede procesar conversaciones multi-turno y decidir si la consulta del usuario requiere acceso a una base de conocimiento factual.
- Filtrado previo en sistemas de QA sobre documentacion tecnica: identifica preguntas sobre normativas o especificaciones (por ejemplo, RFC) que deben pasar por verificacion, y descarta consultas de resolucion de problemas matematicos o creativos.
- Despliegue en el borde (edge) con ONNX: el modelo FP16 de 587,1 MB y el FP32 de 1.173,7 MB permiten ejecutar el gate en CPU (53,6 ms a 64 tokens en FP32) dentro de servicios ligeros o entornos sin GPU.
- Investigacion sobre deteccion de alucinaciones: sirve como componente de referencia para construir sistemas que decidan cuando verificar afirmaciones generadas por un LLM, con metricas publicadas de recall y FPR.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| OOD-2 Mean Macro-F1 (media de ood_real_mixed y ood_multilingual_routing) | 0,9739 |
| OOD-2 Mean AUC | 0,9972 |
| ood_real_mixed Macro-F1 | 0,9906 |
| ood_real_mixed AUC | 0,9990 |
| Recall en consultas factuales dificiles | 99,42 % |
| FPR en matematicas y codigo | 0,83 % |
| Macro-F1 multilingue (enrutamiento) | 0,9572 |
| AUC multilingue | 0,9955 |
| Macro-F1 en Hybrid Boundary (n=60) | 1,0000 |
| Macro-F1 en 2K Multi-Turn sintetico (n=300) | 1,0000 |
| ECE de validacion | 0,0122 |
| Latencia CPU a 64 tokens (FP32 ONNX) | 53,58 ms |
| Deriva maxima FP16 vs FP32 | 0,00002 (corto) / 0,00006 (2.048 tokens) |

Comparado con `vllm-sr/mmbert32k-factcheck-classifier-merged` (OOD-2 Mean 0,8884; recall factual 93,17 %; F1 multilingue con +13,2 pp de diferencia a favor del modelo de Tamarillo), el modelo mejora en todas las metricas reportadas. Frente a la version v1 de la misma familia (OOD-2 Mean 0,9429), la v2 reduce los falsos disparos en codigo y matematicas 13 veces (de 10,83 % a 0,83 %).

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 1,2 GB de pesos mas activaciones; en FP16, unos 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP32 (GTX 1650, RTX 3060 y superiores); en FP16 cabe en GPUs de gama baja como RTX 3050 o T4.
- Cabe en GPU de consumo: si, en cualquier GPU moderna con 2 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (CPU, edge o GPU), Text Embeddings Inference (compatible segun los tags del repo) y endpoints compatibles del Hub.
- Latencia y throughput: 53,58 ms en CPU a 64 tokens con ONNX FP32; la version `small` de la misma familia reporta 21,0 ms con INT8, pero este repositorio no incluye INT8 por problemas de paridad a 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | OOD-2 Mean F1 | FPR codigo/mates | Licencia | ONNX |
|---|---|---|---|---|---|---|---|
| Tamarillo/factcheck-gate-guard-base (este) | 307,5 M | 2.048 | 14 | 0,9739 | 0,83 % | Apache-2.0 | FP32 + FP16 |
| Tamarillo/factcheck-gate-guard-small | 140,6 M | no disponible | 14+ | 0,9668 | 0,83 % | Apache-2.0 | FP32 + FP16 + INT8 |
| Tamarillo/factcheck-gate-guard-tiny-en | 32,0 M | no disponible | ingles | 0,9246 | 0,42 % | Apache-2.0 | FP32 + FP16 + INT8 |
| vllm-sr/mmbert32k-factcheck-classifier-merged | 307,5 M | no disponible | no disponible | 0,8884 | no disponible | no disponible | no disponible |
| vllm-sr/halugate-sentinel | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un clasificador binario: no genera respuestas ni verifica hechos por si mismo, solo decide si hace falta verificacion.
- La ventana de contexto es de 2.048 tokens; prompts mas largos se truncan, lo que puede degradar la clasificacion en conversaciones extensas.
- El recall del 99,42 % y el FPR del 0,83 % corresponden a los conjuntos de evaluacion publicados por el autor; el rendimiento en dominios muy distintos (por ejemplo, jerga medica o legal) no esta garantizado.
- La cuantizacion INT8 se descarto por deriva de paridad a 2.048 tokens (0,093), por lo que no se recomienda forzar INT8 sin recalibracion.
- El modelo no incluye mecanismos de explicabilidad ni etiquetas de razonamiento; la salida es unicamente una probabilidad por clase.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene revisar las licencias de los datasets de entrenamiento (por ejemplo, HelpSteer2 y oasst1) si se requiere trazabilidad completa de datos.
- El numero de descargas y likes en el Hub es bajo (84 descargas, 0 likes en el momento de la consulta), lo que indica un modelo reciente con poca validacion independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/factcheck-gate-guard-base
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo
- Suite de guardrails (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset propio: https://huggingface.co/datasets/Tamarillo/factcheck-gate-boundary-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano small: https://huggingface.co/Tamarillo/factcheck-gate-guard-small
- Modelo hermano tiny-en: https://huggingface.co/Tamarillo/factcheck-gate-guard-tiny-en

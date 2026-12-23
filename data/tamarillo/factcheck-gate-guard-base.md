# Tamarillo/factcheck-gate-guard-base

## Resumen

Tamarillo/factcheck-gate-guard-base es un clasificador binario de texto basado en ModernBERT (jhu-clsp/mmBERT-base, 307,5 M de parametros) que decide si una consulta dirigida a un LLM requiere verificacion factual o puede responderse sin recuperacion ni comprobacion externa. El autor, Tamarillo, lo presenta como una puerta de enrutamiento ("fact-check gate") de una sola linea, con etiquetas `NO_FACT_CHECK_NEEDED` y `FACT_CHECK_NEEDED`, pensada para sustituir directamente a `vllm-sr/mmbert32k-factcheck-classifier-merged` y `vllm-sr/halugate-sentinel` sin `trust_remote_code`.

Su relevancia practica esta en el coste: filtrar en una etapa barata (decenas de milisegundos en CPU) las consultas de matematicas, codigo o creacion literaria evita lanzar pipelines de RAG o verificacion sobre prompts que no los necesitan. Segun la model card, reduce los falsos disparos en codigo y matematicas un 13x respecto a su version v1 (de 10,83 % a 0,83 %) manteniendo un recall de 99,42 % en consultas factuales dificiles, con 2.048 tokens de contexto y soporte para 14 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para clasificacion de secuencias, `ModernBertForSequenceClassification` |
| Parametros totales | 307.531.778 (~307,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | ONNX FP32 y ONNX FP16; INT8 no incluido (descartado por deriva de paridad a 2.048 tokens) |
| Idiomas soportados | en, es, fr, de, pt, it, ja, zh, ru, ko, ar, pl, nl, tr (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx`, `onnx/model_fp16.onnx`) |
| Modelo base | jhu-clsp/mmBERT-base |
| Pipeline | text-classification (binaria) |
| Tamano del repositorio | 6,2 GB |
| Descargas / likes | 113 / 0 |
| Creado / actualizado | 2026-11-25 / 2026-12-18 |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT multilingue afinado para clasificacion binaria de secuencias, con dos etiquetas: `0 = NO_FACT_CHECK_NEEDED` y `1 = FACT_CHECK_NEEDED`. No usa `trust_remote_code` ni PEFT: se carga con `AutoModelForSequenceClassification` estandar de `transformers >= 4.48.0`. Se publica una calibracion de temperatura (`calibration.json`, T = 1,0206) y una ECE de validacion de 0,0122.

El autor declara seis conjuntos de datos de entrenamiento: `Tamarillo/factcheck-gate-boundary-2026` (30.006 ejemplos de entrenamiento y 4.868 de validacion), `vllm-sr/fact-check-classification-dataset`, `OpenAssistant/oasst1`, `nvidia/HelpSteer2`, `microsoft/orca-math-word-problems-200k` e `ise-uiuc/Magicoder-OSS-Instruct-75K`. No se indica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un clasificador, lo habitual seria un ajuste supervisado con entropia cruzada, pero el dato no aparece en la informacion disponible. Como innovacion destacable, el autor reporta evaluaciones sobre conjuntos disjuntos por construccion (OOD-2, `ood_real_mixed` y `ood_multilingual_routing`), un diagnostico de frontera hibrida (n = 60) y un diagnostico sintetico multi-turno de 2.000 tokens (n = 300), con paridad verificada entre PyTorch y ONNX FP32/FP16.

## Capacidades

- Clasificacion binaria de intencion factual: determina si un prompt requiere verificacion externa.
- Deteccion de afirmaciones y consultas factuales ("claim detection") en 14 idiomas.
- Enrutamiento semantico para pipelines de RAG y verificacion: permite saltar la recuperacion en prompts de codigo, matematicas o creacion.
- Guardarrailes de agentes: actua como filtro previo en flujos multi-paso.
- Clasificacion por lotes con truncado a 2.048 tokens.
- Inferencia en CPU, edge y GPU mediante ONNX Runtime, y en `text-embeddings-inference` / endpoints compatibles.
- No genera texto, no razona de forma generativa y no tiene modo de pensamiento ni capacidades de vision o audio.

## Casos de uso

- Enrutamiento previo a RAG: ante cada consulta de usuario, el modelo decide en decenas de milisegundos si hay que invocar el recuperador; con un recall del 99,42 % en consultas factuales dificiles, el ahorro en coste de retrieval es directo sin riesgo apreciable de omitir verificaciones.
- Asistentes de programacion: los prompts de codigo se clasifican como `NO_FACT_CHECK_NEEDED` con una tasa de falsos positivos del 0,83 %, de modo que el asistente no desperdicia llamadas a buscadores ni a un segundo LLM verificador.
- Guardarrail de agentes con tool calling: antes de ejecutar una herramienta de busqueda web, el agente consulta la puerta y solo la invoca cuando el prompt contiene una afirmacion verificable.
- Atencion al cliente automatizada: las preguntas sobre politicas, plazos o datos de producto se marcan como factuales y se derivan al sistema de verificacion, mientras que las peticiones de redaccion o calculo pasan directamente al LLM generador.
- Moderacion de contenido factual en foros o comentarios: clasificacion por lotes de miles de mensajes en CPU para priorizar los que requieren comprobacion humana.
- Pipelines multilingues: al cubrir 14 idiomas, un unico modelo sirve para filtrar consultas en espanol, frances, aleman, japones, arabe, etc., sin mantener clasificadores por idioma.
- Evaluacion de alucinaciones en produccion: integrado en un sistema de observabilidad, marca las respuestas o consultas que deberian haberse contrastado contra una fuente.

## Benchmarks y rendimiento

Datos publicados en la model card (conjuntos disjuntos por construccion):

| Metrica | Valor |
|---|---|
| OOD-2 Mean Macro-F1 | 0,9739 |
| OOD-2 Mean AUC | 0,9972 |
| `ood_real_mixed` Macro-F1 | 0,9906 (AUC 0,9990) |
| `ood_multilingual_routing` Macro-F1 | 0,9572 (AUC 0,9955) |
| Recall en consultas factuales dificiles | 99,42 % |
| Falsos positivos en matematicas/codigo | 0,83 % |
| ECE de validacion | 0,0122 |
| Frontera hibrida (n = 60) Macro-F1 | 1,0000 |
| Multi-turno sintetico 2K (n = 300) Macro-F1 | 1,0000 |
| Latencia CPU a 64 tokens (ONNX FP32) | 53,58 ms |
| Paridad ONNX FP16 vs PyTorch | max Δp = 0,00002 (corto) / 0,00006 (2.048 tokens) |

Comparacion con modelos de la misma familia y con el modelo al que sustituye:

| Modelo | Parametros | Idiomas | OOD Real Mixed F1 | FPR math/code | OOD-2 Mean F1 / AUC | CPU @ 64 tok |
|---|---|---|---|---|---|---|
| factcheck-gate-guard-tiny-en | 32,0 M | ingles | 0,9906 | 0,42 % | 0,9246 / 0,9748 | 7,6 ms (INT8) |
| factcheck-gate-guard-small | 140,6 M | 14+ | 0,9894 | 0,83 % | 0,9668 / 0,9979 | 21,0 ms (INT8) |
| factcheck-gate-guard-base (este) | 307,5 M | 14+ | 0,9906 | 0,83 % | 0,9739 / 0,9972 | 53,6 ms (FP32) |
| vllm-sr/mmbert32k-factcheck-classifier-merged | 307,5 M | no disponible | no disponible | no disponible | 0,8884 (Mean F1) | no disponible |

## Requisitos de hardware

- VRAM estimada: unos 1,3 GB en FP32 y unos 0,7 GB en FP16 para los pesos; con activaciones y lotes pequenos, menos de 2 GB en cualquier configuracion.
- GPU recomendadas: no requiere GPU; funciona en CPU. Para alto throughput, cualquier GPU consumer (RTX 3060, RTX 4090) o de datacenter (A100, H100) sirve con margen amplio.
- Cabe en GPU consumer y en equipos sin GPU: el autor reporta 53,58 ms por prompt de 64 tokens en CPU con ONNX FP32, y su variante `tiny-en` de 61,3 MB FP16 corre incluso en navegador via WASM.
- Opciones de despliegue: `transformers` (pipeline o `AutoModelForSequenceClassification`), ONNX Runtime (CPU/edge/GPU), `text-embeddings-inference`, endpoints compatibles y el SDK Python `tamarillo-guardrails` con integraciones NeMo/MCP.
- Throughput: no disponible de forma agregada; la latencia por peticion en CPU es de 53,6 ms a 64 tokens y el modelo FP16 pesa 587,1 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/factcheck-gate-guard-base | 307,5 M | 2.048 | Apache-2.0 | Clasificador binario de necesidad de fact-check, 14 idiomas | HF + ONNX + SDK |
| vllm-sr/mmbert32k-factcheck-classifier-merged | 307,5 M | 32K (segun nombre) | no disponible | Clasificador de fact-check; requiere `trust_remote_code` | HF |
| vllm-sr/halugate-sentinel | no disponible | no disponible | no disponible | Guardarrail de alucinacion | HF |
| Tamarillo/factcheck-gate-guard-small | 140,6 M | 2.048 | Apache-2.0 | Misma tarea, menor coste, ligeramente inferior en OOD-2 | HF + ONNX |

Frente a `vllm-sr/mmbert32k-factcheck-classifier-merged`, el modelo de Tamarillo mejora el Mean Macro-F1 OOD-2 de 0,8884 a 0,9739 y el recall factual de 93,17 % a 99,42 %, con el mismo numero de parametros y sin codigo remoto; la contrapartida es una ventana de contexto menor (2.048 frente a 32K, segun el nombre del modelo competidor).

## Limitaciones y advertencias

- Es un clasificador, no un generador: no produce respuestas ni verifica hechos, solo decide si conviene verificarlos.
- Ventana de 2.048 tokens: los prompts mas largos se truncan, por lo que una afirmacion factual situada al final de un documento extenso puede no detectarse.
- La cuantizacion INT8 no se publica porque la paridad a 2.048 tokens se degrada (deriva de 0,093); quien necesite INT8 debe asumir ese riesgo o usar la variante `small`.
- El rendimiento multilingue (0,9572 F1) es inferior al monolingue en ingles (0,9906), y los idiomas de la lista no tienen evaluacion individual publicada.
- Riesgo de falsos negativos en consultas factuales formuladas de forma implicita o conversacional; el recall del 99,42 % corresponde a un conjunto concreto de consultas factuales dificiles.
- La calibracion de temperatura (1,0206) debe aplicarse si se usan umbrales de probabilidad; sin ella, los umbrales no son comparables con los del modelo original.
- No hay informacion sobre sesgos demograficos o culturales del modelo base `jhu-clsp/mmBERT-base`.
- La licencia Apache-2.0 permite uso comercial, pero los conjuntos de datos de entrenamiento tienen licencias propias que conviene revisar si se redistribuye el modelo.
- El numero de descargas (113) y likes (0) indica una adopcion muy temprana; no hay validacion independiente del rendimiento declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/factcheck-gate-guard-base
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo
- Suite de guardarrailes (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Corpus de acompanamiento: https://huggingface.co/datasets/Tamarillo/factcheck-gate-boundary-2026
- Variante pequena: https://huggingface.co/Tamarillo/factcheck-gate-guard-small
- Variante inglesa: https://huggingface.co/Tamarillo/factcheck-gate-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base

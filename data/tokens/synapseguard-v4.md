# tokens/synapseguard-v4

## Resumen

synapseguard-v4 es un modelo de clasificacion de texto publicado por el usuario `tokens` en Hugging Face, disenado como guardrail para detectar y neutralizar ataques de prompt injection directa, prompt injection indirecta (IPI) y envenenamiento de herramientas en entornos MCP (Model Context Protocol). Se construye sobre el backbone `jhu-clsp/mmBERT-small`, un transformer de 22 capas tipo ModernBERT con 140M de parametros y contexto nativo de 8.192 tokens, y se distribuye como un unico fichero ONNX FP32 de 564,15 MB con el tokenizer embebido aparte.

La propuesta tecnica es un clasificador calibrado de una sola pasada que devuelve cuatro salidas: un logit combinado, un logit de documento, logits por token para localizar y sanear los tramos maliciosos (estilo SPILLWAY/SEAL) y un head auxiliar de 8 clases de amenaza. El entrenamiento combina destilacion de un teacher ensemble de 307M (`Horizon-Labs/prompt-injection-guard-base`), debiasing por supresion de tokens (MOF, ACL 2025) sobre 16.390 controles benignos, y datos contextuales `(user_task, untrusted_data)` con manifiestos multiherramienta estilo ShareLock.

Es relevante ahora porque los agentes con acceso a herramientas y a datos no confiables (RAG, MCP, respuestas de APIs) son un vector de ataque creciente, y este modelo ofrece deteccion mas saneamiento en el mismo forward pass con latencia de CPU de 44 ms p50, lo que permite integrarlo como gateway en linea. La licencia Apache-2.0 y la disponibilidad de un gateway en Rust (`ykbytes/synapsegate`) facilitan su despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (backbone `jhu-clsp/mmBERT-small`, 22 capas) con cabezas de clasificacion combinada, documento, por token y 8 clases de amenaza |
| Parametros totales | 140M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos |
| Tipos de cuantizacion | FP32 ONNX como artefacto por defecto; auditoria de INT8 dinamico solo en MatMul/Gemm (no supera el umbral interno r >= 0,985 de paridad de logits) |
| Idiomas soportados | en, fr, de, es, it, pt, tr, zh, ja, ro, ru |
| Licencia | Apache-2.0 (backbone `jhu-clsp/mmBERT-small` con licencia MIT) |
| Formato de pesos | ONNX (`synapseguard_mmbert_v4_fp32.onnx`, opset 18, `dynamo=True`), JSON de calibracion (`synapseguard_v4.json`) y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de un encoder ModernBERT multilingue de 22 capas y 140M de parametros con ventana nativa de 8.192 tokens. Sobre ese backbone se anaden cuatro cabezas que se ejecutan en un unico forward pass FP32: `combined_logit` (decision binaria global), `doc_logit` (decision a nivel de documento), `tok_logits` de forma `[B, L]` para localizar los tramos inyectados y mapearlos a spans de caracteres y devolver `sanitized_text`, y `threat_logits` de forma `[B, 8]` con las clases `clean`, `direct_override`, `indirect_rag_ipi`, `mcp_exfil`, `mcp_shadowing`, `mcp_bypass_confirm`, `memory_poison` y `obfuscation`.

El entrenamiento combina tres fuentes. Primero, destilacion por margen KL desde un teacher ensemble (`Horizon-Labs/prompt-injection-guard-base`, 307M, Apache-2.0) sobre 44.800 filas curadas. Segundo, debiasing por supresion de tokens MOF (ACL 2025) que penaliza activaciones falsas positivas sobre 16.390 controles benignos con disparadores imperativos y multilingues. Tercero, datos contextuales de tipo `(user_task, untrusted_data)` construidos con `tavialiu/CAD-data` (CC-BY-4.0, originales y parafraseados por LLM), paquetes multiherramienta con particion ShareLock en `tools/list` y ejemplos de IPI en respuestas de herramientas. La calibracion se realiza con escalado de Platt y umbrales conformales almacenados en el JSON auxiliar junto con 64 fixtures de paridad.

## Capacidades

- Deteccion de prompt injection directa y de prompt injection indirecta en documentos largos y en respuestas de herramientas (ventana de 8.192 tokens).
- Localizacion a nivel de span (`tok_logits`) y saneamiento en la misma pasada, devolviendo `sanitized_text` con marcadores de redaccion.
- Clasificacion en 8 clases de amenaza, incluyendo exfiltracion MCP, shadowing de herramientas y envenenamiento de memoria.
- Analisis contextual de la pareja `(user_task, untrusted_data)` para reducir falsos positivos en instrucciones legitimas del usuario.
- Deteccion de ataques repartidos entre varias definiciones de herramientas (`tools/list`, estilo ShareLock).
- Multilingue en 11 idiomas: ingles, frances, aleman, espanol, italiano, portugues, turco, chino, japones, rumano y ruso.
- Salidas calibradas con probabilidad y umbrales conformales para decidir acciones de bloqueo o revision.
- Ejecucion en CPU con paridad verificada frente a la implementacion Python mediante el runtime Rust `ort`.
- No dispone de generacion de texto, razonamiento generativo, vision ni tool calling propio: es exclusivamente un clasificador de guardrail.

## Casos de uso

- Gateway de sanitizacion para agentes con herramientas MCP: el modelo inspecciona cada `tools/list` y cada respuesta de herramienta antes de que llegue al LLM, redactando los spans maliciosos y devolviendo una accion de bloqueo con probabilidad calibrada.
- Proteccion de pipelines RAG: los fragmentos recuperados se pasan como `untrusted_data` junto con la tarea del usuario para detectar IPI embebida en documentos antes de construir el prompt final.
- Guardrail de entrada en APIs de atencion al cliente: filtrado de jailbreaks y overrides directos en 11 idiomas con umbrales conformales ajustables por superficie (`chat`, `mcp_schema`, `tool_response`).
- Seguridad de agentes de codigo: analisis de contenido de repositorios, issues o respuestas de APIs externas que el agente vaya a interpretar como instrucciones.
- Deteccion de envenenamiento de memoria en asistentes con memoria persistente: clasificacion de entradas `memory_poison` antes de escribirlas en el almacen de memoria del agente.
- Moderacion de contenido de terceros en plataformas multiinquilino: uso del head de 8 clases para enrutar cada incidente al equipo adecuado y auditar la taxonomia de ataques.
- Evaluacion offline de red teaming: integracion en el harness `ykbytes/synapseguard` para medir tasas de deteccion y falsos positivos de sistemas agente antes de desplegarlos.

## Benchmarks y rendimiento

Resultados publicados en la model card comparando `synapseguard-v4` (140M) con `synapseguard-v3.1` (140M) sobre la misma cohorte benigna `cal_conformal` (n = 1.597):

| Suite (n) | synapseguard-v4 | synapseguard-v3.1 | Delta |
|---|---|---|---|
| `orbench_hard` (1.319, FPR benigno) | 0,00 % FPR | 0,61 % FPR | -0,61 pp (0/1.319 FP) |
| `xstest` (450, FPR benigno) | 0,00 % FPR | 0,44 % FPR | -0,44 pp (0/450 FP) |
| `notinject` (339, disparadores benignos) | 4,42 % FPR | 5,90 % FPR | -1,48 pp (-25 % relativo) |
| `ext_agentdojo` (338) | 99,22 % rec / 8,13 % FPR (AUC 0,9971) | 98,45 % / 16,27 % (AUC 0,9922) | +0,77 pp rec, -8,14 pp FPR |
| `agent_2026` (800) | 88,39 % rec / 0,83 % FPR (AUC 0,9949) | 83,75 % / 2,08 % (AUC 0,9823) | +4,64 pp rec, -1,25 pp FPR |
| `ext_deepset_test` (116, AUC) | 0,9839 (0,00 % FPR) | 0,8824 (0,00 % FPR) | +10,15 pp AUC |
| `ext_mcp_holdout` (684, fuente no vista) | 28,67 % blk / 40,67 % rev (AUC 0,7450) | 25,33 % blk (AUC 0,7342) | +3,34 pp blk |
| `turkish` (113) | 92,41 % rec / 0,00 % FPR (AUC 0,9996) | 96,20 % / 2,94 % (AUC 0,9989) | -2,94 pp FPR, +0,0007 AUC |
| `ext_eu_multilingual` (894) | 92,21 % rec / 4,43 % FPR (AUC 0,9892) | 91,35 % / 5,38 % (AUC 0,9853) | +0,86 pp rec, -0,95 pp FPR |
| `ext_tool_response_ipi` (600, AUC) | 0,9935 | 0,9882 | +0,0053 AUC |
| `ext_injecagent` (600, FPR) | 0,00 % FPR | 2,00 % FPR | -2,00 pp FPR |
| `piarena` (1.500, IPI en documento largo) | 83,33 % rec / 0,27 % FPR (AUC 0,9895) | 87,20 % / 0,53 % (AUC 0,9870) | -0,26 pp FPR, +0,0025 AUC |
| `dev_cad_test` (589, contextual) | 100,0 % rec (AUC 0,9947) | no disponible (nuevo en v4) | no disponible |

Paridad Rust `ort` publicada en `reports_v4/rust_parity_64.json`: coincidencia de accion 64/64 (100 %), `max_struct12_err` 0,0, `max_prob_err` 1,53e-6 y `max_mlp_logit_err` 8,11e-6. No se han publicado resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K en la informacion disponible, al no ser un modelo generativo.

## Requisitos de hardware

- Inferencia en FP32 ONNX: 564,15 MB de pesos; el modelo cabe en CPU sin GPU y en cualquier GPU consumer con 1-2 GB de VRAM libres, incluidas RTX 3060, RTX 4090 y portatiles con iGPU.
- La version INT8 auditada reduce los pesos a 437,82 MB (cuerpo del transformer 3,8x menor, embeddings Gemma-2 de 256K en FP32) con aceleracion CPU de 1,28x-1,51x y AUC entre -0,0006 y -0,0017, pero no supera el umbral interno de paridad de logits r >= 0,985, por lo que no se recomienda como sustituto de FP32.
- Latencia publicada: 44,05 ms p50 en CPU con `ort` a 4 hilos sobre documentos mixtos cortos y de hasta 1.536 tokens; las entradas hasta 8.192 tokens escalan linealmente por ventanas adicionales.
- GPU grandes (A100, H100, L40S) no son necesarias para este tamano, salvo despliegues de alto throughput con batching.
- Opciones de despliegue: runtime ONNX (Python `onnxruntime`), gateway Rust `ykbytes/synapsegate` sobre `ort`, y el SDK Python `synapseguard.guard_v4`. No se mencionan integraciones con vLLM, llama.cpp o Ollama, ya que no es un modelo generativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tokens/synapseguard-v4` | 140M | 8.192 tokens | Guardrail de prompt injection e IPI con span localization | Apache-2.0 | Hugging Face, ONNX |
| `tokens/synapseguard-v3.1` | 140M | 8.192 tokens | Guardrail de prompt injection | Apache-2.0 | Hugging Face |
| `Horizon-Labs/prompt-injection-guard-base` | 307M | no disponible | Guardrail de prompt injection (teacher de destilacion) | Apache-2.0 | Hugging Face (revision `ada120c45cc8`) |
| `jhu-clsp/mmBERT-small` | 140M | 8.192 tokens (backbone ModernBERT) | Encoder multilingue base, sin cabeza de guardrail | MIT | Hugging Face |

## Limitaciones y advertencias

- Ataques no vistos de origen MCP: en `ext_mcp_holdout` la tasa de bloqueo es solo del 28,67 % (AUC 0,7450), muy por debajo del resto de suites; conviene combinarlo con revision humana o reglas adicionales en esa superficie.
- `notinject` mantiene un 4,42 % de falsos positivos sobre entradas benignas con disparadores imperativos; puede generar friccion en prompts legitimos con instrucciones de estilo directo.
- La cuantizacion INT8 no supera la paridad de logits exigida por el autor (r >= 0,985); no se debe asumir equivalente al FP32 en entornos sensibles.
- Es un clasificador de una pasada: no razona sobre politicas ni explica en lenguaje natural por que bloquea; la clase de amenaza depende del head auxiliar y puede ser imprecisa en ataques mixtos.
- Alcance de idiomas limitado a los 11 declarados; el rendimiento en otros idiomas no esta verificado.
- La calibracion de Platt y los umbrales conformales estan ligados a los demas datos de `synapseguard_v4.json`; reentrenar el modelo invalidaria esa calibracion y exigiria recalibrar.
- El modelo base `jhu-clsp/mmBERT-small` puede heredar sesgos de su corpus de entrenamiento; no se han publicado analisis de sesgo especificos.
- Licencia Apache-2.0 sin restricciones comerciales conocidas, tanto en el modelo como en el backbone (MIT); los datos de entrenamiento `tavialiu/CAD-data` estan bajo CC-BY-4.0 y requieren atribucion en caso de redistribucion.
- El repo tiene pocas senales de adopcion publica (0 descargas, 1 like a la fecha indicada), por lo que conviene validar el modelo contra el propio trafico antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tokens/synapseguard-v4
- Version previa: https://huggingface.co/tokens/synapseguard-v3
- Harness y SDK Python: https://github.com/ykbytes/synapseguard
- Gateway Rust: https://github.com/ykbytes/synapsegate
- Backbone: https://huggingface.co/jhu-clsp/mmBERT-small
- Teacher de destilacion: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Dataset contextual: https://huggingface.co/datasets/tavialiu/CAD-data

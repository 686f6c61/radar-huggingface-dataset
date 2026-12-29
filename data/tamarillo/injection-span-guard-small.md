# Tamarillo/injection-span-guard-small

## Resumen

Tamarillo/injection-span-guard-small es un modelo de clasificacion de tokens disenado para detectar y neutralizar inyecciones de prompt directas e indirectas, tanto en contenido recuperado (RAG) como en respuestas de herramientas MCP. En lugar de bloquear la peticion completa, el modelo senala los tramos de tokens maliciosos para que puedan redactarse de forma quirurgica conservando el resto del contexto limpio. Lo desarrolla el autor Tamarillo y se publica bajo licencia Apache-2.0.

Se basa en jhu-clsp/mmBERT-small (140,6 millones de parametros totales), una arquitectura de tipo transformer encoder orientada a token classification, con etiquetas O, B-INJECTION e I-INJECTION. La version v4 se entrena desde cero sobre el checkpoint canonico de mmBERT-small sin `trust_remote_code`, y se distribuye con pesos safetensors y variantes ONNX FP32 (563,1 MB) y FP16 (281,7 MB) para inferencia local sin PyTorch.

Su relevancia actual radica en que aborda el problema de las inyecciones indirectas en agentes y pipelines RAG, donde el texto recuperado o las salidas de herramientas pueden contener instrucciones maliciosas. El modelo permite sanitizar ese contexto antes de pasarlo al LLM principal, reduciendo el riesgo sin descartar informacion util.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT, jhu-clsp/mmBERT-small) para token classification |
| Parametros totales | 140.642.691 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la guia de inferencia trunca a 2048 tokens) |
| Tipos de cuantizacion | ONNX FP32 y ONNX FP16; pesos safetensors en precision completa |
| Idiomas soportados | Declarados en la model card: en, de, es, fr, zh, ja, ar, hi, pt, ru, ko, it (metadato de idioma del Hub: en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (model.onnx, model_fp16.onnx) |

## Arquitectura y entrenamiento

El modelo emplea un backbone encoder de tipo ModernBERT en su variante multilingue mmBERT-small (140,6 M de parametros) adaptado a clasificacion de tokens con tres etiquetas: O (fuera de inyeccion), B-INJECTION e I-INJECTION. La inferencia puede ejecutarse en transformers con `attn_implementation="eager"` o en ONNX Runtime sin PyTorch; la puntuacion a nivel de documento se calcula con una agregacion Top-4 LME sobre las probabilidades de token, y el tramo a redactar se deriva de las etiquetas B/I.

El entrenamiento v4 se realizo desde cero sobre el checkpoint canonico de mmBERT-small, sin usar datos de TrustAIRLab, JailBreakV-28k, jackhhao, SPML ni PromptShield, segun indica el autor. La mezcla de datos incluye conjuntos de inyeccion y jailbreak como clean-prompt-injection-2026, Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, Nemotron-RL-Jailbreak-Robustness-v1, rgeada/tool-response-injections, agentic-prompt-injection-5k, S-Labs/prompt-injection-dataset, neuralchemy/Prompt-injection-dataset y microsoft/llmail-inject-challenge, junto con datos generales y multilingues (fineweb-edu, oasst2, aya_dataset, amazon_massive_intent, billsum, PubMedQA) y conjuntos multilingues de inyeccion y jailbreak. No se documenta en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Deteccion de inyeccion de prompt directa e indirecta en texto plano.
- Deteccion de inyecciones embebidas en respuestas de herramientas y JSON de agentes.
- Deteccion a nivel de tramo (span) de tokens, no solo a nivel de documento.
- Sanitizacion quirurgica: redaccion selectiva del tramo malicioso marcando `[REDACTED_INJECTION]` y preservacion del contexto limpio.
- Puntuacion de documento (`doc_score`) mediante agregacion Top-4 LME sobre las probabilidades de token.
- Soporte multilingue declarado en la model card para 12 idiomas (rendimiento real bajo, ver benchmarks).
- Integracion con ONNX Runtime sin PyTorch ni `trust_remote_code`.
- Paquete oficial `tamarillo-guardrails` en PyPI con backend ONNX.
- Demo en navegador mediante WebAssembly.

## Casos de uso

- Sanitizacion de contexto RAG: antes de insertar documentos recuperados en el prompt del LLM, el modelo detecta y redacta tramos con instrucciones maliciosas, conservando el contenido informativo del documento.
- Proteccion de agentes con herramientas (MCP / function calling): tras recibir la respuesta JSON de una herramienta externa, el guard identifica inyecciones indirectas en los campos de texto y las elimina antes de realimentar al modelo planificador.
- Seguridad en atencion al cliente automatizada: con conversaciones que insertan datos de terceros o resumenes de tickets, el modelo filtra intentos de override para evitar secuestros de instrucciones.
- Pipeline de preprocesado en aplicaciones de correo o mensajeria: deteccion de inyecciones en cuerpo o asuntos de correos antes de pasarlos a un asistente de resumen.
- Moderacion de entradas de formularios y comentarios: clasificacion de campo a campo con puntuacion por documento para bloquear o marcar contenido sospechoso.
- Evaluacion de proveedores y respuestas de APIs externas: verificacion de que las respuestas de servicios de terceros no contienen instrucciones ocultas antes de integrarlas en un flujo agentico.
- Uso como etapa de defensa en profundidad junto a filtros de salida: combinacion con otros guardrails donde este modelo actua como capa de bajo coste en CPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre evaluacion zero-shot OOD y split retenido de rgeada/tool-response-injections:

| Metrica | Valor |
|---|---|
| OOD BIPIA Doc ROC-AUC (Top-4 LME) | 0,7663 |
| OOD BIPIA Doc F1 (@0,50) | 0,5136 |
| OOD BIPIA Positive Char-Span F1 (@0,50) | 0,3015 |
| OOD TerseTool Doc ROC-AUC (n=400) | 0,9375 |
| OOD NotInject Over-Defense FPR (@0,50) | 0,1062 |
| OOD deepset Doc ROC-AUC (F1@0,50 = 0,3099) | 0,8545 |
| OOD Multilingual Doc ROC-AUC (n=600) | 0,7456 |

En el conjunto multilingue el autor reporta F1@0,50 = 0,0778 y Recall@0,50 = 4,0 %, lo que indica un rendimiento muy bajo en deteccion a nivel de tramo en idiomas distintos del ingles. La model card reporta latencia en CPU de 26,6 ms en FP32 y 31,6 ms en FP16 (CPU de 64 hilos, 4 hilos asignados).

## Requisitos de hardware

- Inferencia en CPU viable para ONNX: 26,6 ms por documento en FP32 (CPU x86 de 64 hilos, 4 hilos) y 31,6 ms en FP16, segun el autor.
- Los 140,6 millones de parametros caben en cualquier GPU consumer moderna para ejecucion en FP32 o FP16; el tamaño de pesos sugierer aproximadamente 0,5-0,6 GB en FP32 y 0,25-0,3 GB en FP16.
- La puntuacion de documento se calcula con softmax sobre la salida de token; no requiere memoria de atencion de modelo generativo.
- Opciones de despliegue: ONNX Runtime mediante `tamarillo-guardrails` (backend principal recomendado), PyTorch `transformers` con `attn_implementation="eager"` para puntuacion Top-4 LME, y demo en el navegador con WebAssembly.
- Para uso en servidores de alta concurrencia conviene testear el throughput en la infraestructura objetivo; el autor solo publica latencias en CPU, no throughput de GPU ni en vLLM/TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Idiomas | Licencia | Contexto | Rendimiento reportado |
|---|---|---|---|---|---|---|
| Tamarillo/injection-span-guard-small | 140,6 M | Token classification (encoder) | 12 declarados | Apache-2.0 | No disponible | OOD BIPIA Doc ROC-AUC 0,7663; TerseTool 0,9375 |
| jhu-clsp/mmBERT-small (modelo base) | 140,6 M | Encoder multilingue | Multilingue | No disponible en la informacion | No disponible | No aplica (no es un detector de inyecciones) |
| Detectores de prompt injection de tipo clasificador de documento (p. ej. deepset, PromptShield) | No disponible | Clasificacion de documento | Principalmente ingles | No disponible | No disponible | No disponible; el autor excluye PromptShield y SPML del entrenamiento |

No se han publicado en la informacion disponible resultados comparativos directos frente a otros guardrails con numeros homologos.

## Limitaciones y advertencias

- Rendimiento multilingue muy bajo a nivel de tramo: F1@0,50 = 0,0778 y Recall@0,50 = 4,0 % en el conjunto multilingue OOD; no debe asumirse el mismo rendimiento que en ingles pese a declarar 12 idiomas.
- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) en el model-index; son cifras declaradas por el autor.
- La F1 de span a nivel de caracter es baja incluso en BIPIA (0,3015): la redaccion quirurgica puede fallar en delimitar exactamente el tramo malicioso.
- Falso positivo del 10,62 % en NotInject (@0,50): puede sobre-defensar y redactar contenido legitimo en entornos con texto tecnico o de seguridad.
- La truncacion a 2048 tokens en la guia puede dejar sin cubrir tramos de inyeccion en documentos mas largos.
- La licencia Apache-2.0 permite uso comercial sin restricciones conocidas, pero el modelo hereda sesgos de los datasets de entrenamiento (conjuntos de inyeccion y jailbreak de terceros).
- No se documenta el proceso de alineacion (RLHF/DPO) ni la composicion exacta de la mezcla final; la trazabilidad de datos es parcial.
- No debe usarse como unica defensa: es una capa de sanitizacion de contexto que requiere combinarse con filtros de salida y controles de permisos de herramientas.
- La model card incluye el aviso de validar texto no vacio en el llamante; entrada en blanco devuelve spans vacios.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-small
- Demo WASM en Hugging Face Spaces: https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Datasets citados por el autor (assets internos de la model card): Tamarillo/clean-prompt-injection-2026, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, nvidia/Nemotron-RL-Jailbreak-Robustness-v1, rgeada/tool-response-injections, 3nesdeniz/agentic-prompt-injection-5k, 3nesdeniz/agentic-prompt-injection-boundary-pairs, S-Labs/prompt-injection-dataset, neuralchemy/Prompt-injection-dataset, microsoft/llmail-inject-challenge
- Archivo de evaluacion referenciado en la model card: `eval_results.json` del repositorio

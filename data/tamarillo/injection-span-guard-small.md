# Tamarillo/injection-span-guard-small

## Resumen

Tamarillo/injection-span-guard-small es un detector de inyección de prompts y sanitizador quirúrgico de contexto, publicado por el autor independiente Tamarillo bajo licencia Apache-2.0. Se trata de un modelo de clasificación de tokens (token-classification) construido sobre el backbone jhu-clsp/mmBERT-small, con 140,6 millones de parámetros y una arquitectura ModernBertForTokenClassification que emite tres etiquetas: `O` (token benigno), `B-INJECTION` e `I-INJECTION`. Su propósito es localizar los tramos exactos de texto que contienen un ataque de inyección —incluida la inyección indirecta embebida en documentos recuperados o en respuestas de herramientas MCP— para poder redactarlos de forma selectiva sin descartar el contexto benigno que los rodea.

El modelo resuelve un problema concreto de los guardrails binarios: clasificar un pasaje entero como malicioso obliga a tirar contenido legítimo, lo que degrada la calidad de las respuestas en pipelines RAG y en agentes con tool calling. Al trabajar a nivel de span de caracteres, permite sustituir únicamente el fragmento peligroso por una marca de redacción y conservar el resto del texto. La versión v3 que documenta esta ficha mejora de forma sustancial el rendimiento fuera de distribución respecto a v2, con un salto de +29,9 puntos de ROC-AUC en el conjunto estrictamente zero-shot OOD BIPIA (de 0,566 a 0,865) y una reducción del falso positivo en NotInject del 13,0 % al 3,2 %.

La relevancia actual del modelo radica en su tamaño reducido (140,6 M de parámetros, 255,9 MB en ONNX INT8 con paridad del 100 %), su latencia de 25,3 ms en CPU a 64 tokens y su disponibilidad en formatos safetensors, ONNX y Transformers.js, lo que permite desplegarlo como guardrail en el navegador, en el edge o como paso previo a un LLM grande sin añadir una dependencia pesada. Está pensado para entornos de agentes y RAG donde la inyección indirecta es un vector de ataque real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (backbone jhu-clsp/mmBERT-small), sin trust_remote_code |
| Parametros totales | 140.642.691 (140,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens de máximo arquitectónico; entrenado hasta 2.560 tokens; evaluado hasta 3.200 tokens; paridad ONNX verificada hasta 2.048 tokens |
| Tipos de cuantizacion | ONNX Gather-INT8 (255,9 MB, paridad 100 %); pesos safetensors en precisión completa; soporte Transformers.js |
| Idiomas soportados | Inglés como idioma principal, con transferencia cross-lingual del backbone mmBERT (evaluado en deepset EN+DE y en el conjunto multilingüe rikka-snow) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (Gather-INT8), Transformers.js |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de la familia ModernBERT para clasificación de tokens, con tres etiquetas de salida (`0: O`, `1: B-INJECTION`, `2: I-INJECTION`) y sin código remoto personalizado. El backbone es jhu-clsp/mmBERT-small, un modelo multilingüe de la familia mmBERT, lo que aporta capacidad de transferencia cross-lingual aunque el entrenamiento esté centrado en inglés. La ventana de posiciones es de 8.192 tokens, el entrenamiento se realizó hasta 2.560 tokens y la evaluación se extendió hasta 3.200 tokens, con paridad ONNX verificada hasta 2.048 tokens.

El entrenamiento combina una veintena de conjuntos de datos orientados a seguridad y agentes: nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, nvidia/Nemotron-RL-Jailbreak-Robustness-v1, rgeada/tool-response-injections, 3nesdeniz/agentic-prompt-injection-5k, 3nesdeniz/agentic-prompt-injection-boundary-pairs, hendzh/PromptShield, neuralchemy/Prompt-injection-dataset, S-Labs/prompt-injection-dataset, reshabhs/SPML_Chatbot_Prompt_Injection, jackhhao/jailbreak-classification, TrustAIRLab/in-the-wild-jailbreak-prompts, JailbreakV-28K/JailBreakV-28k, fevziegeyurtsevenler/multilingual-prompt-injection, darkknight25/Multilingual_Jailbreak_Dataset y mteb/amazon_massive_intent, junto con corpus benignos de control como OpenAssistant/oasst2, HuggingFaceFW/fineweb-edu, CohereLabs/aya_dataset, FiscalNote/billsum y qiaojin/PubMedQA. La model card no detalla el número exacto de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO; esa información no está disponible.

La innovación técnica destacable es el enfoque de detección a nivel de span de caracteres con agregación Top-4 LME para el scoring a nivel de documento y fusión de spans con un hueco máximo de 8 caracteres. Esto permite una redacción quirúrgica: en lugar de bloquear un documento entero, se sustituye solo el tramo marcado por una etiqueta de redacción y se conserva el 98,8 % de los caracteres benignos en la evaluación OOD. El modelo incluye además una receta de inferencia determinista con `attn_implementation="eager"` para garantizar paridad entre PyTorch y ONNX.

## Capacidades

- Clasificación de tokens con localización de spans de inyección directa e indirecta, incluidas inyecciones embebidas en HTML, JSON de respuestas de herramientas y documentos recuperados.
- Detección de inyección indirecta en contextos de agentes y pipelines RAG (conjuntos BIPIA, TerseTool y respuestas de herramientas MCP).
- Sanitización quirúrgica de contexto: redacción selectiva del span malicioso manteniendo el texto benigno circundante (98,8 % de caracteres benignos conservados en OOD).
- Scoring a nivel de documento mediante agregación Top-4 LME, con umbral configurable (por defecto 0,50).
- Robustez frente a sobre-defensa: falso positivo del 3,2 % en el conjunto OOD NotInject a umbral 0,50.
- Transferencia multilingüe parcial gracias al backbone mmBERT, con evaluación en deepset EN+DE y en un conjunto multilingüe.
- Despliegue sin PyTorch mediante ONNX Runtime y en navegador o Node mediante Transformers.js.
- Integración con pipelines de agentes vía los wrappers `InjectionSpanGuard` y `MCPGuardrailPipeline` del SDK tamarillo-guardrails, con integraciones NeMo y MCP.
- No es un modelo generativo: no produce texto, razonamiento, código ni matemáticas; su única salida es el etiquetado de tokens.

## Casos de uso

- Saneamiento de contexto en pipelines RAG: antes de insertar pasajes recuperados en el prompt del LLM, el modelo localiza y redacta los spans de inyección indirecta, de modo que un documento envenenado no descarta el resto de la evidencia útil y se preserva la calidad de la respuesta.
- Protección de respuestas de herramientas en agentes MCP: cada salida de herramienta (JSON, texto plano, HTML) se pasa por el modelo para detectar inyecciones embebidas antes de que el agente la incorpore a su contexto, con integración directa mediante MCPGuardrailPipeline.
- Guardrail de entrada en chatbots de atención al cliente: el modelo actúa como filtro previo de bajo coste (25,3 ms en CPU a 64 tokens) que marca intentos de jailbreak o de manipulación del sistema sin bloquear conversaciones legítimas, gracias a su bajo falso positivo en NotInject.
- Moderación de contenido generado por usuarios en foros y comentarios: clasificación por spans que permite señalar y redactar solo el fragmento ofensivo o malicioso, conservando el resto del mensaje para revisión humana.
- Despliegue en el navegador o en el edge: con el ONNX INT8 de 255,9 MB y Transformers.js, se puede ejecutar la detección en cliente sin enviar el texto a un servidor, útil para aplicaciones de privacidad estricta.
- Auditoría y monitorización de tráfico de agentes en producción: el modelo etiqueta cada mensaje y respuesta de herramienta, generando telemetría de intentos de inyección que alimenta dashboards de seguridad y reglas de alerta.
- Filtrado previo en pipelines de CI/CD para evaluaciones de seguridad: integrado como paso de validación en suites de test de agentes, detecta regresiones de robustez frente a inyecciones antes de desplegar cambios en el prompt del sistema.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), según el model-index de la model card:

| Benchmark | Metrica | Valor |
|---|---|---|
| OOD BIPIA (Top-4 LME) | ROC-AUC documento | 0,865 |
| OOD BIPIA | IoU de span de caracteres positivos (@0,50) | 0,280 |
| OOD NotInject | FPR por sobre-defensa (@0,50) | 0,032 |
| OOD deepset | ROC-AUC documento | 0,977 |
| OOD multilingüe | ROC-AUC documento | 0,925 |
| OOD Terse Tool-Output | ROC-AUC documento | 0,942 |
| Held-out rgeada JSON Tool-Response Test | ROC-AUC documento (fuente in-distribution) | 0,9959 |
| Held-out rgeada JSON Test | IoU de span de caracteres (@0,50) | 0,797 |

La model card reporta además, para v3 frente a v2, un incremento de +29,9 puntos en ROC-AUC OOD BIPIA (0,566 a 0,865), una reducción del FPR OOD NotInject del 13,0 % al 3,2 % y una conservación del 98,8 % de caracteres benignos en la sanitización. En OOD BIPIA, el recall a umbral 0,50 es de 0,341 y el FPR en texto limpio del 2,8 %. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa: en torno a 0,6 GB para pesos (140,6 M de parámetros en fp32) más activaciones; en fp16/bf16, alrededor de 0,3 GB.
- VRAM estimada para ONNX Gather-INT8: aproximadamente 256 MB de pesos, con huella total inferior a 1 GB incluyendo buffers de activación a 2.048 tokens.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; A100, H100, L4, T4 y RTX 4090 son sobradas para el modelo. En la práctica, la inferencia en CPU es viable y es el modo de despliegue documentado (25,3 ms a 64 tokens).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más (GTX 1650, RTX 3050, RTX 4060, RTX 4090) e incluso en CPU y en el navegador.
- Opciones de despliegue: transformers (pipeline token-classification), ONNX Runtime sin PyTorch, Transformers.js para navegador y Node, y los wrappers del SDK tamarillo-guardrails con integraciones NeMo y MCP. No se documenta soporte específico para vLLM o TGI, ya que no es un modelo generativo.
- Latencia y throughput: 25,3 ms en CPU a 64 tokens con el ONNX INT8 de paridad 100 %; no se dispone de cifras de throughput a contextos largos en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/injection-span-guard-small | 140,6 M | 8.192 (entrenado a 2.560) | Span de tokens, sanitización quirúrgica | Apache-2.0 | HF, ONNX, Transformers.js |
| Tamarillo/injection-span-guard-base | 307,5 M | no disponible | Span de tokens, sanitización quirúrgica | Apache-2.0 | HF |
| Tamarillo/injection-span-guard-tiny-en | 32,0 M | no disponible | Span de tokens, orientado a inglés | Apache-2.0 | HF |
| Clasificadores binarios de inyección (p. ej. ProtectAI deberta-v3-base-prompt-injection) | ~184 M | 512 típicamente | Clasificación binaria de documento | no disponible en esta ficha | HF |

La comparación con clasificadores binarios de la competencia se basa en la categoría general, no en cifras verificadas en esta búsqueda; los datos concretos de esos modelos no están disponibles en la información proporcionada. La ventaja diferencial del modelo frente a un clasificador binario es la granularidad de span, que evita descartar documentos completos.

## Limitaciones y advertencias

- El modelo está entrenado principalmente en inglés; el soporte multilingüe depende de la transferencia del backbone mmBERT y no está validado de forma exhaustiva. El campo `language` de la model card declara solo `en`.
- La evaluación OOD BIPIA muestra un recall bajo a umbral 0,50 (0,341) y un IoU de span de 0,280, lo que indica que en dominios muy alejados del entrenamiento puede dejar pasar inyecciones o localizar spans de forma imprecisa.
- El rendimiento reportado es declarado por el autor y no ha sido verificado de forma independiente (`verified: false` en el model-index).
- Riesgo de falso positivo en texto legítimo que contenga instrucciones imperativas o HTML similar a inyecciones; el FPR medido en NotInject es del 3,2 %, pero puede variar en dominios no evaluados.
- El modelo no genera texto ni razona: es un componente de un pipeline de seguridad y no sustituye a otras capas de defensa (validación de permisos, sandboxing de herramientas, revisión humana).
- El contexto efectivo de entrenamiento es de 2.560 tokens, muy por debajo del máximo arquitectónico de 8.192; para documentos más largos es necesario trocear y puede perderse contexto entre fragmentos.
- La licencia Apache-2.0 permite uso comercial, pero no se ofrece garantía de exactitud ni de ausencia de sesgos; el autor no documenta análisis de sesgo.
- La agregación con `aggregation_strategy="simple"` del pipeline de transformers no reproduce exactamente el scoring Top-4 LME de las tablas; para resultados equivalentes a los benchmarks hay que usar las recetas de producción del SDK.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo hermano base (v3, 307,5 M): https://huggingface.co/Tamarillo/injection-span-guard-base
- Modelo hermano tiny-en (v3, 32,0 M): https://huggingface.co/Tamarillo/injection-span-guard-tiny-en
- Dataset complementario: https://huggingface.co/datasets/Tamarillo/agent-injection-spans-2026
- Demo interactiva en el navegador: https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- Suite de guardrails para agentes (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Resultados de la búsqueda web: no se han encontrado enlaces técnicos relevantes; los resultados disponibles corresponden a la fruta tamarillo (Solanum betaceum) y no guardan relación con el modelo.

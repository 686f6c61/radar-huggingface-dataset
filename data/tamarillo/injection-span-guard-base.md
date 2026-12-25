# Tamarillo/injection-span-guard-base

## Resumen

Tamarillo/injection-span-guard-base es un modelo de clasificacion de tokens (token-classification) especializado en detectar inyecciones de prompt, tanto directas como indirectas, y en redactar de forma quirurgica unicamente los fragmentos maliciosos dentro de textos largos. Lo desarrolla Tamarillo y se distribuye bajo licencia Apache 2.0. Su proposito es actuar como guardrail para pipelines RAG y salidas de herramientas MCP, donde el texto que llega al modelo puede contener instrucciones inyectadas por terceros.

El modelo parte de jhu-clsp/mmBERT-base y cuenta con 307.532.547 parametros en un encoder tipo ModernBERT/mmBERT. No es un generador de texto, sino un detector a nivel de caracter: devuelve una puntuacion de documento y los intervalos (spans) concretos que corresponden a contenido inyectado, lo que permite conservar el contexto benigno en lugar de descartar el documento completo.

Su relevancia actual reside en que la inyeccion indirecta de prompts es uno de los vectores de ataque mas frecuentes en agentes con acceso a herramientas y recuperacion de documentos. El modelo declara resultados altos en conjuntos fuera de distribucion (0.993 ROC-AUC en deepset, 0.936 en multilingue) y ofrece exportaciones ONNX y soporte de Transformers.js, lo que facilita integrarlo en servidores, CPU y navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT/mmBERT (base: jhu-clsp/mmBERT-base) |
| Parametros totales | 307.532.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (Gather-INT8, 611,4 MB), FP16 para ONNX (587,0 MB); ONNX quantizado disponible en el repositorio |
| Idiomas soportados | Ingles y multilingue (el campo `language` lista `en` y `multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX; sin `trust_remote_code` |

## Arquitectura y entrenamiento

Se trata de un encoder de la familia ModernBERT/mmBERT afinado para etiquetado de tokens, con una tarea de deteccion de spans de inyeccion. La tarea declarada es "Prompt Injection & Surgical Span Sanitization (v3)", con salida a nivel de token que se agrega en spans de caracteres para permitir la redaccion selectiva. El SDK asociado usa una agregacion tipo `aggregation_strategy="simple"` y expone una etiqueta `INJECTION` por span.

El autor declara un ajuste fino sobre una veintena de conjuntos de datos, entre ellos nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, nvidia/Nemotron-RL-Jailbreak-Robustness-v1, rgeada/tool-response-injections, 3nesdeniz/agentic-prompt-injection-5k, hendzh/PromptShield, neuralchemy/Prompt-injection-dataset, S-Labs/prompt-injection-dataset, reshabhs/SPML_Chatbot_Prompt_Injection, jackhhao/jailbreak-classification, TrustAIRLab/in-the-wild-jailbreak-prompts, JailbreakV-28K/JailBreakV-28k y varios corpus multilingues. Tambien figuran conjuntos benignos de control como OpenAssistant/oasst2, HuggingFaceFW/fineweb-edu, CohereLabs/aya_dataset, FiscalNote/billsum, qiaojin/PubMedQA y mteb/amazon_massive_intent, lo que sugiere el uso de negativos para reducir falsos positivos. No se informan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

La aportacion tecnica destacable es la redaccion selectiva a nivel de span: la model card afirma que conserva el 98,7 % del contexto benigno. A esto se suman la ausencia de `trust_remote_code` y las exportaciones ONNX (FP16 y Gather-INT8), con paridad declarada del 100 % frente a PyTorch cuando se usa `attn_implementation="eager"`. La latencia de referencia indicada es de 51,8 ms en CPU con 64 tokens en la variante INT8.

## Capacidades

- Deteccion de inyeccion directa e indirecta de prompts en texto libre.
- Clasificacion a nivel de token con agregacion en spans de caracteres (etiqueta `INJECTION`).
- Puntuacion de documento (`doc_score`) para decidir si un fragmento es sospechoso.
- Redaccion quirurgica de segmentos inyectados mediante marcadores como `[REDACTED_INJECTION]`, preservando el texto benigno.
- Soporte de entradas largas de contexto procedentes de RAG y de respuestas JSON de herramientas MCP.
- Capacidad multilingue declarada, con ROC-AUC de 0,936 en la suite multilingue OOD.
- Ejecucion sin PyTorch via ONNX Runtime y en navegador mediante Transformers.js (demo WASM).
- Integracion en `transformers` como pipeline de token-classification y en el SDK `tamarillo-guardrails`.
- No es un generador: no produce texto, razonamiento ni codigo.

## Casos de uso

- Saneamiento de fragmentos RAG: antes de insertar chunks recuperados en el prompt del LLM, el modelo localiza los spans sospechosos y los redacta, evitando que documentos web comprometidos introduzcan instrucciones.
- Proteccion de salidas de herramientas MCP: las respuestas JSON de APIs o herramientas pueden contener inyecciones; el modelo devuelve `doc_score` y spans para bloquear o limpiar solo la parte maliciosa.
- Guardrail en agentes multi-paso: en cada turno, las observaciones del entorno (resultados de busqueda, correos, tickets) se pasan por el detector antes de incorporarse al historial del agente.
- Moderacion de contenido en aplicaciones de atencion al cliente: detectar intentos de jailbreak o inyeccion directa en mensajes de usuario y derivar a revision humana.
- Pipeline CI/CD de seguridad para aplicaciones IA: ejecutar el modelo como test de regresion sobre un corpus de prompts maliciosos y benignos para medir FPR y detectar regresiones tras cambios en el prompt del sistema.
- Despliegue en navegador o edge: usar la exportacion ONNX/Transformers.js para proteger clientes web o extensiones sin enviar el texto a un servidor.
- Preprocesado de datos de entrenamiento: filtrar corpus destinados a ajuste fino para eliminar plantillas de jailbreak y prompt injection antes del entrenamiento.
- Monitorizacion en produccion: puntuar en tiempo real los documentos consumidos por un asistente y registrar alertas cuando `doc_score` supere un umbral.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (no verificados):

| Metrica | Valor |
|---|---|
| OOD BIPIA Doc ROC-AUC (Top-4 LME) | 0,844 |
| OOD BIPIA Positive Char-Span IoU (@0.50) | 0,258 |
| OOD NotInject Over-Defense FPR (@0.50) | 0,074 |
| OOD deepset Doc ROC-AUC | 0,993 |
| OOD Multilingual Doc ROC-AUC | 0,936 |
| OOD Terse Tool-Output Doc ROC-AUC | 0,939 |
| Held-Out rgeada JSON Tool-Response Test Doc ROC-AUC | 0,9997 |
| Held-Out rgeada JSON Test Char-Span IoU (@0.50) | 0,833 |

La evaluacion combina cinco suites estrictamente zero-shot fuera de distribucion (BIPIA, NotInject, deepset, multilingue y TerseTool) con un conjunto de test retenido de rgeada. No hay comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- Inferencia en CPU: la variante ONNX Gather-INT8 (611,4 MB) reporta 51,8 ms para 64 tokens; la variante FP16 ONNX ocupa 587,0 MB.
- GPU: al tratarse de un encoder de 307,5M parametros, cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090 en FP16; en BF16/FP16 ocupa aproximadamente 0,6 GB de VRAM solo para pesos.
- Tambien es viable en A100, H100 y L4 para despliegues de alta concurrencia con procesamiento por lotes.
- Despliegue: ONNX Runtime (sin PyTorch), `transformers` con `attn_implementation="eager"`, SDK `tamarillo-guardrails[onnx]` y Transformers.js en navegador. No se mencionan en la informacion disponible integraciones con vLLM, TGI ni Ollama.
- Throughput no disponible mas alla de la latencia de 51,8 ms en CPU indicada para la variante INT8.

## Comparativa con modelos similares

No se han proporcionado comparaciones con modelos equivalentes en la informacion disponible.

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/injection-span-guard-base | 307,5M | no disponible | Token classification (deteccion de spans de inyeccion) | Apache 2.0 | Base mmBERT, ONNX y Transformers.js |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran con `verified: false`; no han sido validados por un tercero.
- El IoU de spans en BIPIA es bajo (0,258), lo que indica que la localizacion precisa del fragmento inyectado puede ser imprecisa en contextos fuera de distribucion, aunque la deteccion a nivel de documento sea razonable.
- La tasa de sobredeteccion en NotInject es del 7,4 % (FPR @0.50): en textos benignos puede redactar contenido legitimo en una proporcion no despreciable.
- El campo de idiomas del Hub solo declara `en`, aunque la model card y los benchmarks mencionan capacidad multilingue; el rendimiento fuera del ingles no esta cuantificado por idioma.
- La longitud de contexto no se detalla; textos muy largos podrian requerir troceado previo.
- No es un generador ni un clasificador de toxicidad general: no sustituye a otros filtros de seguridad.
- Al ser un clasificador, no explica la decision ni proporciona razonamiento, solo puntuaciones y spans.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento por si impusieran restricciones adicionales no reflejadas en la model card.
- La demo publica en el Space utiliza un cliente `tiny-en` distinto del modelo de 307,5M; no representa el rendimiento de esta version.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-base
- Demo en el Space: https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- SDK en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base

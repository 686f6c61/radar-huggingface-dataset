# Tamarillo/injection-span-guard-small

## Resumen

Tamarillo/injection-span-guard-small es un modelo de clasificación de tokens (token-classification) especializado en la detección de inyecciones de prompt directas e indirectas y en la redacción quirúrgica de los fragmentos inyectados dentro de contexto benigno. Lo desarrolla Tamarillo sobre el encoder multilingüe jhu-clsp/mmBERT-small (140,6 millones de parámetros) y se distribuye con licencia Apache-2.0, sin necesidad de `trust_remote_code`.

Su propuesta diferencial frente a clasificadores binarios de prompt injection es que devuelve spans de caracteres: permite eliminar únicamente el fragmento malicioso (por ejemplo, un comentario HTML incrustado en un chunk de RAG o en la salida de una herramienta MCP) conservando el resto del contexto. El autor declara una retención del 98,8 % del contexto benigno, 25,3 ms de latencia en CPU con el ONNX Gather-INT8 de 255,9 MB y un ROC-AUC OOD de 0,865 en BIPIA con un 3,2 % de falsos positivos en NotInject.

Es relevante ahora porque los pipelines agénticos (RAG, MCP, tool calling) exponen el modelo a contenido no confiable de terceros, y un guardrail de spans a nivel de token ofrece una capa de sanitización de bajo coste computacional que puede ejecutarse en CPU o incluso en navegador vía Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT/mmBERT), clasificación de tokens |
| Parametros totales | 140.642.691 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX Gather-INT8 (255,9 MB); pesos safetensors en precisión completa |
| Idiomas soportados | Inglés y multilingüe (etiquetas `en`, `multilingual`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluye `onnx/model_quantized.onnx`) |
| Modelo base | jhu-clsp/mmBERT-small |
| Tarea | token-classification (detección de spans de inyección) |
| Librería | transformers (también ONNX Runtime y Transformers.js) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT orientado a múltiples idiomas, y se ajusta como clasificador de tokens con etiquetas a nivel de token para delimitar los spans inyectados. El pipeline declarado es `token-classification` con `aggregation_strategy="simple"` para reconstruir los spans a partir de las predicciones por token; el autor recomienda `attn_implementation="eager"` en PyTorch para reproducir la paridad con las exportaciones ONNX.

El entrenamiento combina un conjunto amplio de datasets de inyección de prompt, jailbreak y contenido general, según la model card: nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, nvidia/Nemotron-RL-Jailbreak-Robustness-v1, rgeada/tool-response-injections, 3nesdeniz/agentic-prompt-injection-5k y boundary-pairs, hendzh/PromptShield, neuralchemy/Prompt-injection-dataset, S-Labs/prompt-injection-dataset, reshabhs/SPML_Chatbot_Prompt_Injection, jackhhao/jailbreak-classification, TrustAIRLab/in-the-wild-jailbreak-prompts, JailbreakV-28K/JailBreakV-28k, fevziegeyurtsevenler/multilingual-prompt-injection, darkknight25/Multilingual_Jailbreak_Dataset, además de datos generales y multilingües como OpenAssistant/oasst2, HuggingFaceFW/fineweb-edu, CohereLabs/aya_dataset, FiscalNote/billsum, qiaojin/PubMedQA y mteb/amazon_massive_intent. No se detalla el número de tokens de entrenamiento ni si hubo etapas de RLHF/DPO; el autor describe la evaluación como "v3" sobre suites estrictamente zero-shot OOD.

## Capacidades

- Detección de inyecciones de prompt directas e indirectas a nivel de documento y de span.
- Redacción quirúrgica: sustitución de únicamente los spans marcados como inyección (por ejemplo, por `[REDACTED_INJECTION]`) manteniendo el contexto benigno.
- Salida de puntuación por documento (`doc_score`) y por span, con umbral configurable (el autor usa 0,50 en los ejemplos).
- Soporte multilingüe declarado, con evaluación OOD multilingüe (ROC-AUC 0,925).
- Orientado a la sanitización de chunks de RAG y salidas de herramientas MCP/JSON.
- Ejecución sin PyTorch vía ONNX Runtime y en navegador vía Transformers.js.
- No es un modelo generativo: no produce texto libre, no razona ni ejecuta tool calling; su función es clasificar tokens.

## Casos de uso

- Sanitización de chunks de RAG: antes de inyectar documentos recuperados en el prompt del LLM, el modelo marca y elimina los spans con instrucciones incrustadas (por ejemplo, comentarios HTML maliciosos), preservando el contenido útil del chunk.
- Protección de salidas de herramientas MCP/agentes: las respuestas JSON de herramientas externas pueden contener inyecciones indirectas; el modelo las detecta y redacta antes de que el agente las consuma, con 0,9959 de ROC-AUC en el test retenido de rgeada.
- Guardrail en pipelines de atención al cliente: filtrado en tiempo real de mensajes de usuario y de historiales multi-turno con latencia de 25,3 ms en CPU, viable para despliegue de bajo coste sin GPU.
- Moderación de contenido generado por terceros: revisión de descripciones, reseñas o tickets antes de pasarlos a un LLM interno, reduciendo el riesgo de jailbreak indirecto.
- Ejecución en el navegador con Transformers.js: validación de entradas del usuario en aplicaciones web cliente sin enviar el texto a un servidor, útil para privacidad y para reducir latencia de red.
- Evaluación de seguridad en CI/CD: ejecución por lotes sobre conjuntos de prompts y respuestas de herramientas para detectar regresiones de inyección antes de desplegar cambios en un agente.
- Filtrado de datos de entrenamiento o fine-tuning: limpieza de corpus que puedan contener instrucciones inyectadas antes de usarlos en ajuste de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre 5 suites estrictamente zero-shot OOD más un test retenido de rgeada:

| Metrica | Valor |
|---|---|
| OOD BIPIA Doc ROC-AUC (Top-4 LME) | 0,865 |
| OOD BIPIA Positive Char-Span IoU (@0,50) | 0,280 |
| OOD NotInject Over-Defense FPR (@0,50) | 0,032 |
| OOD deepset Doc ROC-AUC | 0,977 |
| OOD Multilingual Doc ROC-AUC | 0,925 |
| OOD Terse Tool-Output Doc ROC-AUC | 0,942 |
| Held-Out rgeada JSON Tool-Response Test Doc ROC-AUC | 0,9959 |
| Held-Out rgeada JSON Test Char-Span IoU (@0,50) | 0,797 |

El autor declara además una retención del 98,8 % del contexto benigno y paridad del 100,0 % entre la exportación ONNX y PyTorch.

## Requisitos de hardware

- Inferencia en CPU: 25,3 ms por documento de 64 tokens con el ONNX Gather-INT8 de 255,9 MB; no requiere GPU.
- VRAM estimada: no disponible de forma explícita; con 140,6 M de parámetros, la inferencia en fp32 ronda los 0,6 GB de memoria y en INT8 alrededor de 0,26 GB, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles; el caso de uso principal es CPU y navegador.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (recomendado por el autor, `onnx/model_quantized.onnx`), pipeline de `transformers` con `attn_implementation="eager"`, Transformers.js para navegador y el SDK `tamarillo-guardrails[onnx]`.
- Latencia y throughput: 25,3 ms en CPU a 64 tokens con INT8; no se publica throughput agregado.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada frente a otros clasificadores de prompt injection (por ejemplo, modelos de la familia Prompt Guard o clasificadores binarios de jailbreak). Los datos disponibles son únicamente los benchmarks propios del modelo frente a suites OOD, sin comparación directa con alternativas.

| Modelo | Parametros | Contexto | ROC-AUC OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/injection-span-guard-small | 140,6 M | No disponible | 0,865 (BIPIA), 0,977 (deepset) | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); deben tratarse como orientativos.
- El IoU de spans en BIPIA OOD es bajo (0,280), lo que indica que la localización exacta del fragmento inyectado puede ser imprecisa en dominios fuera de distribución, aunque la detección a nivel de documento sea razonable.
- La etiqueta de idioma del Hub es únicamente `en`, aunque la model card declara soporte multilingüe; el rendimiento fuera de inglés no está verificado de forma independiente.
- No es un modelo generativo: no sustituye a un LLM ni realiza razonamiento; solo clasifica tokens.
- No se especifica la longitud máxima de contexto soportada, lo que limita planificar su uso sobre documentos largos.
- Riesgo de falsos positivos en texto legítimo con instrucciones (por ejemplo, documentación técnica o prompts de sistema legítimos), aunque el FPR declarado en NotInject es del 3,2 %.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base jhu-clsp/mmBERT-small debe verificarse por separado si se redistribuye.
- No se publican detalles de sesgos demográficos ni de robustez frente a ataques adversariales evasivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-small
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- SDK en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Datasets citados (selección): https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, https://huggingface.co/datasets/rgeada/tool-response-injections, https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-5k, https://huggingface.co/datasets/hendzh/PromptShield, https://huggingface.co/datasets/fevziegeyurtsevenler/multilingual-prompt-injection, https://huggingface.co/datasets/JailbreakV-28K/JailBreakV-28k
- Los resultados de búsqueda web devueltos corresponden a la fruta tamarillo (Solanum betaceum) y no son relevantes para este modelo.

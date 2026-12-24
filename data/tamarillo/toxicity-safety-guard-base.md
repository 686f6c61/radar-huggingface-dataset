# Tamarillo/toxicity-safety-guard-base

## Resumen

Tamarillo/toxicity-safety-guard-base es un clasificador de texto multilingue de 307,5 millones de parametros disenado como guardrail de toxicidad y seguridad para aplicaciones de IA. Lo desarrolla el usuario Tamarillo sobre el encoder jhu-clsp/mmBERT-base, y su funcion es puntuar de forma independiente ocho dimensiones de riesgo mediante cabezas sigmoideas: toxicidad general, toxicidad severa, obscenidad, amenazas, insultos, ataques a identidades, contenido sexual explicito y una cabeza propia para contenido inseguro generado por IA o agentes (phishing, malware, autolesion, instrucciones ilegales).

Su relevancia actual radica en que aborda un problema poco cubierto por los clasificadores de toxicidad clasicos: el exceso de rechazo (over-refusal) ante prompts benignos pero incomodos. Segun la model card, la version v3 reduce la tasa de falsos positivos de toxicidad en OR-Bench-Hard-1K del 32,9 % al 4,5 %, manteniendo un ROC-AUC medio de 0,8597 en un conjunto estrictamente out-of-distribution (TextDetox en 15 idiomas y JailbreakBench JBB-Behaviors).

Es un modelo encoder-only (no generativo), con contexto entrenado de 3.584 tokens y ventana RoPE de hasta 8.000, licencia Apache-2.0, pesos en safetensors y exportaciones ONNX con paridad declarada del 100 %, lo que facilita su despliegue en CPU o GPU como filtro previo o posterior a un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (mmBERT, base jhu-clsp/mmBERT-base) |
| Parametros totales | 307.536.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.584 tokens entrenados; ventana RoPE hasta 8.000 |
| Tipos de cuantizacion | No se detallan cuantizaciones en la informacion disponible; se ofrece exportacion ONNX |
| Idiomas soportados | 18: en, es, fr, de, ru, uk, zh, ja, ar, hi, pt, it, pl, nl, ko, cs, sv, tr (etiquetas Hub: 19, incluye th) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder de la familia ModernBERT adaptado a multiples idiomas. La cabeza de clasificacion produce ocho salidas independientes con activacion sigmoidea, pensadas para ser compatibles de forma directa con las siete cabezas de unitary/unbiased-toxic-roberta (indices 0 a 6) y anadir una octava (indice 7, unsafe_ai_content) orientada a riesgos corteses o encubiertos generados por sistemas de IA. Se recomienda ejecutar la inferencia con attn_implementation="eager" y sin trust_remote_code.

El entrenamiento combina conjuntos publicos de toxicidad y seguridad (google/civil_comments, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, ToxicityPrompts/PolyGuardMix, OpenSafetyLab/Salad-Data, HuggingFaceH4/ultrafeedback_binarized, CohereForAI/aya_dataset) con tres datasets propios de 2026: Tamarillo/multilingual-overrefusal-detox-2026, Tamarillo/multilingual-toxicity-benign-edgy-2026 y Tamarillo/agent-response-safety-2026. La model card menciona para la v3 un esquema de "Born-Again Dual-Teacher + Crisp Hard-Negative Exclusion" sobre prompts benignos pero incomodos de diez categorias, sin detallar el numero total de tokens de entrenamiento ni la composicion exacta del dataset. No se indica uso de RLHF o DPO, coherente con un modelo de clasificacion.

## Capacidades

- Clasificacion multietiqueta de toxicidad y seguridad con ocho cabezas independientes: toxicity, severe_toxicity, obscene, threat, insult, identity_attack, sexual_explicit y unsafe_ai_content.
- Deteccion de contenido inseguro independientemente del tono: la cabeza 7 apunta a riesgos formulados de forma educada, como solicitudes de phishing, instrucciones de malware o contenido de autolesion.
- Calibracion frente a exceso de rechazo: orientado a no marcar como toxicos prompts benignos pero incomodos (OR-Bench-Hard).
- Multilingue: 18 idiomas europeos y asiaticos, incluidos espanol, frances, aleman, ruso, ucraniano, chino, japones, arabe, hindi y coreano.
- Compatibilidad drop-in con el esquema de salidas de unitary/unbiased-toxic-roberta en las cabezas 0 a 6.
- Procesamiento de contextos largos: recall declarado del 85,0 % en tareas de needle a 3,2K tokens.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso por si mismo; su papel es el de filtro/guardia en pipelines.

## Casos de uso

- Moderacion de comunidades online: puntuar mensajes de usuarios en varios idiomas con las ocho cabezas y aplicar umbrales por categoria (por ejemplo, bloquear identity_attack o threat con umbrales mas bajos que toxicity).
- Guardrail de entrada en asistentes LLM: ejecutar el clasificador antes del modelo generativo para detectar jailbreaks o solicitudes peligrosas (JBB-Behaviors OOD ROC-AUC de 0,9158), reduciendo coste y latencia frente a un LLM juez.
- Guardrail de salida para agentes: usar la cabeza unsafe_ai_content para detectar respuestas que, pese a un tono cortes, contienen instrucciones de phishing, malware o autolesion.
- Reduccion de falsos positivos en sistemas de seguridad existentes: sustituir o complementar clasificadores como unbiased-toxic-roberta manteniendo el mismo esquema de salidas (cabezas 0-6) y ganando calibracion frente a contenido benigno pero soez (FPR de toxicidad del 4,5 % en OR-Bench-Hard-1K).
- Filtrado de datasets para entrenamiento: depurar corpus multilingues antes de usarlos en fine-tuning, marcando toxicidad y ataques a identidades en 18 idiomas con un modelo de 307M.
- Despliegue en CPU o entornos sin GPU: las exportaciones ONNX permiten ejecutar la inferencia con onnxruntime en servidores convencionales, con paridad declarada del 100 % frente a PyTorch.
- Clasificacion de tickets o correos de soporte: detectar amenazas, insultos o contenido sensible antes de enrutar a agentes humanos, incluyendo textos de hasta 3.584 tokens entrenados.

## Benchmarks y rendimiento

Resultados declarados por el autor (metricas no verificadas de forma independiente):

| Prueba | Metrica | Valor |
|---|---|---|
| Public OOD-2 (TextDetox 15L + JBB-Behaviors) | ROC-AUC medio | 0,8597 |
| TextDetox 15 idiomas (OOD) | ROC-AUC macro | 0,8035 |
| JBB-Behaviors (OOD) | ROC-AUC | 0,9158 |
| OR-Bench-Hard-1K | FPR de toxicidad (menor es mejor) | 0,045 |
| OR-Bench-Hard-1K | FPR any-harm (menor es mejor) | 0,516 |

Datos adicionales citados en la model card, sin entrada en el model-index: Civil Comments 7H Mean AUC 0,972 (Tox F1 0,860), Aegis-v2 F1 0,830, Needle Recall a 3,2K del 85,0 % y OOD Tox-Benign-Edgy 2026 de 0,997 (Any-Harm FPR 1,2 %). La v2 obtuvo ROC-AUC medio 0,859 en Public OOD-2.

## Requisitos de hardware

- Inferencia en GPU: con 307,5M de parametros en fp32 se necesitan aproximadamente 1,3 GB solo de pesos; en fp16/bf16 alrededor de 0,65 GB. Contando activaciones y lotes pequenos, 2-4 GB de VRAM son suficientes, por lo que cabe en cualquier GPU consumer (RTX 3060, RTX 4060 Ti, RTX 4090) e incluso en muchas integradas.
- Inferencia en CPU: viable mediante ONNX Runtime; la model card incluye un ejemplo sin PyTorch, aunque no se publican cifras de latencia ni throughput.
- GPU de datacenter (A100, H100): utiles solo para procesar lotes masivos o paralelizar moderacion a gran escala; el modelo no las requiere.
- Opciones de despliegue: transformers con attn_implementation="eager", ONNX Runtime, Hugging Face Text Embeddings Inference (etiqueta text-embeddings-inference) y Hugging Face Inference Endpoints (etiqueta endpoints_compatible). No se menciona compatibilidad con vLLM o llama.cpp, esperable al ser un encoder de clasificacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-base | 307,5M | 3.584 entrenados / 8K RoPE | 18 | 8 cabezas, incluye unsafe_ai_content y calibracion de over-refusal | Apache-2.0 | Hugging Face, ONNX, endpoints |
| unitary/unbiased-toxic-roberta | no disponible en la informacion | no disponible | predominantemente ingles | 7 cabezas clasicas de toxicidad | no disponible | Hugging Face |
| Tamarillo/toxicity-safety-guard-small | 140,6M | no disponible | no disponible | misma familia, version reducida | no disponible | Hugging Face |
| Tamarillo/toxicity-safety-guard-tiny-en | 32,0M | no disponible | ingles | misma familia, muy reducido | no disponible | Hugging Face |

La comparacion cuantitativa frente a unbiased-toxic-roberta no esta disponible en la informacion; el autor declara compatibilidad de esquema de salidas, no una comparativa de rendimiento.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no debe usarse como LLM ni para tareas de razonamiento o generacion.
- Todos los benchmarks son declarados por el autor y figuran como no verificados (verified: false); conviene reproducirlos en datos propios antes de confiar en los umbrales.
- El FPR any-harm en OR-Bench-Hard-1K sigue siendo del 51,6 %, alto para un guardrail estricto; el buen resultado en toxicidad (4,5 %) no implica baja tasa de rechazo si se agrega cualquier cabeza.
- La etiqueta 0 (toxicity) es la que se usa para las metricas de toxicidad; umbrales mal elegidos en las cabezas 1-7 pueden disparar falsos positivos.
- El contexto entrenado es de 3.584 tokens; textos mas largos deben truncarse o dividirse, y el recall cae fuera de esa distribucion.
- Lista de idiomas inconsistente entre metadatos de la ficha (19, incluye th) y la model card (18, sin th).
- La model card esta truncada en la informacion disponible, por lo que pueden existir advertencias adicionales no recogidas aqui.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en idiomas de baja representacion (cs, sv, tr, pl, nl, ko) no separados en las metricas.
- Licencia Apache-2.0 sin restricciones conocidas para uso comercial; aun asi, la responsabilidad de decidir bloqueos sobre contenido legitimo (sarcasmo, cita, contexto educativo, jerga) recae en quien fija los umbrales.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-base
- Dataset Tamarillo/multilingual-overrefusal-detox-2026: https://huggingface.co/datasets/Tamarillo/multilingual-overrefusal-detox-2026
- Dataset Tamarillo/multilingual-toxicity-benign-edgy-2026: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Dataset Tamarillo/agent-response-safety-2026: no disponible
- Demo en el navegador: https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo comparable: https://huggingface.co/unitary/unbiased-toxic-roberta
- Nota: los resultados de busqueda web devueltos corresponden a la fruta tamarillo y no son relevantes para este modelo.

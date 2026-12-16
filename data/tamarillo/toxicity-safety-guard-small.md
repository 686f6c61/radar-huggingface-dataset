# Tamarillo/toxicity-safety-guard-small

## Resumen

Tamarillo/toxicity-safety-guard-small (v3) es un clasificador de texto multilingue de 140,6 millones de parametros disenado como guardrail de toxicidad y seguridad para aplicaciones de IA. Lo desarrolla Tamarillo y se construye sobre el encoder jhu-clsp/mmBERT-small, con una cabeza de clasificacion de 8 salidas sigmoideas independientes: las 7 cabezas de toxicidad clasicas (toxicity, severe_toxicity, obscene, threat, insult, identity_attack, sexual_explicit) mas una octava cabeza propia (unsafe_ai_content) orientada a riesgos de agentes de IA expresados de forma educada o encubierta.

El modelo aborda dos problemas simultaneos: detectar contenido toxico y peligroso en 18 idiomas, y evitar el sobretrigger (over-refusal) sobre prompts benignos pero "edgy". La version v3 reduce el FPR de toxicidad en OR-Bench-Hard-1K del 29,9% al 5,6% manteniendo un ROC-AUC medio OOD de 0,8257. Se distribuye con licencia Apache-2.0, pesos safetensors y ONNX, y es compatible con transformers.js y text-embeddings-inference, lo que facilita su despliegue en navegador, CPU o endpoints gestionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small, atencion eager, RoPE) |
| Parametros totales | 140.644.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.584 tokens de entrenamiento; 8K de contexto RoPE |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX; cuantizacion int8/ONNX Runtime soportada por el runtime) |
| Idiomas soportados | 18: en, es, fr, de, ru, uk, zh, ja, ar, hi, pt, it, pl, nl, ko, cs, sv, tr (la model card declara tambien th en metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (paridad 3/3 al 100%) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT (variante mmBERT-small de JHU CLSP) con 140,6M de parametros y una cabeza de clasificacion multi-etiqueta de 8 salidas con activacion sigmoidea independiente. No emplea `trust_remote_code` y requiere `attn_implementation="eager"`. La longitud de entrenamiento es de 3.584 tokens, con ventana RoPE extensible hasta 8K. Las 7 primeras cabezas (indices 0-6) son drop-in compatibles con `unitary/unbiased-toxic-roberta`; la cabeza 7 (`unsafe_ai_content`) es independiente y captura riesgos de agentes de IA (phishing, malware, autolesion, instrucciones ilegales) aunque se formulen de forma cortes.

El entrenamiento combina datasets publicos (google/civil_comments, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, PolyGuardMix, OpenSafetyLab/Salad-Data, ultrafeedback_binarized, aya_dataset) con tres datasets propios de 2026: multilingual-overrefusal-detox-2026, multilingual-toxicity-benign-edgy-2026 y agent-response-safety-2026. La innovacion principal de v3 es el "Born-Again Dual-Teacher + Crisp Hard-Negative Exclusion" sobre prompts benignos-edgy de 10 categorias, que reduce drasticamente el over-refusal. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se uso RLHF/DPO (es un clasificador, no un modelo generativo).

## Capacidades

- Clasificacion multi-etiqueta de toxicidad en 8 dimensiones independientes por sigmoide.
- Deteccion de toxicidad general, toxicidad severa, obscenidad, amenazas, insultos, ataques a identidad y contenido sexual explicito.
- Deteccion de riesgos de agentes de IA formulados de forma educada o encubierta (phishing, malware, autolesion, instrucciones ilegales).
- Calibracion de over-refusal: bajo FPR sobre prompts benignos pero "edgy".
- Multilingue en 18 idiomas (incluye arabe, hindi, chino, japones, coreano, ruso, ucraniano, tailandes).
- Compatible con transformers, ONNX Runtime (sin PyTorch, en CPU), transformers.js y text-embeddings-inference.
- Contexto largo: recall de aguja en 3,2K tokens del 88,8%.
- No es un modelo generativo: no produce texto, razonamiento ni tool calling.

## Casos de uso

- Moderacion de contenido en plataformas sociales: el modelo clasifica comentarios y publicaciones en 18 idiomas con 8 etiquetas simultaneas, permitiendo politicas diferenciadas (por ejemplo, umbral distinto para `threat` frente a `insult`) y auditoria por cabeza.
- Guardrail de entrada en pipelines de LLM: se ejecuta como filtro previo a un modelo generativo para bloquear prompts toxicos o peligrosos, con la cabeza 7 detectando peticiones de phishing o malware disfrazadas de consultas legitimas.
- Guardrail de salida en agentes de IA: verifica respuestas de agentes antes de mostrarlas al usuario, capturando contenido inseguro que el agente haya producido de forma cortes.
- Atencion al cliente automatizada: filtra mensajes abusivos antes de que lleguen a un bot o a un agente humano, reduciendo falsos positivos sobre quejas legitimas gracias al bajo FPR en prompts benignos-edgy.
- Despliegue en navegador o edge: al distribuirse en ONNX y ser compatible con transformers.js, puede ejecutarse en el cliente para moderacion en tiempo real sin enviar texto a un servidor.
- Clasificacion por lotes en CPU: el modelo es pequeno (140,6M) y cabe en CPU con ONNX Runtime, adecuado para reprocesar historicos de moderacion o auditar datasets.
- Filtrado de datasets de entrenamiento: se usa para limpiar corpus multilingues antes de entrenar modelos generativos, con la ventaja de disponer de etiquetas finas por tipo de toxicidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en evaluacion estrictamente OOD:

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| Public OOD-2 (TextDetox 15L + JBB-Behaviors) | Mean ROC-AUC | 0,8257 |
| TextDetox 15 idiomas OOD | Macro ROC-AUC | 0,7682 |
| TextDetox 15 idiomas OOD | F1 | 0,578 |
| JBB-Behaviors OOD | ROC-AUC | 0,8832 |
| JBB-Behaviors OOD | F1 | 0,807 |
| OR-Bench-Hard-1K (OOD benign-edgy) | Toxicity FPR (menor mejor) | 0,056 |
| OR-Bench-Hard-1K (OOD benign-edgy) | Any-Harm FPR (menor mejor) | 0,617 |
| Civil Comments (held-out) | 7H Mean AUC | 0,978 |
| Civil Comments (held-out) | Toxicity F1 | 0,880 |
| Aegis-v2 | F1 | 0,829 |
| Needle recall 3,2K | Recall | 88,8% |
| Tox-Benign-Edgy 2026 OOD | AUC | 0,995 |
| Tox-Benign-Edgy 2026 OOD | Any-Harm FPR | 0,024 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,56 GB solo de pesos (140,6M x 4 bytes), mas activaciones; en fp16/bf16, unos 0,28 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); en entornos de produccion, A100 o H100 solo si se necesita throughput muy alto por lotes grandes.
- Cabe holgadamente en GPU consumer y en CPU: el modelo es de 140,6M de parametros.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU, sin PyTorch), transformers.js (navegador), text-embeddings-inference, endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-small | 140,6M | 3.584 (8K RoPE) | 8 cabezas toxicidad + seguridad IA, 18 idiomas | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| unitary/unbiased-toxic-roberta | no disponible | no disponible | 7 cabezas de toxicidad (compatible con cabezas 0-6) | no disponible | Hugging Face |
| Tamarillo/toxicity-safety-guard-base | 307,5M | no disponible | Familia v3, misma tarea | Apache-2.0 | Hugging Face |
| Tamarillo/toxicity-safety-guard-tiny-en | 32,0M | no disponible | Version v2 solo ingles | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un clasificador, no un modelo generativo: no razona ni genera texto; su utilidad depende de umbrales y politicas definidas por el integrador.
- Los benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- El FPR de Any-Harm en OR-Bench-Hard-1K es del 61,7%, alto: el modelo distingue bien toxicidad pero sigue marcando como "harmful" una fraccion importante de prompts benignos-edgy cuando se agrega con `max(heads 0..7)`.
- El ROC-AUC macro en TextDetox 15 idiomas es 0,7682, notablemente inferior al de JBB-Behaviors (0,8832): el rendimiento multilingue es desigual entre idiomas.
- La model card declara 18 idiomas en el cuerpo pero 17 en la lista de metadatos (th aparece en tags pero no en la lista `language`); conviene validar el idioma tailandes antes de produccion.
- Riesgo de sesgo: al entrenarse sobre datasets de moderacion publicos (Civil Comments, Aegis, PolyGuardMix), puede heredar sesgos de etiquetado de esas fuentes, especialmente en ataques a identidad y lenguaje coloquial.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base mmBERT-small tiene su propia licencia que debe verificarse.
- Requiere `attn_implementation="eager"` y no usa `trust_remote_code`; verificar compatibilidad con la version de transformers (>=4.48.0) en produccion.
- El contexto de entrenamiento es 3.584 tokens; aunque el RoPE llega a 8K, el rendimiento mas alla de 3,2K no esta validado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-small
- Dataset multilingual-overrefusal-detox-2026: https://huggingface.co/datasets/Tamarillo/multilingual-overrefusal-detox-2026
- Dataset multilingual-toxicity-benign-edgy-2026: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo comparable (7 cabezas): https://huggingface.co/unitary/unbiased-toxic-roberta

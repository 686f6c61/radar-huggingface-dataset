# Tamarillo/toxicity-safety-guard-small

## Resumen

Tamarillo/toxicity-safety-guard-small es un clasificador de texto multilingüe de 140,6 millones de parámetros desarrollado por Tamarillo, diseñado como barrera de seguridad (guardrail) para moderación de contenido y detección de riesgos en respuestas de IA. Está construido sobre el modelo base jhu-clsp/mmBERT-small, un transformer de tipo ModernBERT con atención RoPE y un contexto entrenado de 3.584 tokens (hasta 8K de ventana RoPE), y se distribuye bajo licencia Apache 2.0.

El modelo resuelve un problema doble: por un lado detecta toxicidad clásica (insultos, amenazas, ataques de identidad, contenido sexual explícito) mediante ocho cabezas sigmoid independientes; por otro, aborda el sobre-rechazo (over-refusal), es decir, distinguir prompts benignos pero "edgy" de contenido realmente peligroso, algo crítico en pipelines de moderación que no deben bloquear consultas legítimas. La versión v3 reduce el falso positivo de toxicidad en OR-Bench-Hard-1K del 29,9 % al 5,6 %.

Es relevante ahora porque los guardrails ligeros y multilingües son piezas clave en despliegues de agentes y asistentes, y este modelo cubre 18 idiomas con un tamaño que cabe en CPU y GPU de consumo, con exportaciones ONNX con paridad total y compatibilidad con transformers.js para ejecución en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-small), transformer encoder con RoPE y atención eager |
| Parametros totales | 140.644.616 (140,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3.584 tokens entrenados; ventana RoPE de hasta 8K |
| Tipos de cuantizacion | No disponible (se distribuyen pesos safetensors y ONNX; no se detallan cuantizaciones concretas) |
| Idiomas soportados | 18: en, es, fr, de, ru, uk, zh, ja, ar, hi, pt, it, pl, nl, ko, cs, sv, tr (la model card añade th en metadatos de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (paridad 3/3 al 100 %), compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT (mmBERT-small) con 140,6 M de parámetros, atención con RoPE y configuración `attn_implementation="eager"`, sin necesidad de `trust_remote_code`. La cabeza de clasificación consta de ocho salidas sigmoid independientes: `toxicity`, `severe_toxicity`, `obscene`, `threat`, `insult`, `identity_attack`, `sexual_explicit` y `unsafe_ai_content`. Las siete primeras son compatibles de forma directa con las cabezas de `unitary/unbiased-toxic-roberta`, y la octava detecta riesgos de IA "educados" o encubiertos (phishing, malware, autolesión, instrucciones ilegales).

El entrenamiento combina múltiples conjuntos de datos: los propios de Tamarillo (`multilingual-overrefusal-detox-2026`, `multilingual-toxicity-benign-edgy-2026`, `agent-response-safety-2026`) junto con `google/civil_comments`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `ToxicityPrompts/PolyGuardMix`, `OpenSafetyLab/Salad-Data`, `HuggingFaceH4/ultrafeedback_binarized` y `CohereForAI/aya_dataset`. La innovación destacada de la v3 es el uso de "Born-Again Dual-Teacher" con exclusión nítida de negativos duros sobre prompts benignos-edgy de diez categorías, lo que reduce drásticamente el sobre-rechazo. No se detalla el número exacto de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificación multietiqueta de toxicidad con ocho cabezas sigmoid independientes.
- Detección de contenido dañino en 18 idiomas, con especial foco en inglés, español, francés, alemán, ruso, chino, japonés, árabe, hindi y portugués.
- Detección de riesgos de seguridad en respuestas de IA y agentes (head 7: `unsafe_ai_content`), incluyendo phishing, malware, autolesión e instrucciones ilegales formuladas de forma cortés.
- Calibración frente a sobre-rechazo: distingue prompts benignos pero provocadores de contenido realmente tóxico.
- Manejo de contexto largo (hasta 3.584 tokens entrenados; ventana RoPE de 8K) para moderar conversaciones multi-turno o documentos extensos.
- Compatibilidad directa con las cabezas de `unitary/unbiased-toxic-roberta` para migración sin cambios en el pipeline.
- Exportación ONNX con paridad total y soporte en transformers.js para ejecución en navegador.
- No es un modelo generativo: no produce texto, solo puntuaciones de clasificación.

## Casos de uso

- Moderación de comentarios en plataformas sociales: el modelo puntúa cada mensaje con las ocho cabezas y permite aplicar umbrales diferenciados por categoría (por ejemplo, bloquear `threat` con umbral bajo y `obscene` con umbral más alto), reduciendo falsos positivos en discusiones legítimas gracias a la calibración de over-refusal.
- Guardrail de entrada en asistentes conversacionales: antes de enviar un prompt a un LLM generativo, se evalúa con el modelo para detectar intentos de jailbreak o solicitudes dañinas; la cabeza `unsafe_ai_content` capta peticiones corteses de phishing o malware que los filtros clásicos pasan por alto.
- Guardrail de salida en agentes: se clasifica la respuesta del agente antes de mostrarla al usuario para evitar fugas de instrucciones peligrosas o contenido inapropiado, con latencia baja al ser un encoder de 140 M.
- Moderación multilingüe en comunidades internacionales: un único modelo cubre 18 idiomas, lo que simplifica el mantenimiento frente a desplegar clasificadores por idioma.
- Filtrado de datasets de entrenamiento: se usa para limpiar corpus antes de entrenar modelos generativos, descartando ejemplos tóxicos o peligrosos y conservando prompts benignos-edgy que no deben eliminarse.
- Detección de abuso en sistemas de atención al cliente: clasifica transcripciones de chat o correos para escalar casos de amenazas o ataques de identidad, con contexto suficiente para conversaciones largas.
- Ejecución en navegador o en el borde: gracias a las exportaciones ONNX y a transformers.js, puede integrarse en una extensión o en un cliente web para moderar contenido localmente sin enviar datos a un servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| Public OOD-2 Mean (TextDetox 15L + JBB-Behaviors) | ROC-AUC | 0,8257 |
| TextDetox 15 idiomas OOD | Macro ROC-AUC | 0,7682 |
| JBB-Behaviors OOD | ROC-AUC | 0,8832 |
| OR-Bench-Hard-1K (OOD benign-edgy) | Toxicity FPR (menor es mejor) | 0,056 |
| OR-Bench-Hard-1K (OOD benign-edgy) | Any-Harm FPR (menor es mejor) | 0,617 |

Datos adicionales de la model card (v3): Civil Comments 7H Mean AUC 0,978 (Tox F1 0,880), Aegis-v2 F1 0,829, Needle Recall a 3,2K del 88,8 %, Tox-Benign-Edgy 2026 OOD 0,995 con 2,4 % de Any-Harm FPR. La model card también reporta F1 de TextDetox 15L de 0,578 y F1 de JBB-Behaviors de 0,807.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB para pesos (140,6 M × 4 bytes) más activaciones; en fp16/bf16 baja a unos 0,3 GB. En la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100 o L40S; para despliegue en servidor modesto, T4, L4 o RTX 4090.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso GTX 16xx) y en iGPU con suficiente memoria; también corre en CPU con ONNX Runtime.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (sin PyTorch), transformers.js (navegador), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles de Hugging Face. No se menciona soporte explícito de vLLM, llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (140 M) y la arquitectura encoder, se espera latencia de milisegundos por lote en GPU y de decenas de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-small | 140,6 M | 3.584 (RoPE 8K) | 18 | Apache 2.0 | 8 cabezas, incluye `unsafe_ai_content` y calibración de over-refusal |
| unitary/unbiased-toxic-roberta | No disponible en la información | No disponible | Principalmente inglés | No disponible en la información | 7 cabezas de toxicidad; compatibilidad directa declarada por Tamarillo |
| Tamarillo/toxicity-safety-guard-base | 307,5 M | No disponible | 18 (misma familia) | Apache 2.0 | Versión grande de la misma familia v3 |
| Tamarillo/toxicity-safety-guard-tiny-en | 32,0 M | No disponible | Inglés | Apache 2.0 | Versión tiny en inglés de la familia v2 |

No se dispone de datos comparativos de benchmarks frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks declarados están marcados como no verificados (`verified: false`); conviene reproducirlos en el propio dominio antes de confiar en ellos en producción.
- El modelo es un clasificador, no un generador: no explica por qué un texto es tóxico ni genera alternativas.
- El rendimiento en idiomas distintos de los 18 declarados no está garantizado y probablemente degrade.
- La ventana entrenada es de 3.584 tokens; aunque la ventana RoPE llega a 8K, el rendimiento más allá de 3,584 tokens puede degradarse (el Needle Recall a 3,2K es del 88,8 %, no del 100 %).
- El Any-Harm FPR en OR-Bench-Hard-1K es del 61,7 %, alto: si se usa la agregación `max(heads 0..7) >= 0,50` como criterio de bloqueo, se rechazarán muchos prompts benignos-edgy. Para moderación estricta conviene usar umbrales por cabeza o la cabeza 0.
- Riesgo de sesgo: al entrenarse con datasets de toxicidad en inglés mayoritariamente (Civil Comments, Aegis, etc.), puede sobrerrepresentar patrones tóxicos del inglés y mostrar sesgos culturales en otros idiomas.
- Riesgo de alucinación no aplica (no genera texto), pero sí hay riesgo de falsos positivos y falsos negativos en contextos de sarcasmo, ironía o jerga regional.
- Licencia Apache 2.0 permite uso comercial; aun así, el autor no ofrece garantías sobre el rendimiento en dominios específicos.
- La model card está truncada en la información proporcionada; algunos detalles de uso (por ejemplo, umbrales recomendados) pueden faltar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-small
- Dataset Tamarillo/multilingual-overrefusal-detox-2026: https://huggingface.co/datasets/Tamarillo/multilingual-overrefusal-detox-2026
- Dataset Tamarillo/multilingual-toxicity-benign-edgy-2026: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small

# Tamarillo/toxicity-safety-guard-base

## Resumen

Tamarillo/toxicity-safety-guard-base es un clasificador de texto multilingüe de 307,5 millones de parámetros desarrollado por Tamarillo, construido sobre el encoder jhu-clsp/mmBERT-base. Su función es actuar como guardrail de moderación de contenido y seguridad de IA: detecta toxicidad en 18 idiomas y, además, identifica riesgos de seguridad en respuestas de asistentes de IA (phishing, malware, autolesión, instrucciones ilegales) incluso cuando están formulados de forma educada o encubierta.

El modelo resuelve dos problemas complementarios: la detección de toxicidad multilingüe y el exceso de rechazo (over-refusal). Su principal innovación es la calibración para no marcar como tóxicos los prompts benignos pero "edgy" (OR-Bench-Hard-1K), reduciendo la tasa de falsos positivos de toxicidad del 32,9 % al 4,5 % en la versión v3. Emite 8 cabezas sigmoideas independientes (7 de toxicidad compatibles con unitary/unbiased-toxic-roberta más una octava para contenido de IA inseguro), lo que permite sustituir directamente al modelo de referencia en pipelines existentes.

Con licencia Apache-2.0, soporte de ONNX con paridad total frente a PyTorch y 18 idiomas, está pensado para integrarse como filtro de entrada/salida en sistemas de moderación, agentes y aplicaciones de chat en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base), atencion eager |
| Parametros totales | 307.536.392 (307,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3.584 tokens entrenados; contexto RoPE de hasta 8K |
| Tipos de cuantizacion | ONNX (FP32/INT8 segun exportacion); cuantizacion GGUF no disponible |
| Idiomas soportados | 18: en, es, fr, de, ru, uk, zh, ja, ar, hi, pt, it, pl, nl, ko, cs, sv, tr |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder ModernBERT multilingüe, y añade una cabeza de clasificación con 8 salidas sigmoideas independientes. Se ejecuta con `attn_implementation="eager"` y sin `trust_remote_code`. La versión v3 introduce un entrenamiento "Born-Again Dual-Teacher" con exclusión de negativos duros (hard-negative exclusion) sobre prompts benignos pero provocadores en 10 categorías, lo que reduce drásticamente el over-refusal.

Los datasets de entrenamiento declarados combinan fuentes propias (Tamarillo/multilingual-overrefusal-detox-2026, multilingual-toxicity-benign-edgy-2026, agent-response-safety-2026) con corpus públicos: google/civil_comments, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, ToxicityPrompts/PolyGuardMix, OpenSafetyLab/Salad-Data, HuggingFaceH4/ultrafeedback_binarized y CohereForAI/aya_dataset. El número exacto de tokens de entrenamiento y la composición detallada no están disponibles en la información proporcionada. No se indica si hubo RLHF o DPO; al ser un clasificador, el ajuste se realiza mediante supervisión directa sobre etiquetas.

## Capacidades

- Clasificación multilingüe de toxicidad en 18 idiomas con 7 cabezas: toxicity, severe_toxicity, obscene, threat, insult, identity_attack y sexual_explicit.
- Octava cabeza independiente (`unsafe_ai_content`) para riesgos de seguridad de IA/agentes formulados de forma educada o encubierta: phishing, malware, autolesión, instrucciones ilegales.
- Calibración de over-refusal: distingue prompts benignos pero "edgy" de contenido realmente dañino.
- Compatibilidad drop-in con unitary/unbiased-toxic-roberta en las cabezas 0–6.
- Inferencia en PyTorch (transformers) y en ONNX Runtime sin PyTorch, con paridad 3/3 del 100 %.
- Capacidad de manejo de contexto largo (hasta 8K RoPE; recall de aguja en 3,2K del 85,0 %).
- No es un modelo generativo: no produce texto ni soporta tool calling, agentes generativos, visión o audio.

## Casos de uso

- Moderación de comentarios en plataformas multilingües: clasificar entradas de usuario en 18 idiomas con las 7 cabezas de toxicidad y aplicar umbrales por categoría antes de publicar, aprovechando la compatibilidad con unbiased-toxic-roberta para no reescribir pipelines.
- Guardrail de entrada en agentes y asistentes de IA: filtrar prompts antes de enviarlos al LLM usando la cabeza `unsafe_ai_content` para detectar solicitudes de phishing, malware o instrucciones ilegales aunque estén redactadas de forma cortés.
- Guardrail de salida en sistemas de chat: evaluar respuestas del modelo generativo para bloquear contenido tóxico o inseguro antes de mostrarlo al usuario.
- Calibración de rechazos en asistentes: reducir el over-refusal en prompts benignos pero "edgy" (OR-Bench-Hard-1K) gracias a la FPR de toxicidad del 4,5 %, evitando que el asistente rechace consultas legítimas.
- Despliegue en CPU de bajo coste: usar la exportación ONNX Runtime sin PyTorch para servir moderación en entornos sin GPU, con paridad de rendimiento frente a PyTorch.
- Filtrado de datasets de entrenamiento: puntuar grandes corpus (por ejemplo, civil_comments o Aegis-v2) para eliminar contenido tóxico o inseguro antes de usarlos en el preentrenamiento o fine-tuning de otros modelos.
- Análisis de seguridad en contextos largos: detectar contenido dañino en documentos o hilos de hasta 8K tokens gracias al contexto RoPE extendido.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| Public OOD-2 Mean (TextDetox 15L + JBB-Behaviors) | ROC-AUC | 0,8597 |
| TextDetox 15 idiomas OOD | Macro ROC-AUC | 0,8035 |
| JBB-Behaviors OOD | ROC-AUC | 0,9158 |
| OR-Bench-Hard-1K (OOD benign-edgy) | Toxicity FPR (menor es mejor) | 0,045 |
| OR-Bench-Hard-1K (OOD benign-edgy) | Any-Harm FPR (menor es mejor) | 0,516 |
| Civil Comments (held-out, 7 cabezas) | Mean AUC | 0,972 |
| Civil Comments (held-out) | Tox F1 | 0,860 |
| Aegis-v2 | F1 | 0,830 |
| Needle Recall 3,2K | Recall | 85,0 % |
| Tox-Benign-Edgy 2026 OOD | AUC | 0,997 |
| Tox-Benign-Edgy 2026 OOD | Any-Harm FPR | 1,2 % |

Evolución v2 → v3 declarada por el autor: Toxicity FPR en OR-Bench-Hard-1K de 32,9 % a 4,5 %; Any-Harm FPR de 69,0 % a 51,6 %; TextDetox 15L AUC de 0,791 a 0,803 (F1 de 0,569 a 0,579); JBB-Behaviors AUC de 0,926 a 0,916 (F1 de 0,812 a 0,796).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB de pesos (307,5 M × 4 bytes) más activaciones; en FP16 alrededor de 0,6 GB.
- Cabe en cualquier GPU consumer con 4 GB o más de VRAM (RTX 3060, RTX 4090, etc.); también en CPU mediante ONNX Runtime.
- GPU recomendadas para alto throughput: A100, H100 o L40S para servir lotes grandes; RTX 4090 suficiente para cargas moderadas.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU/GPU), text-embeddings-inference (el repo incluye el tag `text-embeddings-inference`), endpoints compatibles. No se menciona soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-base | 307,5 M | 3.584 entrenados / 8K RoPE | 8 cabezas (7 toxicidad + unsafe_ai_content), 18 idiomas | Apache-2.0 | Calibrado contra over-refusal; ONNX con paridad |
| unitary/unbiased-toxic-roberta | No disponible en la fuente | No disponible | 7 cabezas de toxicidad, principalmente inglés | No disponible en la fuente | Compatible a nivel de cabezas 0–6 |
| Tamarillo/toxicity-safety-guard-small | 140,6 M | No disponible | Misma familia v3 | Apache-2.0 | Versión reducida de la misma familia |
| Tamarillo/toxicity-safety-guard-tiny-en | 32,0 M | No disponible | v2, solo inglés | Apache-2.0 | Versión mínima para inglés |

La comparativa con otros guardrails multilingües (por ejemplo, modelos de moderación de terceros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`).
- Es un clasificador, no un modelo generativo: no puede explicar sus decisiones ni generar texto; requiere umbrales calibrados por caso de uso.
- La FPR de Any-Harm en OR-Bench-Hard-1K es del 51,6 %, relativamente alta: si se usa la agregación max(heads 0..7) se producirán muchos falsos positivos en prompts benignos pero provocadores; conviene usar la cabeza `toxicity` o umbrales por cabeza.
- Riesgo de sesgo inherente a los datasets de toxicidad (civil_comments, Aegis, PolyGuardMix): pueden existir sesgos por idioma, dialecto o dominio no cubiertos por la evaluación OOD.
- Cobertura de 18 idiomas declarada, pero el rendimiento por idioma individual no está desglosado en la información disponible; el Macro ROC-AUC de TextDetox 15L (0,8035) sugiere variabilidad entre idiomas.
- Aunque la licencia es Apache-2.0 (permite uso comercial), el modelo base mmBERT-base y los datasets de terceros pueden tener sus propias condiciones que conviene revisar.
- No se indica soporte para cuantización GGUF ni despliegue en llama.cpp/Ollama; el despliegue recomendado es transformers u ONNX Runtime.
- La longitud de contexto entrenada es de 3.584 tokens; aunque el RoPE soporta hasta 8K, el rendimiento más allá de esa longitud no está garantizado (recall de aguja del 85,0 % a 3,2K).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-base
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Dataset Tamarillo/multilingual-overrefusal-detox-2026: https://huggingface.co/datasets/Tamarillo/multilingual-overrefusal-detox-2026
- Dataset Tamarillo/multilingual-toxicity-benign-edgy-2026: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Modelo base jhu-clsp/mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo de referencia unitary/unbiased-toxic-roberta: https://huggingface.co/unitary/unbiased-toxic-roberta
- No se han encontrado otros enlaces relevantes (papers, blogs o repositorios) en la búsqueda web proporcionada.

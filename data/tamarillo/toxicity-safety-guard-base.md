# Tamarillo/toxicity-safety-guard-base

## Resumen

Tamarillo/toxicity-safety-guard-base es un clasificador de texto (`text-classification`) de la organización Tamarillo, construido sobre el modelo base jhu-clsp/mmBERT-base y publicado con licencia Apache-2.0. Con 307,5 millones de parámetros, actúa como un sistema de guardrails multilingüe que puntúa textos en 18 idiomas frente a siete categorías de toxicidad (toxicidad general, toxicidad severa, obscenidad, ataque de identidad, insulto, amenaza y contenido sexual explícito) más una octava cabeza dedicada a riesgos de seguridad en respuestas de IA (`unsafe_ai_content`). El objetivo principal es doble: moderar contenido tóxico y, al mismo tiempo, calibrar el sobre-rechazo para no bloquear peticiones benignas aunque tengan un tono áspero.

El modelo está diseñado como reemplazo directo de `unitary/unbiased-toxic-roberta`: expone las mismas siete cabezas sigmoideas independientes (índices 0 a 6) y añade la octava para seguridad de IA, lo que permite sustituirlo en pipelines existentes sin reentrenar la lógica de umbrales. Se distribuye en formato ONNX cuantizado (611,4 MB en INT8, 587,0 MB en FP16) y en safetensors para PyTorch, con soporte para `transformers`, `onnxruntime`, LiteLLM y `protectai/llm-guard`. Su relevancia actual radica en que combina detección de toxicidad y seguridad de agentes en un único modelo compacto ejecutable en CPU (52,04 ms para 64 tokens en INT8), con métricas declaradas de ROC-AUC de 0,8597 en un conjunto OOD-2 público y una tasa de falsos positivos del 4,5 % en OR-Bench-Hard-1K para la categoría de toxicidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (mmBERT), con cabezas de clasificación sigmoideas múltiples |
| Parámetros totales | 307.536.392 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 3.584 tokens entrenados (8K nativos según el autor; `max_length=3584` en los ejemplos) |
| Tipos de cuantización | FP16 (587,0 MB ONNX), INT8 cuantizado (611,4 MB ONNX), safetensors en precisión completa |
| Idiomas soportados | 18: en, es, fr, de, ru, uk, zh, ja, ar, hi, pt, it, pl, nl, ko, cs, sv, tr (la model card lista también th) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (FP16 e INT8 cuantizado) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder transformer multilingüe de la familia ModernBERT, y le añade ocho cabezas de clasificación independientes con activación sigmoidea: siete para toxicidad (toxicidad, toxicidad severa, obscenidad, ataque de identidad, insulto, amenaza y contenido sexual explícito) y una octava para `unsafe_ai_content`. Esta configuración multi-cabeza con sigmoide permite que las categorías no sean mutuamente excluyentes y que el umbral se calibre de forma independiente por clase.

El entrenamiento combina datasets públicos y propios: `Tamarillo/multilingual-overrefusal-detox-2026`, `Tamarillo/multilingual-toxicity-benign-edgy-2026`, `Tamarillo/agent-response-safety-2026`, `google/civil_comments`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `ToxicityPrompts/PolyGuardMix`, `OpenSafetyLab/Salad-Data`, `argilla/ultrafeedback-binarized-preferences-cleaned` y `CohereForAI/aya_dataset`. La model card menciona explícitamente la inclusión de ejemplos benignos con tono áspero (benign-edgy) y de respuestas de agentes, lo que explica el foco en calibrar el sobre-rechazo. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición proporcional del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación multilingüe de toxicidad en 18 idiomas con ocho cabezas sigmoideas independientes.
- Detección de riesgos de seguridad en contenido generado por IA (`unsafe_ai_content`), incluido contenido peligroso redactado de forma educada y sin profanidad.
- Calibración de sobre-rechazo: el modelo está optimizado para no marcar como tóxicas peticiones benignas con tono áspero (métricas en OR-Bench-Hard-1K).
- Ejecución ligera en CPU y en navegador mediante ONNX Runtime y WebAssembly (demo pública en Spaces).
- Compatibilidad como guardrail en producción con LiteLLM (`TamarilloLocalGuardrail`) y `protectai/llm-guard`.
- Reemplazo directo de `unitary/unbiased-toxic-roberta` en las siete cabezas de toxicidad estándar.
- Salida por probabilidades calibradas tras sigmoide, apta para umbrales configurables por categoría.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes. Es exclusivamente un clasificador.

## Casos de uso

- Moderación de contenido en foros y comentarios: el modelo puntúa cada mensaje en las siete categorías de toxicidad y permite aplicar umbrales por categoría antes de publicar, con cobertura en 18 idiomas y hasta 3.584 tokens por entrada.
- Guardrail de entrada en aplicaciones de chat con LLM: como filtro previo a la generación, detecta peticiones dañinas o jailbreaks (ROC-AUC de 0,9158 en JBB-Behaviors OOD) y bloquea o redirige antes de invocar al modelo generativo.
- Guardrail de salida en agentes de IA: la cabeza `unsafe_ai_content` detecta respuestas peligrosas redactadas con educación, algo que los clasificadores de toxicidad clásicos pasan por alto.
- Reducción de sobre-rechazo en asistentes: al calibrarse sobre OR-Bench-Hard-1K con una tasa de falsos positivos del 4,5 % en toxicidad, permite que un asistente deje de rechazar peticiones legítimas con tono áspero sin relajar la detección de daño real.
- Cumplimiento y auditoría en plataformas multilingües: puede ejecutarse sobre logs históricos para etiquetar conversaciones en 18 idiomas y alimentar informes de moderación o de seguridad (DSA, políticas internas).
- Despliegue en entornos sin GPU: con ONNX INT8 en CPU (52,04 ms para 64 tokens) se puede integrar en servicios de bajo coste, funciones serverless o incluso en el navegador vía WASM.
- Sustitución directa en pipelines existentes que ya usan `unitary/unbiased-toxic-roberta`: las cabezas 0 a 6 replican la estructura esperada, por lo que la migración solo requiere cambiar el `model_id` y, opcionalmente, añadir la octava categoría.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en la model card (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| Public OOD-2 (TextDetox 15 idiomas + JBB-Behaviors) | Media ROC-AUC | 0,8597 |
| TextDetox 15 idiomas OOD | Macro ROC-AUC | 0,8035 |
| JailbreakBench JBB-Behaviors OOD | ROC-AUC | 0,9158 |
| OR-Bench-Hard-1K | FPR de toxicidad (menor es mejor) | 0,045 |
| OR-Bench-Hard-1K | FPR de Any-Harm (menor es mejor) | 0,516 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, y no sería pertinente: se trata de un clasificador, no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada: no aplica realmente; el modelo es lo bastante pequeño para ejecutarse en CPU. En GPU, los pesos en FP16 ocupan aproximadamente 587 MB (ONNX) o ~615 MB en safetensors, más la memoria de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es sobrada; para despliegue de alto throughput, A100, H100 o L4 son adecuadas, aunque el modelo está claramente pensado para ejecutarse en CPU.
- Cabe en cualquier GPU consumer, incluso en tarjetas con 4 GB de VRAM, y en CPU con 1-2 GB de RAM libre para el modelo cuantizado.
- Opciones de despliegue: ONNX Runtime (con `providers=["CPUExecutionProvider"]`), PyTorch `transformers>=4.48.0` (con `attn_implementation="eager"` para igualar el comportami­ento de ONNX), LiteLLM (`TamarilloLocalGuardrail`), `protectai/llm-guard`, `text-embeddings-inference` según tags del Hub, y demo en navegador vía WASM.
- Latencia declarada: 52,04 ms para 64 tokens en CPU con ONNX INT8. No se ha publicado throughput en GPU ni latencias para secuencias más largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento OOD | Formatos |
|---|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-base | 307,5 M | 3.584 tokens | 18 | Apache-2.0 | ROC-AUC 0,8597 (OOD-2) | safetensors, ONNX FP16/INT8 |
| unitary/unbiased-toxic-roberta | no disponible en la información | no disponible | inglés principalmente | no disponible | no disponible | safetensors, ONNX |
| Otros guardrails de toxicidad multilingües | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de cifras de rendimiento de los modelos comparables, por lo que la comparación cuantitativa no es posible. La referencia explícita del autor es `unitary/unbiased-toxic-roberta` como modelo a sustituir, del cual replica el esquema de siete cabezas de toxicidad.

## Limitaciones y advertencias

- Modelo de clasificación: no genera texto, no razona y no soporta tool calling ni uso como agente generativo.
- Los benchmarks declarados no están verificados de forma independiente (todos marcados como `verified: false` en el `model-index`).
- La tasa de falsos positivos de "Any-Harm" en OR-Bench-Hard-1K es del 51,6 %, considerablemente alta: no es un detector fiable de cualquier tipo de daño, solo de las categorías entrenadas.
- Es un sistema de puntuación probabilística; no sustituye una revisión humana en escenarios sensibles ni puede garantizar la ausencia de contenido dañino.
- Riesgo de sesgo y de deriva cultural en idiomas poco representados: aunque declara cobertura en 18 idiomas, el detalle de composición por idioma no se ha publicado.
- Cap de contexto entrenado de 3.584 tokens (8K nativos): textos muy largos deben truncarse o dividirse, lo que puede ocultar contenido tóxico en partes no evaluadas.
- El uso comercial está permitido por la licencia Apache-2.0, pero el autor no ofrece garantías sobre el rendimiento en dominios no vistos ni sobre el cumplimiento normativo específico (DSA, COPPA, etc.).
- La cabeza `unsafe_ai_content` está orientada a respuestas de IA, no a contenido general: su comportamiento fuera de ese dominio no está documentado.
- El tamaño del repositorio (11,3 GB) incluye artefactos de entrenamiento y no refleja el tamaño de inferencia (587-611 MB en ONNX).

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-base
- Demo en Spaces (WASM): https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset Tamarillo/multilingual-overrefusal-detox-2026: https://huggingface.co/datasets/Tamarillo/multilingual-overrefusal-detox-2026
- Dataset Tamarillo/multilingual-toxicity-benign-edgy-2026: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Dataset Tamarillo/agent-response-safety-2026: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Dataset google/civil_comments: https://huggingface.co/datasets/google/civil_comments
- Dataset nvidia/Aegis-AI-Content-Safety-Dataset-2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset ToxicityPrompts/PolyGuardMix: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
- Dataset OpenSafetyLab/Salad-Data: https://huggingface.co/datasets/OpenSafetyLab/Salad-Data
- Dataset argilla/ultrafeedback-binarized-preferences-cleaned: https://huggingface.co/datasets/argilla/ultrafeedback-binarized-preferences-cleaned
- Dataset CohereForAI/aya_dataset: https://huggingface.co/datasets/CohereForAI/aya_dataset
- Modelo de referencia a sustituir: https://huggingface.co/unitary/unbiased-toxic-roberta
- Batch OR-Bench-Hard-1K: https://huggingface.co/datasets/bench-llm/or-bench

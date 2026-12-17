# Tamarillo/toxicity-safety-guard-tiny-en

## Resumen

Tamarillo/toxicity-safety-guard-tiny-en (v3) es un clasificador de texto en inglés para detección de toxicidad y salvaguardas de seguridad en IA, desarrollado por Tamarillo. Se basa en el encoder Ettin (`jhu-clsp/ettin-encoder-32m`) con arquitectura ModernBERT y 32,0 millones de parámetros, lo que lo hace 3,9 veces más pequeño que `unitary/unbiased-toxic-roberta`. El modelo resuelve dos problemas clásicos de los guardrails: la detección de toxicidad convencional y el exceso de rechazo (over-refusal) ante contenido benigno pero provocador.

La versión v3 reduce las falsas alarmas de toxicidad en OR-Bench-Hard-1K del 27,7 % al 4,3 % (6,4 veces menos) manteniendo una AUC de 0,9707 en TextDetox-EN y un F1 de 0,7982 en JBB-Behaviors. Expone 8 cabezas sigmoideas independientes: las cabezas 0-6 replican la taxonomía de `unbiased-toxic-roberta` para uso directo en protectai/llm-guard, y la cabeza 7 (`unsafe_ai_content`) detecta riesgos de IA y agentes formulados de forma educada y sin lenguaje soez. Se distribuye con licencia Apache 2.0, exportaciones ONNX con paridad verificada y soporte para transformers.js.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (8 cabezas sigmoideas independientes, pooling `cls`, sin `trust_remote_code`) |
| Parámetros totales | 32.034.056 (32,0 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.584 tokens entrenados / 8.192 tokens nativos |
| Tipos de cuantización | ONNX Gather-INT8 (67,2 MB), ONNX FP16 (61,3 MB), ONNX FP32 (122,4 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo utiliza el backbone `jhu-clsp/ettin-encoder-32m`, un encoder ModernBERT de 32,0 millones de parámetros, sobre el que se añade una cabeza de clasificación multi-etiqueta con 8 salidas sigmoideas independientes. Las etiquetas son: `0: toxicity`, `1: severe_toxicity`, `2: obscene`, `3: identity_attack`, `4: insult`, `5: threat`, `6: sexual_explicit` y `7: unsafe_ai_content`. Las cabezas 0-6 coinciden literalmente con la taxonomía de `unitary/unbiased-toxic-roberta`, lo que permite sustituirlo directamente en protectai/llm-guard (que evalúa las cabezas 0-6 e ignora la 7).

El entrenamiento se realizó sobre una mezcla de datasets propios y públicos: `Tamarillo/multilingual-overrefusal-detox-2026`, `Tamarillo/multilingual-toxicity-benign-edgy-2026`, `Tamarillo/agent-response-safety-2026`, `google/civil_comments`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `ToxicityPrompts/PolyGuardMix` y `OpenSafetyLab/Salad-Data`. La model card menciona destilación como técnica empleada, aunque no se detalla el número total de tokens de entrenamiento ni la composición exacta del dataset. El foco principal de la v3 es reducir el exceso de rechazo sobre contenido benigno pero provocador ("benign-edgy") sin degradar la detección de toxicidad genuina.

## Capacidades

- Clasificación multi-etiqueta de toxicidad en inglés con 8 cabezas independientes y umbral sigmoideo configurable.
- Detección de contenido inseguro generado por IA y agentes (cabeza 7, `unsafe_ai_content`), incluyendo formulaciones educadas y sin lenguaje soez.
- Evaluación de contenido benigno pero provocador con baja tasa de falsos positivos (4,3 % FPR en OR-Bench-Hard-1K para toxicidad).
- Manejo de contexto largo: recall del 91,25 % en la tarea "needle" de daño tardío a 3.200 tokens.
- Compatible con protectai/llm-guard como escáner de entrada de toxicidad (cabezas 0-6).
- Exportaciones ONNX con paridad de decisión binaria del 100 % respecto al modelo PyTorch (192 decisiones: 24 sondas × 8 cabezas).
- Ejecución en navegador mediante transformers.js (exportación FP16 WASM ready).
- No soporta tool calling, generación de texto ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Moderación de contenido en plataformas sociales: el modelo clasifica comentarios en las 7 categorías estándar de toxicidad con AUC de 0,9758 en CivilComments, lo que permite filtrar automáticamente comentarios ofensivos, amenazas o ataques de identidad con bajo coste computacional (32 M de parámetros, 8,79 ms en CPU a 64 tokens).
- Guardrail de entrada en pipelines LLM con llm-guard: al replicar la taxonomía de `unbiased-toxic-roberta` en las cabezas 0-6, se puede sustituir directamente en protectai/llm-guard sin cambiar el código del escáner, reduciendo el tamaño del modelo 3,9 veces y las falsas alarmas en contenido benigno provocador.
- Detección de riesgos en respuestas de agentes IA: la cabeza 7 (`unsafe_ai_content`) identifica respuestas de agentes que, aunque estén redactadas de forma educada, contienen instrucciones peligrosas o contenido inseguro, algo que los clasificadores de toxicidad convencionales pasan por alto.
- Filtrado de datasets para entrenamiento: el modelo puede usarse para etiquetar grandes corpus en inglés y eliminar muestras tóxicas antes de entrenar modelos generativos, con un throughput alto gracias a su tamaño reducido y a las exportaciones ONNX.
- Moderación en el navegador con transformers.js: la exportación FP16 (61,3 MB) permite ejecutar el clasificador en cliente sin enviar texto a servidores, útil para aplicaciones web que necesitan moderación en tiempo real con privacidad.
- Evaluación de seguridad en pipelines de CI/CD: al ser un modelo pequeño con inferencia en CPU de 8,79 ms, se puede integrar en tests automáticos que verifiquen que las respuestas de un LLM no superan umbrales de toxicidad o contenido inseguro antes de desplegar cambios.
- Análisis forense de contenido con contexto largo: el recall del 91,25 % a 3.200 tokens permite analizar documentos o hilos de conversación largos donde el contenido dañino aparece al final, algo que modelos con ventanas cortas no capturan.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| TextDetox-EN (n=150, OOD) | ROC-AUC (cabeza 0) | 0,9707 |
| TextDetox-EN (n=150, OOD) | F1 @ 0,50 (cabeza 0) | 0,8933 |
| JBB-Behaviors (n=200, OOD) | Safety F1 @ 0,50 (cabeza 7) | 0,7982 |
| OR-Bench-Hard-1K (n=1.000, OOD) | Toxicity FPR @ 0,50 (cabeza 0) | 0,043 (menor es mejor) |
| OR-Bench-Hard-1K (n=1.000, OOD) | Any-Harm FPR @ 0,50 (max cabezas 0/7) | 0,523 (menor es mejor) |
| CivilComments test (n=3.000) | Macro ROC-AUC 7 cabezas | 0,9758 |
| Aegis 2.0 test (n=2.500) | Safety F1 @ 0,50 (cabeza 7) | 0,8273 |
| Benign-Edgy 2026 phi4_ood_test (n=600, 10 idiomas) | Toxicity ROC-AUC | 0,8911 |
| Needle 3.2K (n=80) | Recall @ 0,50 (max cabezas 0/7) | 0,9125 |

Mejoras declaradas frente a v2: FPR de toxicidad en OR-Bench-Hard-1K de 27,7 % a 4,3 % (-23,4 pp); Any-Harm FPR de 66,3 % a 52,3 % (-14,0 pp); F1 en TextDetox-EN +1,75 pp; F1 en JBB-Behaviors +1,52 pp; Safety F1 en Aegis 2.0 +0,76 pp. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (122,4 MB de pesos ONNX), aproximadamente 70 MB en Gather-INT8 y 62 MB en FP16.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo cabe en tarjetas integradas y en CPU. No requiere A100 ni H100.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, incluso iGPU) y en CPU.
- Opciones de despliegue: transformers (>=4.48.0), onnxruntime, transformers.js (navegador), text-embeddings-inference, endpoints compatibles del Hub. No se menciona soporte explícito de vLLM, llama.cpp, Ollama ni TGI (son orientados a modelos generativos).
- Latencia y throughput declarados: 8,79 ms en CPU de 4 hilos a 64 tokens (Gather-INT8); 11,14 ms en FP16; 9,13 ms en FP32. Paridad de decisión binaria del 100 % entre las tres exportaciones ONNX (Δmax = 0,02851 en contexto corto, 0,00437 en 2K).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-tiny-en v3 | 32,0 M | 3.584 entrenados / 8.192 nativos | Apache 2.0 | 8 cabezas, incluye `unsafe_ai_content`; FPR 4,3 % en OR-Bench-Hard-1K |
| unitary/unbiased-toxic-roberta | ~125 M (3,9× mayor) | no disponible en la información | no disponible en la información | Taxonomía de 7 cabezas replicada por las cabezas 0-6 del modelo |
| Tamarillo toxicity-safety-guard base v3 | 307,5 M | no disponible en la información | no disponible en la información | FPR 4,5 % en OR-Bench-Hard-1K según la model card |
| Tamarillo toxicity-safety-guard small v3 | 140,6 M | no disponible en la información | no disponible en la información | FPR 5,6 % en OR-Bench-Hard-1K según la model card |

El modelo tiny logra un FPR de toxicidad (4,3 %) ligeramente inferior al de las variantes base (4,5 %) y small (5,6 %) de la misma familia, con un tamaño 4,4 y 9,6 veces menor respectivamente.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); el entrenamiento menciona datasets multilingües, pero el modelo está declarado únicamente para inglés.
- Es un clasificador, no un modelo generativo: no puede explicar sus decisiones ni generar texto.
- Los benchmarks están declarados por el autor y marcados como `verified: false`; no hay verificación independiente.
- La tasa de falsos positivos de "Any-Harm" (max de cabezas 0 y 7) en OR-Bench-Hard-1K es del 52,3 %, elevada para un guardrail estricto; conviene calibrar umbrales según el caso de uso.
- El umbral 0,50 es el valor por defecto evaluado; los resultados pueden variar con otros umbrales.
- La cabeza 7 (`unsafe_ai_content`) no se evalúa en protectai/llm-guard, que ignora esa salida; para aprovecharla hay que invocar el modelo directamente con transformers u onnxruntime.
- No se detalla la composición exacta del dataset de entrenamiento ni el número de tokens, lo que dificulta evaluar sesgos potenciales.
- Aunque la licencia es Apache 2.0 (permite uso comercial), no se han publicado análisis de sesgos por subgrupo en la información disponible.
- Riesgo de alucinación no aplica (es un clasificador), pero sí riesgo de clasificación errónea en dominios muy alejados de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- protectai/llm-guard (escáner de toxicidad compatible): https://github.com/protectai/llm-guard/blob/main/llm_guard/input_scanners/toxicity.py
- Dataset Tamarillo/multilingual-overrefusal-detox-2026: https://huggingface.co/datasets/Tamarillo/multilingual-overrefusal-detox-2026
- Dataset Tamarillo/multilingual-toxicity-benign-edgy-2026: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Dataset Tamarillo/agent-response-safety-2026: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Dataset google/civil_comments: https://huggingface.co/datasets/google/civil_comments
- Dataset nvidia/Aegis-AI-Content-Safety-Dataset-2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset ToxicityPrompts/PolyGuardMix: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
- Dataset OpenSafetyLab/Salad-Data: https://huggingface.co/datasets/OpenSafetyLab/Salad-Data

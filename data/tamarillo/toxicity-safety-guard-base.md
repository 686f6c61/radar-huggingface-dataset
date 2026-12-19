# Tamarillo/toxicity-safety-guard-base

## Resumen

Tamarillo/toxicity-safety-guard-base es un clasificador de texto multilingüe de 307,5 millones de parámetros desarrollado por Tamarillo, especializado en detección de toxicidad y seguridad de contenido de IA. Está construido sobre jhu-clsp/mmBERT-base, un encoder ModernBERT multilingüe, y se distribuye con licencia Apache 2.0. Su función principal es actuar como guardrail en pipelines de moderación de contenido y despliegues de agentes basados en LLM.

La innovación principal del modelo es su calibración frente al sobre-rechazo (over-refusal): no solo detecta toxicidad convencional, sino que está entrenado para distinguir prompts benignos pero "edgy" de contenido realmente dañino, reduciendo falsos positivos en moderación. Además, incorpora una octava cabeza independiente (`unsafe_ai_content`) orientada a riesgos de seguridad de IA formulados de forma educada o encubierta, como phishing, malware o instrucciones ilegales.

El modelo soporta 18 idiomas y está disponible en formato safetensors y ONNX, con paridad 100% entre ambos formatos. Se integra directamente en la librería transformers y es compatible con text-embeddings-inference y endpoints de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) sobre jhu-clsp/mmBERT-base |
| Parámetros totales | 307.536.392 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.584 tokens entrenados / 8K contexto RoPE |
| Tipos de cuantización | no disponible (pesos safetensors y ONNX en el repo) |
| Idiomas soportados | en, es, fr, de, ru, uk, zh, ja, ar, hi, pt, it, pl, nl, ko, cs, sv, tr, th |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en jhu-clsp/mmBERT-base, un encoder de arquitectura ModernBERT con atención RoPE y ventana de contexto extendida. Sobre esta base se han añadido 8 cabezas de clasificación independientes con activación sigmoide, en lugar de una única cabeza softmax: `toxicity`, `severe_toxicity`, `obscene`, `threat`, `insult`, `identity_attack`, `sexual_explicit` y `unsafe_ai_content`. Las siete primeras son compatibles con el esquema de unitary/unbiased-toxic-roberta, lo que facilita la sustitución directa en pipelines existentes.

El entrenamiento combina múltiples datasets: google/civil_comments, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, ToxicityPrompts/PolyGuardMix, OpenSafetyLab/Salad-Data, HuggingFaceH4/ultrafeedback_binarized, CohereForAI/aya_dataset y tres datasets propios de Tamarillo orientados a over-refusal multilingüe, benign-edgy y seguridad de respuestas de agentes. La versión v3 introduce una técnica de "Born-Again Dual-Teacher + Crisp Hard-Negative Exclusion" sobre prompts benignos-edgy en 10 categorías, que reduce el FPR de toxicidad en OR-Bench-Hard-1K del 32,9% al 4,5%. El número total de tokens de entrenamiento no está disponible en la información proporcionada.

## Capacidades

- Clasificación multietiqueta de toxicidad en 8 dimensiones independientes mediante sigmoides.
- Detección de contenido dañino en 18 idiomas, incluyendo lenguas con alfabetos no latinos (árabe, hindi, chino, japonés, ruso, ucraniano, tailandés).
- Calibración específica contra over-refusal en prompts benignos pero controvertidos.
- Detección de riesgos de seguridad de IA formulados de forma educada o encubierta (phishing, malware, autolesión, instrucciones ilegales) mediante la cabeza `unsafe_ai_content`.
- Compatible con pipelines de guardrails y moderación de contenido en producción.
- Ejecución en CPU sin PyTorch mediante ONNX Runtime.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- Soporte de contexto largo (hasta 3.584 tokens entrenados, 8K con RoPE) para clasificar documentos o conversaciones extensas.

## Casos de uso

- Moderación de contenido en plataformas UGC: el modelo clasifica comentarios, publicaciones y mensajes en 18 idiomas con 8 etiquetas simultáneas, permitiendo políticas granulares (por ejemplo, bloquear `threat` pero solo marcar `insult` para revisión humana).
- Guardrail de entrada en agentes LLM: integrado antes del modelo generativo, filtra prompts dañinos y reduce el riesgo de jailbreaks; la cabeza `unsafe_ai_content` detecta peticiones encubiertas de phishing o malware.
- Guardrail de salida en asistentes conversacionales: clasifica las respuestas del LLM antes de mostrarlas al usuario, con contexto de hasta 3.584 tokens para evaluar respuestas largas.
- Reducción de falsos positivos en moderación: la calibración contra over-refusal (FPR de toxicidad del 4,5% en OR-Bench-Hard-1K) permite moderar sin bloquear prompts legítimos sobre seguridad, medicina o ficción.
- Sustitución directa de unitary/unbiased-toxic-roberta: las cabezas 0-6 mantienen el esquema del modelo de referencia, por lo que los pipelines existentes pueden migrar cambiando el checkpoint sin reescribir la lógica de agregación.
- Clasificación en CPU para entornos sin GPU: la versión ONNX permite desplegar el modelo en servidores CPU con latencia aceptable para moderación en tiempo casi real.
- Análisis de conversaciones multi-turno: con 3.584 tokens de contexto entrenado, puede clasificar hilos completos de atención al cliente o foros para detectar toxicidad acumulada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| Public OOD-2 Mean ROC-AUC | ROC-AUC | 0,8597 |
| TextDetox 15L OOD Macro ROC-AUC | ROC-AUC | 0,8035 |
| JBB-Behaviors OOD ROC-AUC | ROC-AUC | 0,9158 |
| OR-Bench-Hard-1K Toxicity FPR | FPR (menor es mejor) | 0,045 |
| OR-Bench-Hard-1K Any-Harm FPR | FPR (menor es mejor) | 0,516 |

Datos adicionales de la model card (v3): Civil Comments 7H Mean AUC 0,972 (Tox F1 0,860), Aegis-v2 F1 0,830, Needle Recall a 3,2K del 85,0%, Tox-Benign-Edgy 2026 OOD 0,997 con 1,2% Any-Harm FPR. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB para los pesos (307,5M parámetros × 4 bytes) más overhead de activaciones; en fp16 aproximadamente 0,6 GB.
- Cabe en cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090) y también en CPU mediante ONNX Runtime.
- GPU recomendadas para alto throughput: A100, H100 o L40S para servir lotes grandes con text-embeddings-inference o vLLM-like batching.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPU o GPU), text-embeddings-inference, endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-base | 307,5M | 3.584 / 8K RoPE | 18 | Apache 2.0 | 8 cabezas, calibrado contra over-refusal |
| unitary/unbiased-toxic-roberta | no disponible | 512 | en | Apache 2.0 | 7 cabezas, esquema compatible |
| Tamarillo/toxicity-safety-guard-small | 140,6M | no disponible | no disponible | Apache 2.0 | Variante pequeña de la misma familia |
| Tamarillo/toxicity-safety-guard-tiny-en | 32,0M | no disponible | en | Apache 2.0 | Variante tiny solo inglés |

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; conviene reproducirlos en el dominio objetivo antes de confiar en ellos en producción.
- El FPR de Any-Harm en OR-Bench-Hard-1K es del 51,6%, lo que implica que aproximadamente la mitad de los prompts benignos-edgy se marcan como dañinos en la agregación max(heads 0..7); para moderación estricta por toxicidad el FPR es mucho menor (4,5%).
- El modelo es un clasificador, no un generador: no explica sus decisiones ni proporciona justificación textual.
- La cobertura de idiomas es amplia pero el rendimiento puede variar entre idiomas; los benchmarks reportados se centran en TextDetox 15L y JBB-Behaviors.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo puede heredar sesgos de los datasets de entrenamiento (Civil Comments, Aegis, PolyGuardMix, etc.).
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí existe riesgo de clasificaciones erróneas en dominios no representados en entrenamiento.
- No se dispone de información sobre cuantizaciones oficiales (GGUF, GPTQ, AWQ) en el repositorio; solo safetensors y ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-base
- Dataset multilingüe over-refusal: https://huggingface.co/datasets/Tamarillo/multilingual-overrefusal-detox-2026
- Dataset multilingüe toxicity benign-edgy: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base

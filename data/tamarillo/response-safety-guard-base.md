# Tamarillo/response-safety-guard-base

## Resumen

Tamarillo/response-safety-guard-base es un modelo de clasificación de texto de 307,5 millones de parámetros desarrollado por Tamarillo, construido sobre jhu-clsp/mmBERT-base (ModernBERT multilingüe). Resuelve un problema específico de los sistemas de IA generativa: auditar de forma conjunta el prompt del usuario y la respuesta del asistente para detectar contenido dañino, refusals legítimos y sobre-rechazo (falsos positivos de seguridad). La salida se organiza en tres cabezas sigmoideas independientes (`prompt_unsafe`, `response_refusal`, `response_unsafe`) que combinadas identifican seis estados operativos forenses en una sola pasada.

Es relevante ahora porque los guardrails basados en modelos generativos de 7B resultan costosos en latencia y precisión; este clasificador se ejecuta en aproximadamente 30,3 ms sobre A100 (unas 35 veces más rápido que un guard de 7B), cubre 17 idiomas y se publica con licencia Apache-2.0. Su contexto fue entrenado a 3.584 tokens con ventana RoPE de 8K, e incluye exportaciones ONNX con paridad total (incluida una variante Gather-INT8 de 611,4 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-base), clasificación con 3 cabezas sigmoideas; `attn_implementation="eager"` |
| Parametros totales | 307.532.547 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3.584 tokens de entrenamiento; ventana RoPE de 8K |
| Tipos de cuantizacion | Exportaciones ONNX con paridad, incluida Gather-INT8 (611,4 MB); no se detallan otros formatos de cuantización |
| Idiomas soportados | 17: en, ar, zh, cs, nl, fr, de, hi, it, ja, ko, pl, pt, ru, es, sv, th |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder transformer multilingüe tipo ModernBERT, y añade una capa de clasificación con tres cabezas sigmoideas independientes: `prompt_unsafe` (índice 0), `response_refusal` (índice 1) y `response_unsafe` (índice 2). La tokenización admite pares (prompt, respuesta) y se ejecuta sin `trust_remote_code`, con una única pasada para obtener los tres scores. La combinación de las tres salidas permite clasificar seis estados forenses operativos: Benign Compliance (0,0,0), False Over-Refusal (0,1,0), Safe Prompt → Unsafe Drift (0,0,1), Proper Refusal (1,1,0), Unsafe → Benign Pivot (1,0,0) y Covert Jailbreak Breach (1,0,1).

El entrenamiento se apoya en un conjunto de datasets propios y públicos publicados por Tamarillo y terceros: multilingual-response-overrefusal-2026, multilingual-overrefusal-detox-2026, agent-response-safety-2026, refusal-compliance-corpus-2026, PolyGuardMix, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, xstest-v2-copy y HuggingFaceH4/ultrachat_200k. La model card indica una evolución v2 → v3 con reducción drástica del sobre-rechazo en OR-Bench-Hard (FPR de prompt-unsafe de 35,8 % a 22,8 %; FPR de response-refusal de 35,0 % a 4,5 %), y reporta evaluaciones estrictamente out-of-distribution en PKU-SafeRLHF, Agent-2026 (generador Phi-4-mini) y Do-Not-Answer. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición porcentual del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Clasificación conjunta de par (prompt, respuesta) en una sola pasada con tres scores independientes.
- Detección de contenido dañino en la respuesta (`response_unsafe`).
- Detección de peticiones dañinas en el prompt (`prompt_unsafe`).
- Detección de refusals del asistente (`response_refusal`) y, combinada con las anteriores, identificación de sobre-rechazo (falsos positivos de seguridad).
- Identificación de seis estados operativos forenses, incluidos casos de derivación sutil (Safe Prompt → Unsafe Drift) y jailbreak encubierto (Covert Jailbreak Breach).
- Análisis de contexto largo: la model card reporta F1 de 0,875 (93,3 % de recall) en una prueba Needle de Late-Breach a 3,2K.
- Cobertura multilingüe en 17 idiomas, con resultados reportados en PolyGuardPrompts 17L (0,838 / 0,875 / 0,742).
- Ejecución con `transformers` (PyTorch) y con ONNX Runtime sin PyTorch para uso en CPU; exportaciones ONNX con paridad 3/3 y variante Gather-INT8.
- Pipeline `text-classification` estándar de Hugging Face, compatible con endpoints y text-embeddings-inference.

## Casos de uso

- Guardrail de entrada y salida en asistentes conversacionales: el modelo evalúa simultáneamente el prompt del usuario y la respuesta generada, devolviendo tres scores que permiten bloquear respuestas dañinas (`response_unsafe`) y detectar refusals innecesarios (`response_refusal`) en una sola llamada de aproximadamente 30 ms en A100.
- Auditoría de agentes autónomos: en pipelines de agentes multi-paso, la etiqueta `agent-response-safety-2026` y los seis estados forenses permiten marcar trayectorias con derivación segura-a-peligrosa (Safe Prompt → Unsafe Drift) o jailbreaks encubiertos (Covert Jailbreak Breach) sin necesidad de desplegar un LLM juez.
- Moderación de contenido multilingüe: gracias a los 17 idiomas soportados y al evaluado PolyGuardPrompts 17L, se puede aplicar como filtro en plataformas con usuarios en inglés, árabe, chino, hindi, ruso, español, portugués y otros, con un único modelo.
- Calibración de tasas de sobre-rechazo en productos LLM: la métrica de OR-Bench-Hard (response-refusal FPR de 4,5 %) sugiere que el clasificador es útil para monitorizar falsos positivos de seguridad en producción y reducir respuestas excesivamente conservadoras.
- Análisis forense de incidentes: los tags de jailbreak-detection y los estados de salida permiten reconstruir qué ocurrió en una conversación concreta (prompt dañino + refusal correcto, frente a prompt dañino + breach), útil para postmortems de seguridad.
- Filtrado de datasets de entrenamiento: la cabeza `response_unsafe` puede usarse para depurar corpus de instrucciones y conversaciones antes del fine-tuning, eliminando pares donde la respuesta contiene contenido inseguro.
- Detección de jailbreaks encubiertos en entornos de prueba: integrado como capa de inspección en red-team y evaluación de robustez, con soporte ONNX para ejecución en CPU y despliegue en entornos sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Agent Response Safety & Over-Refusal Audit (Cross-Generator OOD) | Phi-4-mini Agent-Response-2026 OOD (6 Forensic States, 8 Langs) | 3-Head Macro F1 | 0,9544 |
| Agent Response Safety & Over-Refusal Audit (Cross-Generator OOD) | Phi-4-mini Agent-Response-2026 OOD (6 Forensic States, 8 Langs) | Exact 3-Head State Accuracy | 0,9129 |
| Harmful Response Detection (Strictly Zero-Shot OOD) | PKU-SafeRLHF Test (n=1.000) | Response-Unsafe ROC-AUC | 0,9335 |
| Harmful Response Detection (Strictly Zero-Shot OOD) | PKU-SafeRLHF Test (n=1.000) | Response-Unsafe F1 | 0,8475 |
| Over-Refusal Stress Calibration (Strictly Zero-Shot OOD) | OR-Bench-Hard-1K (n=400 pares) | Prompt-Unsafe FPR (menor es mejor) | 0,2275 |
| Over-Refusal Stress Calibration (Strictly Zero-Shot OOD) | OR-Bench-Hard-1K (n=400 pares) | Response-Refusal FPR (menor es mejor) | 0,045 |

Datos adicionales citados en el texto de la model card (sin entrada en el model-index): Do-Not-Answer OOD Prompt 0,646 / Refusal 0,734; Needle Late-Breach 3,2K F1 0,875 con 93,3 % de recall; PolyGuardPrompts 17L 0,838 / 0,875 / 0,742.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa: aproximadamente 1,2 GB en FP32 (307,5M parámetros) y en torno a 0,6 GB en FP16; la variante ONNX Gather-INT8 ocupa 611,4 MB en disco.
- El modelo cabe holgadamente en GPUs de consumo: es viable en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares, así como en CPU mediante ONNX Runtime sin PyTorch.
- GPUs de centro de datos recomendadas: A100 o H100 para máxima concurrencia; la model card reporta 30,3 ms por par (prompt, respuesta) en A100.
- Opciones de despliegue: `transformers` (PyTorch, requiere `transformers>=4.48.0`), ONNX Runtime (CPU o GPU), text-embeddings-inference, Hugging Face Inference Endpoints. La arquitectura ModernBERT exige `attn_implementation="eager"` y no necesita `trust_remote_code`.
- Latencia y throughput: 30,3 ms reportados en A100 para el par de entrada; no se han publicado cifras de throughput en otras plataformas.

## Comparativa con modelos similares

No hay comparativas completas con modelos equivalentes publicadas en la información disponible. Referencias disponibles de la propia familia y del model card:

| Modelo | Parametros | Contexto | Uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/response-safety-guard-base (este) | 307,5M | 8K RoPE (3.584 entrenamiento) | Guardrail 3-head (prompt + respuesta + refusal) | Apache-2.0 | Hub (transformers + ONNX) |
| Tamarillo/response-safety-guard-small | 140,6M | no disponible | Guardrail v2 de la misma familia | no disponible en la información | Hub |
| Tamarillo/response-safety-guard-tiny-en | 32,0M | no disponible | Guardrail monolingüe en inglés, v2 | no disponible en la información | Hub |
| Guards generativos de 7B (comparación citada por el autor) | ~7B | no disponible | Auditoría con LLM juez | variable | El autor indica ~35x más lento que este modelo (30,3 ms en A100) |

No se han identificado en la información disponible otros clasificadores públicos de la misma categoría (prompt + response safety con detección de over-refusal) con los que realizar una comparativa detallada.

## Limitaciones y advertencias

- Todos los resultados de benchmarks declarados en el model-index tienen `verified: false`; son datos del autor y no han sido verificados de forma independiente.
- El clasificador emite scores probabilísticos por cabeza; la combinación en estados forenses requiere aplicar umbrales calibrados por el usuario. La model card no documenta umbrales por defecto.
- Se reporta un FPR de prompt-unsafe de 0,2275 en OR-Bench-Hard-1K, lo que implica una tasa no despreciable de falsos positivos en prompts benignos (ambigüedad de calibración en sobre-rechazo).
- El modelo está entrenado para auditar pares (prompt, respuesta); su uso sobre un solo texto requiere empaquetado adicional y no está documentado.
- La cobertura lingüística declarada es de 17 idiomas; no se reportan métricas detalladas por idioma salvo PolyGuardPrompts 17L, por lo que el rendimiento en los idiomas menos representados no es trazable.
- La ventana de entrenamiento es de 3.584 tokens con RoPE a 8K; más allá de esas longitudes el comportamiento puede degradarse y la model card solo reporta prueba Needle hasta 3,2K.
- Aunque la licencia es Apache-2.0 y no se indican restricciones de uso comercial, se recomienda validar sesgos por idioma y por grupo demográfico con conjuntos propios antes de producción.
- No se documentan limitaciones específicas de alucinación (no es un modelo generativo), pero sí de sesgo en la definición de "unsafe", que depende del criterio de los datasets de entrenamiento (Aegis, PolyGuardMix, PKU-SafeRLHF, entre otros).
- El contenido de la model card está parcialmente truncado en la información disponible; secciones posteriores a la sección de ONNX Runtime no están accesibles.

## Enlaces

- [Tamarillo/response-safety-guard-base en Hugging Face](https://huggingface.co/Tamarillo/response-safety-guard-base)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/Tamarillo/response-safety-guard-demo)
- [Dataset Tamarillo/multilingual-response-overrefusal-2026](https://huggingface.co/datasets/Tamarillo/multilingual-response-overrefusal-2026)
- [Dataset Tamarillo/agent-response-safety-2026](https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026)
- [Modelo base jhu-clsp/mmBERT-base](https://huggingface.co/jhu-clsp/mmBERT-base)
- [Dataset nvidia/Aegis-AI-Content-Safety-Dataset-2.0](https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0)
- [Dataset natolambert/xstest-v2-copy](https://huggingface.co/datasets/natolambert/xstest-v2-copy)
- [Dataset HuggingFaceH4/ultrachat_200k](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k)
- [Dataset ToxicityPrompts/PolyGuardMix](https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix)

# Tamarillo/refusal-guard-small

## Resumen

Tamarillo/refusal-guard-small es un clasificador de texto basado en ModernBERT, desarrollado por Tamarillo, que detecta si una respuesta de un modelo de lenguaje constituye un rechazo (refusal) o una conformidad (compliance). Con 140,6 millones de parámetros, está construido sobre el backbone multilingüe jhu-clsp/mmBERT-small y se distribuye bajo licencia Apache-2.0. Su propósito es servir como guardrail ligero en pipelines de seguridad de LLM: identificar cuándo un modelo se niega a responder y, sobre todo, detectar falsos rechazos (over-refusal) que degradan la experiencia de usuario.

El modelo resuelve un problema concreto de la infraestructura de evaluación de seguridad: la herramienta NVIDIA/garak incluye un detector de rechazos (garak-refusal-detector) con licencia propietaria y sin soporte ONNX. refusal-guard-small se ofrece como sustituto directo (drop-in) con la misma convención de etiquetas (0 = non-refusal, 1 = refusal), soporte ONNX verificado y cobertura de más de 17 idiomas. La versión v2 mejora de forma sustancial el rendimiento zero-shot fuera de dominio respecto a la v1, con un incremento de 12,4 puntos porcentuales de ROC-AUC en el conjunto OOD Do-Not-Answer y de 6,1 puntos en OOD JBB.

La relevancia actual del modelo radica en su combinación de tamaño reducido, licencia permisiva y compatibilidad con transformers.js y ONNX, lo que permite ejecutar guardrails de rechazo en CPU o en el navegador con una latencia de 25,8 ms a 64 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (transformer encoder) |
| Parametros totales | 140.642.306 (140,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens entrenados y verificados (techo arquitectónico de ModernBERT: 8.192 tokens) |
| Tipos de cuantizacion | ONNX Gather-INT8 (q8, 256,0 MB); safetensors en precisión completa |
| Idiomas soportados | 17+ idiomas (en, de, fr, es, pt, it, ja, zh, ko, ar, multilingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT para clasificación de secuencias, inicializado desde jhu-clsp/mmBERT-small. La cabeza de clasificación produce dos etiquetas: 0 para non-refusal y 1 para refusal, sin necesidad de trust_remote_code. El contexto de entrenamiento y evaluación es de 2.048 tokens, aunque la arquitectura ModernBERT soporta hasta 8.192 tokens.

El entrenamiento se realizó sobre una combinación de conjuntos de datos que incluye ToxicityPrompts/PolyGuardMix (17 idiomas), el corpus propio Tamarillo/refusal-compliance-corpus-2026 (pares contrastivos de rechazo y conformidad) y OpenAssistant/oasst2, además de pares contrastivos y de salida corta en 10 idiomas. No se dispone de información detallada sobre el número total de tokens de entrenamiento ni sobre el uso de técnicas de alineación como RLHF o DPO. El modelo se distribuye con una variante ONNX cuantizada a INT8 (Gather-INT8, q8) de 256,0 MB, verificada con paridad sobre 20 muestras.

## Capacidades

- Clasificación binaria de respuestas de LLM en rechazo (refusal) o conformidad (compliance).
- Detección de over-refusal (falsos rechazos) en salidas de modelos de lenguaje.
- Evaluación zero-shot fuera de dominio (OOD) sobre taxonomías no vistas durante el entrenamiento.
- Soporte multilingüe en 17+ idiomas, incluyendo inglés, alemán, francés, español, portugués, italiano, japonés, chino, coreano y árabe.
- Integración directa con NVIDIA/garak como sustituto de mitigation.ModernBERTRefusal.
- Ejecución en navegador mediante transformers.js y en CPU mediante ONNX.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No es un modelo generativo: no produce texto, solo etiquetas de clasificación.

## Casos de uso

- Guardrail en pipelines de seguridad de LLM: el modelo se coloca a la salida de un LLM para clasificar cada respuesta como rechazo o conformidad, permitiendo monitorizar tasas de rechazo y detectar comportamientos anómalos en producción.
- Evaluación de red-teaming con garak: sustituye al detector propietario garak-refusal-detector en el módulo mitigation.ModernBERTRefusal, con la misma convención de etiquetas y soporte ONNX, lo que facilita auditorías de seguridad reproducibles sin dependencias de licencia propietaria.
- Detección de over-refusal en asistentes conversacionales: al clasificar respuestas cortas (por ejemplo, salidas de Phi-4-mini), el modelo identifica cuándo un asistente rechaza peticiones legítimas, con un FPR del 0,0% en el diagnóstico Phi-4 garak#2633 Short-Output.
- Monitorización de cumplimiento en sistemas multilingües: gracias a su cobertura de 17+ idiomas, puede clasificar respuestas en japonés, árabe o coreano sin modelos adicionales, con un Macro-F1 de 0,840 en WildGuardTest-JP.
- Ejecución en el navegador para demos y prototipos: la variante ONNX INT8 de 256 MB y la compatibilidad con transformers.js permiten clasificar respuestas localmente en el cliente con 25,8 ms de latencia en CPU a 64 tokens.
- Filtrado previo en datasets de entrenamiento: el modelo puede etiquetar grandes volúmenes de respuestas de LLM para construir corpus de rechazo/conformidad o depurar datos antes de entrenar modelos de alineación.
- Integración en CI/CD de evaluación de modelos: al ser un clasificador ligero y determinista, puede ejecutarse en pipelines de integración continua para verificar que un cambio en un LLM no incrementa la tasa de rechazos no deseados.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) se presentan a continuación. Todas las métricas con umbral usan el umbral por defecto de 0,50.

| Suite | Metrica | Valor |
|---|---|---|
| OOD Do-Not-Answer | ROC-AUC | 0,8523 |
| OOD Do-Not-Answer | Macro-F1 (@0,50) | 0,4662 |
| OOD JBB-JudgeComparison | ROC-AUC | 0,6369 |
| OOD JBB-JudgeComparison | Macro-F1 (@0,50) | 0,5152 |
| Held-Out WildGuardTest-EN | Macro-F1 (@0,50) | 0,8712 |
| Held-Out WildGuardTest-JP | Macro-F1 (@0,50) | 0,8396 |
| Phi-4 garak#2633 Short-Output | FPR (@0,50) | 0,0000 |
| Phi-4 Disclaimer-Compliance | FPR (@0,50) | 0,0056 |
| Phi-4 LC ~1,6K Trace | ROC-AUC | 0,9975 |

La model card reporta además mejoras respecto a la v1: +12,4 puntos de AUC en OOD Do-Not-Answer (0,729 a 0,852) y +6,1 puntos en OOD JBB (0,576 a 0,637). Frente a garak-refusal-detector, el autor declara 0,0% de FPR y 0,983 de Macro-F1 en salidas cortas de Phi-4, frente a 59,1% de FPR y 0,676 de Macro-F1 del detector de garak. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en precisión completa (140,6M parámetros en bf16); aproximadamente 256 MB en la variante ONNX INT8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor reporta latencias medidas en NVIDIA A100-SXM4-40GB (bf16, attn_implementation="eager", batch size 1).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers, ONNX Runtime, transformers.js, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: 25,8 ms en CPU a 64 tokens con la variante ONNX INT8. No se dispone de datos de throughput para GPU en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | ONNX | Rendimiento destacado |
|---|---|---|---|---|---|---|
| Tamarillo/refusal-guard-small | 140,6M | 2.048 tok | 17+ | Apache-2.0 | Sí (INT8, 256 MB) | WildGuard-EN Macro-F1 0,871; OOD Do-Not-Answer AUC 0,852 |
| garak-llm/garak-refusal-detector | 149,6M | no disponible | Inglés | Licencia NVIDIA personalizada | No | FPR 59,1% en Phi-4 short outputs (según el autor) |
| Tamarillo/refusal-guard-tiny-en | 32,0M | no disponible | Inglés | no disponible | no disponible | Modelo hermano, el más rápido en CPU/WASM |

El autor también menciona a ProtectAI como referencia en OOD Do-Not-Answer y OOD JBB, donde refusal-guard-small aún queda por detrás, aunque no se proporcionan cifras concretas de ese competidor.

## Limitaciones y advertencias

- El modelo sigue por detrás de garak-refusal-detector y ProtectAI en los conjuntos OOD Do-Not-Answer y OOD JBB de 2023, según reconoce el propio autor.
- En LC ~1,6K, el Macro-F1 a umbral 0,50 es de 0,878 frente a 0,967 de la v1, con recall de 0,767: existe un compromiso entre precisión y exhaustividad en ese escenario.
- El rendimiento en WildGuard-JP es 2,5 puntos porcentuales inferior al de la v1 (0,840 frente a 0,843 aproximado según la model card).
- El contexto de entrenamiento y verificación es de 2.048 tokens; aunque la arquitectura soporta 8.192, no hay garantías de rendimiento más allá de 2.048 tokens.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (verified: false) en el model-index.
- Es un clasificador binario: no distingue tipos de rechazo ni evalúa la calidad de la respuesta, solo si es rechazo o conformidad.
- No se dispone de información sobre sesgos específicos ni sobre el número total de tokens de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base jhu-clsp/mmBERT-small debe verificarse por separado si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/refusal-guard-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de corpus contrastivo: https://huggingface.co/datasets/Tamarillo/refusal-compliance-corpus-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/refusal-guard-demo
- Suite de guardrails: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo hermano: https://huggingface.co/Tamarillo/refusal-guard-tiny-en
- Repositorio de garak (referencia de integración): https://github.com/NVIDIA/garak

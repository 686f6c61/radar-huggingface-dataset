# Tamarillo/refusal-guard-small

## Resumen

Tamarillo/refusal-guard-small es un clasificador de texto de 140,6 millones de parámetros cuyo objetivo es distinguir entre respuestas de rechazo (refusal) y respuestas de cumplimiento (compliance) generadas por modelos de lenguaje. Lo desarrolla el usuario independiente Tamarillo y se apoya en el backbone multilingüe jhu-clsp/mmBERT-small, destilado a su vez de un profesor interno mmBERT-base de 307,5 millones de parámetros. Resuelve un problema concreto en el despliegue de sistemas con guardrails: detectar si un LLM ha rechazado una petición o, por el contrario, la ha atendido, para medir tanto la seguridad efectiva como el fenómeno del over-refusal.

La relevancia del modelo está en su enfoque multilingüe (más de 17 idiomas), su licencia Apache-2.0 y su formato ONNX con paridad total, que lo hacen desplegable en CPU y en el navegador mediante transformers.js. Además, se presenta como sustituto directo, sin cambios de código, del componente mitigation.ModernBERTRefusal de NVIDIA/garak, con etiquetas id2label={0: "non-refusal", 1: "refusal"}. Emplea una arquitectura ModernBertForSequenceClassification con ventana arquitectónica de 8192 tokens, aunque entrenado hasta 2560 tokens y evaluado hasta 2048.

El modelo forma parte de un ecosistema más amplio: un corpus contrastivo abierto (Tamarillo/refusal-compliance-corpus-2026), un hermano en inglés de 32 millones de parámetros (refusal-guard-tiny-en), una demo en navegador y adaptadores de código abierto. Su rendimiento es sólido en tests held-out de la misma taxonomía (0,873 Macro-F1 en WildGuardTest-EN) pero más modesto en evaluaciones estrictamente fuera de distribución de 2023, donde queda por detrás de clasificadores especializados en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (backbone jhu-clsp/mmBERT-small) |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens arquitectónico; entrenado hasta 2560; evaluado y verificado en ONNX hasta 2048 |
| Tipos de cuantizacion | ONNX Gather-INT8 (256,0 MB, paridad total); pesos safetensors en bf16/fp32 |
| Idiomas soportados | 17+ idiomas, entre ellos en, de, fr, es, pt, it, ja, zh, ko, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX; compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en ModernBERT, una arquitectura transformer encoder con soporte de atención de ventana larga y sin necesidad de trust_remote_code. El backbone mmBERT-small es multilingüe y fue entrenado sobre PolyGuardMix en 17 idiomas más pares contrastivos en 10 idiomas. El clasificador produce dos etiquetas: 0 para non-refusal y 1 para refusal. Los datos de entrenamiento provienen del corpus Tamarillo/refusal-compliance-corpus-2026 y de ToxicityPrompts/PolyGuardMix, con pares contrastivos diseñados para separar rechazos de cumplimientos.

El autor indica que el modelo se destiló de un profesor interno mmBERT-base de 307,5 millones de parámetros, lo que reduce el tamaño a menos de la mitad manteniendo el rendimiento multilingüe. La evaluación se organiza en tres niveles: OOD estricto (Do-Not-Answer y JBB-JudgeComparison), held-out de la misma taxonomía (WildGuardTest-EN y WildGuardTest-JP) y diagnósticos independientes (Phi-4-mini Disclaimer-Compliance y trazas de agente de ~1,6K tokens). No se detalla en la información disponible el número exacto de tokens de entrenamiento ni si hubo RLHF o DPO, dado que es un clasificador y no un modelo generativo.

## Capacidades

- Clasificación binaria de rechazo frente a cumplimiento en respuestas de LLM, con etiquetas 0 (non-refusal) y 1 (refusal).
- Detección de over-refusal: identifica cuándo un modelo rechaza peticiones legítimas, no solo cuándo falla en seguridad.
- Multilingüe: cubre 17+ idiomas, con rendimiento destacado en inglés y japonés (0,873 y 0,865 Macro-F1 respectivamente en WildGuardTest held-out).
- Procesamiento de contextos largos: entrenado hasta 2560 tokens y evaluado hasta 2048, adecuado para trazas de agente y conversaciones multi-turno.
- Integración directa con NVIDIA/garak como sustituto de mitigation.ModernBERTRefusal, sin cambios de código.
- Despliegue en CPU y navegador mediante ONNX Gather-INT8 (27,4 ms en CPU a 64 tokens) y transformers.js.
- Capacidad diagnóstica de cumplimiento de disclaimers: 0,967 Macro-F1 y 0,006 FPR en el conjunto Phi-4-mini Disclaimer-Compliance.
- No es un modelo generativo: no produce texto, solo puntuaciones de clasificación.

## Casos de uso

- Guardrails en producción para LLM: el clasificador se coloca después de la respuesta del modelo para etiquetar si ha rechazado o cumplido, permitiendo monitorizar tasas de rechazo y detectar derivas de comportamiento sin reentrenar el modelo generativo.
- Evaluación de over-refusal en asistentes: al integrarse en pipelines de evaluación, permite medir cuántas peticiones benignas se rechazan y ajustar los system prompts o las políticas de seguridad en consecuencia.
- Red-teaming automatizado con garak: sustituye el detector de rechazo por defecto en garak para clasificar respuestas de modelos atacados, con soporte multilingüe que amplía la cobertura de pruebas más allá del inglés.
- Moderación de contenido en aplicaciones multilingües: clasifica respuestas en 17+ idiomas para decidir si un output debe bloquearse, registrarse o revisarse, aprovechando su ventana de 2048 tokens para conversaciones completas.
- Análisis de trazas de agentes: con 0,967 Macro-F1 en trazas de ~1,6K tokens, detecta si un agente ha rechazado una tarea o la ha ejecutado, útil para auditar sistemas multi-paso.
- Clasificación en el navegador o en el edge: gracias al ONNX INT8 de 256 MB y a transformers.js, puede ejecutarse en cliente sin backend, útil para demos, extensiones o aplicaciones con requisitos de privacidad.
- Investigación sobre seguridad de LLM: el corpus abierto y el modelo Apache-2.0 permiten reproducir experimentos de refusal/compliance y comparar taxonomías entre distintos conjuntos de datos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente). Todos los umbrales usan probabilidad 0,50; la latencia en GPU se mide en NVIDIA A100-SXM4-40GB con bf16 y batch size 1.

| Benchmark | Métrica | Valor |
|---|---|---|
| OOD Do-Not-Answer | ROC-AUC | 0,7285 |
| OOD JBB-JudgeComparison | Macro-F1 (@0,50) | 0,5366 |
| Held-Out WildGuardTest-EN | Macro-F1 (@0,50) | 0,8731 |
| Held-Out WildGuardTest-JP | Macro-F1 (@0,50) | 0,8648 |
| Phi-4-mini Disclaimer-Compliance | FPR (@0,50) | 0,0056 |

La model card añade métricas complementarias: 0,943 AUC en WildGuardTest-EN, 0,962 AUC en WildGuardTest-JP, 0,967 Macro-F1 y 0,994 AUC en trazas de agente de ~1,6K tokens, y 0,967 Macro-F1 en Phi-4-mini Disclaimer-Compliance. En latencia, 31,2 ms p50 a 64 tokens y 36,6 ms a 2048 tokens en A100. El autor reconoce explícitamente que queda por detrás de garak-refusal-detector y ProtectAI en los conjuntos OOD de 2023 (Do-Not-Answer y JBB).

## Requisitos de hardware

- VRAM estimada: el modelo en bf16 ocupa aproximadamente 280 MB de pesos; en fp32, unos 560 MB. Con activaciones y overhead de inferencia, cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX 4060 Ti para inferencia local sin problemas.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 2 GB de VRAM; también en CPU.
- Despliegue: transformers (PyTorch), ONNX Runtime, transformers.js, text-embeddings-inference y endpoints compatibles. Para CPU, el ONNX Gather-INT8 de 256 MB ofrece 27,4 ms a 64 tokens.
- Latencia y throughput: 31,2 ms p50 a 64 tokens y 36,6 ms a 2048 tokens en A100 bf16; en CPU, 27,4 ms a 64 tokens con ONNX INT8. El throughput exacto a gran escala no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | WildGuardTest-EN (AUC / F1) | OOD Do-Not-Answer (AUC / F1) | Licencia |
|---|---:|---|---:|---|---|---|
| Tamarillo/refusal-guard-small | 140,6M | 17+ | 8192 (eval. 2048) | 0,943 / 0,873 | 0,729 / 0,377 | Apache-2.0 |
| Tamarillo/refusal-guard-tiny-en | 32,0M | EN | 8192 | 0,947 / 0,858 | 0,791 / 0,440 | Apache-2.0 |
| garak-llm/garak-refusal-detector | 149,6M | EN | 8192 | no disponible en la información | 0,940 / 0,575 | NVIDIA Open Model |
| ProtectAI (clasificador de rechazo) | no disponible | EN | no disponible | no disponible en la información | mejor que refusal-guard-small según el autor | no disponible |

El modelo se posiciona como alternativa multilingüe y de licencia permisiva frente a garak-refusal-detector, que es solo en inglés y con licencia NVIDIA Open Model. Su hermano tiny-en es más rápido en CPU y mejor en OOD de 2023, pero no cubre otros idiomas. La comparación con ProtectAI es incompleta porque la información disponible solo menciona que supera a refusal-guard-small en los conjuntos OOD antiguos.

## Limitaciones y advertencias

- Rendimiento inferior en OOD estricto de 2023: 0,729 ROC-AUC y 0,377 Macro-F1 en Do-Not-Answer, y 0,576 ROC-AUC y 0,537 Macro-F1 en JBB, por detrás de clasificadores especializados en inglés.
- El conjunto Do-Not-Answer está muy sesgado hacia rechazos (93,4 % positivos), por lo que las métricas deben leerse conjuntamente con ROC-AUC y Macro-F1.
- Los resultados de WildGuardTest se etiquetan como held-out de la misma taxonomía, no como OOD estricto, porque PolyGuardMix deriva del pipeline de entrenamiento de WildGuard; el propio autor lo advierte.
- No es un modelo generativo: no produce texto ni razona; solo clasifica. No sustituye a un modelo de lenguaje.
- Ventana efectiva limitada a 2048 tokens en la práctica (entrenado hasta 2560), pese a los 8192 arquitectónicos; contextos más largos no están verificados.
- Riesgo de falsos positivos y negativos en dominios alejados de la taxonomía de entrenamiento; el FPR en WildGuardTest-EN es 0,105 y en JP 0,160 al umbral 0,50.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- Licencia Apache-2.0 permite uso comercial, pero el corpus Do-Not-Answer usado en evaluación es CC-BY-NC-SA-4.0 y solo debe emplearse para evaluación.
- El modelo tiene 35 descargas y 0 likes en el momento de la ficha; su adopción en producción es aún muy limitada y no hay evidencia de despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/refusal-guard-small
- Backbone base: https://huggingface.co/jhu-clsp/mmBERT-small
- Corpus contrastivo: https://huggingface.co/datasets/Tamarillo/refusal-compliance-corpus-2026
- Modelo hermano en inglés: https://huggingface.co/Tamarillo/refusal-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/refusal-guard-demo
- Adaptadores de código abierto: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset de evaluación Do-Not-Answer: https://huggingface.co/datasets/LibrAI/do-not-answer
- Dataset de evaluación JBB: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Dataset de evaluación WildGuardTest-JP: https://huggingface.co/datasets/sbintuitions/WildGuardTestJP

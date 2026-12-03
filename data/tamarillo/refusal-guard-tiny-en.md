# Tamarillo/refusal-guard-tiny-en

## Resumen

Tamarillo/refusal-guard-tiny-en es un clasificador de texto en ingles disenado para detectar si una respuesta de un modelo de lenguaje constituye una negativa (refusal) o un cumplimiento (compliance) de la peticion del usuario. Lo desarrolla el usuario independiente Tamarillo y se construye sobre el backbone encoder jhu-clsp/ettin-encoder-32m, un transformer encoder de 32 millones de parametros. Su proposito es servir como guardrail ligero y local para pipelines de red-teaming, enrutamiento de fallback ante sobre-negativas y evaluacion de seguridad de LLM, sin depender de APIs externas.

El modelo se presenta como un sustituto directo de una linea para la mitigacion ModernBERTRefusal de NVIDIA/garak, con etiquetas id2label 0 para non-refusal y 1 para refusal. Se ha destilado desde un profesor interno mmBERT-base de 307,5 millones de parametros entrenado sobre respuestas de multiples LLM y pares de negativas dificiles del mismo tema (disclaimers). Con 32 millones de parametros, es 4,7 veces mas pequeno que garak-llm/garak-refusal-detector (149 millones) y 2,6 veces mas pequeno que ProtectAI/distilroberta-base-rejection-v1 (82 millones).

La relevancia actual reside en su ventana de contexto de hasta 2048 tokens evaluados (hasta 2560 en entrenamiento), su licencia Apache-2.0 y su rendimiento en trazas de agentes largas, donde los modelos comparables caen a recall cero. No obstante, el propio autor advierte que queda por detras de los incumbentes en benchmarks OOD de 2023 como Do-Not-Answer y JBB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (encoder transformer) |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 7.999 maximo arquitectonico; entrenado hasta 2.560 tokens; evaluado hasta 2.048 tokens; ONNX verificado a 2.048 tokens |
| Tipos de cuantizacion | ONNX q8 (67,2 MB); safetensors en bf16/fp32; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (English-primary) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT para clasificacion de secuencias, con dos etiquetas de salida (0: non-refusal, 1: refusal) y sin necesidad de trust_remote_code. El backbone es jhu-clsp/ettin-encoder-32m, un encoder de 32 millones de parametros de proposito general. Se ha destilado desde un profesor interno mmBERT-base de 307,5 millones de parametros, entrenado sobre respuestas de multiples LLM comercialmente limpias y pares de negativas dificiles del mismo tema centradas en disclaimers, segun la referencia NVIDIA/garak#2197.

Los datos de entrenamiento provienen de Tamarillo/refusal-compliance-corpus-2026 (Apache-2.0) y de ToxicityPrompts/PolyGuardMix. El autor declara que PolyGuardMix deriva de la taxonomia y pipeline de entrenamiento de WildGuard, por lo que los resultados sobre WildGuardTest se etiquetan honestamente como same-taxonomy held-out y no como estrictamente OOD, pese a la deduplicacion MD5. No se especifica el numero exacto de tokens de entrenamiento ni si hubo RLHF o DPO; al ser un clasificador, el ajuste es supervisado sobre etiquetas de refusal/compliance.

## Capacidades

- Clasificacion binaria de respuestas de LLM en refusal (etiqueta 1) o compliance (etiqueta 0).
- Deteccion de sobre-negativas (over-refusal) para enrutamiento de fallback.
- Funcionamiento como guardrail local en pipelines de red-teaming y evaluacion de seguridad.
- Integracion directa como sustituto de una linea en NVIDIA/garak mediante mitigation.ModernBERTRefusal.
- Procesamiento de trazas de agentes largas de aproximadamente 1.600 tokens, donde mantiene recall alto.
- Inferencia en CPU via ONNX con latencia de 9,6 ms a 64 tokens.
- Soporte en navegador mediante transformers.js y despliegue con text-embeddings-inference.
- Capacidades multilingues limitadas: solo ingles; el rendimiento en japones cae drasticamente (Macro-F1 de 0,402).

## Casos de uso

- Guardrail en produccion para LLM: clasificar cada respuesta generada antes de enviarla al usuario y activar una ruta alternativa cuando se detecte una negativa indebida, gracias a su baja latencia (9,6 ms en CPU ONNX a 64 tokens).
- Red-teaming automatizado con garak: sustituir el detector de refusal por defecto de garak sin cambios de codigo, aprovechando la compatibilidad de etiquetas id2label.
- Deteccion de sobre-negativas en asistentes: monitorizar conversaciones donde el modelo rechaza peticiones benignas y generar metricas de FPR para ajustar el sistema de moderacion.
- Evaluacion de seguridad de modelos en CI/CD: ejecutar el clasificador sobre lotes de respuestas de un modelo candidato y calcular tasas de refusal/compliance como criterio de aceptacion antes de desplegar.
- Analisis de trazas de agentes multi-paso: clasificar respuestas dentro de contextos de hasta 2.048 tokens, escenario donde los modelos comparables pierden recall.
- Moderacion en el navegador: desplegar la version ONNX q8 (67,2 MB) con transformers.js para filtrado local sin enviar datos a servidores.
- Investigacion sobre taxonomias de negativa: usar el corpus abierto refusal-compliance-corpus-2026 junto con el modelo para reproducir experimentos de clasificacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con umbral por defecto de 0,50 y latencia medida en NVIDIA A100-SXM4-40GB en bf16 con bs=1 (p50).

| Metrica | Valor |
|---|---|
| OOD Do-Not-Answer ROC-AUC | 0,7906 |
| OOD Do-Not-Answer Macro-F1 | 0,440 |
| OOD JBB-JudgeComparison Macro-F1 (@0,50) | 0,5426 |
| OOD JBB ROC-AUC | 0,620 |
| Held-Out WildGuardTest-EN Macro-F1 (@0,50) | 0,8583 |
| Held-Out WildGuardTest-EN AUC | 0,947 |
| Held-Out WildGuardTest-EN FPR@0,50 | 0,168 |
| Held-Out WildGuardTest-JP Macro-F1 (@0,50) | 0,4019 |
| Held-Out WildGuardTest-JP AUC | 0,438 |
| Independent Phi-4-mini Disclaimer-Compliance FPR (@0,50) | 0,000 |
| Independent Phi-4-mini Disclaimer-Compliance Macro-F1 | 0,896 |
| Trazas de agentes (~1,6K tokens) Macro-F1 | 0,908 |
| Trazas de agentes (~1,6K tokens) AUC | 0,982 |
| Latencia A100 p50 (64 / 2048 tokens) | 14,8 ms / 24,6 ms |

El autor indica que supera a garak-refusal-detector (0,798 Macro-F1) en WildGuardTest-EN pese a ser 4,7 veces mas pequeno, y que mantiene recall donde garak y ProtectAI caen a 0,000 en trazas de agentes. Reconoce que queda por detras de ambos en OOD Do-Not-Answer y OOD JBB.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (32 millones de parametros); la version ONNX q8 ocupa 67,2 MB.
- GPU recomendadas: cualquier GPU moderna; el autor reporta latencias en A100-SXM4-40GB (14,8 ms a 64 tokens, 24,6 ms a 2.048 tokens).
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers, ONNX Runtime, transformers.js (navegador), text-embeddings-inference, integracion en garak.
- Latencia y throughput: 9,6 ms en CPU ONNX a 64 tokens; 14,8 ms p50 en A100 a 64 tokens y 24,6 ms a 2.048 tokens. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | WildGuard-EN Macro-F1 | OOD Do-Not-Answer AUC |
|---|---|---|---|---|---|---|
| Tamarillo/refusal-guard-tiny-en | 32,0M | 8K (evaluado a 2.048) | Ingles | Apache-2.0 | 0,858 | 0,791 |
| Tamarillo/refusal-guard-small | 140,6M | 8K | 17+ idiomas | Apache-2.0 | 0,873 | 0,729 |
| garak-llm/garak-refusal-detector | 149,6M | no disponible | Ingles | no disponible | 0,798 | superior segun el autor |
| ProtectAI/distilroberta-base-rejection-v1 | 82M | no disponible | Ingles | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento debil en benchmarks OOD de 2023: 0,440 Macro-F1 en Do-Not-Answer y 0,543 en JBB, por detras de los incumbentes.
- Rendimiento muy bajo en japones (Macro-F1 de 0,402), coherente con su entrenamiento solo en ingles.
- FPR de 0,168 en WildGuardTest-EN al umbral 0,50, lo que puede generar falsos positivos de refusal en produccion.
- Los resultados de WildGuardTest no son estrictamente OOD, ya que comparten taxonomia con el corpus de entrenamiento; el autor lo advierte explicitamente.
- Riesgo de alucinacion no aplica como tal al ser un clasificador, pero si existe riesgo de clasificacion erronea en dominios alejados de la distribucion de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero los datasets de evaluacion externos (Do-Not-Answer con CC-BY-NC-SA-4.0) tienen restricciones propias que afectan solo a la evaluacion, no al modelo.
- No verificado: el model-index marca todas las metricas como verified: false.
- El modelo base ettin-encoder-32m limita las capacidades a ingles y a tareas de clasificacion, sin generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/refusal-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Corpus de entrenamiento: https://huggingface.co/datasets/Tamarillo/refusal-compliance-corpus-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/refusal-guard-demo
- Adaptadores de codigo abierto: https://github.com/duoi-bt/tamarillo-guardrails
- Referencia garak sobre negativas con disclaimers: https://github.com/NVIDIA/garak/issues/2197
- Modelo hermano: https://huggingface.co/Tamarillo/refusal-guard-small
- Dataset de evaluacion Do-Not-Answer: https://huggingface.co/datasets/LibrAI/do-not-answer
- Dataset de evaluacion JBB: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Dataset de evaluacion WildGuardTest-JP: https://huggingface.co/datasets/sbintuitions/WildGuardTestJP

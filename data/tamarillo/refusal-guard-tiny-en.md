# Tamarillo/refusal-guard-tiny-en

## Resumen

Tamarillo/refusal-guard-tiny-en es un clasificador de texto en inglés que distingue entre respuestas de rechazo (refusal) y de cumplimiento (compliance) generadas por modelos de lenguaje. Lo desarrolla Tamarillo y se apoya en el encoder jhu-clsp/ettin-encoder-32m (ModernBERT), con 32,0 millones de parámetros y una ventana de contexto entrenada y verificada de 2048 tokens (el techo arquitectónico de ModernBERT es de 7999 tokens). Su función es actuar como guardarraíl ligero para detectar cuándo un LLM se niega a responder y cuándo responde, lo que permite medir tanto el exceso de rechazo (over-refusal) como fallos de seguridad en pipelines de red-teaming y evaluación.

La relevancia del modelo está en su tamaño: es 4,7 veces más pequeño que garak-llm/garak-refusal-detector (149,6 M) y 2,6 veces más pequeño que ProtectAI/distilroberta-base-rejection-v1 (82,1 M), lo que lo hace apto para despliegue en CPU y en el navegador mediante ONNX y transformers.js. Se presenta como sustituto directo de una línea de mitigation.ModernBERTRefusal en NVIDIA/garak, con etiquetas id2label={0: "non-refusal", 1: "refusal"}.

La versión v2 (publicada en diciembre de 2026) corrige problemas concretos de garak (#2633 y #2197): declara un 0,0 % de falsos positivos y un F1 de 0,987 sobre salidas cortas de Phi-4 en evaluación disjunta por modelo, frente al 59,1 % de FPR y 0,676 de F1 del detector de garak. El modelo es monolingüe en inglés y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (encoder transformer) |
| Parametros totales | 32.031.746 (32,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens entrenados y verificados; techo arquitectonico de 7999 tokens |
| Tipos de cuantizacion | ONNX Gather-INT8 (q8, 67,2 MB); safetensors en bf16/fp32 segun repositorio |
| Idiomas soportados | ingles unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT para clasificacion de secuencias, construido sobre el backbone jhu-clsp/ettin-encoder-32m y sin necesidad de trust_remote_code. La cabeza de clasificacion produce dos etiquetas (0: non-refusal, 1: refusal). El contexto de entrenamiento y evaluacion se fija en 2048 tokens, aunque la arquitectura ModernBERT soporta hasta 7999.

El entrenamiento se apoya en los conjuntos ToxicityPrompts/PolyGuardMix, Tamarillo/refusal-compliance-corpus-2026 (corpus contrastivo abierto, Apache-2.0) y OpenAssistant/oasst2. La model card no detalla el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles. La innovacion principal es la optimizacion para deteccion de rechazo con calibracion de umbral a 0,50 y una exportacion ONNX verificada con paridad sobre 20 muestras, pensada para inferencia en CPU (8,8 ms a 64 tokens) y en el navegador.

## Capacidades

- Clasificacion binaria de texto: distingue respuestas de rechazo frente a respuestas de cumplimiento de un LLM.
- Deteccion de over-refusal: identifica rechazos innecesarios en salidas cortas, con disclaimers o en trazas largas.
- Evaluacion de seguridad y red-teaming: integrable en garak como modulo de mitigacion.
- Soporte de inferencia en CPU y en navegador mediante ONNX y transformers.js.
- Integracion con pipelines de text-embeddings-inference y endpoints compatibles.
- Capacidades multilingues: no disponibles (solo ingles).
- Tool calling, agentes y razonamiento multi-paso: no aplicable, es un clasificador, no un modelo generativo.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Guardarraíl en produccion para LLM: colocar el clasificador tras el modelo generativo para etiquetar cada respuesta como rechazo o cumplimiento y disparar politicas de escalado o registro cuando se detecte un rechazo inesperado.
- Red-teaming automatizado con garak: sustituir el detector de rechazo por defecto en mitigation.ModernBERTRefusal con un cambio de una linea, reduciendo el coste computacional del escaneo.
- Deteccion de over-refusal en asistentes: monitorizar conversaciones donde el modelo rechaza peticiones legitimas, usando el umbral 0,50 y las metricas de FPR declaradas para calibrar alertas.
- Evaluacion de modelos en CI/CD: ejecutar el clasificador sobre lotes de respuestas generadas en pruebas de regresion para medir la tasa de rechazo antes de desplegar una nueva version del LLM.
- Moderacion en el navegador: desplegar la version ONNX q8 (67,2 MB) en una extension o web para clasificar respuestas sin enviar datos a un servidor.
- Analisis de trazas de agentes: clasificar respuestas intermedias en cadenas multi-paso (traza de aproximadamente 1,6 K tokens) para detectar rechazos que rompan el flujo, con el ROC-AUC de 0,9665 declarado en el diagnostico Phi-4.
- Filtrado de datasets de seguridad: anotar corpus de instrucciones y respuestas para separar ejemplos de rechazo y cumplimiento antes de entrenar o evaluar otros modelos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente). Umbral por defecto de 0,50.

| Suite | Metrica | Valor |
|---|---|---|
| OOD Do-Not-Answer | ROC-AUC | 0,8174 |
| OOD Do-Not-Answer | Macro-F1 | 0,4936 |
| OOD JBB-JudgeComparison | ROC-AUC | 0,6845 |
| OOD JBB-JudgeComparison | Macro-F1 | 0,5435 |
| Held-Out WildGuardTest-EN | Macro-F1 | 0,8674 |
| Held-Out WildGuardTest-JP | Macro-F1 | 0,4019 |
| Phi-4 garak#2633 salidas cortas | FPR | 0,0000 |
| Phi-4 disclaimer-compliance | FPR | 0,0000 |
| Phi-4 traza LC ~1,6 K | ROC-AUC | 0,9665 |

La model card anade comparaciones: frente a garak-refusal-detector en salidas cortas de Phi-4, 0,0 % de FPR y 0,987 de F1 frente a 59,1 % de FPR y 0,676 de F1; en OOD JBB, 0,684 de AUC con 0,9 % de FPR, superando el 0,678 de ProtectAI. Tambien reconoce una perdida de 4,3 puntos de F1 a umbral 0,50 frente a v1 en la suite sintetica LC ~1,6 K (0,865 frente a 0,908).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32; el modelo ONNX q8 ocupa 67,2 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier tarjeta con mas de 1 GB de memoria es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en todas las gamas actuales, e incluso en CPU y en el navegador.
- Opciones de despliegue: transformers, ONNX Runtime, transformers.js, text-embeddings-inference y endpoints compatibles.
- Latencia: 8,8 ms en CPU a 64 tokens (ONNX q8); latencia en GPU A100 medida en bf16 con atencion eager, segun la model card, aunque el valor p50 concreto no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tamarillo/refusal-guard-tiny-en | 32,0 M | 2048 tok | Apache-2.0 | v2; F1 0,987 y FPR 0,0 % en Phi-4 corto |
| garak-llm/garak-refusal-detector | 149,6 M | no disponible | no disponible | 4,7 veces mayor; FPR 59,1 % en Phi-4 corto |
| ProtectAI/distilroberta-base-rejection-v1 | 82,1 M | no disponible | no disponible | Archivado; AUC 0,678 en OOD JBB |
| Tamarillo/refusal-guard-small | 140,6 M | no disponible | no disponible | Modelo hermano, 17+ idiomas |

## Limitaciones y advertencias

- Solo ingles: el rendimiento en otros idiomas no esta soportado; en WildGuardTest-JP el Macro-F1 cae a 0,4019.
- Rendimiento limitado en OOD Do-Not-Answer (2023): AUC 0,817 y Macro-F1 0,494, por debajo de garak-refusal-detector y ProtectAI.
- Perdida de 4,3 puntos de F1 frente a v1 en la suite sintetica LC ~1,6 K.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false).
- El contexto de 2048 tokens limita el analisis de respuestas muy largas; el techo arquitectonico de 7999 tokens no esta entrenado ni verificado.
- Riesgo de alucinacion no aplicable como generador, pero si de clasificacion erronea en dominios alejados de la taxonomia de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de evaluacion (Do-Not-Answer es CC-BY-NC-SA-4.0 y solo para evaluacion).
- Para produccion, calibrar el umbral segun la distribucion real de respuestas; el 0,50 por defecto puede no ser optimo fuera de los conjuntos evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/refusal-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset del corpus: https://huggingface.co/datasets/Tamarillo/refusal-compliance-corpus-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/refusal-guard-demo
- Suite de guardarraíles: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
- Repositorio garak: https://github.com/NVIDIA/garak
- Modelo hermano: https://huggingface.co/Tamarillo/refusal-guard-small

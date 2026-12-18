# Tamarillo/factcheck-gate-guard-small

## Resumen

Tamarillo/factcheck-gate-guard-small es un clasificador binario de texto basado en ModernBERT (backbone `jhu-clsp/mmBERT-small`, 140,6 M de parámetros) desarrollado por Tamarillo. Su tarea no es generar texto, sino decidir si una consulta o prompt requiere verificación factual (`FACT_CHECK_NEEDED`) o puede resolverse sin recuperación ni comprobación de hechos (`NO_FACT_CHECK_NEEDED`). Funciona como puerta de enrutado (*gate*) delante de pipelines RAG o de agentes, de modo que las consultas puramente matemáticas, de programación o creativas se saltan la fase cara de recuperación y verificación.

La versión v2 está entrenada para funcionar como sustituto directo de `vllm-sr/mmbert32k-factcheck-classifier-merged` y `vllm-sr/halugate-sentinel` con una sola línea de `transformers` (sin `trust_remote_code`). Soporta 14 idiomas, una ventana de 2.048 tokens y se distribuye con pesos en safetensors y tres variantes ONNX (FP32, FP16 e INT8 selectiva). El modelo INT8 ejecuta una inferencia de 64 tokens en CPU en unos 21 ms, lo que lo hace viable como guardarraíl de baja latencia en producción.

Su relevancia actual radica en el coste: filtrar consultas que no necesitan verificación reduce llamadas a motores de búsqueda, APIs de verificación y segundas pasadas de un LLM juez, manteniendo una tasa de recuperación (*recall*) cercana al 99 % sobre consultas factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (`ModernBertForSequenceClassification`, encoder transformer con RoPE y atención de contexto largo) |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32, FP16, INT8 selectiva (ONNX) |
| Idiomas soportados | en, es, fr, de, pt, it, ja, zh, ru, ko, ar, pl, nl, tr (14) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (`FP32`, `FP16`, `INT8`) |
| Modelo base | jhu-clsp/mmBERT-small |
| Pipeline | text-classification (binaria: 0 = NO_FACT_CHECK_NEEDED, 1 = FACT_CHECK_NEEDED) |
| Tamano del repositorio | 3,7 GB |
| Calibracion | temperatura 0.9566 (`calibration.json`) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 140,6 M de parámetros derivado de `jhu-clsp/mmBERT-small`, adaptado como clasificador de secuencias con dos etiquetas. No emplea decodificación autoregresiva ni modo de razonamiento: produce directamente logits sobre la secuencia de entrada. La ventana de 2.048 tokens permite clasificar prompts largos, incluidos payloads multi-turno de agentes.

El entrenamiento combina un corpus propio de frontera de enrutado (`Tamarillo/factcheck-gate-boundary-2026`, 30.006 ejemplos de entrenamiento y 4.868 de validación) con conjuntos públicos: `vllm-sr/fact-check-classification-dataset`, `OpenAssistant/oasst1`, `nvidia/HelpSteer2`, `microsoft/orca-math-word-problems-200k` e `ise-uiuc/Magicoder-OSS-Instruct-75K`. Estos últimos aportan los ejemplos negativos de matemáticas y código que enseñan al modelo a no disparar la verificación en ese tipo de consultas. La model card no detalla el número total de tokens de entrenamiento ni si se aplicó RLHF o DPO; al ser un clasificador, la optimización se realiza sobre la pérdida de clasificación con calibración posterior de temperatura.

Las innovaciones destacables son de despliegue más que de arquitectura: exportación ONNX con verificación de paridad (diferencia máxima de probabilidad de 0,00615 en secuencias cortas y 0,01530 a 2.048 tokens) y una cuantización INT8 selectiva que reduce el modelo a 417,1 MB y acelera la inferencia un 1,30× respecto a FP32.

## Capacidades

- Clasificación binaria de intención factual: distingue consultas que requieren verificación de las que no.
- Detección de consultas de programación y matemáticas para suprimir falsos positivos de verificación (tasa de falsos positivos del 0,83 % en el conjunto Math/Code).
- Enrutado multilingüe en 14 idiomas, con AUC de 0,9964 en 9 idiomas no ingleses de TyDiQA frente a prompts creativos de Aya.
- Manejo de payloads multi-turno de agentes de hasta 2.048 tokens (Macro-F1 de 1,0000 en el conjunto sintético de 300 ejemplos).
- Integración directa como `pipeline("text-classification")` de `transformers` sin `trust_remote_code`.
- Inferencia en CPU, edge y GPU mediante ONNX Runtime.
- No soporta generación de texto, tool calling, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Enrutado previo a RAG: colocar el gate delante del recuperador para que las consultas de código, matemáticas o creativas eviten la búsqueda vectorial y las llamadas al verificador, reduciendo coste y latencia del pipeline.
- Guardarraíl de agentes: clasificar cada prompt de usuario en un sistema multi-agente para decidir si se activa una herramienta de búsqueda o verificación antes de responder.
- Filtrado de consultas en asistentes de atención al cliente: descartar preguntas procedimentales o de cálculo que no necesitan comprobación factual, manteniendo la verificación en preguntas sobre datos, fechas o normativa.
- Moderación de pipelines de generación aumentada en producción: sustituir `vllm-sr/mmbert32k-factcheck-classifier-merged` con una sola línea de código y sin `trust_remote_code`, simplificando la auditoría de dependencias.
- Sistemas multilingües: enrutar consultas en español, francés, alemán, portugués, italiano, japonés, chino, ruso, coreano, árabe, polaco, neerlandés y turco con un único modelo en lugar de clasificadores por idioma.
- Despliegue en edge o entornos sin GPU: con la variante ONNX INT8 de 417,1 MB y 21 ms por inferencia en CPU, el gate puede ejecutarse en la misma máquina que el resto del servicio sin penalizar el presupuesto de latencia.
- Evaluación de prompts largos de agentes: clasificar conversaciones multi-turno de hasta 2.048 tokens para decidir si el siguiente paso requiere verificación externa.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a conjuntos de evaluación propios y OOD (*out-of-distribution*):

| Metrica | Valor |
|---|---|
| OOD-2 Mean ROC-AUC | 0,9979 |
| OOD-2 Mean Macro-F1 | 0,9668 |
| `ood_real_mixed` Macro-F1 | 0,9894 |
| `ood_real_mixed` AUC | 0,9994 |
| Recall en SimpleQA + FRAMES | 99,17 % |
| Falsos positivos en Math/Code | 0,83 % |
| AUC multilingüe (9 idiomas TyDiQA vs. Aya) | 0,9964 |
| Macro-F1 multilingüe | 0,9443 |
| Macro-F1 en payloads multi-turno de 2.048 tokens (n=300) | 1,0000 |
| Latencia CPU INT8 @ 64 tokens | 21,00 ms |
| Latencia CPU FP32 @ 64 tokens | 27,29 ms |

Comparación con modelos de la misma familia y con el modelo al que sustituye, según la propia model card:

| Modelo | Parametros | Idiomas | Real Mixed OOD F1 | Math/Code FPR | OOD-2 Mean (F1 / AUC) | CPU @ 64 tok |
|---|---|---|---|---|---|---|
| `factcheck-gate-guard-tiny-en` | 32,0 M | Ingles | 0,9906 | 0,42 % | 0,9246 / 0,9748 | 7,6 ms (INT8) |
| `factcheck-gate-guard-small` (este) | 140,6 M | 14+ | 0,9894 | 0,83 % | 0,9668 / 0,9979 | 21,0 ms (INT8) |
| `factcheck-gate-guard-base` | 307,5 M | 14+ | 0,9906 | 0,83 % | 0,9739 / 0,9972 | 53,6 ms (FP32) |
| `vllm-sr/mmbert32k` (referencia) | no disponible | no disponible | no disponible | no disponible | AUC 0,9596 | no disponible |

La model card indica que el modelo ocupa el primer puesto en OOD-2 Mean ROC-AUC entre los 9 modelos evaluados, con una mejora de 17× en falsos disparos de código y matemáticas respecto a la v1 (de 14,25 % a 0,83 %).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP32 (140,6 M de parámetros), 0,3 GB en FP16 y unos 0,4 GB para el ONNX INT8 de 417,1 MB, más el overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre sirve; el modelo no requiere A100, H100 ni RTX 4090. Funciona en RTX 3060, RTX 4060 y GPUs integradas con soporte de ONNX Runtime.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (CPU, edge y GPU), Text Embeddings Inference (el repositorio está etiquetado con `text-embeddings-inference` y `endpoints_compatible`), y el SDK Python `tamarillo-guardrails` con integraciones NeMo y MCP.
- Latencia y throughput: 21,00 ms por inferencia en CPU con INT8 a 64 tokens; 27,29 ms en FP32. El throughput no está publicado, pero al ser un encoder de 140 M de parámetros el cuello de botella es el preprocesado y no el cálculo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento OOD-2 (F1 / AUC) | Disponibilidad |
|---|---|---|---|---|---|---|
| `Tamarillo/factcheck-gate-guard-small` | 140,6 M | 2.048 | 14 | Apache-2.0 | 0,9668 / 0,9979 | Hugging Face, ONNX, SDK |
| `Tamarillo/factcheck-gate-guard-tiny-en` | 32,0 M | no disponible | Ingles | Apache-2.0 | 0,9246 / 0,9748 | Hugging Face, ONNX |
| `Tamarillo/factcheck-gate-guard-base` | 307,5 M | no disponible | 14+ | Apache-2.0 | 0,9739 / 0,9972 | Hugging Face, ONNX |
| `vllm-sr/mmbert32k-factcheck-classifier-merged` | no disponible | no disponible | no disponible | no disponible | AUC 0,9596 | Hugging Face |
| `vllm-sr/halugate-sentinel` | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El modelo `small` es el punto medio de la familia: frente a `tiny-en` gana cobertura multilingüe y precisión OOD a cambio de 4,4× más parámetros y 2,8× más latencia; frente a `base` pierde 0,7 puntos de F1 OOD-2 pero es 2,5× más rápido en CPU. Frente a `vllm-sr/mmbert32k`, la model card reporta una mejora de 3,8 puntos de AUC OOD-2 y de 11,9 puntos de F1 en enrutado multilingüe.

## Limitaciones y advertencias

- Es un clasificador binario: no genera respuestas ni explica por qué una consulta requiere verificación.
- El umbral de decisión (0,50 por defecto) y la temperatura de calibración (0,9566) están ajustados a los conjuntos de evaluación del autor; conviene recalibrarlos sobre datos propios antes de producción.
- Riesgo de falsos negativos: aunque el recall en SimpleQA + FRAMES es del 99,17 %, un 0,83 % de consultas factuales puede pasar sin verificación, lo que en dominios sensibles (salud, finanzas, legal) puede ser inaceptable.
- Los benchmarks son autoinformados por el autor sobre conjuntos OOD propios, no sobre benchmarks estándar de terceros (MMLU, HumanEval, GSM8K no se reportan).
- La ventana de contexto está limitada a 2.048 tokens; prompts más largos se truncan y pueden perder la señal factual.
- Aunque soporta 14 idiomas, la evaluación multilingüe se limita a 9 idiomas de TyDiQA; el rendimiento en los demás (coreano, árabe, polaco, neerlandés, turco) no está cuantificado.
- No se han publicado análisis de sesgos demográficos ni de robustez frente a prompts adversarios.
- La licencia Apache-2.0 permite uso comercial sin restricciones, pero el modelo base (`jhu-clsp/mmBERT-small`) y los datasets de entrenamiento tienen sus propias licencias que conviene revisar.
- El repositorio ocupa 3,7 GB por incluir las tres variantes ONNX; para despliegues ligeros conviene descargar solo el artefacto necesario.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Tamarillo/factcheck-gate-guard-small)
- [Demo interactiva en el navegador](https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo)
- [Suite de guardarraíles para agentes (10 modelos)](https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite)
- [SDK Python ONNX e integraciones NeMo/MCP](https://github.com/duoi-bt/tamarillo-guardrails)
- [Dataset de frontera de enrutado](https://huggingface.co/datasets/Tamarillo/factcheck-gate-boundary-2026)
- [Modelo base jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
- [Modelo hermano factcheck-gate-guard-tiny-en](https://huggingface.co/Tamarillo/factcheck-gate-guard-tiny-en)
- [Modelo hermano factcheck-gate-guard-base](https://huggingface.co/Tamarillo/factcheck-gate-guard-base)

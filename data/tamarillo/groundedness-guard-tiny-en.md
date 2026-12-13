# Tamarillo/groundedness-guard-tiny-en

## Resumen

Tamarillo/groundedness-guard-tiny-en es un modelo de clasificación de tokens especializado en detectar alucinaciones y verificar la fundamentación (groundedness) de respuestas generadas por sistemas RAG y agentes de IA. Lo desarrolla Tamarillo y se construye sobre el encoder jhu-clsp/ettin-encoder-32m, con 32 millones de parámetros, lo que lo sitúa entre los detectores de alucinaciones más ligeros disponibles. Su función es doble: localiza a nivel de token y span exacto qué fragmentos de una respuesta no están respaldados por el contexto, y produce una puntuación calibrada de consistencia a nivel de documento.

La relevancia del modelo radica en su tamaño y su licencia permisiva. Con 32 millones de parámetros es aproximadamente 3,4 veces más pequeño que vectara/hallucination_evaluation_model y 9,6 veces más pequeño que encoders de 308 millones, lo que permite desplegarlo en CPU con latencias de milisegundos. Está entrenado hasta 3.584 tokens y evaluado hasta 4.096 sobre un backbone de 8K, y se distribuye con pesos safetensors y ONNX verificados en paridad, sin necesidad de trust_remote_code.

La versión v2 mejora sustancialmente a la v1: en RAGTruth_test pasa de 0,716 a 0,871 AUC, y en la media de tres suites estrictamente fuera de distribución (SummEval, FRANK, WikiBio-GPT3) sube de 0,638 a 0,702. El modelo está orientado exclusivamente al inglés y se presenta como componente de guardrails y observabilidad para pipelines de generación aumentada por recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado hasta 3.584 tokens; evaluado hasta 4.096 sobre backbone de 8K |
| Tipos de cuantizacion | ONNX FP32 (122,4 MB); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tipo ModernBERT con 32 millones de parámetros, derivado de jhu-clsp/ettin-encoder-32m. La cabeza de clasificación de tokens emite dos etiquetas: 0 para "supported" y 1 para "hallucinated". La entrada es un par (contexto, respuesta) y la salida combina la probabilidad por token con un agregado a nivel de documento mediante Top-6 Log-Mean-Exp (beta=2,0), que produce una puntuación calibrada de consistencia calculada como 1 - sigmoid(Top-6 LME). Alternativamente admite una puntuación basada en 1 - max P(hallucinated).

El entrenamiento combina múltiples conjuntos de datos orientados a detección de alucinaciones y fidelidad: ParticleMedia/RAGTruth, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, alisawuffles/WANLI, nyu-mll/multi_nli, McGill-NLP/FaithDial, lytang/C2D-and-D2C-MiniCheck, Salesforce/summedits y s-nlp/PsiloQA. La versión v2 se destila desde Tamarillo/groundedness-guard-base v2 mediante la técnica CORTEX-LS-SpanKD, que transfiere conocimiento de span a un modelo mucho menor. No se especifican en la información disponible el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La arquitectura no requiere trust_remote_code y el modelo es compatible con transformers.js y despliegue ONNX.

## Capacidades

- Detección de alucinaciones a nivel de span: localiza los fragmentos exactos de una respuesta que no están respaldados por el contexto, con offsets de caracteres.
- Puntuación calibrada de groundedness a nivel de documento o claim, mediante Top-6 LME o máximo de probabilidad de alucinación.
- Verificación de fidelidad en pipelines RAG: compara la respuesta generada con el contexto recuperado.
- Clasificación de tokens con dos etiquetas (supported / hallucinated), compatible con la interfaz de KRLabsOrg/lettucedect-v2-mmbert-base.
- Capacidad de retención de profundidad: mantiene el rendimiento entre 250 y 3.200 tokens con una caída de solo -0,022 AUC.
- Integración en guardrails y observabilidad de agentes, con SDK Python ONNX e integraciones NeMo/MCP.
- Ejecución en navegador mediante transformers.js y ONNX.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo de razonamiento; es un clasificador, no un generador.

## Casos de uso

- Verificación de respuestas en RAG: dado un contexto recuperado y la respuesta del LLM, el modelo devuelve una puntuación de consistencia y los spans alucinados, permitiendo bloquear o marcar respuestas antes de mostrarlas al usuario.
- Guardrail en producción para agentes: integrado como filtro previo a la entrega, detecta afirmaciones no fundamentadas en las respuestas de un agente que consulta herramientas y documentos.
- Observabilidad y forense de agentes: registra qué fragmentos de cada respuesta carecen de soporte documental, facilitando auditorías y análisis de causa raíz en fallos de RAG.
- Moderación de resúmenes automáticos: aplicado a resúmenes generados sobre documentos largos, señala frases que introducen información no presente en el original.
- Validación de respuestas en atención al cliente: con contexto de conversación y base de conocimiento, el modelo comprueba que las respuestas del chatbot no inventen políticas o datos.
- Filtrado en pipelines de generación de contenido: descarta o reescribe fragmentos alucinados en artículos y respuestas generadas antes de su publicación.
- Evaluación de calidad de LLM en CI/CD: como test automático que puntúa la fidelidad de las salidas de un modelo ante cambios de prompt o versión.
- Detección en navegador: despliegue ONNX con transformers.js para resaltar spans no fundamentados en una interfaz web sin backend.

## Benchmarks y rendimiento

| Benchmark | Resultado v2 | Resultado v1 |
|---|---|---|
| RAGTruth_test (ID) AUC | 0,871 | 0,716 |
| RAGTruth_test Hal F1 | 0,743 | no disponible |
| SummEval (0-shot OOD) AUC | 0,580 | 0,512 |
| FRANK (0-shot OOD) AUC | 0,760 | 0,649 |
| WikiBio-GPT3 (0-shot OOD) AUC | 0,765 | 0,753 |
| Media 3 suites OOD | 0,702 | 0,638 |
| Media 4 núcleos | 0,744 | no disponible |
| PsiloQA EN (ID) | 0,955 | no disponible |
| EN Char-Span F1 | 0,642 | 0,559 |
| Retención de profundidad 250→3.200 tok | -0,022 AUC | no disponible |

Latencia en CPU con ONNX FP32: 11,1 ms a 64 tokens, 82,0 ms a 512 tokens y 798,2 ms a 2.048 tokens, con un tamaño de 122,4 MB.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en FP32 (122,4 MB en ONNX); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (RTX 3060 o superior) acelera la inferencia.
- Cabe en GPU consumer: sí, en todas, incluidas integradas.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js para navegador, SDK tamarillo-guardrails, integraciones NeMo y MCP.
- Latencia: 11,1 ms a 64 tokens, 82,0 ms a 512 tokens y 798,2 ms a 2.048 tokens en CPU ONNX FP32.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/groundedness-guard-tiny-en | 32,0M | EN | 3.584 entrenamiento / 4.096 evaluación | Apache-2.0 | Span-level + score calibrado |
| Tamarillo/groundedness-guard-small | 140,6M | 14 idiomas | no disponible | no disponible | Misma familia, multilingüe |
| Tamarillo/groundedness-guard-base | 307,5M | 14 idiomas | no disponible | no disponible | Modelo profesor del que se destila el tiny |
| vectara/hallucination_evaluation_model | ~108M (3,4× mayor) | EN | no disponible | no disponible | Referencia de detección de alucinaciones |
| KRLabsOrg/lettucedect-v2-mmbert-base | ~110M (base mBERT) | multilingüe | no disponible | no disponible | Interfaz de etiquetas compatible |

## Limitaciones y advertencias

- Solo inglés: no cubre otros idiomas, a diferencia de los modelos small y base de la misma familia.
- Es un clasificador, no un generador: no produce texto ni razona; su utilidad depende del contexto y la respuesta que recibe.
- Riesgo de falsos positivos y negativos en dominios muy alejados de los datos de entrenamiento; las métricas OOD rondan 0,58-0,77 AUC, lejos de la perfección.
- El rendimiento cae en textos muy largos más allá de la ventana evaluada (4.096 tokens), aunque la retención medida hasta 3.200 tokens es estable.
- La puntuación calibrada depende del umbral elegido (por defecto 0,5) y del agregado Top-6 LME; requiere ajuste por dominio en producción.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrecen garantías sobre sesgos ni exactitud en dominios sensibles.
- No se han documentado sesgos específicos en la información disponible; conviene evaluar sobre datos propios antes de desplegar.
- El pipeline estándar de token-classification de Hugging Face solo acepta cadenas simples; es necesario usar el helper de pares (contexto, respuesta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Suite de guardrails (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo small de la familia: https://huggingface.co/Tamarillo/groundedness-guard-small
- Modelo base de la familia: https://huggingface.co/Tamarillo/groundedness-guard-base

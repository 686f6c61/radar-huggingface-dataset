# Tamarillo/groundedness-guard-base

## Resumen

Tamarillo/groundedness-guard-base es un modelo de clasificación de tokens (token-classification) especializado en detectar alucinaciones y medir la fidelidad (groundedness) de respuestas generadas por sistemas RAG y agentes de IA respecto a un contexto de referencia. Lo desarrolla Tamarillo y se construye sobre el backbone multilingüe jhu-clsp/mmBERT-base, con 307,5 millones de parámetros y soporte para 15 idiomas. Su función es doble: localizar a nivel de token y de span exactamente qué fragmentos de una respuesta no están respaldados por el contexto, y emitir una puntuación calibrada de groundedness a nivel de documento o afirmación.

La relevancia del modelo radica en que cubre una necesidad operativa concreta en pipelines de generación aumentada por recuperación: la verificación automática de fidelidad sin depender de un LLM juez, con coste de inferencia bajo y sin `trust_remote_code`. Está diseñado para integrarse como capa de guardrails y observabilidad, con salida compatible con KRLabsOrg/lettucedect-v2-mmbert-base, lo que facilita su adopción en sistemas existentes. La versión v3 amplía la cobertura a 15 idiomas (incluido japonés), entrena hasta 3.584 tokens y evalúa hasta 4.096 sobre un backbone de 8K, con pesos ONNX verificados en paridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-base) para token-classification |
| Parametros totales | 307.531.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado hasta 3.584 tokens; evaluado hasta 4.096 tokens sobre backbone de 8K |
| Tipos de cuantizacion | ONNX (paridad verificada); no se detallan otros formatos cuantizados |
| Idiomas soportados | 15: en, ar, ca, cs, de, es, eu, fa, fi, fr, hi, it, ja, sv, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea un encoder transformer de la familia ModernBERT (mmBERT-base) configurado como clasificador de tokens con dos etiquetas: `0` para fragmentos respaldados por el contexto y `1` para fragmentos alucinados. La salida permite dos modos de uso: localización exacta de spans alucinados a nivel de token/carácter, y puntuación calibrada de groundedness a nivel de documento o afirmación mediante `1 - sigmoid(Top-6 LME)` o `1 - max P(hallucinated)`.

El entrenamiento combina múltiples conjuntos de datos: Tamarillo/rag-hallucination-spans-2026 (propio, 8 idiomas), ParticleMedia/RAGTruth, s-nlp/PsiloQA, lytang/C2D-and-D2C-MiniCheck, Salesforce/summedits, alisawuffles/WANLI, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1 y nyu-mll/multi_nli. No se detallan en la información disponible el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La v3 incorpora japonés y mejora la localización de spans en 13 idiomas no ingleses.

## Capacidades

- Detección de alucinaciones a nivel de token y de span de carácter en respuestas generadas frente a un contexto.
- Puntuación calibrada de groundedness a nivel de documento o afirmación.
- Localización exacta de fragmentos no respaldados, con salida compatible con KRLabsOrg/lettucedect-v2-mmbert-base.
- Soporte multilingüe en 15 idiomas (incluidos español, catalán, euskera, árabe, persa, hindi, japonés y chino).
- Evaluación en contextos largos (hasta 4.096 tokens evaluados).
- Integración sin `trust_remote_code` con transformers, ONNX y transformers.js.
- Orientado a guardrails, forense de agentes y observabilidad en pipelines RAG.

## Casos de uso

- Verificación de fidelidad en pipelines RAG: el modelo compara la respuesta generada con los documentos recuperados y marca los spans no respaldados, permitiendo bloquear o corregir respuestas antes de mostrarlas al usuario.
- Guardrails en producción para asistentes conversacionales: como capa previa a la entrega, filtra respuestas con alta probabilidad de alucinación usando el score calibrado de groundedness.
- Forense y auditoría de agentes: registra qué fragmentos de las respuestas de un agente no tenían respaldo en las fuentes, útil para depurar fallos multi-paso y trazar incidentes.
- Observabilidad de sistemas LLM: monitoriza en continuo la tasa de spans alucinados por idioma y por tipo de consulta para detectar regresiones tras cambios de modelo o de recuperador.
- Evaluación automática de resúmenes y respuestas: sustituye o complementa a jueces LLM en la evaluación de faithfulness sobre datasets como SummEval o FRANK, con coste de inferencia mucho menor.
- Moderación de contenido generado en 15 idiomas: aplica el detector en flujos multilingües donde no hay un modelo juez específico por idioma.
- Integración en el navegador con transformers.js/ONNX: permite resaltar spans alucinados en demos interactivas sin enviar datos a un servidor.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| SummEval + FRANK + WikiBio-GPT3 (3-Suite Strictly OOD Mean) | ROC-AUC | 0,8422 |
| SummEval (OOD) | ROC-AUC | 0,8076 |
| FRANK (OOD) | ROC-AUC | 0,9292 |
| WikiBio-GPT3 (OOD) | ROC-AUC | 0,7897 |
| RAGTruth_test (ID) | ROC-AUC | 0,9014 |
| RAGTruth_test (ID) | Hallucination F1 (@0,50) | 0,7670 |
| PsiloQA Test (14 idiomas, ID) | EN Char-Span F1 (@0,50) | 0,6623 |
| PsiloQA Test (14 idiomas, ID) | 13-Lang Non-EN Char-Span F1 (@0,50) | 0,4536 |
| PsiloQA Test (14 idiomas, ID) | 14-Lang Overall Char-Span F1 (@0,50) | 0,5122 |
| Tamarillo/rag-hallucination-spans-2026 (Phi-4-mini OOD, 8 idiomas) | ROC-AUC | 0,9310 |
| Tamarillo/rag-hallucination-spans-2026 (Phi-4-mini OOD, 8 idiomas) | Hallucination F1 (@0,50) | 0,8561 |

Mejoras declaradas de v2 a v3: PsiloQA 14-Lang Overall Char-Span F1 de 0,4158 a 0,5122 (+0,0964); 13-Lang Non-EN de 0,3365 a 0,4536 (+0,1171); EN de 0,6045 a 0,6623; Phi-4-mini RAG-2026 OOD ROC-AUC de 0,9137 a 0,9310 y Hal-F1 de 0,8266 a 0,8561; RAGTruth_test ROC-AUC de 0,8931 a 0,9014. Retención en contexto largo (4-Depth LC Needle): +0,000 AUC, 0,9619 a 3,2K tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,2 GB solo de pesos (307,5M parámetros); en FP16/BF16 alrededor de 0,6 GB; en cuantización de 8 bits, en torno a 0,3 GB. No se publican cifras oficiales de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en FP16; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 y similares.
- Cabe en GPU de consumo y en CPU para cargas moderadas, dado el tamaño del modelo.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (paridad verificada), transformers.js para el navegador. No se mencionan vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Tamarillo/groundedness-guard-base | 307,5M | Entrenado 3.584 / evaluado 4.096 tok | Token-span + score calibrado, 15 idiomas | Apache-2.0 |
| Tamarillo/groundedness-guard-small | 140,6M | No disponible | Token-span + score, 15 idiomas | Apache-2.0 |
| Tamarillo/groundedness-guard-tiny-en | 32,0M | No disponible | Token-span, solo inglés | Apache-2.0 |
| KRLabsOrg/lettucedect-v2-mmbert-base | No disponible | No disponible | Detección de spans, salida compatible | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no se incluyen cifras comparativas de benchmarks.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El rendimiento en idiomas distintos del inglés es notablemente inferior: Char-Span F1 de 0,4536 en 13 idiomas no ingleses frente a 0,6623 en inglés.
- Requiere un contexto de referencia explícito; no detecta alucinaciones en respuestas sin fuente asociada.
- La detección se limita a la ventana de contexto del backbone (8K), aunque el entrenamiento y la evaluación se realizan hasta 3.584 y 4.096 tokens respectivamente.
- Riesgo de falsos positivos y negativos en dominios muy alejados de los datos de entrenamiento; los resultados OOD son inferiores a los ID (por ejemplo, WikiBio-GPT3 ROC-AUC 0,7897 frente a RAGTruth ID 0,9014).
- Licencia Apache-2.0 permite uso comercial, pero no se detallan restricciones adicionales de los datasets de entrenamiento.
- No se documentan sesgos específicos ni comportamiento en dominios sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-base
- Modelo pequeño: https://huggingface.co/Tamarillo/groundedness-guard-small
- Modelo tiny (inglés): https://huggingface.co/Tamarillo/groundedness-guard-tiny-en
- Demo interactiva (ONNX en navegador): https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Dataset complementario: https://huggingface.co/datasets/Tamarillo/rag-hallucination-spans-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base

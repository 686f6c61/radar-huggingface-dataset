# Tamarillo/groundedness-guard-small

## Resumen

Tamarillo/groundedness-guard-small (v3) es un modelo de clasificación de tokens para detectar alucinaciones y verificar la fidelidad (groundedness) de respuestas generadas en sistemas RAG y agentes de IA. Lo desarrolla Tamarillo y está construido sobre el encoder multilingüe `jhu-clsp/mmBERT-small` (140,6 M de parámetros), con licencia Apache-2.0 y sin necesidad de `trust_remote_code`.

Su función principal es doble: localizar a nivel de token y de span exactamente qué fragmentos de una respuesta no están respaldados por el contexto (etiquetas `0: supported`, `1: hallucinated`) y emitir una puntuación calibrada de fidelidad a nivel de documento o de afirmación mediante `1 - sigmoid(Top-6 LME)` o `1 - max P(hallucinated)`. Es compatible como reemplazo directo de `KRLabsOrg/lettucedect-v2-mmbert-base` con una sola línea de configuración.

La versión v3 amplía la cobertura a 15 idiomas (incluido japonés), incorpora un modo de larga longitud (entrenamiento hasta 3.584 tokens y evaluación hasta 4.096 sobre un backbone de 8K) y publica pesos ONNX verificados por paridad con PyTorch. Es relevante ahora porque ofrece verificación en producción de alucinaciones en pipelines RAG y trazabilidad de agentes ("agent-forensics") con un modelo pequeño, desplegable en CPU y navegador vía Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small, token-classification) |
| Parametros totales | 140.642.306 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Entrenado hasta 3.584 tokens; evaluado hasta 4.096 tokens sobre backbone de 8K |
| Tipos de cuantizacion | ONNX (parity-verified); cuantizaciones adicionales no disponibles |
| Idiomas soportados | 15: en, ar, ca, cs, de, es, eu, fa, fi, fr, hi, it, ja, sv, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte del encoder `jhu-clsp/mmBERT-small` (arquitectura ModernBERT, 140,6 M de parámetros) adaptado como cabezal de clasificación de tokens para detección de spans de alucinación. El backbone mmBERT aporta cobertura multilingüe y soporte de contexto largo (8K), lo que el autor aprovecha para entrenar hasta 3.584 tokens y evaluar en ventanas de hasta 4.096 tokens.

El entrenamiento combina un corpus propio de spans de alucinación RAG (`Tamarillo/rag-hallucination-spans-2026`, 8 idiomas, Apache-2.0) con conjuntos públicos de verificación de fidelidad y consistencia: `ParticleMedia/RAGTruth`, `s-nlp/PsiloQA`, `lytang/C2D-and-D2C-MiniCheck`, `Salesforce/summedits`, `alisawuffles/WANLI`, `MoritzLaurer/synthetic_zeroshot_mixtral_v0.1` y `nyu-mll/multi_nli`. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición porcentual del dataset ni si se empleó RLHF o DPO (un modelo de token-classification de este tipo normalmente se afina con supervisión de spans, pero no se confirma explícitamente).

La innovación destacable es la doble salida: localización exacta de spans de alucinación a nivel de token/carácter más una puntuación calibrada de groundedness calculada por agregación de logits (Top-6 LME o máximo de probabilidad de alucinación). También se publican pesos ONNX con verificación de paridad numérica respecto a PyTorch, habilitando inferencia en navegador con Transformers.js sin `trust_remote_code`.

## Capacidades

- Detección de alucinaciones y verificación de groundedness en respuestas de sistemas RAG.
- Localización a nivel de token y carácter de los spans no respaldados por el contexto (clasificación binaria por token).
- Puntuación calibrada de fidelidad a nivel de documento o de afirmación (`1 - sigmoid(Top-6 LME)` o `1 - max P(hallucinated)`).
- Multilingüe: 15 idiomas con evaluación específica en PsiloQA (14 idiomas) y en un test OOD de 8 idiomas.
- Soporte de contexto largo: entrenamiento hasta 3.584 tokens y evaluación hasta 4.096, con retención medida en pruebas de tipo "needle" a 4 profundidades.
- Integración como guardrail en pipelines RAG y como herramienta de observabilidad y forense de agentes ("agent-forensics").
- Compatibilidad drop-in con `KRLabsOrg/lettucedect-v2-mmbert-base` (mismo formato de etiquetas 0/1).
- Inferencia en PyTorch (Transformers), ONNX y Transformers.js en navegador.
- No dispone de generación de texto ni de capacidades de visión o audio: es un encoder de clasificación.

## Casos de uso

- Guardrail de salida en pipelines RAG: antes de devolver una respuesta al usuario, se ejecuta el modelo con el contexto recuperado y la respuesta generada; si la puntuación de groundedness cae por debajo del umbral o se detectan spans de alucinación, se bloquea, se marca o se fuerza una regeneración.
- Registro y trazabilidad de agentes (agent-forensics): al guardar las trazas de un agente, el modelo etiqueta qué tramos de cada respuesta no proceden de las herramientas o del contexto, permitiendo auditar fallos multi-paso y depurar comportamientos erráticos.
- Atención al cliente automatizada: se verifica cada respuesta frente a la base de conocimiento antes de enviarla, reduciendo afirmaciones inventadas sobre políticas, plazos o productos en conversaciones multi-turno con ventanas de hasta 4.096 tokens.
- Evaluación offline de pipelines RAG: se calcula la tasa de spans alucinados y la puntuación de groundedness sobre conjuntos de prueba internos como métrica de regresión en CI, con evaluaciones OOD en SummEval, FRANK y WikiBio-GPT3.
- Observabilidad y monitorización en producción: al ser un modelo de 140,6 M en ONNX, se puede ejecutar en CPU o en el borde para etiquetar respuestas en tiempo real y agregar métricas de fidelidad por versión de modelo o fuente de documentos.
- Localización de errores para anotadores humanos: los spans de alucinación identificados a nivel de carácter sirven para que revisores humanos inspeccionen sólo los tramos marcados, optimizando la anotación multilingüe (por ejemplo, en los 14 idiomas de PsiloQA).
- Verificación en frontends de navegador con Transformers.js: la demo ONNX permite resaltar spans alucinados directamente en el cliente, útil para herramientas interactivas de revisión editorial o demos sin backend.
- Filtrado de resúmenes y resúmenes de documentos: con la evaluación sobre SummEval y FRANK, se puede comprobar que un resumen generado no introduce afirmaciones ausentes del texto original.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). Fuente: `model-index` de la model card.

| Tarea / conjunto | Métrica | Valor |
|---|---|---|
| SummEval + FRANK + WikiBio-GPT3 (OOD estricto, media 3-suites) | ROC-AUC | 0.7901 |
| SummEval (OOD) | ROC-AUC | 0.7117 |
| FRANK (OOD) | ROC-AUC | 0.8668 |
| WikiBio-GPT3 (OOD) | ROC-AUC | 0.7919 |
| RAGTruth_test (ID) | ROC-AUC | 0.9041 |
| RAGTruth_test (ID) | Hallucination F1 @0.50 | 0.7639 |
| PsiloQA test, EN (ID) | Char-Span F1 @0.50 | 0.6734 |
| PsiloQA test, 13 idiomas no-EN (ID) | Char-Span F1 @0.50 | 0.5101 |
| PsiloQA test, 14 idiomas (ID) | Char-Span F1 @0.50 | 0.5535 |
| rag-hallucination-spans-2026, Phi-4-mini OOD test, 8 idiomas | ROC-AUC | 0.9207 |
| rag-hallucination-spans-2026, Phi-4-mini OOD test, 8 idiomas | Hallucination F1 @0.50 | 0.8485 |

Mejoras declaradas de v2 a v3 (small): PsiloQA 14 idiomas F1 de 0.5018 a 0.5535 (+0.0517); no-EN de 0.4433 a 0.5101 (+0.0668); EN de 0.6509 a 0.6734; OOD Phi-4-mini ROC-AUC de 0.9028 a 0.9207; Hal-F1 de 0.8102 a 0.8485; SummEval OOD ROC-AUC de 0.6993 a 0.7117; RAGTruth_test ROC-AUC de 0.9022 a 0.9041. La model card también cita retención de contexto largo de -0,006 AUC a 4 profundidades y 0,9464 a 3,2K tokens, y detección EN en PsiloQA de 0,9383.

No se proporcionan comparativas numéricas con otros modelos externos.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 140,6 M de parámetros, los pesos en FP32 ocupan en torno a 0,56 GB y en FP16 en torno a 0,28 GB; la memoria de activaciones dependerá de la longitud de entrada (hasta 4.096 tokens). Cifras exactas no disponibles en la información proporcionada.
- GPU recomendadas: cualquier GPU moderna con >=2-4 GB de VRAM es suficiente; A100, H100 o RTX 4090 están muy sobredimensionadas para este tamaño y sólo tendrían sentido si se procesan muchos documentos en paralelo.
- Cabe en GPU de consumo: sí, en GPUs como RTX 3060/4060 o incluso en CPU, dado el tamaño reducido y la disponibilidad de pesos ONNX.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime, Transformers.js (navegador). El modelo está marcado como `endpoints_compatible`. No se confirma disponibilidad de GGUF ni soporte específico en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada (el autor sólo reporta curvas de Pareto y retención de contexto largo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento reportado |
|---|---|---|---|---|---|
| Tamarillo/groundedness-guard-small | 140,6 M | entreno 3.584 / eval 4.096 | Apache-2.0 | 15 | ROC-AUC 0.7901 (OOD medio), 0.9041 (RAGTruth ID), F1 span 0.5535 (PsiloQA 14L) |
| Tamarillo/groundedness-guard-tiny-en | 32,0 M | no disponible | no disponible | EN | no disponible |
| Tamarillo/groundedness-guard-base | 307,5 M | no disponible | no disponible | 15 | no disponible |
| KRLabsOrg/lettucedect-v2-mmbert-base | no disponible | no disponible | no disponible | no disponible | no disponible (compatibilidad drop-in declarada) |

No se dispone de datos de benchmarks verificados para los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Todos los resultados de benchmarks son declarados por el autor y figuran con `verified: false`; conviene validarlos en datos propios antes de adoptar decisiones de producción.
- Los propios datos muestran un diferencial notable entre lenguas: en PsiloQA (ID), el Char-Span F1 en EN es 0.6734 frente a 0.5101 en la media de los 13 idiomas no ingleses, lo que indica menor fiabilidad de localización de spans fuera del inglés.
- El modelo no genera texto ni razona de forma autónoma: sólo clasifica tokens/spans frente a un contexto; si el contexto de referencia está contaminado o incompleto, la verificación de groundedness puede ser engañosa.
- Los requisitos de entrada (contexto y respuesta concatenados) implican que la calidad del resultado depende de la calidad de la recuperación del RAG; un fallo de recuperación puede producir falsos positivos o falsos negativos.
- El entrenamiento con datasets tipo NLI y suma (WANLI, MultiNLI, SummEval) puede introducir sesgos presentes en esas fuentes; no se documentan análisis de sesgo específicos.
- Aunque la licencia Apache-2.0 permite uso comercial, no se documentan garantías de robustez frente a adversarios ni de calibración del umbral por dominio; el umbral 0,50 usado en las métricas Habrá que ajustarlo por caso.
- El repo pesa 5,1 GB, mayor que lo que sugieren los 140,6 M de parámetros, probablemente por múltiples artefactos (ONNX, cuantizaciones, assets); conviene seleccionar sólo los ficheros necesarios en despliegues con límite de disco.
- Contexto de facto limitado a 4.096 tokens en evaluación; entradas más largas requieren segmentación propia y pueden degradar la localización de spans que crucen cortes.
- No se documentan tasas de alucinación específicas para idiomas de bajos recursos más allá de los 15 listados ni para dominios altamente especializados.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-small
- Dataset compañero: https://huggingface.co/datasets/Tamarillo/rag-hallucination-spans-2026
- Demo Space: https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo drop-in compatible citado: https://huggingface.co/KRLabsOrg/lettucedect-v2-mmbert-base
- Familia tiny-en: https://huggingface.co/Tamarillo/groundedness-guard-tiny-en
- Familia base: https://huggingface.co/Tamarillo/groundedness-guard-base
- RAGTruth: https://huggingface.co/datasets/ParticleMedia/RAGTruth
- PsiloQA: https://huggingface.co/datasets/s-nlp/PsiloQA
- C2D-and-D2C-MiniCheck: https://huggingface.co/datasets/lytang/C2D-and-D2C-MiniCheck
- SummEval: https://huggingface.co/datasets/Salesforce/summedits
- WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
- synthetic_zeroshot_mixtral_v0.1: https://huggingface.co/datasets/MoritzLaurer/synthetic_zeroshot_mixtral_v0.1
- MultiNLI: https://huggingface.co/datasets/nyu-mll/multi_nli

# Tamarillo/groundedness-guard-base

## Resumen

Tamarillo/groundedness-guard-base (v3) es un modelo de clasificación de tokens de 307,5 millones de parámetros desarrollado por Tamarillo que detecta alucinaciones y mide la fidelidad (groundedness) de respuestas generadas frente a un contexto de referencia. Está construido sobre `jhu-clsp/mmBERT-base`, un backbone multilingüe con ventana de 8K tokens, y está entrenado hasta 3.584 tokens con evaluación verificada hasta 4.096. Su propósito es actuar como guardrail en pipelines de RAG y agentes de IA: identificar exactamente qué fragmentos de una respuesta no están respaldados por las fuentes recuperadas.

El modelo devuelve dos salidas complementarias: localización fina a nivel de span (etiquetas `0: soportado` / `1: alucinado`), compatible con `KRLabsOrg/lettucedect-v2-mmbert-base`, y una puntuación calibrada de groundedness a nivel documento o afirmación calculada como `1 - sigmoid(Top-6 LME)` o `1 - max P(alucinado)`. Cubre 14 identificación en 15 idiomas (`en, ar, ca, cs, de, es, eu, fa, fi, fr, hi, it, ja, sv, zh`), se distribuye con licencia Apache-2.0 y exporta pesos en safetensors y ONNX verificado con paridad.

Su relevancia actual radica en que combina detección y localización multilingüe en un modelo compacto que funciona sin `trust_remote_code`, con exportación a ONNX y Transformers.js, lo que permite ejecutarlo en el navegador o en entornos de producción sin GPU dedicada. Existe una familia completa (tiny-en de 32M, small de 140,6M y base de 307,5M) y un dataset compañero abierto, `Tamarillo/rag-hallucination-spans-2026`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modernbert / mmBERT-base) para token-classification |
| Parametros totales | 307.531.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado hasta 3.584 tokens; evaluado hasta 4.096 sobre backbone de 8K |
| Tipos de cuantizacion | Pesos en safetensors y ONNX con paridad verificada; cuantizacion adicional no disponible |
| Idiomas soportados | 15: en, ar, ca, cs, de, es, eu, fa, fi, fr, hi, it, ja, sv, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT multilingüe (`jhu-clsp/mmBERT-base`) con cabeza de clasificación de tokens, de 307,5 millones de parámetros y backbone con ventana de 8K tokens. Entrena sobre secuencias de hasta 3.584 tokens y mantiene retención en pruebas de aguja a cuatro profundidades de contexto largo (retention +0.000 AUC a 3.2K tokens, 0.9619 AUC). El objetivo de entrenamiento es de clasificación binaria por token (span soportado vs. alucinado) con una cabeza auxiliar de LME (Logit Mean Ensemble, Top-6) para obtener la puntuación de documento.

El conjunto de entrenamiento combina datos sintéticos (`Tamarillo/rag-hallucination-spans-2026`, `lytang/C2D-and-D2C-MiniCheck`, `MoritzLaurer/synthetic_zeroshot_mixtral_v0.1`) con benchmarks de fidelidad y NLI (`ParticleMedia/RAGTruth`, `s-nlp/PsiloQA`, `Salesforce/summedits`, `alisawuffles/WANLI`, `nyu-mll/multi_nli`). No se reporta en la información disponible el número total de tokens de entrenamiento ni el uso de RLHF o DPO. La v3 añade cobertura de japonés y mejora los resultados OOD multilingües y la localización de spans de caracteres en PsiloQA respecto a la v2 (detalle en la sección de benchmarks).

## Capacidades

- Detección binaria de alucinación a nivel documento mediante puntuación escalar calibrada.
- Localización exacta a nivel de token y span de caracteres de los fragmentos no respaldados por el contexto.
- Verificación de groundedness en pipelines RAG y salidas de agentes (agent-forensics y observability).
- Clasificación de tokens multilengüe en 15 idiomas, con soporte de japonés añadido en v3.
- Inferencia ligera sin `trust_remote_code`, con exportación a ONNX y despliegue en Transformers.js para navegador.
- Salida compatible a nivel de etiquetas con `KRLabsOrg/lettucedect-v2-mmbert-base`.
- Uso como guardrail en tiempo real: filtrado de respuestas antes de mostrarlas al usuario.
- No incluye generación de texto, tool calling ni capacidades multimodales: es un verificador, no un generador.

## Casos de uso

- Guardrail en pipelines RAG: insertar el modelo tras el generador para puntuar cada respuesta frente al contexto recuperado y bloquear o resaltar spans con probabilidad alta de alucinación antes de la salida al usuario.
- Observabilidad y forense de agentes: el prompt de span-detection permite registrar qué afirmaciones ha emitido un agente sin respaldo factual en trazas largas, útil para depurar fallos multi-paso en producción.
- Atención al cliente sobre base documental: verificar respuestas de un asistente antes de mostrarlas, con la ventaja de los 3.584 tokens de contexto, que cubren conversaciones multi-turno con múltiples documentos recuperados.
- Evaluación offline de sistemas generativos: calcular la tasa de groundedness de un modelo en idiomas no ingleses (14 idiomas) y producir métricas comparables entre versiones.
- Validación de resúmenes: el modelo distingue的可 exactamente qué frases de un resumen no están respaldadas por el documento fuente, con evaluación OOD reportada en SummEval (0.8076 ROC-AUC).
- Moderación empresarial multilingüe en despliegue sin GPU: la salida ONNX verificada y el soporte de Transformers.js permiten ejecutarlo en el navegador o en funciones serverless para filtrar contenidos generados.
- Cuantificación de riesgos en pipelines de BI: verificar informes generados automáticamente frente a tablas y anexos antes de que lleguen a dirección (caso OOD reportado en 8 idiomas con 0.9310 ROC-AUC).

## Benchmarks y rendimiento

Los datos siguientes provienen del model-index y de la model card del autor (no verificados de forma independiente).

| Tarea / evaluacion | Metrica | Valor |
|---|---|---|
| SummEval + FRANK + WikiBio-GPT3 (3-suite strictly OOD) | ROC-AUC medio | 0.8422 |
| SummEval (OOD) | ROC-AUC | 0.8076 |
| FRANK (OOD) | ROC-AUC | 0.9292 |
| WikiBio-GPT3 (OOD) | ROC-AUC | 0.7897 |
| RAGTruth test (ID) | ROC-AUC | 0.9014 |
| RAGTruth test (ID) | Hallucination F1 @0.50 | 0.7670 |
| PsiloQA 14 idiomas (ID) | Char-Span F1 @0.50 overall | 0.5122 |
| PsiloQA 13 idiomas no-EN (ID) | Char-Span F1 @0.50 | 0.4536 |
| PsiloQA EN (ID) | Char-Span F1 @0.50 | 0.6623 |
| RAG-hallucination-spans-2026, Phi-4-mini OOD (8 idiomas) | ROC-AUC | 0.9310 |
| RAG-hallucination-spans-2026, Phi-4-mini OOD (8 idiomas) | Hallucination F1 @0.50 | 0.8561 |

Mejoras reportadas de la v2 a la v3: PsiloQA overall 0.4158 -> 0.5122; no-EN 0.3365 -> 0.4536; EN 0.6045 -> 0.6623 (IoU 0.4951); RAG-2026 OOD ROC-AUC 0.9137 -> 0.9310; F1 0.8266 -> 0.8561 (EN 0.9240, 7 no-EN 0.9497); RAGTruth 0.8931 -> 0.9014. No se han publicado comparativas numéricas frente a modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB; en fp16/bf16: aproximadamente 0,7 GB; en int8: aproximadamente 0,4 GB. Estimaciones orientativas, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con más de 2 GB de VRAM (A100, H100, L4, T4, RTX 4090, RTX 3060) para批次 grande; la carga en fp16 cabe con holgura.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 3070, RTX 4060, RTX 4090 o incluso en iGPU si se usa ONNX.
- Opciones de despliegue: transformers (>=4.48.0), ONNX Runtime, Transformers.js (navegador), vLLM no aplica (no es modelo generativo); TGI puede servir la tarea como token-classification.
- Latencia y throughput: no disponible en la información proporcionada; el autor proporciona una demo en Space con visualización de spans en navegador, pero no cifras de throughput.
- Tamaño del repositorio en Hub: 11,2 GB (incluye safetensors y exportaciones ONNX).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| Tamarillo/groundedness-guard-base | 307,5M | Entrenamiento 3.584 tok, eval 4.096 | 15 | Apache-2.0 | RAG OOD 0.9310 ROC-AUC; RAGTruth 0.9014 |
| Tamarillo/groundedness-guard-small | 140,6M | no disponible | 15 | Apache-2.0 | no disponible |
| Tamarillo/groundedness-guard-tiny-en | 32,0M | no disponible | en | Apache-2.0 | no disponible |
| KRLabsOrg/lettucedect-v2-mmbert-base | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base es el más grande de su propia familia; la comparativa con `lettucedect-v2-mmbert-base` solo está documentada como compatibilidad de etiquetas, no como resultados numéricos. No hay datos de benchmarks comparativos frente a otros detectores de alucinación en la información disponible.

## Limitaciones y advertencias

- Todos los resultados de benchmarks son autodeclarados por el autor y no han sido verificados de forma independiente.
- El rendimiento cae fuertemente fuera del inglés: Char-Span F1 en PsiloQA es 0,6623 en inglés frente a 0,4536 en los 13 idiomas no ingleses, lo que limita su uso como guardrail fiable en producción multilingüe.
- Riesgo de alucinación del propio detector: al ser un clasificador, puede producir falsos positivos y falsos negativos; se recomienda calibrador de umbral por dominio.
- El modelo verifica fidelidad frente a un contexto dado, no verdad factual absoluta: si el contexto recuperado contiene errores, un span fiel a ese contexto no será marcado.
- Los tokens de contexto y entrenamiento están acotados (3.584 / 4.096); conversaciones o documentos muy largos pueden sufrir degradación.
- No es un modelo generativo: no puede reescribir ni corregir las respuestas, solo señalarlas.
- La licencia Apache-2.0 permite uso comercial; no se reporta ninguna restricción adicional.
- El repositorio ocupa 11,2 GB por las múltiples exportaciones; si solo se necesita una, conviene descargar el fichero específico.
- El modelo requiere `transformers>=4.48.0` para el backbone modernbert; versiones anteriores no son compatibles.
- No se dispone de información sobre sesgos específicos por idioma o dominio más allá de la brecha de rendimiento no-EN reportada.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-base
- Tiny-en: https://huggingface.co/Tamarillo/groundedness-guard-tiny-en
- Small: https://huggingface.co/Tamarillo/groundedness-guard-small
- Demo Space: https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Dataset compañero: https://huggingface.co/datasets/Tamarillo/rag-hallucination-spans-2026
- RAGTruth: https://huggingface.co/datasets/ParticleMedia/RAGTruth
- PsiloQA: https://huggingface.co/datasets/s-nlp/PsiloQA
- SummEval (summedits): https://huggingface.co/datasets/Salesforce/summedits
- WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
- MultiNLI: https://huggingface.co/datasets/nyu-mll/multi_nli
- MiniCheck (C2D-and-D2C): https://huggingface.co/datasets/lytang/C2D-and-D2C-MiniCheck
- Backbone mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo compatible referenciado: https://huggingface.co/KRLabsOrg/lettucedect-v2-mmbert-base
- Resultados de búsqueda web: los únicos resultados disponibles son sobre la fruta tamarillo y no son relevantes para este modelo.

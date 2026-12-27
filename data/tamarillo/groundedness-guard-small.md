# Tamarillo/groundedness-guard-small

## Resumen

Tamarillo/groundedness-guard-small es un clasificador de tokens (token classification) desarrollado por Tamarillo, especializado en detectar alucinaciones en salidas de sistemas RAG y agentes de IA, localizando además los fragmentos exactos no respaldados por el contexto. Se basa en jhu-clsp/mmBERT-small, con 140.642.306 parámetros, y se distribuye bajo licencia Apache 2.0 en formatos safetensors y ONNX. El modelo procesa hasta 4.096 tokens y cubre 15 idiomas.

Su relevancia actual radica en que ofrece una capa de guardrails/observabilidad ligera: según el autor, infiere en 25,0 ms en CPU con una variante ONNX Gather-INT8 de 255,9 MB, sin requerir `trust_remote_code`. Reporta resultados competitivos en detección OOD multilingüe (0,9207 ROC-AUC en 8 idiomas sobre el split Phi-4-mini OOD Test de Tamarillo/rag-hallucination-spans-2026) y en localización de spans de alucinación en 14 idiomas (PsiloQA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (mmBERT-small, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.642.306 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | ONNX Gather-INT8 (255,9 MB); no se detallan otras variantes |
| Idiomas soportados | en, ar, ca, cs, de, es, eu, fa, fi, fr, hi, it, ja, sv, zh (15 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (transformers, transformers.js compatible) |

## Arquitectura y entrenamiento

El modelo es un token classifier construido sobre jhu-clsp/mmBERT-small, un encoder multilingüe de la familia ModernBERT optimizado para secuencias largas. La tarea es de etiquetado por token con dos etiquetas de compatibilidad (`0: supported`, `1: hallucinated`, según la model card, que lo declara drop-in compatible con `KRLabsOrg/lettucedect-v2-mmbert-base`), lo que permite tanto un score global de consistencia como extraer arcos de caracteres de los fragmentos alucinados.

El entrenamiento combina varios conjuntos: un dataset propio (Tamarillo/rag-hallucination-spans-2026) junto con RAGTruth, PsiloQA, C2D-and-D2C-MiniCheck, SummEval, WANLI, synthetic_zeroshot_mixtral_v0.1 y MultiNLI. La model card no detalla el número de tokens de entrenamiento, la composición exacta de proporciones ni si hubo etapas de RLHF o DPO. Se destacan como innovaciones técnicas el empaquetado en ONNX Gather-INT8 para inferencia en CPU sin PyTorch, la latencia reportada de 25,0 ms en CPU con 64 tokens, y la compatibilidad con transformers.js para ejecución en navegador (la demo Space emplea un cliente más pequeño, tiny-en, en WASM).

## Capacidades

- Detección de alucinaciones y verificación de groundedness en salidas de RAG y agentes de IA respecto a un contexto dado.
- Localización de spans exactos (character-span localization) de contenido no respaldado, con probabilidad por fragmento.
- Puntuación global de consistencia/groundedness (consistent_score).
- Soporte multilingüe en 15 idiomas, con localización de spans en 14 (según resultados en PsiloQA).
- Integración vía transformers (AutoModelForTokenClassification), ONNX Runtime, PyTorch y transformers.js.
- SDK Python "tamarillo-guardrails" con backend ONNX sin PyTorch.
- Compatible con endpoints de Hugging Face (endpoints_compatible).
- No es un modelo generativo: no produce texto ni realiza razonamiento; no se documentan tool calling ni capacidades de agente.
- No se documentan modos de "thinking" ni capacidades de visión o audio.

## Casos de uso

- Guardrails en pipelines RAG: antes de devolver una respuesta al usuario, pasar contexto recuperado y respuesta por el guard para bloquear o reescribir fragmentos con alta probabilidad de alucinación (p. ej. cifras y políticas), usando `hallucinated_spans`.
- Observabilidad y forense de agentes: registrar spans no respaldados en trazas de producción para diagnosticar qué pasos de un agente multi-herramienta generan contenido inventado.
- Validación de resúmenes financieros o documentales: detectar discrepancias numéricas entre documento fuente y resumen, como en el ejemplo de la model card (revenue 4,2M vs 4,8M; cobertura de daños por inundación).
- Verificación en tiempo real con baja latencia: al correr en CPU en ~25 ms por 64 tokens en INT8, puede colocarse como filtro síncrono en gateways de inferencia sin GPU adicional.
- Despliegue en navegador o edge: mediante ONNX/transformers.js, verificar respuestas en aplicaciones client-side (con la salvedad de que la demo usa la variante tiny-en, no este checkpoint de 140,6M).
- Control de calidad multilingüe: auditar salidas en los 15 idiomas cubiertos (español, catalán, euskera incluidos) en producto internacional.
- Evaluación offline de datasets: calcular ROC-AUC/F1 de consistency en evaluaciones de RAG o summarización en lugar de Paneles humanos costosos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false` en el model-index):

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| SummEval + FRANK + WikiBio-GPT3 (3-Suite Strictly OOD Mean) | ROC-AUC | 0,7901 |
| SummEval (OOD) | ROC-AUC | 0,7117 |
| FRANK (OOD) | ROC-AUC | 0,8668 |
| WikiBio-GPT3 (OOD) | ROC-AUC | 0,7919 |
| RAGTruth test (ID) | ROC-AUC | 0,9041 |
| RAGTruth test (ID) | Hallucination F1 @0.50 | 0,7639 |
| PsiloQA test 14 idiomas (ID) | EN Char-Span F1 @0.50 | 0,6734 |
| PsiloQA test 14 idiomas (ID) | 13 idiomas non-EN Char-Span F1 @0.50 | 0,5101 |
| PsiloQA test 14 idiomas (ID) | Overall 14-lang Char-Span F1 @0.50 | 0,5535 |
| Tamarillo/rag-hallucination-spans-2026, split phi4_ood_test (8 idiomas, OOD) | ROC-AUC | 0,9207 |
| Tamarillo/rag-hallucination-spans-2026, split phi4_ood_test (8 idiomas, OOD) | Hallucination F1 @0.50 | 0,8485 |

No se han publicado comparativas con otros modelos en la información disponible; la model card menciona compatibilidad drop-in con `KRLabsOrg/lettucedect-v2-mmbert-base` sin cifras comparativas.

## Requisitos de hardware

- VRAM/peso en FP32: ~562 MB según 140,6M parámetros; el repo completo ocupa 5,1 GB (incluye múltiples artefactos y formatos).
- Variante ONNX Gather-INT8: 255,9 MB, ejecutable sin PyTorch.
- CPU: 25,0 ms por 64 tokens reportados por el autor en INT8 (sin especificar CPU).
- GPU: no se especifican modelos recomendados; por tamaño cabe holgadamente en GPU consumer (RTX 3060, 4060, 4090) y en GPU de centro de datos (A100, H100) sobradamente.
- Cabe en consumer GPU y también en CPU pura.
- Despliegue: transformers (PyTorch), ONNX Runtime, transformers.js, SDK tamarillo-guardrails; endpoints de Hugging Face compatibles. No se documenta soporte específico para vLLM, TGI, llama.cpp u Ollama (son motores orientados a generación y el modelo es encoder de clasificación).
- Throughput y latencias para otros tamaños de secuencia no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/groundedness-guard-small | 140,6M | 4.096 | Token classification (hallucination/groundedness) | Apache-2.0 | 15 idiomas, ONNX INT8, 25 ms CPU |
| KRLabsOrg/lettucedect-v2-mmbert-base | no disponible | no disponible | Alucinación token-level | no disponible | Declarado compatible/drop-in por el autor; sin cifras comparativas |
| Detectores NLI basados en modelos tipo DeBERTa | no disponible en esta ficha | no disponible | Entailment como proxy de groundedness | según checkpoint | Alternativa conceptual, no comparada en la info |
| Jueces LLM (p. ej. GPT-4 class) | >100B | variable | Evaluación generativa de groundedness | propietaria | Mucho mayor coste y latencia; no comparado en la info |

No se disponen de resultados numéricos de alternativas en la información proporcionada, por lo que la comparación cuantitativa queda como "no disponible".

## Limitaciones y advertencias

- Benchmarks declarados por el autor y marcados como no verificados (`verified: false`); conviene reproducirlos antes de decisiones de producción.
- Rendimiento claramente inferior en localización de spans fuera de inglés (0,5101 F1 en 13 idiomas no-EN frente a 0,6734 en EN), lo que implica mayor riesgo de falsos negativos/positivos en idiomas distintos del inglés.
- Es un modelo discriminativo: no detecta alucinaciones factuales fuera del contexto proporcionado (necesita el contexto de referencia y la respuesta; no verifica el mundo).
- Dependencia de que el contexto de entrada sea el correcto: si la recuperación RAG es mala, la verificación puede marcar contenido legítimo como no soportado o, al contrario, respaldar contenido erróneo recuperado.
- Contexto de 4.096 tokens: documentos o respuestas más largos deben dividirse, con posible pérdida de coherencia entre fragmentos.
- Licencia Apache-2.0: permite uso comercial sin restricción significativa, siempre cumpliendo la atribución y avisos de licencia. Debe tenerse en cuenta también la licencia del modelo base (jhu-clsp/mmBERT-small), no detallada aquí.
- La demo pública en WASM usa un modelo más pequeño (tiny-en), no este checkpoint: no sirve para extrapolar exactamente el rendimiento de groundedness-guard-small.
- Alucinación propia del detector: puede errar, especialmente en dominios no cubiertos por sus datasets de entrenamiento; no debe usarse como único mecanismo de seguridad en producción.
- No se dispone de información sobre sesgos demográficos o culturales del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-small
- Demo (Space en navegador): https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small (según metadatos; no enlazado explícitamente en la info)
- Datasets citados: https://huggingface.co/datasets/Tamarillo/rag-hallucination-spans-2026 · https://huggingface.co/datasets/ParticleMedia/RAGTruth · https://huggingface.co/datasets/s-nlp/PsiloQA · https://huggingface.co/datasets/lytang/C2D-and-D2C-MiniCheck · https://huggingface.co/datasets/Salesforce/summedits · https://huggingface.co/datasets/alisawuffles/WANLI · https://huggingface.co/datasets/MoritzLaurer/synthetic_zeroshot_mixtral_v0.1 · https://huggingface.co/datasets/nyu-mll/multi_nli
- Nota: los resultados de la búsqueda web sobre "Tamarillo" corresponden al fruto Solanum betaceum y no son relevantes para este modelo; no se han encontrado enlaces artículos, papers o repositorios adicionales del modelo en la información proporcionada.

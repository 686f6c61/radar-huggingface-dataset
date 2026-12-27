# Tamarillo/groundedness-guard-base

## Resumen

Tamarillo/groundedness-guard-base es un clasificador de tokens (token-classification) de 307,5 millones de parámetros derivado de jhu-clsp/mmBERT-base, desarrollado por Tamarillo y publicado bajo licencia Apache 2.0. Su funcion es detectar alucinaciones en salidas de sistemas RAG y agentes de IA, senalando ademas los fragmentos exactos (spans) de la respuesta que no estan respaldados por el contexto proporcionado.

El modelo resuelve un problema concreto de guardrails y observabilidad: verificar en tiempo de inferencia si una respuesta generada es fiel al contexto recuperado, a nivel de caracter, y no solo como clasificacion binaria global. Soporta 15 idiomas (en, ar, ca, cs, de, es, eu, fa, fi, fr, hi, it, ja, sv, zh) y una longitud de contexto de 4.096 tokens segun la model card, lo que permite evaluar respuestas largas completas en una sola pasada.

Su relevancia actual viene de que ofrece verificacion de groundedness sin `trust_remote_code`, con exportacion a ONNX (587 MB en FP16; 611,4 MB en INT8 con paridad del 100 %) y compatibilidad con transformers.js, lo que lo hace desplegable en servidor o en navegador. Es compatible como reemplazo directo de KRLabsOrg/lettucedect-v2-mmbert-base con el esquema de etiquetas `0: supported`, `1: hallucinated`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (ModernBERT / mmBERT-base), token classification |
| Parametros totales | 307.531.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | ONNX FP16 (587,0 MB), ONNX Gather-INT8 cuantizado (611,4 MB); safetensors en precision completa |
| Idiomas soportados | 15: en, ar, ca, cs, de, es, eu, fa, fi, fr, hi, it, ja, sv, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx), transformers.js |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder multilingue de la familia ModernBERT, y se ajusta como clasificador de tokens con dos clases (`0: supported`, `1: hallucinated`), de forma que la salida permite tanto una puntuacion global de consistencia como la localizacion de spans de caracter alucinados. La model card indica un contexto de hasta 4.096 tokens y ausencia de `trust_remote_code`.

El entrenamiento utiliza un conjunto de datasets declarados: Tamarillo/rag-hallucination-spans-2026 (propio), ParticleMedia/RAGTruth, s-nlp/PsiloQA, lytang/C2D-and-D2C-MiniCheck, Salesforce/summedits, alisawuffles/WANLI, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1 y nyu-mll/multi_nli. La informacion disponible no detalla el numero de tokens de entrenamiento ni la composicion exacta de las mezclas, ni si se aplicaron fases de RLHF o DPO (no disponible). La evaluacion se organiza en regimenes ID (in-distribution) y strictamente OOD (SummEval, FRANK, WikiBio-GPT3), lo que sugiere un enfasis en generalizacion fuera de dominio.

## Capacidades

- Deteccion de alucinaciones en respuestas de sistemas RAG a partir de contexto y respuesta.
- Localizacion de spans de caracter no respaldados (span detection) con probabilidad maxima por span.
- Puntuacion global de consistencia (consistent_score) para umbralizacion en guardrails.
- Verificacion de fidelidad (faithfulness) y groundedness en salidas de agentes.
- Clasificacion a nivel de token compatible con transformers, ONNX Runtime y transformers.js.
- Cobertura multilingue en 15 idiomas, con evaluacion especifica de localizacion de spans en 14 idiomas.
- Soporte de trazas forenses y observabilidad de agentes (agent-forensics, observability).
- No dispone de generacion de texto, tool calling ni capacidades de vision o audio: es exclusivamente un verificador.

## Casos de uso

- Guardrail en pipelines RAG: se evalua cada respuesta generada contra los fragmentos recuperados y se rechaza o se marca la respuesta si el `consistent_score` cae por debajo de un umbral; el modelo devuelve spans concretos que permiten mostrar al usuario que parte no esta sustentada.
- Observabilidad y auditoria de agentes: registro sistematico de spans alucinados por turno permite construir metricas de fiabilidad por herramienta, prompt o modelo generador en produccion.
- Atencion al cliente automatizada: verificacion en linea de respuestas sobre politicas y catalogo, con localizacion de fragmentos erroneos (como en el ejemplo de la model card con cifras de ingresos y cobertura de daños).
- Validacion de resumenes y respuestas a preguntas: uso de los regimenes OOD sobre SummEval y FRANK para filtrar resumenes y salidas extintas al contexto en sistemas de documentacion interna.
- Despliegue en navegador (transformers.js) para herramientas de revision de contenido: el ONNX permite ejecutar la verificacion en cliente sin enviar datos fuera del dispositivo.
- Integracion como filtro de seguridad en CI/CD de prompts y evaluaciones: la API de Python de `tamarillo-guardrails` con backend ONNX puntua groundedness en tests automatizados de regresion de prompts.
- Verificacion multilingue en mercados de habla no inglesa: los resultados en 14 idiomas (PsiloQA) y en 8 idiomas OOD orientan su uso en sistemas de soporte con contenido en espanol, frances, aleman, arabe, etc.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por un tercero):

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| SummEval + FRANK + WikiBio-GPT3 (media OOD estricta) | ROC-AUC | 0,8422 |
| SummEval (OOD) | ROC-AUC | 0,8076 |
| FRANK (OOD) | ROC-AUC | 0,9292 |
| WikiBio-GPT3 (OOD) | ROC-AUC | 0,7897 |
| RAGTruth test (ID) | ROC-AUC | 0,9014 |
| RAGTruth test (ID) | Hallucination F1 @0,50 | 0,7670 |
| PsiloQA (14 idiomas, ID) | EN char-span F1 @0,50 | 0,6623 |
| PsiloQA (13 idiomas no EN, ID) | char-span F1 @0,50 | 0,4536 |
| PsiloQA (14 idiomas, ID) | char-span F1 @0,50 global | 0,5122 |
| rag-hallucination-spans-2026, Phi-4-mini OOD test (8 idiomas) | ROC-AUC | 0,9310 |
| rag-hallucination-spans-2026, Phi-4-mini OOD test (8 idiomas) | Hallucination F1 @0,50 | 0,8561 |

## Requisitos de hardware

- Inferencia en GPU: 307,5 millones de parametros en precision completa (fp32) ocupan aproximadamente 1,2 GB de VRAM; en fp16/bf16 alrededor de 0,6 GB; el ONNX FP16 ocupa 587,0 MB en disco y el INT8 611,4 MB.
- Cabe en GPU de consumo: RTX 4090, RTX 4080, RTX 3090 y, en general, cualquier GPU con 4 GB o mas; tambien puede ejecutarse en CPU para peticiones de baja concurrencia.
- Despliegue: transformers (>=4.48.0) con PyTorch, ONNX Runtime (via `tamarillo-guardrails[onnx]`), transformers.js y ONNX en navegador. La model card no cita configuraciones de vLLM, TGI, llama.cpp ni Ollama (modelo de clasificacion, no generativo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/groundedness-guard-base | 307,5 M | 4.096 tokens | Token classification multilingue (15 idiomas) | Apache 2.0 | Veredicto por span, ONNX y transformers.js |
| KRLabsOrg/lettucedect-v2-mmbert-base | no disponible | no disponible | Token classification | no disponible | Compatible a nivel de etiquetas (`0: supported`, `1: hallucinated`) segun la model card |
| Modelos generativos LLM-as-a-judge (familia Phi-4-mini, entre otros) | no disponible | no disponible | Verificacion mediante generacion | no disponible | Empleado como generador en el test OOD del autor; no hay comparativa numerica publicada |

No se dispone de resultados comparativos directos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks del model-index estan marcados como no verificados (`verified: false`); deben tratarse como resultados declarados por el autor.
- La localizacion de spans en idiomas distintos del ingles es notablemente inferior: F1 de 0,4536 frente a 0,6623 en ingles en PsiloQA; no se recomienda umbralizar span detection fuera del ingles sin recalibracion.
- La deteccion se limita a comprobar respaldo en el contexto proporcionado: una respuesta puede ser correcta pero estar sin apoyo contextual y sera marcada como alucinacion; y viceversa, una alucinacion coincidente con texto erroneo del contexto puede pasar.
- El limite de contexto es de 4.096 tokens; respuestas y contextos mas largos requieren troceado con perdida de contexto global.
- Riesgo de falsos positivos en respuestas inferenciales (parafrasis, calculos derivados, simplificaciones) que no reproducen literalmente el contexto.
- El repositorio ocupa 11,2 GB, aunque los artefactos ONNX necesarios para produccion son sustancialmente menores.
- No es un modelo generativo ni sustituye a la revision humana en dominios regulados; conviene combinarlo con reglas deterministas para datos sensibles.
- Licencia Apache 2.0: uso comercial permitido con atribucion y avisos de licencia, sin garantias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-base
- Demo en navegador (WASM): https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- SDK de Python (PyPI): https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset propio: https://huggingface.co/datasets/Tamarillo/rag-hallucination-spans-2026
- Datasets citados: ParticleMedia/RAGTruth, s-nlp/PsiloQA, lytang/C2D-and-D2C-MiniCheck, Salesforce/summedits, alisawuffles/WANLI, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, nyu-mll/multi_nli (todos en Hugging Face bajo su identificador `org/dataset`)
- Otras fuentes web de la busqueda: los resultados encontrados corresponden a la fruta tamarillo (Wikipedia y articulos de jardineria), sin relacion con el modelo; no se han identificado papers, blogs tecnicos ni repositorios adicionales del modelo.

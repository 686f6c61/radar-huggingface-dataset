# Tamarillo/groundedness-guard-base

## Resumen

Tamarillo/groundedness-guard-base es un modelo de clasificación de tokens (token classification) desarrollado por Tamarillo, orientado a la detección de alucinaciones y la verificación de groundedness en sistemas RAG y agentes de IA. Se construye sobre el backbone jhu-clsp/mmBERT-base, con 307,5 millones de parámetros y cobertura de 15 idiomas, y devuelve tanto la localización exacta de los spans alucinados a nivel de token como una puntuación calibrada de consistencia a nivel de documento o afirmación.

El modelo resuelve un problema concreto de producción: determinar si la respuesta generada por un LLM está respaldada por el contexto recuperado o, por el contrario, contiene afirmaciones inventadas, y señalar exactamente qué fragmento es el problemático. Es relevante ahora porque los pipelines de RAG y los agentes autónomos necesitan guardrails verificables que no dependan de otro LLM juez, y este modelo ofrece una alternativa determinista, ligera y con licencia Apache-2.0, con exportación verificada a ONNX y soporte de transformers.js para ejecución en navegador.

La versión v3 amplía la cobertura lingüística con japonés, mejora la localización de spans en 14 idiomas (PsiloQA Char-Span F1 de 0,4158 a 0,5122) y mantiene el rendimiento en contextos largos de hasta 3.584 tokens de entrenamiento y 4.096 tokens de evaluación sobre un backbone de 8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT / mmBERT-base) para token classification |
| Parametros totales | 307.531.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado hasta 3.584 tokens; evaluado hasta 4.096 tokens sobre backbone de 8K |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors y ONNX; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | 15: en, ar, ca, cs, de, es, eu, fa, fi, fr, hi, it, ja, sv, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (paridad verificada), compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente una adaptación de jhu-clsp/mmBERT-base, especializado en token classification con dos etiquetas: `0` (soportado) y `1` (alucinado). La salida se utiliza de dos formas: localización exacta de spans de caracteres/tokens y agregación mediante Top-6 LME (log-mean-exp) o máximo de probabilidad de alucinación para obtener una puntuación calibrada de groundedness (`1 - sigmoid(Top-6 LME)`). El diseño es drop-in compatible con KRLabsOrg/lettucedect-v2-mmbert-base.

El entrenamiento combina múltiples datasets supervisados y de transferencia: Tamarillo/rag-hallucination-spans-2026 (propio, 8 idiomas), ParticleMedia/RAGTruth, s-nlp/PsiloQA, lytang/C2D-and-D2C-MiniCheck, Salesforce/summedits, alisawuffles/WANLI, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1 y nyu-mll/multi_nli. No se detalla en la información disponible el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO (en un modelo de clasificación de tokens no sería el mecanismo habitual). La innovación técnica destacable es la verificación de paridad ONNX y la capacidad de ejecución en navegador vía transformers.js, además de la evaluación explícita en condiciones out-of-distribution (SummEval, FRANK, WikiBio-GPT3) y en contextos largos con retención de aguja (needle retention).

## Capacidades

- Detección de alucinaciones a nivel de token y span, con etiquetas `0: supported` y `1: hallucinated`.
- Localización exacta de spans de caracteres alucinados, útil para resaltado en interfaces.
- Puntuación calibrada de groundedness a nivel de documento o afirmación mediante Top-6 LME o máximo de probabilidad.
- Verificación de fidelidad en pipelines RAG (respuesta frente a contexto recuperado).
- Soporte multilingüe en 15 idiomas, con rendimiento destacado en inglés y cobertura no inglesa evaluada en 13 idiomas.
- Capacidad de procesamiento de contexto largo (hasta 3.584 tokens de entrenamiento, 4.096 de evaluación).
- Ejecución sin `trust_remote_code`, con exportación ONNX de paridad verificada y soporte de transformers.js para inferencia en navegador.
- Uso como guardrail en agentes y observabilidad (agent-forensics), no como generador de texto.

## Casos de uso

- Guardrail en pipelines RAG: antes de mostrar una respuesta al usuario, el modelo compara la respuesta con los documentos recuperados y marca los spans no soportados; su puntuación calibrada permite fijar un umbral de rechazo o regeneración.
- Observabilidad y forense de agentes: registrar qué fragmentos de las respuestas de un agente no están respaldados por las herramientas o el contexto, para auditar comportamiento y depurar fallos multi-paso.
- Resaltado de alucinaciones en interfaces: la localización exacta de spans de caracteres permite subrayar en rojo las partes no fundamentadas de una respuesta en un chat o visor de documentos.
- Verificación de resúmenes: comprobar si un resumen generado es fiel a la fuente original, usando la puntuación de groundedness y los spans detectados como señal de fidelidad.
- Filtrado de datos sintéticos: descartar o marcar muestras generadas por LLM que contienen afirmaciones no soportadas por el contexto, antes de usarlas en entrenamiento o evaluación.
- Control de calidad en atención al cliente automatizada: validar que las respuestas del bot se apoyan en la base de conocimiento y no inventan políticas, precios o plazos.
- Inferencia en navegador o edge: gracias a ONNX y transformers.js, ejecutar la verificación en el cliente sin enviar el contexto a un servidor, útil para aplicaciones con requisitos de privacidad.
- Evaluación de sistemas de recuperación: usar la tasa de spans alucinados como métrica para comparar configuraciones de chunking, reranking o modelos generadores.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados de forma independiente) son los siguientes:

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| SummEval + FRANK + WikiBio-GPT3 (3-Suite Strictly OOD Mean) | ROC-AUC | 0,8422 |
| SummEval (OOD) | ROC-AUC | 0,8076 |
| FRANK (OOD) | ROC-AUC | 0,9292 |
| WikiBio-GPT3 (OOD) | ROC-AUC | 0,7897 |
| RAGTruth test (ID) | ROC-AUC | 0,9014 |
| RAGTruth test (ID) | Hallucination F1 (@0,50) | 0,7670 |
| PsiloQA test, inglés (ID) | Char-Span F1 (@0,50) | 0,6623 |
| PsiloQA test, 13 idiomas no ingleses (ID) | Char-Span F1 (@0,50) | 0,4536 |
| PsiloQA test, 14 idiomas (ID) | Char-Span F1 (@0,50) | 0,5122 |
| rag-hallucination-spans-2026, Phi-4-mini OOD test, 8 idiomas | ROC-AUC | 0,9310 |
| rag-hallucination-spans-2026, Phi-4-mini OOD test, 8 idiomas | Hallucination F1 (@0,50) | 0,8561 |

La model card menciona además valores complementarios: PsiloQA EN Det 0,9558, retención en contexto largo de 0,9619 AUC a 3,2K tokens y desglose por idioma del test OOD (EN 0,9240, 7 idiomas no ingleses 0,9497). No se han publicado resultados de benchmarks comparativos frente a modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB solo para pesos (307,5M parámetros), más activaciones y buffers; en fp16/bf16 alrededor de 0,6 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para fp16/bf16 en secuencias moderadas; A100, H100 o L40S para lotes grandes y contextos de 3.584-4.096 tokens.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, siempre que se ajuste el tamaño de lote a la longitud de contexto.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (con paridad verificada), transformers.js para navegador; no se mencionan integraciones específicas con vLLM, TGI, llama.cpp u Ollama (este último no aplica al no ser un modelo generativo GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/groundedness-guard-base | 307,5M | 3.584 (entrenamiento) / 4.096 (evaluación) | Token classification, 15 idiomas, spans + score | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| Tamarillo/groundedness-guard-small | 140,6M | No disponible | Token classification, 15 idiomas | Apache-2.0 | Hugging Face |
| Tamarillo/groundedness-guard-tiny-en | 32,0M | No disponible | Token classification, solo inglés | Apache-2.0 | Hugging Face |
| KRLabsOrg/lettucedect-v2-mmbert-base | No disponible | No disponible | Detección de alucinaciones, compatible a nivel de etiquetas | No disponible | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, jueces LLM como MiniCheck) no está disponible con datos verificables en la información proporcionada. El modelo se posiciona como la variante grande de una familia propia con alternativas small y tiny-en, y como sustituto directo de lettucedect-v2-mmbert-base por compatibilidad de etiquetas.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index; conviene reproducirlos en el dominio propio antes de confiar en ellos.
- El rendimiento en idiomas distintos del inglés es notablemente inferior: Char-Span F1 de 0,4536 en 13 idiomas no ingleses frente a 0,6623 en inglés en PsiloQA.
- Es un modelo de clasificación de tokens, no un generador: no produce explicaciones ni corrige la respuesta, solo señala spans y puntuaciones.
- La puntuación de groundedness depende de umbrales (por defecto 0,5) y del agregado Top-6 LME; un umbral mal calibrado genera falsos positivos o negativos en producción.
- El contexto máximo de entrenamiento es 3.584 tokens; aunque se evalúa hasta 4.096 sobre un backbone de 8K, secuencias más largas pueden degradar la precisión.
- Riesgo de alucinación del propio detector: puede marcar como soportadas afirmaciones que el contexto no respalda si la paráfrasis es muy cercana, o marcar como alucinadas paráfrasis legítimas.
- Sesgos heredados del backbone mmBERT-base y de los datasets de entrenamiento (RAGTruth, PsiloQA, SummEval, etc.), que pueden no representar dominios especializados como medicina, derecho o finanzas.
- Licencia Apache-2.0: permite uso comercial, pero exige mantener avisos de licencia y no ofrece garantías.
- No se documentan esquemas de cuantizacion ni latencias medidas, lo que dificulta estimar costes de despliegue sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-base
- Variante small: https://huggingface.co/Tamarillo/groundedness-guard-small
- Variante tiny-en: https://huggingface.co/Tamarillo/groundedness-guard-tiny-en
- Demo interactiva (Space): https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Dataset complementario: https://huggingface.co/datasets/Tamarillo/rag-hallucination-spans-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo compatible a nivel de etiquetas: https://huggingface.co/KRLabsOrg/lettucedect-v2-mmbert-base

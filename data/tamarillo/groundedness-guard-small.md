# Tamarillo/groundedness-guard-small

## Resumen

Tamarillo/groundedness-guard-small es un modelo de clasificación de tokens en inglés y otros 14 idiomas, desarrollado por Tamarillo, diseñado para detectar alucinaciones y verificar la fidelidad (groundedness) de respuestas generadas por sistemas RAG y agentes de IA respecto a un contexto de referencia. Está construido sobre el backbone jhu-clsp/mmBERT-small (140,6 millones de parámetros) y se distribuye bajo licencia Apache-2.0, sin necesidad de `trust_remote_code`.

El modelo resuelve un problema específico de producción: dada una ventana de contexto y una respuesta generada, devuelve tanto la localización exacta de los fragmentos alucinados a nivel de token/span (etiquetas `0: supported`, `1: hallucinated`) como una puntuación calibrada de groundedness a nivel de documento o afirmación. Es relevante ahora porque los pipelines RAG y los agentes autónomos necesitan guardrails ligeros, multilingües y desplegables en entornos con recursos limitados, y este modelo cubre 15 idiomas con un backbone de 140,6M de parámetros entrenado hasta 3.584 tokens y evaluado hasta 4.096 tokens.

La versión v3 añade japonés, mejora la localización de spans en 14 idiomas y mantiene compatibilidad directa con KRLabsOrg/lettucedect-v2-mmbert-base, lo que facilita su integración como capa de observabilidad en sistemas existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.642.306 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado hasta 3.584 tokens; evaluado hasta 4.096 tokens sobre backbone de 8K |
| Tipos de cuantizacion | ONNX (parity-verified); cuantizaciones adicionales no disponibles |
| Idiomas soportados | 15: en, ar, ca, cs, de, es, eu, fa, fi, fr, hi, it, ja, sv, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente una adaptación de jhu-clsp/mmBERT-small con 140,6 millones de parámetros, configurado como cabeza de clasificación de tokens (token-classification). La salida es una etiqueta binaria por token (`0: supported`, `1: hallucinated`), de la que se derivan tanto los spans de caracteres alucinados como una puntuación calibrada de groundedness calculada como `1 - sigmoid(Top-6 LME)` o `1 - max P(hallucinated)`.

El entrenamiento combina múltiples datasets: Tamarillo/rag-hallucination-spans-2026 (propio, Apache-2.0, 8 idiomas), ParticleMedia/RAGTruth, s-nlp/PsiloQA, lytang/C2D-and-D2C-MiniCheck, Salesforce/summedits, alisawuffles/WANLI, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1 y nyu-mll/multi_nli. La model card no detalla el número exacto de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO; al tratarse de un modelo de clasificación de tokens, el ajuste se realiza mediante supervisión directa sobre etiquetas de span. La versión v3 incorpora japonés y mejora la retención en contexto largo (4 profundidades de needle, retención de -0,006 AUC con 0,9464 a 3,2K tokens).

## Capacidades

- Detección de alucinaciones a nivel de token y span de caracteres en respuestas generadas.
- Verificación de groundedness a nivel de documento o afirmación con puntuaciones calibradas.
- Localización exacta de fragmentos no soportados por el contexto (span-detection).
- Soporte multilingüe en 15 idiomas, con rendimiento diferenciado entre inglés y el resto.
- Integración como guardrail en pipelines RAG y como capa de observabilidad en agentes.
- Forense de agentes (agent-forensics) para auditar trazas de razonamiento.
- Compatibilidad directa con KRLabsOrg/lettucedect-v2-mmbert-base (interfaz de una línea).
- Exportación ONNX con paridad verificada y soporte para transformers.js (ejecución en navegador).
- No soporta tool calling, function calling ni generación de texto: es un modelo discriminativo de clasificación.

## Casos de uso

- Guardrail en pipelines RAG: antes de devolver una respuesta al usuario, el modelo compara la respuesta generada con los documentos recuperados y marca los spans no soportados, permitiendo rechazar o reescribir la respuesta. Es adecuado por su ventana de 3.584 tokens de entrenamiento y su ROC-AUC de 0,9041 en RAGTruth.
- Observabilidad de agentes autónomos: en un bucle de agente multi-paso, se ejecuta el modelo sobre cada respuesta intermedia para detectar afirmaciones no fundamentadas en el contexto de herramientas, registrando los spans alucinados en logs de auditoría.
- Verificación de resúmenes automáticos: dado un documento fuente y un resumen generado, el modelo localiza qué frases del resumen no están respaldadas por el original, útil en flujos de generación de informes.
- Atención al cliente automatizada: en respuestas basadas en base de conocimiento, el modelo actúa como filtro post-generación para evitar que el chatbot invente políticas, precios o plazos, con soporte para 15 idiomas.
- Evaluación offline de modelos generativos: como métrica de fidelidad en pipelines de evaluación continua, comparando respuestas de distintos LLM contra el mismo contexto de referencia.
- Ejecución en navegador con transformers.js: gracias a la exportación ONNX con paridad verificada, el modelo puede desplegarse en el cliente para resaltar spans alucinados en interfaces de revisión humana sin enviar datos a un servidor.
- Filtrado previo en sistemas de búsqueda aumentada multilingüe: para consultas en español, catalán, euskera, árabe, hindi, japonés, etc., el modelo verifica la fidelidad de las respuestas antes de mostrarlas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SummEval + FRANK + WikiBio-GPT3 (3-Suite Strictly OOD Mean) | ROC-AUC | 0,7901 |
| SummEval (OOD) | ROC-AUC | 0,7117 |
| FRANK (OOD) | ROC-AUC | 0,8668 |
| WikiBio-GPT3 (OOD) | ROC-AUC | 0,7919 |
| RAGTruth_test (ID) | ROC-AUC | 0,9041 |
| RAGTruth_test (ID) | Hallucination F1 (@0,50) | 0,7639 |
| PsiloQA Test 14 idiomas (ID) | EN Char-Span F1 (@0,50) | 0,6734 |
| PsiloQA Test 14 idiomas (ID) | 13-Lang Non-EN Char-Span F1 (@0,50) | 0,5101 |
| PsiloQA Test 14 idiomas (ID) | 14-Lang Overall Char-Span F1 (@0,50) | 0,5535 |
| rag-hallucination-spans-2026 Phi-4-mini OOD Test (8 idiomas) | ROC-AUC | 0,9207 |
| rag-hallucination-spans-2026 Phi-4-mini OOD Test (8 idiomas) | Hallucination F1 (@0,50) | 0,8485 |

Mejoras declaradas de v2 a v3: PsiloQA 14-Lang Overall Char-Span F1 de 0,5018 a 0,5535 (+0,0517); 13-Lang Non-EN de 0,4433 a 0,5101 (+0,0668); EN de 0,6509 a 0,6734 (IoU 0,5076); Phi-4-mini OOD ROC-AUC de 0,9028 a 0,9207; Hal-F1 de 0,8102 a 0,8485 (EN 0,9154, 7 Non-EN 0,9346); SummEval OOD de 0,6993 a 0,7117; 3-Suite OOD Mean de 0,7888 a 0,7901; RAGTruth_test de 0,9022 a 0,9041 (0,7639 Hal F1); PsiloQA EN Det 0,9383; retención LC Needle de -0,006 AUC (0,9464 a 3,2K tokens).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 (140,6M parámetros × 4 bytes) y alrededor de 0,3 GB en fp16/bf16; el repo ocupa 5,1 GB por incluir múltiples artefactos y exportaciones ONNX.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; funciona en RTX 3060, RTX 4090, A100, H100 y también en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU con latencia aceptable para inferencia por lotes.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js para navegador, y servidores compatibles con la librería transformers (por ejemplo, endpoints de Hugging Face). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son el formato natural para un encoder de clasificación de tokens.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Tamarillo/groundedness-guard-small | 140,6M | 3.584 (entrenamiento) / 4.096 (evaluación) | Clasificación de tokens, 15 idiomas | Apache-2.0 |
| Tamarillo/groundedness-guard-tiny-en | 32,0M | No disponible | Clasificación de tokens, solo inglés | No disponible en la información |
| Tamarillo/groundedness-guard-base | 307,5M | No disponible | Clasificación de tokens, 15 idiomas | No disponible en la información |
| KRLabsOrg/lettucedect-v2-mmbert-base | No disponible | No disponible | Clasificación de tokens, compatible en interfaz | No disponible en la información |

La familia Tamarillo ofrece tres tamaños (tiny-en, small y base) con la misma tarea; el modelo small es el punto medio multilingüe. La compatibilidad declarada con KRLabsOrg/lettucedect-v2-mmbert-base permite sustituir uno por otro sin cambiar el código de integración.

## Limitaciones y advertencias

- Los benchmarks declarados en la model card no están verificados (`verified: false`), por lo que deben tomarse como cifras del autor.
- El rendimiento en idiomas distintos del inglés es notablemente inferior: Char-Span F1 de 0,5101 en 13 idiomas no ingleses frente a 0,6734 en inglés.
- Es un modelo discriminativo de clasificación de tokens: no genera texto, no soporta tool calling ni razonamiento multi-paso por sí mismo.
- La puntuación de groundedness depende de umbrales (por defecto 0,50) y de la estrategia de agregación (Top-6 LME o max P), que el usuario debe calibrar según su dominio.
- El contexto de entrenamiento es de 3.584 tokens; aunque se evalúa hasta 4.096 sobre un backbone de 8K, no hay garantía de rendimiento más allá de ese rango.
- No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset, lo que limita la reproducibilidad.
- Aunque la licencia es Apache-2.0 (permisiva para uso comercial), el modelo base jhu-clsp/mmBERT-small y los datasets de terceros pueden tener sus propias condiciones que conviene revisar.
- Riesgo de alucinación del propio detector: al ser un clasificador, puede producir falsos positivos y falsos negativos, especialmente en dominios muy alejados de los datos de entrenamiento.
- No se han publicado datos de sesgos específicos ni de comportamiento en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-small
- Modelo tiny-en: https://huggingface.co/Tamarillo/groundedness-guard-tiny-en
- Modelo base: https://huggingface.co/Tamarillo/groundedness-guard-base
- Demo interactiva (Space): https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Dataset companion: https://huggingface.co/datasets/Tamarillo/rag-hallucination-spans-2026
- Modelo base backbone: jhu-clsp/mmBERT-small (referenciado en la model card)
- Modelo compatible en interfaz: KRLabsOrg/lettucedect-v2-mmbert-base (referenciado en la model card)

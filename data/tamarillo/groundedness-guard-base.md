# Tamarillo/groundedness-guard-base

## Resumen

Tamarillo/groundedness-guard-base es un modelo de clasificación de tokens especializado en detectar alucinaciones y medir la fidelidad (groundedness) de respuestas generadas por LLM respecto a un contexto de referencia. Lo desarrolla Tamarillo y se construye sobre el backbone multilingüe jhu-clsp/mmBERT-base, con 307.531.778 parámetros. Su función no es generar texto, sino señalar qué fragmentos de una respuesta no están respaldados por el contexto aportado, un problema central en sistemas RAG y en agentes que encadenan pasos de razonamiento.

La versión v2 del modelo emite dos salidas complementarias: localización exacta a nivel de token y span de caracteres (etiquetas 0 para soportado y 1 para alucinado) y una puntuación calibrada de groundedness a nivel de documento o afirmación mediante una agregación Top-6 LME. Es compatible de forma directa con KRLabsOrg/lettucedect-v2-mmbert-base, lo que permite sustituirlo en pipelines existentes sin cambios de código.

Es relevante por su equilibrio entre tamaño contenido, cobertura de 14 idiomas (incluido el español) y despliegue sin trust_remote_code bajo licencia Apache-2.0, con pesos ONNX verificados para inferencia en CPU y en navegador mediante transformers.js. Frente a la v1, mejora el rendimiento fuera de distribución de forma estricta y amplía la retención de contexto hasta 3.584 tokens de entrenamiento y 4.096 de evaluación sobre un backbone de 8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, backbone jhu-clsp/mmBERT-base) con cabeza de clasificación de tokens |
| Parametros totales | 307.531.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado hasta 3.584 tokens; evaluado hasta 4.096 tokens sobre backbone de 8K |
| Tipos de cuantizacion | ONNX FP32 (1.173,7 MB); otras cuantizaciones no disponibles |
| Idiomas soportados | en, ar, ca, cs, de, es, eu, fa, fi, fr, hi, it, sv, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder ModernBERT multilingüe, y le añade una cabeza de token classification con dos etiquetas (supported y hallucinated). No emplea decodificación autoregresiva ni generación: procesa pares (contexto, respuesta) y emite logits por token, de los que se derivan tanto los spans de caracteres alucinados como la puntuación de consistencia mediante sigmoid y agregación log-mean-exp con beta 2.0 sobre los seis tokens más anómalos.

El entrenamiento combina múltiples conjuntos orientados a detección de alucinaciones y fidelidad: ParticleMedia/RAGTruth, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, alisawuffles/WANLI, nyu-mll/multi_nli, McGill-NLP/FaithDial, lytang/C2D-and-D2C-MiniCheck, Salesforce/summedits y s-nlp/PsiloQA. La model card no detalla el número exacto de tokens de entrenamiento ni la composición porcentual del dataset, ni confirma el uso de RLHF o DPO, por lo que esos datos se consideran no disponibles. La innovación destacable es la doble salida (span-level y document-level) con calibración mediante Top-6 LME, pensada para resistir el ruido de tokens aislados.

## Capacidades

- Detección de alucinaciones a nivel de token y de span de caracteres, con etiquetas supported y hallucinated.
- Puntuación calibrada de groundedness a nivel de documento o afirmación (1 menos sigmoid del Top-6 LME, o 1 menos la probabilidad máxima de alucinación).
- Verificación de fidelidad en pipelines RAG: comprobar si la respuesta está respaldada por los documentos recuperados.
- Forensia de agentes: localizar en qué paso de una cadena de razonamiento se introduce información no soportada.
- Cobertura multilingüe en 14 idiomas, con evaluación específica en PsiloQA para 13 idiomas no ingleses.
- Compatibilidad drop-in con KRLabsOrg/lettucedect-v2-mmbert-base.
- Inferencia sin trust_remote_code, con pesos ONNX para CPU y para navegador vía transformers.js.
- No soporta tool calling, function calling ni generación de texto: es un clasificador, no un LLM generativo.

## Casos de uso

- Verificación de respuestas en RAG: dado un contexto recuperado y la respuesta del LLM, el modelo devuelve una puntuación de consistencia y resalta los fragmentos no soportados, lo que permite bloquear o reescribir respuestas antes de mostrarlas al usuario.
- Guardarraíl en producción para asistentes: integrado como paso previo a la entrega, filtra respuestas con baja puntuación de groundedness y activa una respuesta de fallback o una segunda pasada de recuperación.
- Forensia de agentes multi-paso: al analizar la traza de un agente, el detector localiza el span exacto donde se introdujo una afirmación no respaldada, lo que facilita depurar cadenas de razonamiento largas.
- Evaluación de calidad de resúmenes: con contextos de hasta 3.584 tokens, mide si cada afirmación del resumen está soportada por el documento fuente, útil en pipelines de sumarización automática.
- Moderación de contenido generado en atención al cliente: comprueba que las respuestas sobre políticas o productos se ciñen a la documentación oficial y no inventan condiciones.
- Análisis de fidelidad en múltiples idiomas: al cubrir 14 idiomas, permite auditar respuestas generadas en español, catalán, euskera, francés o alemán con el mismo modelo, sin fragmentar el stack por lengua.
- Observabilidad en CI/CD de LLM: ejecutar el detector sobre un conjunto de regresión para detectar degradaciones de fidelidad tras cambios de prompt o de modelo generador.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado v2 |
|---|---|---|
| RAGTruth_test (ID) | AUC | 0,893 |
| RAGTruth_test (ID) | Hal F1 | 0,754 |
| SummEval (0-shot OOD) | AUC | 0,808 |
| FRANK (0-shot OOD) | AUC | 0,930 |
| WikiBio-GPT3 (0-shot OOD) | AUC | 0,782 |
| Media 3 suites OOD | AUC | 0,840 |
| Media 4 núcleos | AUC | 0,853 |
| PsiloQA (ID) EN | AUC | 0,943 |
| PsiloQA (ID) 13 idiomas no EN | AUC | 0,848 |
| Char-Span F1 EN | F1 | 0,605 |
| Char-Span F1 14 idiomas | F1 | 0,416 |
| Retención 250 a 3.200 tokens | Delta AUC | +0,008 |

Mejoras v1 a v2: RAGTruth_test de 0,782 a 0,893; SummEval de 0,797 a 0,808; FRANK de 0,916 a 0,930; WikiBio-GPT3 de 0,755 a 0,782; media 3 OOD de 0,823 a 0,840; Char-Span F1 EN de 0,537 a 0,605.

Latencia CPU ONNX FP32: 56,2 ms a 64 tokens, 406,9 ms a 512 tokens, 3.439,7 ms a 2.048 tokens.

## Requisitos de hardware

- VRAM estimada: el modelo completo en FP32 ocupa aproximadamente 1,2 GB en ONNX (1.173,7 MB); en safetensors FP32 son unos 1,23 GB (307,5M parámetros por 4 bytes), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100; en la práctica cualquier GPU con 2 GB o más de VRAM es suficiente para inferencia en FP32.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers con AutoModelForTokenClassification, ONNX Runtime, transformers.js en navegador, y el SDK Python ONNX tamarillo-guardrails con integraciones NeMo y MCP.
- Latencia y throughput: en CPU ONNX FP32, 56,2 ms a 64 tokens, 406,9 ms a 512 tokens y 3.439,7 ms a 2.048 tokens. No se han publicado cifras de throughput en GPU en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Idiomas |
|---|---|---|---|---|---|
| Tamarillo/groundedness-guard-base | 307,5M | 3.584 entrenamiento / 4.096 evaluación | Detección de alucinaciones span y documento | Apache-2.0 | 14 |
| Tamarillo/groundedness-guard-small | 140,6M | No disponible | Detección de groundedness | Apache-2.0 | 14 |
| Tamarillo/groundedness-guard-tiny-en | 32,0M | No disponible | Detección de groundedness en inglés | Apache-2.0 | en |
| KRLabsOrg/lettucedect-v2-mmbert-base | No disponible | No disponible | Detección de alucinaciones compatible a nivel de etiquetas | No disponible | No disponible |

La comparativa con modelos externos a la familia Tamarillo no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo etiquetas y puntuaciones; no debe esperarse tool calling ni razonamiento propio.
- Riesgo de falsos positivos y negativos en la detección de spans: el Char-Span F1 en 14 idiomas es 0,416 frente a 0,605 en inglés, por lo que la localización precisa en lenguas no inglesas es menos fiable.
- La puntuación de groundedness agregada puede verse afectada por contextos muy largos o por respuestas con muchas afirmaciones independientes; el modelo se entrenó hasta 3.584 tokens.
- Sesgos conocidos: no se detallan en la model card; al derivar de mmBERT-base y de datasets como MultiNLI y WANLI, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la calibración de la puntuación puede desviarse en dominios muy alejados de los datos de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento si se redistribuye el modelo.
- El pipeline por defecto token-classification de Hugging Face acepta solo cadenas simples; es necesario usar el helper de pares (contexto, respuesta) que documenta la model card.
- La información disponible no detalla el número de tokens de entrenamiento ni el proceso de alineación, lo que limita la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-base
- Demo interactivo en navegador: https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Suite de guardarraíles de agentes (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo tiny en inglés: https://huggingface.co/Tamarillo/groundedness-guard-tiny-en
- Modelo small multilingüe: https://huggingface.co/Tamarillo/groundedness-guard-small
- Backbone mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo compatible lettucedect-v2-mmbert-base: https://huggingface.co/KRLabsOrg/lettucedect-v2-mmbert-base

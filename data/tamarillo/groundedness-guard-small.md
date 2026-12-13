# Tamarillo/groundedness-guard-small

## Resumen

Tamarillo/groundedness-guard-small es un modelo de clasificación de tokens (token-classification) especializado en la detección de alucinaciones y la verificación de groundedness en respuestas generadas por sistemas RAG y agentes de IA. Lo desarrolla Tamarillo y está construido sobre el backbone jhu-clsp/mmBERT-small, un transformer de tipo encoder con 140.642.306 parámetros totales. Su función es recibir un par (contexto, respuesta) y localizar a nivel de token y de span de caracteres qué fragmentos de la respuesta no están respaldados por el contexto, además de emitir una puntuación calibrada de consistencia a nivel de documento.

El modelo resuelve un problema concreto de producción: verificar de forma automática que las respuestas de un sistema RAG o de un agente se apoyan en las fuentes recuperadas. A diferencia de clasificadores binarios de respuesta completa, devuelve simultáneamente etiquetas por token (0: supported, 1: hallucinated) y una puntuación calibrada calculada como 1 - sigmoid(Top-6 LME) o 1 - max P(hallucinated). La versión v2 es relevante porque mejora de forma sustancial las métricas de la v1, con un salto en RAGTruth_test de 0.746 a 0.902 AUC y mejoras en conjuntos estrictamente out-of-distribution como SummEval, FRANK y WikiBio-GPT3.

El modelo cubre 14 idiomas (en, ar, ca, cs, de, es, eu, fa, fi, fr, hi, it, sv, zh), se distribuye con licencia Apache-2.0 y no requiere trust_remote_code, lo que facilita su integración en pipelines existentes. Está entrenado hasta 3.584 tokens y evaluado hasta 4.096 tokens sobre un backbone de 8K, y cuenta con pesos ONNX verificados para paridad, lo que permite ejecución en navegador mediante transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, backbone jhu-clsp/mmBERT-small) |
| Parametros totales | 140.642.306 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado hasta 3.584 tokens; evaluado hasta 4.096 tokens sobre backbone de 8K |
| Tipos de cuantizacion | ONNX FP32 (537,0 MB); no se detallan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | en, ar, ca, cs, de, es, eu, fa, fi, fr, hi, it, sv, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (transformers.js compatible) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT (mmBERT-small) con 140,6 millones de parámetros, configurado para token-classification con id2label = {0: "supported", 1: "hallucinated"} y sin necesidad de trust_remote_code. La cabeza de clasificación opera sobre cada token de la respuesta y produce logits por token; a partir de ellos se calcula z_hal = logit(hallucinated) - logit(supported) y se agrega mediante una bolsa Top-6 Log-Mean-Exp con beta=2.0 para obtener la puntuación de consistencia a nivel de documento, robusta frente al ruido de tokens individuales. El modelo se entrenó con truncation="only_first" sobre el contexto, con fallback a longest_first.

El entrenamiento combina múltiples conjuntos de datos orientados a detección de alucinaciones y fidelidad: ParticleMedia/RAGTruth, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, alisawuffles/WANLI, nyu-mll/multi_nli, McGill-NLP/FaithDial, lytang/C2D-and-D2C-MiniCheck, Salesforce/summedits y s-nlp/PsiloQA. La versión small se destila a partir de Tamarillo/groundedness-guard-base v2 mediante la técnica CORTEX-LS-SpanKD, lo que explica su cobertura multilingüe y su rendimiento cercano al modelo base con un tercio de los parámetros. La model card no detalla el número exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Detección de alucinaciones a nivel de token y de span exacto de caracteres, con etiquetas supported / hallucinated.
- Puntuación calibrada de groundedness a nivel de documento o de claim mediante 1 - sigmoid(Top-6 LME) o 1 - max P(hallucinated).
- Localización de fragmentos no respaldados por el contexto, con offsets de caracteres y probabilidad máxima por span.
- Verificación de fidelidad en sistemas RAG (respuesta frente a documentos recuperados).
- Evaluación de resúmenes y atribución de afirmaciones en tareas de summarization y factuality.
- Cobertura multilingüe en 14 idiomas, con especial rendimiento en inglés y resultados evaluados en 13 idiomas no ingleses sobre PsiloQA.
- Compatibilidad con transformers.js y ejecución en navegador mediante ONNX.
- Integración con la suite de guardrails de Tamarillo (SDK Python ONNX, NeMo y MCP).
- No es un modelo generativo: no produce texto, solo clasifica y puntúa.
- No se documentan capacidades de tool calling, agentes o visión; su rol en agentes es el de observabilidad y forensia de respuestas.

## Casos de uso

- Verificación de respuestas RAG en producción: el modelo recibe el contexto recuperado y la respuesta generada, y devuelve un score de consistencia junto con los spans exactos no respaldados, lo que permite bloquear o marcar respuestas antes de mostrarlas al usuario.
- Guardarraíl en agentes de IA: integrado en la suite Agent Guardrails, permite auditar cada paso de un agente multi-paso y detectar afirmaciones que no se derivan de las herramientas o documentos consultados.
- Observabilidad y forensia de alucinaciones: al devolver spans de caracteres, facilita el registro y el análisis post-mortem de qué fragmento exacto falló en una conversación o generación.
- Evaluación de sistemas de resumen: sobre SummEval y FRANK, el modelo puntúa la fidelidad de resúmenes respecto al documento fuente, útil en pipelines de evaluación automática.
- Moderación de contenido factual en atención al cliente: con 27,8 ms en CPU ONNX a 64 tokens, puede ejecutarse en línea sobre cada respuesta de un chatbot para descartar afirmaciones no soportadas por la base de conocimiento.
- Procesamiento en el navegador: gracias a los pesos ONNX y transformers.js, permite demos y validaciones del lado del cliente sin enviar datos a un servidor, útil en entornos con requisitos de privacidad.
- Filtrado de datos sintéticos: puede emplearse para verificar la groundedness de respuestas generadas por modelos mayores antes de usarlas en destilación o fine-tuning.
- Análisis multilingüe de fidelidad: con cobertura en 14 idiomas, permite desplegar un mismo verificador en productos con base de usuarios internacional.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado v2 |
|---|---|---|
| RAGTruth_test (ID) | AUC | 0.902 |
| RAGTruth_test (ID) | Hal F1 | 0.758 |
| SummEval (0-shot OOD) | AUC | 0.699 |
| FRANK (0-shot OOD) | AUC | 0.873 |
| WikiBio-GPT3 (0-shot OOD) | AUC | 0.794 |
| Media 3 suites OOD | AUC | 0.789 |
| Media 4 nucleos | AUC | 0.817 |
| PsiloQA (ID) EN | AUC | 0.930 |
| PsiloQA (ID) 13 idiomas no EN | AUC | 0.857 |
| Span F1 caracteres EN | F1 | 0.651 |
| Span F1 14 idiomas | F1 | 0.502 |
| Retencion de profundidad 250 a 3.200 tokens | Delta AUC | -0.006 |
| CPU ONNX FP32 a 64 tokens | Latencia | 27,8 ms |
| CPU ONNX FP32 a 512 tokens | Latencia | 198,6 ms |
| CPU ONNX FP32 a 2.048 tokens | Latencia | 1.865,3 ms |

Mejoras de v1 a v2 en groundedness-guard-small: RAGTruth_test de 0.746 a 0.902 (OOD a ID), SummEval de 0.684 a 0.699, FRANK de 0.814 a 0.873, WikiBio-GPT3 de 0.760 a 0.794, media de 3 OOD de 0.753 a 0.789 y Span F1 de caracteres en inglés de 0.548 a 0.651.

## Requisitos de hardware

- Inferencia en CPU: el modelo ONNX FP32 ocupa 537,0 MB y ofrece 27,8 ms a 64 tokens, 198,6 ms a 512 tokens y 1.865,3 ms a 2.048 tokens.
- VRAM estimada: al tratarse de un modelo de 140,6 M de parámetros, en FP32 requiere aproximadamente 0,6 GB de pesos más activaciones; en FP16 alrededor de 0,3 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con al menos 2 GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con 2 GB o más de VRAM.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js en navegador, y el SDK tamarillo-guardrails con integraciones NeMo y MCP. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificación.
- Latencia y throughput: solo se publican latencias en CPU ONNX FP32; no hay datos de throughput en GPU en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/groundedness-guard-small | 140,6 M | 3.584 entrenamiento / 4.096 evaluado | Apache-2.0 | Token-classification de groundedness, 14 idiomas | Hugging Face, ONNX, transformers.js |
| Tamarillo/groundedness-guard-tiny-en | 32,0 M | No disponible | Apache-2.0 (presumible, misma familia) | Igual, solo inglés | Hugging Face |
| Tamarillo/groundedness-guard-base | 307,5 M | No disponible | Apache-2.0 (presumible, misma familia) | Igual, 14 idiomas, modelo profesor | Hugging Face |
| KRLabsOrg/lettucedect-v2-mmbert-base | No disponible | No disponible | No disponible | Detección de alucinaciones compatible a nivel de etiquetas | Hugging Face |

El modelo declara compatibilidad directa de etiquetas con KRLabsOrg/lettucedect-v2-mmbert-base, lo que permite sustituirlo en una línea. No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa con ellos.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas, solo clasifica y puntúa; no sustituye al generador.
- Riesgo de falsos positivos y negativos en la detección de spans: el Span F1 en 14 idiomas es 0.502, notablemente inferior al 0.651 en inglés, lo que indica menor precisión de localización fuera del inglés.
- El rendimiento en OOD estricto (SummEval 0.699 AUC) es inferior al rendimiento in-distribution (RAGTruth 0.902 AUC); conviene calibrar el umbral por dominio.
- La longitud de contexto efectiva es de 3.584 tokens de entrenamiento y 4.096 de evaluación; contextos más largos requieren truncado y pueden degradar la verificación.
- El truncado se aplica preferentemente al contexto (only_first), de modo que contextos muy largos pueden perder la evidencia relevante.
- No se documentan sesgos específicos ni evaluación de sesgo en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base mmBERT-small debe verificarse por separado si se redistribuye.
- Las latencias publicadas son en CPU ONNX FP32; no hay datos de latencia en GPU ni de throughput para planificar capacidad en producción.
- El pipeline por defecto de Hugging Face para token-classification acepta solo cadenas simples; es necesario usar el helper de par (contexto, respuesta) que documenta la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-small
- Modelo tiny en inglés: https://huggingface.co/Tamarillo/groundedness-guard-tiny-en
- Modelo base de la familia: https://huggingface.co/Tamarillo/groundedness-guard-base
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Suite de guardrails para agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo compatible lettucedect-v2-mmbert-base: https://huggingface.co/KRLabsOrg/lettucedect-v2-mmbert-base

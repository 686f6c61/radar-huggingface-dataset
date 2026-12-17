# Tamarillo/groundedness-guard-tiny-en

## Resumen

Tamarillo/groundedness-guard-tiny-en (v2) es un modelo de clasificación de tokens en inglés, de 32,0 millones de parámetros, desarrollado por Tamarillo y construido sobre el encoder jhu-clsp/ettin-encoder-32m. Su función es detectar alucinaciones y verificar la fidelidad (groundedness) de respuestas generadas por modelos de lenguaje respecto a un contexto de referencia, devolviendo tanto la localización exacta de los fragmentos alucinados a nivel de token y de carácter como una puntuación calibrada de consistencia a nivel de documento o afirmación.

El modelo está diseñado para pipelines de RAG y para guardrails de agentes: recibe un par (contexto, respuesta) y etiqueta cada token de la respuesta como «supported» (0) o «hallucinated» (1), con una puntuación de groundedness derivada de una agregación Top-6 Log-Mean-Exp sobre los logits. Es relevante ahora porque ocupa un nicho de observabilidad y control de calidad en sistemas de IA generativa con un coste computacional muy bajo: 11,1 ms en CPU ONNX FP32 para 64 tokens y 82,0 ms para 512 tokens, con un artefacto ONNX de 122,4 MB.

La versión v2 se destila desde Tamarillo/groundedness-guard-base v2 mediante la técnica CORTEX-LS-SpanKD y mejora de forma sustancial la v1 en métricas fuera de dominio estricto (por ejemplo, SummEval pasa de 0,512 a 0,580 AUC y FRANK de 0,649 a 0,760 AUC). El modelo se distribuye bajo licencia Apache 2.0, sin necesidad de trust_remote_code, y es compatible con transformers.js y con el pipeline de token-classification de Transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base jhu-clsp/ettin-encoder-32m) con cabeza de clasificación de tokens |
| Parámetros totales | 32.031.746 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado hasta 3.584 tokens y evaluado hasta 4.096 tokens sobre un backbone de 8K |
| Tipos de cuantización | ONNX FP32 (122,4 MB); no se detallan otras cuantizaciones en la información disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (repo de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo parte del encoder jhu-clsp/ettin-encoder-32m, un transformer tipo ModernBERT de 32,0 millones de parámetros, sobre el que se añade una cabeza de clasificación de tokens con dos etiquetas: 0 para «supported» y 1 para «hallucinated». La inferencia se realiza sobre la concatenación de contexto y respuesta, con truncado preferente del contexto (truncation="only_first") y un máximo de 3.584 tokens. La salida de logits se transforma en una probabilidad por token mediante sigmoide sobre la diferencia z_hal = logit[1] − logit[0], y la puntuación de consistencia a nivel de documento se obtiene con una agregación Top-6 Log-Mean-Exp (beta = 2,0) que reduce la sensibilidad al ruido de tokens aislados.

El entrenamiento combina múltiples conjuntos de datos de detección de alucinaciones y fidelidad: ParticleMedia/RAGTruth, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, alisawuffles/WANLI, nyu-mll/multi_nli, McGill-NLP/FaithDial, lytang/C2D-and-D2C-MiniCheck, Salesforce/summedits y s-nlp/PsiloQA. La versión v2 se obtiene por destilación desde Tamarillo/groundedness-guard-base v2 con la técnica CORTEX-LS-SpanKD, que transfiere tanto las puntuaciones a nivel de documento como la localización de spans a nivel de token. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Detección de alucinaciones y verificación de groundedness en respuestas generadas respecto a un contexto dado.
- Localización exacta de fragmentos alucinados a nivel de token y de carácter (span detection), con fusión de tokens contiguos en spans de carácter.
- Puntuación calibrada de consistencia a nivel de documento o afirmación mediante Top-6 LME o 1 − max P(hallucinated).
- Salida compatible en una línea con KRLabsOrg/lettucedect-v2-mmbert-base (etiquetas 0 = supported, 1 = hallucinated).
- Integración en pipelines de guardrails y observabilidad de agentes (agent-forensics, observability).
- Ejecución en navegador mediante transformers.js y ONNX.
- Soporte de contexto largo: retención de profundidad de 250 a 3.200 tokens con una caída de −0,022 AUC.
- Capacidad multilingüe: no disponible (modelo solo en inglés).

## Casos de uso

- Verificación de respuestas en pipelines RAG: el modelo recibe el contexto recuperado y la respuesta generada, y devuelve una puntuación de consistencia más los spans alucinados, lo que permite descartar o marcar respuestas antes de mostrarlas al usuario. Es adecuado por su bajo coste (82 ms en CPU para 512 tokens) y su capacidad de localizar el fragmento problemático.
- Guardrails en agentes autónomos: se puede insertar como filtro intermedio entre la generación del agente y la ejecución de acciones, bloqueando afirmaciones no sustentadas por el contexto disponible y registrando los spans para auditoría forense.
- Observabilidad y monitorización de calidad en producción: al ser un modelo de 32 M de parámetros con ONNX de 122,4 MB, puede desplegarse en el mismo nodo que el servicio de generación para medir de forma continua la tasa de alucinación por consulta y por modelo.
- Evaluación de resúmenes y respuestas de asistentes conversacionales: con métricas fuera de dominio como SummEval (0,580 AUC) y FRANK (0,760 AUC), sirve para evaluar la fidelidad de resúmenes generados respecto al documento fuente en inglés.
- Detección de afirmaciones no soportadas en respuestas de atención al cliente: el modelo marca los spans concretos que no aparecen respaldados por la base de conocimiento, lo que facilita la revisión humana o el escalado automático.
- Filtrado previo en pipelines de generación aumentada con contexto largo: gracias a la retención de profundidad (−0,022 AUC entre 250 y 3.200 tokens) y a la ventana evaluada de hasta 4.096 tokens, puede aplicarse a contextos extensos sin degradación apreciable.
- Integración en flujos de CI/CD para evaluación de modelos: el SDK de Python ONNX y las integraciones con NeMo y MCP permiten incorporar la verificación de groundedness como test automático en la evaluación de nuevas versiones de modelos generativos.

## Benchmarks y rendimiento

| Benchmark | v2 | v1 | Notas |
|---|---|---|---|
| RAGTruth_test (ID) | 0,871 AUC / 0,743 Hal F1 | 0,716 | v1 OOD, v2 ID |
| SummEval (0-shot OOD) | 0,580 AUC | 0,512 | Estrictamente 0-shot |
| FRANK (0-shot OOD) | 0,760 AUC | 0,649 | Estrictamente 0-shot |
| WikiBio-GPT3 (0-shot OOD) | 0,765 AUC | 0,753 | Estrictamente 0-shot |
| Media 3-OOD | 0,702 AUC | 0,638 | SummEval, FRANK, WikiBio-GPT3 |
| Media 4-Core | 0,744 | No disponible | — |
| PsiloQA EN (ID) | 0,955 | No disponible | — |
| EN Char-Span F1 | 0,642 | 0,559 | — |
| Retención de profundidad 250→3.200 tokens | −0,022 AUC | No disponible | — |
| Latencia CPU ONNX FP32 | 11,1 ms @ 64 tok; 82,0 ms @ 512 tok; 798,2 ms @ 2.048 tok | No disponible | Artefacto de 122,4 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 32,0 millones de parámetros; en FP32 ocupa aproximadamente 128 MB de pesos y en FP16 unos 64 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) es más que suficiente; el modelo está pensado para ejecutarse incluso en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también en CPU, con 11,1 ms a 64 tokens y 82,0 ms a 512 tokens en ONNX FP32.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime, transformers.js para navegador, y el SDK Python ONNX tamarillo-guardrails con integraciones NeMo y MCP.
- Latencia y throughput estimados: latencia CPU ONNX FP32 de 11,1 ms (64 tokens), 82,0 ms (512 tokens) y 798,2 ms (2.048 tokens); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/groundedness-guard-tiny-en v2 | 32,0 M | Hasta 4.096 tokens evaluados | 0,702 AUC media 3-OOD; 0,871 AUC RAGTruth_test; 11,1 ms CPU @ 64 tok | Apache 2.0 | Hugging Face, ONNX, transformers.js |
| Tamarillo/groundedness-guard-small v2 | 140,6 M | No disponible | No disponible | No disponible | Hugging Face (14 idiomas) |
| Tamarillo/groundedness-guard-base v2 | 307,5 M | No disponible | No disponible | No disponible | Hugging Face (14 idiomas) |
| vectara/hallucination_evaluation_model | 3,4× mayor que tiny (aprox. 109 M) | No disponible | No disponible | No disponible | Hugging Face |
| KRLabsOrg/lettucedect-v2-mmbert-base | No disponible | No disponible | No disponible | No disponible | Hugging Face (compatible en salida) |

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni evaluado para otros idiomas.
- El pipeline por defecto de token-classification de Hugging Face acepta solo cadenas individuales; es necesario usar el helper de pares (contexto, respuesta) para obtener la puntuación y los spans correctos.
- La puntuación de consistencia depende de una agregación Top-6 LME con beta = 2,0; cambios en el umbral o en la agregación alteran la calibración y deben validarse en el dominio de uso.
- Riesgo de alucinación del propio detector: los resultados fuera de dominio estrictamente 0-shot son moderados (0,580 AUC en SummEval), por lo que en dominios muy distintos a los datos de entrenamiento la precisión puede degradarse.
- No se detallan sesgos conocidos en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los conjuntos de datos de entrenamiento (RAGTruth, WANLI, multi_nli, FaithDial, MiniCheck, SummEval, PsiloQA) si se redistribuye el modelo.
- El truncado se aplica preferentemente al contexto (truncation="only_first"), lo que puede eliminar información relevante en contextos muy largos y provocar falsos positivos de alucinación.
- No se proporcionan datos de throughput ni de rendimiento en GPU en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Suite de guardrails (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo de referencia compatible en salida: https://huggingface.co/KRLabsOrg/lettucedect-v2-mmbert-base
- Modelo comparable: https://huggingface.co/vectara/hallucination_evaluation_model

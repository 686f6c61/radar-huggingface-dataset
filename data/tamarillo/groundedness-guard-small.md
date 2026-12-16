# Tamarillo/groundedness-guard-small

## Resumen

Tamarillo/groundedness-guard-small (v3) es un modelo de clasificacion de tokens basado en `jhu-clsp/mmBERT-small` (140,6 millones de parametros) desarrollado por Tamarillo para detectar alucinaciones y verificar la fundamentacion (groundedness) de respuestas generadas por sistemas RAG y agentes de IA. Su funcion es doble: localiza los fragmentos exactos (spans) de una respuesta que no estan respaldados por el contexto proporcionado, y devuelve una puntuacion calibrada de consistencia a nivel de documento o afirmacion.

Con una ventana de contexto entrenada hasta 3.584 tokens y evaluada hasta 4.096 tokens sobre un backbone de 8K, el modelo cubre 15 idiomas (incluido el espanol) y se distribuye con pesos en safetensors y ONNX verificado en paridad, sin requerir `trust_remote_code`. Es relevante porque ofrece una alternativa ligera y de licencia Apache-2.0 para guardrails de verificacion en pipelines de produccion, con compatibilidad directa con el formato de salida de `KRLabsOrg/lettucedect-v2-mmbert-base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modernbert, base `jhu-clsp/mmBERT-small`) |
| Parametros totales | 140.642.306 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrenado hasta 3.584 tokens; evaluado hasta 4.096 tokens (backbone de 8K) |
| Tipos de cuantizacion | ONNX (paridad verificada); cuantizacion adicional no disponible |
| Idiomas soportados | en, ar, ca, cs, de, es, eu, fa, fi, fr, hi, it, ja, sv, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo modernbert (familia mmBERT) con 140,6 millones de parametros, afinado como clasificador de tokens para etiquetar cada token de una respuesta como soportado (`0`) o alucinado (`1`). A partir de las probabilidades por token se derivan tanto los spans exactos de alucinacion como una puntuacion calibrada de groundedness mediante `1 - sigmoid(Top-6 LME)` o `1 - max P(hallucinated)`.

El entrenamiento combina conjuntos de datos de deteccion de alucinaciones, consistencia factual y NLI, entre ellos `Tamarillo/rag-hallucination-spans-2026`, `ParticleMedia/RAGTruth`, `s-nlp/PsiloQA`, `lytang/C2D-and-D2C-MiniCheck`, `Salesforce/summedits`, `alisawuffles/WANLI`, `MoritzLaurer/synthetic_zeroshot_mixtral_v0.1` y `nyu-mll/multi_nli`. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si se empleo RLHF o DPO. La version v3 anade el idioma japones y mejora la localizacion de spans en 14 idiomas y el rendimiento out-of-distribution en 8 idiomas frente a v2.

## Capacidades

- Clasificacion de tokens para deteccion de alucinaciones y verificacion de groundedness en respuestas RAG y de agentes.
- Localizacion exacta de spans de caracteres alucinados (token/span-level hallucination localization).
- Puntuacion calibrada de consistencia a nivel de documento o afirmacion (`1 - sigmoid(Top-6 LME)` o `1 - max P(hallucinated)`).
- Soporte multilingue en 15 idiomas: ingles, arabe, catalan, checo, aleman, espanol, euskera, persa, finlandes, frances, hindi, italiano, japones, sueco y chino.
- Compatibilidad drop-in con el formato de salida de `KRLabsOrg/lettucedect-v2-mmbert-base`.
- Ejecucion sin `trust_remote_code` y despliegue en navegador via ONNX y transformers.js.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni tool calling; su funcion es exclusivamente de verificacion y guardrail.

## Casos de uso

- Guardrail en pipelines RAG: antes de devolver una respuesta al usuario, el modelo compara la respuesta con los fragmentos recuperados y marca los spans no respaldados, permitiendo filtrar o reescribir la salida.
- Observabilidad y forensics de agentes: registrar puntuaciones de groundedness por paso de un agente multi-paso para auditar donde se introducen afirmaciones no fundamentadas.
- Verificacion de resumenes automaticos: puntuar la fidelidad de resumenes generados frente al documento fuente usando la puntuacion calibrada a nivel de documento.
- Control de calidad en atencion al cliente automatizada: detectar respuestas que contradicen la base de conocimiento antes de enviarlas, con umbral configurable (`threshold=0.5` por defecto).
- Filtrado de datos sinteticos: descartar o anotar generaciones de LLM no fundamentadas en conjuntos de entrenamiento o evaluacion multilingues.
- Despliegue en navegador o edge: usar la version ONNX con transformers.js para resaltar spans alucinados en una interfaz web sin backend GPU.
- Evaluacion comparativa de LLMs: medir la tasa de alucinacion de distintos generadores sobre el mismo contexto usando el modelo como juez ligero.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Tarea / conjunto | Metrica | Valor |
|---|---|---|
| SummEval + FRANK + WikiBio-GPT3 (3-Suite Strictly OOD Mean) | ROC-AUC | 0.7901 |
| SummEval (OOD) | ROC-AUC | 0.7117 |
| FRANK (OOD) | ROC-AUC | 0.8668 |
| WikiBio-GPT3 (OOD) | ROC-AUC | 0.7919 |
| RAGTruth_test (ID) | ROC-AUC | 0.9041 |
| RAGTruth_test (ID) | Hallucination F1 (@0.50) | 0.7639 |
| PsiloQA Test 14 idiomas (ID) | EN Char-Span F1 (@0.50) | 0.6734 |
| PsiloQA Test 14 idiomas (ID) | 13-Lang Non-EN Char-Span F1 (@0.50) | 0.5101 |
| PsiloQA Test 14 idiomas (ID) | 14-Lang Overall Char-Span F1 (@0.50) | 0.5535 |
| rag-hallucination-spans-2026 (Phi-4-mini OOD Test, 8 idiomas) | ROC-AUC | 0.9207 |
| rag-hallucination-spans-2026 (Phi-4-mini OOD Test, 8 idiomas) | Hallucination F1 (@0.50) | 0.8485 |

Mejoras v2 a v3 declaradas: PsiloQA Overall Char-Span F1 de 0.5018 a 0.5535; 13-Lang Non-EN de 0.4433 a 0.5101; EN de 0.6509 a 0.6734 (IoU 0.5076); Phi-4-mini OOD ROC-AUC de 0.9028 a 0.9207 y Hal-F1 de 0.8102 a 0.8485 (EN 0.9154, 7 Non-EN 0.9346); SummEval OOD de 0.6993 a 0.7117; 3-Suite OOD Mean de 0.7888 a 0.7901; RAGTruth_test de 0.9022 a 0.9041. Retencion en needle a 4 profundidades: -0.006 AUC (0.9464 a 3.2K tokens).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 para 140,6 M de parametros; inferior en fp16/bf16 o cuantizacion ONNX.
- GPU recomendadas: no requiere GPU de datacenter; cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) es suficiente. A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime, transformers.js para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Tamarillo/groundedness-guard-small (v3) | 140,6 M | 3.584 (entrenado) / 4.096 (evaluado) | Deteccion de alucinaciones y groundedness, 15 idiomas | Apache-2.0 |
| Tamarillo/groundedness-guard-tiny-en (v2) | 32,0 M | no disponible | Deteccion de alucinaciones, solo ingles | no disponible |
| Tamarillo/groundedness-guard-base (v3) | 307,5 M | no disponible | Deteccion de alucinaciones, 15 idiomas | no disponible |
| KRLabsOrg/lettucedect-v2-mmbert-base | no disponible | no disponible | Deteccion de alucinaciones (formato de salida compatible) | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparables no estan completos en la informacion disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- El rendimiento en idiomas distintos del ingles es notablemente inferior: Char-Span F1 de 0.5101 en 13 idiomas no ingleses frente a 0.6734 en ingles.
- Es un modelo discriminativo de clasificacion de tokens; no genera texto ni razona, por lo que no puede sustituir a un LLM en tareas generativas.
- Riesgo de falsos positivos y negativos en la deteccion de spans; el umbral (@0.50) es configurable pero no se documentan curvas de calibracion detalladas.
- La longitud de contexto de entrenamiento es 3.584 tokens; el rendimiento mas alla de ese limite no esta garantizado aunque se haya evaluado hasta 4.096.
- Sesgos conocidos no documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento citados.
- El tamano del repositorio (5,1 GB) es elevado para un modelo de 140,6 M de parametros, probablemente por los artefactos ONNX incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-small
- Modelo tiny-en: https://huggingface.co/Tamarillo/groundedness-guard-tiny-en
- Modelo base: https://huggingface.co/Tamarillo/groundedness-guard-base
- Demo Space: https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- Dataset companero: https://huggingface.co/datasets/Tamarillo/rag-hallucination-spans-2026
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo compatible: https://huggingface.co/KRLabsOrg/lettucedect-v2-mmbert-base

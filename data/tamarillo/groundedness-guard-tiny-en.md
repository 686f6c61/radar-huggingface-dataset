# Tamarillo/groundedness-guard-tiny-en

## Resumen

Tamarillo/groundedness-guard-tiny-en es un clasificador de tokens (token-classification) en ingles disenado para detectar alucinaciones en respuestas generadas por sistemas RAG y agentes de IA, y para resaltar los fragmentos exactos no respaldados por el contexto. Lo desarrolla Tamarillo y se construye sobre el encoder jhu-clsp/ettin-encoder-32m, con 32.031.746 parametros y licencia Apache-2.0.

Su relevancia actual radica en que ofrece una capa de guardrails muy ligera (61,3 MB en ONNX FP16, 11,1 ms de latencia en CPU para 64 tokens) que puede ejecutarse 100% en local, incluso en el navegador mediante WASM con transformers.js, sin necesidad de trust_remote_code ni de GPU. Reporta un AUC de 0,871 en RAGTruth_test (in-domain) y 0,919 en un test needle de 3,2K tokens, lo que lo hace util para observabilidad y forense de agentes en produccion.

El modelo esta especializado exclusivamente en ingles y en la tarea de groundedness/faithfulness: no genera texto, sino que etiqueta cada token de la respuesta como soportado o alucinado y agrega una puntuacion de consistencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.031.746 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.584 tokens (max_length usado en los ejemplos de inferencia) |
| Tipos de cuantizacion | FP32 y FP16 (ONNX); safetensors en el repo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx y model_fp16.onnx) |
| Pipeline | token-classification (2 clases: 0 = supported, 1 = hallucinated) |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, inicializado desde jhu-clsp/ettin-encoder-32m (32M parametros), y ajustado como clasificador de tokens binario con dos etiquetas: 0 para token soportado y 1 para token alucinado. La inferencia se realiza emparejando contexto y respuesta como pares de secuencias, con truncation="only_first" y max_length=3584, y se calcula una puntuacion de consistencia agregando los logits de los tokens de la respuesta mediante una log-sum-exp sobre los k tokens mas sospechosos.

El entrenamiento utiliza una mezcla de datasets de deteccion de alucinaciones y fidelidad: ParticleMedia/RAGTruth, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, alisawuffles/WANLI, nyu-mll/multi_nli, McGill-NLP/FaithDial, lytang/C2D-and-D2C-MiniCheck, Salesforce/summedits y s-nlp/PsiloQA. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (en un clasificador de tokens no son habituales). Tampoco se especifican innovaciones tecnicas adicionales mas alla del propio diseno de span-detection y la exportacion a ONNX/WASM.

## Capacidades

- Deteccion de alucinaciones en respuestas de RAG y agentes de IA en ingles.
- Extraccion de spans exactos (caracteres) no respaldados por el contexto, con probabilidad maxima por span.
- Puntuacion de consistencia (consistent_score) agregada por respuesta.
- Clasificacion token a token con dos etiquetas (supported / hallucinated).
- Ejecucion en CPU (11,1 ms para 64 tokens en FP32) y en navegador via WASM con transformers.js.
- Compatibilidad con ONNX Runtime sin PyTorch y con transformers>=4.48.0.
- Integracion con el SDK tamarillo-guardrails (backend ONNX).
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales: es exclusivamente un verificador de groundedness.

## Casos de uso

- Guardrails en pipelines RAG: verificar cada respuesta generada contra los documentos recuperados antes de mostrarla al usuario, marcando o bloqueando los spans alucinados gracias a la deteccion a nivel de token.
- Observabilidad de agentes: registrar en produccion la tasa de alucinacion por consulta y por modelo generador, usando el consistent_score como metrica continua.
- Forense de respuestas: localizar exactamente que fragmento de una respuesta no esta respaldado por el contexto para auditar incidentes o reclamaciones.
- Validacion de resumenes y respuestas en atencion al cliente automatizada: comprobar que las respuestas multi-turno no inventan datos (precios, politicas, cifras) frente al contexto recuperado.
- Ejecucion en el navegador: desplegar la verificacion en una aplicacion web con transformers.js y el modelo ONNX FP16 (61,3 MB), sin enviar datos a servidores externos.
- Filtrado en pipelines de generacion de codigo o documentacion: detectar afirmaciones no soportadas por la documentacion de referencia antes de publicar.
- Evaluacion offline de modelos generadores: usar el clasificador como juez automatico de faithfulness en benchmarks internos de RAG.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| RAGTruth_test AUC (in-domain) | 0,871 |
| Needle 3,2K tokens AUC | 0,919 |
| Media AUC en 3 tests OOD | 0,702 |
| Latencia CPU (64 tokens, FP32) | 11,1 ms |
| Tamano ONNX FP16 | 61,3 MB |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo ONNX FP16 ocupa 61,3 MB y el repo completo 0,7 GB.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU y WASM. Cualquier GPU puede acelerar la inferencia con ONNX Runtime o PyTorch, pero no es necesaria.
- Cabe en cualquier GPU consumer (y en CPU de portatil); incluso en navegador via WASM.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), transformers>=4.48.0 con PyTorch, transformers.js en navegador, SDK tamarillo-guardrails con backend ONNX.
- Latencia y throughput: 11,1 ms en CPU para 64 tokens en FP32; no se dispone de datos de throughput para secuencias mas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUC RAGTruth | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| groundedness-guard-tiny-en (este) | 32,0M | 3.584 tok | 0,871 | Apache-2.0 | Hugging Face, ONNX, WASM |
| KRLabsOrg/lettucedect-v2-mmbert-base | no disponible | no disponible | no disponible | no disponible | Hugging Face (compatible con el mismo esquema 0/1) |
| Otros verificadores de groundedness | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona compatibilidad drop-in con KRLabsOrg/lettucedect-v2-mmbert-base (mismo esquema de etiquetas 0: supported, 1: hallucinated), pero no se proporcionan datos comparativos de parametros, contexto ni rendimiento de ese modelo en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en otros idiomas.
- Es un clasificador de tokens, no un generador: no puede producir respuestas ni razonar por si mismo.
- El rendimiento fuera de dominio (media AUC 0,702 en 3 tests OOD) es notablemente inferior al in-domain (0,871), por lo que puede degradarse en dominios muy distintos a los datos de entrenamiento.
- Riesgo de falsos positivos y falsos negativos en spans ambiguos o en contextos muy largos truncados a 3.584 tokens (truncation="only_first" descarta el final del contexto).
- La licencia Apache-2.0 permite uso comercial, pero no se detallan restricciones adicionales del autor.
- No se especifican sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- Para produccion, conviene calibrar el umbral de consistent_score y validar con datos propios del dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/groundedness-guard-tiny-en
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/groundedness-guard-demo
- SDK PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo compatible mencionado: https://huggingface.co/KRLabsOrg/lettucedect-v2-mmbert-base

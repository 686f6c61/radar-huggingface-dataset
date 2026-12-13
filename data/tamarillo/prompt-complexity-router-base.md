# Tamarillo/prompt-complexity-router-base

## Resumen

Tamarillo/prompt-complexity-router-base es un clasificador de complejidad de prompts disenado para enrutamiento de costes en pipelines de LLM. Lo desarrolla el proyecto Tamarillo y se presenta como sustitucion directa de `routellm/bert_gpt4_augmented` (el `BERTRouter` de lm-sys/RouteLLM) y como alternativa a `nvidia/prompt-task-and-complexity-classifier`. Su funcion es decidir, antes de invocar un modelo grande, si un prompt requiere un modelo frontier o basta con uno rapido y barato.

El modelo parte del backbone `jhu-clsp/mmBERT-base`, un encoder ModernBERT multilingue, y se ha afinado como clasificador de tres clases: modelo fuerte necesario, empate/moderado y modelo debil suficiente. Con 307,5 millones de parametros, admite prompts de hasta 2.048 tokens (RoPE nativo hasta 8.192) y cubre mas de 15 idiomas, incluido el castellano.

Su relevancia actual esta en la optimizacion de costes de agentes: con un clasificador de 308 MB es posible desviar una parte importante del trafico a modelos economicos sin degradar la calidad percibida. El autor reporta un ROC-AUC medio de 0,927 en dos suites OOD publicas, con exportaciones ONNX de paridad completa y licencia Apache-2.0, lo que facilita su despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT/mmBERT), clasificacion de secuencias con 3 clases |
| Parametros totales | 307.532.547 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens entrenados; RoPE nativo hasta 8.192 |
| Tipos de cuantizacion | FP32, FP16 y Gather-INT8 (exportaciones ONNX) |
| Idiomas soportados | en, zh, es, fr, de, ru, pl, ja, ko, pt, it, ar, tr, nl, th, hi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT (variante multilingue mmBERT de JHU CLSP) con cabeza de clasificacion de tres etiquetas. La salida softmax se interpreta de forma compatible con RouteLLM: la probabilidad de la clase 0 corresponde a "modelo fuerte necesario" y equivale a `1 - (p[1] + p[2])`, mientras que una puntuacion continua de complejidad se obtiene como `p[0] + 0.5 * p[1]`. El tokenizer fija `model_max_length` en 2.048, de modo que el `BERTRouter` de RouteLLM hereda directamente una ventana de contexto cuatro veces mayor.

El entrenamiento combina el corpus propio `Tamarillo/prompt-routing-complexity-2026` (3.639 prompts de entrenamiento generados con Qwen3-8B y 600 prompts OOD disjuntos generados con Phi-4-mini-instruct, repartidos en 8 idiomas y 5 estratos ortogonales de longitud) con datos auxiliares de preferencia y tarea: arena-human-preference-140k y 55k, gpt4_judge_battles, competition_math, mbpp y billsum. La model card no detalla el numero total de tokens vistos ni si se aplico RLHF o DPO; el enfoque es supervision de clasificacion sobre etiquetas de enrutamiento derivadas de esos conjuntos.

## Capacidades

- Clasificacion de complejidad de prompts en tres clases (fuerte, empate, debil) y puntuacion continua en [0, 1].
- Enrutamiento coste-calidad compatible con `lm-sys/RouteLLM` (`BERTRouter`) sin `trust_remote_code`.
- Evaluacion de robustez frente a longitud: suite OOD de longitud invertida (n=1.200) con AUC 0,874 y TPR@5%FPR de 0,768.
- Capacidad multilingue: suite OOD multilingue (n=400) con AUC 0,980 y TPR@5%FPR de 0,905; 16 idiomas declarados.
- Manejo de prompts largos y conversaciones multi-turno hasta 2.048 tokens.
- Exportacion ONNX con paridad 3/3 (FP32, FP16 y Gather-INT8) para inferencia en CPU.
- Integracion como `AutoModelForSequenceClassification` estandar de transformers (>=4.48, <5).
- SDK y demos asociados: `tamarillo-guardrails` (Python ONNX) con integraciones NeMo y MCP, y demo WASM en navegador.

## Casos de uso

- Enrutamiento de costes en produccion: colocar el clasificador delante de un gateway de LLM para decidir si cada peticion va a un modelo frontier o a uno economico; con 26,4 ms por batch de 64 tokens en A100 el coste anadido es despreciable frente al ahorro.
- Atencion al cliente automatizada: clasificar consultas multi-turno de hasta 2.048 tokens y reservar el modelo grande solo para casos ambiguos o de reclamacion compleja, manteniendo la calidad en las conversaciones largas.
- Agentes autonomos con observabilidad: integrar el router en el bucle de un agente para etiquetar cada paso como simple o complejo y ajustar dinamicamente el modelo invocado, reduciendo el gasto en pasos rutinarios.
- Generacion de codigo en pipelines de CI/CD: detectar prompts de implementacion o depuracion complejos (el modelo se entreno con datos de mbpp) y dirigirlos a un modelo fuerte, mientras que las consultas triviales usan uno rapido.
- Procesamiento documental multilingue: con soporte de 16 idiomas y datos de billsum, enrutar resumenes y extracciones en castellano, frances o aleman sin necesidad de un clasificador por idioma.
- Despliegue en el borde o en navegador: las exportaciones ONNX INT8 (611,4 MB) y FP16 (587 MB) permiten ejecutar el router en CPU o via WebAssembly, util para demos, prototipos y entornos sin GPU.
- Control de gasto en plataformas internas: actuar como guardrail que registra la distribucion de complejidad del trafico y alimenta dashboards de coste por equipo o por caso de uso.

## Benchmarks y rendimiento

Datos publicados en la model card (ROC-AUC y TPR@5%FPR sobre suites OOD propias del autor):

| Suite OOD | Metrica | prompt-complexity-router-base | prompt-complexity-router-small | prompt-complexity-router-tiny-en |
|---|---|---|---|---|
| Longitud invertida (n=1.200) | ROC-AUC | 0,874 | 0,855 | 0,873 |
| Longitud invertida (n=1.200) | TPR@5%FPR | 0,768 | 0,728 | 0,742 |
| Multilingue (n=400) | ROC-AUC | 0,980 | 0,973 | 0,667 |
| Multilingue (n=400) | TPR@5%FPR | 0,905 | 0,875 | 0,080 |
| Media de las dos suites | ROC-AUC | 0,927 | 0,914 | 0,770 |

Comparacion con alternativas citadas por el autor: +15,6 puntos porcentuales de AUC medio sobre `routellm` y +19,7 puntos sobre `nvidia`. Latencia medida: 26,4 ms en A100 con 64 tokens; 53,04 ms en CPU con FP32. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), ya que el modelo es un clasificador y no un generador.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB en FP32 y 0,6 GB en FP16 para los pesos; el consumo real depende del tamano de batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor reporta 26,4 ms por batch de 64 tokens en A100. Una RTX 4090 o RTX 3060 es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para cargas moderadas (53 ms por batch en FP32).
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (FP32, FP16, Gather-INT8), Text Embeddings Inference (tag `text-embeddings-inference`), integracion con RouteLLM `BERTRouter`, SDK `tamarillo-guardrails` y demo WASM en navegador.
- Latencia y throughput: 26,4 ms por batch de 64 tokens en A100; 53,04 ms en CPU con FP32; 8,73 ms en CPU INT8 para la variante tiny-en (referencia de la familia). El throughput escala con el batch y la longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUC medio OOD (2 suites) | Idiomas | Licencia |
|---|---|---|---|---|---|
| Tamarillo/prompt-complexity-router-base | 307,5M | 2.048 | 0,927 | 16 | Apache-2.0 |
| Tamarillo/prompt-complexity-router-small | 140,6M | 2.048 | 0,914 | Multilingue | Apache-2.0 |
| Tamarillo/prompt-complexity-router-tiny-en | 32,0M | 2.048 | 0,770 | Ingles | Apache-2.0 |
| routellm/bert_gpt4_augmented | No disponible | No disponible | 0,771 (segun autor) | No disponible | No disponible |
| nvidia/prompt-task-and-complexity-classifier | No disponible | No disponible | 0,730 (segun autor) | No disponible | No disponible |

Las cifras de routellm y nvidia proceden de la comparacion publicada por el autor del modelo y no se han verificado de forma independiente.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no produce texto ni responde a los prompts, solo estima su complejidad.
- Los benchmarks son suites OOD propias del autor; no hay evaluacion independiente publicada, por lo que la generalizacion a dominios muy distintos (legal, medico, codigo especializado) debe validarse con datos propios.
- El umbral de decision (`0,29` para frontier en el ejemplo de la model card) es un valor de referencia y debe calibrarse segun la mezcla de trafico y el coste relativo de los modelos del usuario.
- Riesgo de clasificacion erronea: un prompt complejo mal clasificado como simple puede degradar la calidad de la respuesta; conviene monitorizar la tasa de escalado.
- Dependencia de version: requiere `transformers>=4.48,<5`; `routellm` puede fijar una version anterior incompatible con ModernBERT, por lo que hay que instalar routellm primero y actualizar transformers despues.
- En PyTorch 2.4.x con CUDA y batches de mas de 512 tokens con padding, el autor recomienda `attn_implementation="eager"`.
- Sesgos: al entrenarse sobre datos de preferencia de LMArena y prompts generados por modelos, puede heredar sesgos de esos corpus y de los idiomas mejor representados (ingles y chino).
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero no hay garantia del autor sobre el rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/prompt-complexity-router-base
- Dataset de entrenamiento: https://huggingface.co/datasets/Tamarillo/prompt-routing-complexity-2026
- Demo interactivo en navegador: https://huggingface.co/spaces/Tamarillo/prompt-complexity-router-demo
- Suite de guardrails (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Repositorio RouteLLM: https://github.com/lm-sys/RouteLLM
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Variante small: https://huggingface.co/Tamarillo/prompt-complexity-router-small
- Variante tiny-en: https://huggingface.co/Tamarillo/prompt-complexity-router-tiny-en
- Modelo RouteLLM de referencia: https://huggingface.co/routellm/bert_gpt4_augmented
- Clasificador de NVIDIA: https://huggingface.co/nvidia/prompt-task-and-complexity-classifier

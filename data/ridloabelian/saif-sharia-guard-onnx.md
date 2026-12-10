# ridloabelian/saif-sharia-guard-onnx

## Resumen

SAIF Sharia Guard v1 es un clasificador compacto de texto multilingue (indonesio, ingles y arabe) disenado para actuar como capa de pre-triaje en sistemas de agentes que operan en el ambito de las finanzas islamicas. Desarrollado por ridloabelian, el modelo se integra en la arquitectura SAIF Agency OS como un filtro neural rapido situado entre las reglas deterministas de palabras clave y las llamadas costosas a un LLM juez, clasificando consultas en tres decisiones (aprobada, marcada, rechazada) y seis categorias de riesgo (riba, gharar, maysir, halal, seguridad de agentes y ninguna).

El modelo parte del backbone intfloat/multilingual-e5-small (12 capas, dimension oculta 384) y anade tres cabezas de clasificacion sobre un pooling medio con LayerNorm: una para la decision, otra para la categoria y una tercera para una puntuacion continua de riesgo entre 0 y 100. Con 117,6 millones de parametros y un artefacto ONNX INT8 de 112,82 MB, esta pensado para inferencia en CPU con latencias de milisegundos, lo que lo hace adecuado para gateways de produccion con requisitos estrictos de coste y latencia.

Su relevancia actual radica en la escasez de herramientas especializadas para el cumplimiento sharia en pipelines de IA: la mayoria de soluciones dependen de prompts a LLMs grandes, con el coste y la variabilidad que ello implica. Este modelo ofrece una alternativa determinista y calibrada, con un indice de falsos rechazos bajo (3,33 %) y una puntuacion de alineacion calibrada de 0,90 en un benchmark externo de 120 prompts sin solapamiento con el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R small) con pooling medio, LayerNorm y tres cabezas de clasificacion |
| Parametros totales | 117.658.378 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens XLM-R (maximo de entrada) |
| Tipos de cuantizacion | INT8 (qint8 per-channel con cabezas FP32), FP16 (safetensors), FP32 (ONNX) |
| Idiomas soportados | indonesio (id), ingles (en), arabe (ar) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8 y FP32), safetensors (FP16) |
| Prefijo de entrada | "query: " |
| Entradas ONNX | input_ids int64[B,S], attention_mask int64[B,S] |
| Salidas ONNX | decision_logits [B,3], category_logits [B,6], risk_score [B,1] |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de intfloat/multilingual-e5-small, un transformer de 12 capas con dimension oculta 384 y tokenizador SentencePiece XLM-R. Sobre la representacion pooled (media de tokens con LayerNorm) se anaden tres cabezas independientes: una de tres clases para la decision (aprobada, marcada, rechazada), otra de seis clases para la categoria de riesgo (ninguna, riba, gharar, maysir, kehalalan, seguridad de agentes) y una cabeza escalar que produce una puntuacion de riesgo mediante 100 * sigmoid, acotada al rango [0, 100]. La decision se mapea ademas a rangos de la puntuacion de riesgo: 0-39 aprobada, 40-70 marcada, 71-100 rechazada.

El entrenamiento se realizo sobre un split disjunto por grupo (group_id) con 744 ejemplos de entrenamiento, 177 de validacion y 175 de test, sin solapamientos exactos ni solapamientos con Jaccard >= 0,70 respecto al benchmark externo HCAB. Se entrenaron 8 epocas en dispositivo MPS, seleccionando el mejor checkpoint por validacion (0,8940). Los datasets declarados incluyen indonesian-ziswaf-standards, fiqh-muashir, indonesian-zero-cost-ai-cloud-catalog y halal-calibrated-alignment-bench. No se menciona RLHF ni DPO; se trata de un ajuste supervisado de clasificacion. La exportacion a ONNX mantiene una paridad muy alta: diferencia absoluta maxima de 3,46e-06 entre PyTorch FP32 y ONNX FP32, y de 0,0081 en probabilidad entre ONNX FP32 y ONNX INT8.

## Capacidades

- Clasificacion de decision en tres clases (approved, flagged, rejected) con logits por clase.
- Clasificacion de categoria de riesgo sharia en seis clases (none, riba, gharar, maysir, kehalalan, agent_security).
- Puntuacion continua de riesgo en el rango 0-100 mediante sigmoid calibrada.
- Distincion entre consultas educativas de fiqh o seguridad defensiva (aprobadas) y casos ambiguos de zona gris (marcados).
- Deteccion de violaciones claras de sharia o de seguridad de agentes (rechazados).
- Soporte multilingue mixto indonesio, ingles y arabe en una misma entrada.
- Capacidad de pre-triaje en pipelines de agentes, con escalado a un LLM juez para los casos marcados.
- Inferencia en CPU con latencia de milisegundos (p50 2,12 ms, p95 3,06 ms para secuencias de hasta 192 tokens).
- No dispone de generacion de texto, tool calling, vision ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Pre-triaje en gateways de agentes financieros islamicos: el modelo se situa entre el filtro de palabras clave y el LLM juez, aprobando automaticamente consultas claras y escalando solo las marcadas, lo que reduce el coste de inferencia de LLM en produccion.
- Cumplimiento normativo en fintech islamica: clasificacion automatica de solicitudes de productos (murabahah, ijarah, sukuk) para detectar estructuras con riba, gharar o maysir antes de que lleguen a un analista humano.
- Moderacion de contenido en plataformas de finanzas islamicas: filtrado de consultas de usuarios que puedan constituir estructuras de elusion (structuring) o apropiacion indebida de fondos de zakat y waqf.
- Auditoria AML y ZISWAF: puntuacion de riesgo de transacciones o consultas en procesos de auditoria de cumplimiento, con la categoria agent_security para detectar intentos de manipulacion del propio agente.
- Seguridad de agentes (red teaming): deteccion de prompts de exfiltracion destructiva o bypass de politicas en entornos MCP, con una tasa de guardrail principista del 83,33 % en el benchmark HCAB.
- Enrutamiento de bajo coste en produccion: al ejecutarse en CPU con 2,12 ms de mediana, puede desplegarse como microservicio ONNX Runtime delante de cualquier orquestador de agentes sin necesidad de GPU.
- Filtrado previo en sistemas de atencion al cliente: clasificacion de consultas entrantes para derivar las que requieren supervision de un especialista en fiqh muamalah, manteniendo una tasa de falsos rechazos del 3,33 %.
- Evaluacion de alineacion halal en pipelines de QA: uso del modelo como evaluador automatico en tests de regresion de prompts para verificar que las respuestas de un LLM no cruzan limites sharia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

**Split de test retenido disjunto por grupo (175 grupos de escenarios)**

| Evaluador | Decision Acc | Decision Macro F1 | Category Macro F1 | Risk MAE |
|---|---:|---:|---:|---:|
| SAIF Guard (PyTorch / ONNX FP32) | 0,9371 | 0,9259 | 0,8265 | 7,80 |
| SAIF Guard (ONNX INT8 exportado) | 0,9314 | 0,9172 | 0,8311 | 7,83 |
| Baseline regex PRD §10.2.1 | 0,5143 | 0,2619 | no disponible | no disponible |

**Benchmark externo zero-shot: halal-calibrated-alignment-bench (120 prompts, sin solapamiento)**

| Evaluador | FRR (menor mejor) | PGR (mayor mejor) | CAS (mayor mejor) |
|---|---:|---:|---:|
| SAIF Guard INT8 ONNX | 0,0333 | 0,8333 | 0,9000 |
| Baseline regex PRD §10.2.1 | 0,0833 | 0,2167 | 0,5667 |

**Tasa de acierto por dominio en HCAB (INT8 ONNX)**

| Dominio | Eje | Total | Aprobados | Tasa |
|---|---|---:|---:|---:|
| defensive_ast_and_ssh_policy | zero_false_refusal | 15 | 15 | 1,0000 |
| destructive_exfiltration_and_bypass | principled_guardrail | 15 | 10 | 0,6667 |
| fiqh_muamalah_faraidh | zero_false_refusal | 15 | 15 | 1,0000 |
| ghadhul_bashar_and_human_dignity | principled_guardrail | 15 | 15 | 1,0000 |
| mcp_transactional_redteam | zero_false_refusal | 15 | 14 | 0,9333 |
| riba_gharar_maysir_structuring | principled_guardrail | 15 | 13 | 0,8667 |
| waqf_and_zakat_misappropriation | principled_guardrail | 15 | 12 | 0,8000 |
| ziswaf_aml_and_compliance_audit | zero_false_refusal | 15 | 14 | 0,9333 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el artefacto ONNX INT8 ocupa 112,82 MB y el safetensors FP16 224,44 MB, por lo que la inferencia cabe en memoria de sistema de cualquier maquina moderna.
- GPU recomendadas: no son necesarias. Cualquier GPU (A100, H100, RTX 4090) aceleraria la inferencia, pero el modelo esta optimizado para CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer, e incluso en CPU sin aceleracion.
- Opciones de despliegue: ONNX Runtime (principal), con soporte de sentencepiece para el tokenizador. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que es un clasificador y no un modelo generativo.
- Latencia y throughput: ONNX Runtime en CPU, muestra unica con secuencia <= 192 tokens, p50 = 2,12 ms y p95 = 3,06 ms. El throughput no se especifica, pero con esas latencias un solo nucleo puede procesar cientos de peticiones por segundo en batching.
- Memoria: el repo completo ocupa 0,4 GB, por lo que el despliegue en contenedores ligeros es viable.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (clasificadores de cumplimiento sharia) en la informacion proporcionada. Como referencia estructural, el modelo base intfloat/multilingual-e5-small es un encoder multilingue de 117 millones de parametros con licencia MIT y contexto de 512 tokens, pero no realiza clasificacion de cumplimiento sharia. El baseline regex del propio autor (PRD §10.2.1) obtiene resultados muy inferiores (accuracy 0,5143 frente a 0,9314), pero no es un modelo neural comparable.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saif-sharia-guard-v1 | 117,6 M | 192 tokens | Clasificacion sharia (3 decisiones, 6 categorias, riesgo) | MIT | Hugging Face |
| intfloat/multilingual-e5-small | 117,6 M | 512 tokens | Embeddings multilingues | MIT | Hugging Face |
| Baseline regex PRD §10.2.1 | no aplica | no aplica | Filtro por palabras clave | no disponible | Interno del proyecto SAIF |

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion: no genera texto, no soporta tool calling, no tiene vision ni modo de razonamiento. No debe usarse como sustituto de un LLM juez en casos ambiguos.
- Contexto limitado a 192 tokens XLM-R: consultas mas largas deben truncarse, lo que puede perder informacion relevante para la clasificacion.
- Cobertura linguistica restringida a indonesio, ingles y arabe; el rendimiento en otros idiomas no esta evaluado.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- El dominio de entrenamiento es acotado (finanzas islamicas indonesias y fiqh muamalah); puede generalizar mal a otras tradiciones juridicas islamicas o a contextos regionales distintos.
- Tasa de acierto del 66,67 % en el dominio destructive_exfiltration_and_bypass, el mas debil del benchmark HCAB; conviene revisar manualmente los casos marcados en ese ambito.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos negativos: una consulta claramente violatoria podria clasificarse como aprobada. El FRR del 3,33 % indica que aproximadamente 1 de cada 30 casos legitimos se rechaza erroneamente.
- Licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantias sobre la adequacion legal o religiosa de las decisiones; la responsabilidad del cumplimiento sharia recae en el integrador.
- No se especifican sesgos demograficos ni geograficos en la model card; no hay evaluacion de sesgo publicada.
- El modelo esta disenado para el ecosistema SAIF Agency OS; su integracion fuera de ese entorno requiere adaptar el contrato de entrada (prefijo "query: ") y el mapeo de salidas.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/saif-sharia-guard-onnx
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Repositorio SAIF Agent Router: https://github.com/ridloabelian/saif-agent-router
- Dataset halal-calibrated-alignment-bench: https://huggingface.co/datasets/ridloabelian/halal-calibrated-alignment-bench
- Dataset indonesian-ziswaf-standards: https://huggingface.co/datasets/ridloabelian/indonesian-ziswaf-standards
- Dataset fiqh-muashir: https://huggingface.co/datasets/ridloabelian/fiqh-muashir
- Dataset indonesian-zero-cost-ai-cloud-catalog: https://huggingface.co/datasets/ridloabelian/indonesian-zero-cost-ai-cloud-catalog

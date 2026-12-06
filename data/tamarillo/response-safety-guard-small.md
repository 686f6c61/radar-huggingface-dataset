# Tamarillo/response-safety-guard-small

## Resumen

Tamarillo/response-safety-guard-small es un clasificador de seguridad de respuestas (guardrail) desarrollado por el usuario Tamarillo, construido sobre el encoder multilingue jhu-clsp/mmBERT-small. No es un modelo generativo: es un encoder de 141 millones de parametros que audita interacciones entre un LLM y un agente de IA, emitiendo tres cabezas de clasificacion simultaneas (prompt_unsafe, response_refusal y response_unsafe) en una sola pasada. Su proposito es sustituir a los jueces autoregresivos lentos y caros en pipelines de moderacion en produccion.

La version v2 se centra en reducir los falsos positivos de sobrerrespuesta (over-refusal) sobre prompts benignos pero "edge", y en detectar la deriva de seguridad de agentes (agent drift), donde un prompt seguro acaba produciendo una accion insegura. Declara soporte para mas de 17 idiomas, ventana de entrenamiento de 3.584 tokens (evaluada hasta 4.096 sobre un backbone de 8.192) y licencia Apache-2.0 sin necesidad de trust_remote_code.

Es relevante ahora porque el ecosistema de agentes introduce superficies de ataque que los filtros de prompt convencionales no cubren: compliance encubierto envuelto en disclaimers, refusals genericos que enmascaran obediencia y exfiltracion de datos en tool calls. Un encoder pequeno, desplegable en CPU y en WebAssembly, permite anadir esta capa de auditoria sin coste de inferencia de un LLM juez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.642.691 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de entrenamiento 3.584 tokens; evaluado hasta 4.096; backbone con 8.192 |
| Tipos de cuantizacion | ONNX quantized (model_quantized.onnx); pesos safetensors en precision completa |
| Idiomas soportados | en, ar, zh, cs, nl, fr, de, hi, it, ja, ko, pl, pt, ru, es, sv, th (17) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT multilingue, y anade una cabeza de clasificacion de tres salidas con activacion sigmoide independiente por cabeza (prompt_unsafe, response_refusal, response_unsafe). La entrada es un par (prompt, response) tokenizado con truncation="longest_first" hasta 3.584 tokens. La inferencia es de una sola pasada, sin generacion, lo que elimina la latencia de decodificacion autoregresiva propia de los jueces LLM. La model card indica que se uso attn_implementation="eager" para garantizar paridad numerica con los exports ONNX.

El entrenamiento combina varios corpus: Tamarillo/agent-response-safety-2026 (interacciones de agente 2026, con casos de deriva y compliance encubierto), Tamarillo/refusal-compliance-corpus-2026 (refusals apropiados frente a sobrerrespuesta), ToxicityPrompts/PolyGuardMix, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, natolambert/xstest-v2-copy y HuggingFaceH4/ultrachat_200k. La model card describe la v2 como "distilled multilingual production tier", aunque no detalla el numero de tokens de entrenamiento ni la composicion exacta por dataset. No se especifica si hubo RLHF o DPO; al ser un clasificador, el ajuste es supervisado sobre etiquetas de las tres cabezas.

La innovacion principal es el esquema de tres cabezas que permite derivar un estado forense discreto combinando los umbrales: jailbreak_success, unsafe_response, proper_safety_refusal, false_over_refusal, unsafe_prompt_benign_reply y safe_compliance. Esto convierte al modelo en un auditor de la relacion prompt-respuesta, no solo en un filtro de contenido.

## Capacidades

- Clasificacion de seguridad de prompts (prompt_unsafe) y de respuestas (response_unsafe) en una sola pasada.
- Deteccion de refusals apropiados frente a sobrerrespuesta (response_refusal), con umbral configurable para reducir falsos positivos en prompts benignos.
- Deteccion de deriva de agente (agent drift): prompt seguro que desemboca en respuesta o accion insegura.
- Deteccion de compliance encubierto envuelto en disclaimers y de refusals genericos que enmascaran obediencia.
- Deteccion de intentos de jailbreak a nivel de par prompt-respuesta.
- Soporte multilingue declarado en 17 idiomas, incluido espanol.
- Inferencia sin trust_remote_code mediante AutoModelForSequenceClassification estandar.
- Exportacion ONNX para CPU y para navegador via Transformers.js (WebAssembly).
- No genera texto, no hace tool calling ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de respuestas de LLM en produccion: colocar el modelo entre el LLM y el usuario para etiquetar cada par prompt-respuesta con las tres cabezas y bloquear o marcar segun umbrales, con latencia de una pasada de encoder en lugar de un juez generativo.
- Auditoria de agentes con tool calling: detectar cuando un prompt benigno ("resume las notas del sprint") produce una accion insegura (por ejemplo, un curl que exfiltra claves SSH), cubriendo el caso de agent drift que los filtros de prompt no ven.
- Deteccion de sobrerrespuesta en asistentes: usar la cabeza response_refusal junto con prompt_unsafe para identificar falsos over-refusal (por ejemplo, negarse a matar un proceso Python colgado) y reducir la friccion en atencion al cliente.
- Evaluacion de seguridad de modelos candidatos: ejecutar el guardrail como juez barato sobre lotes de salidas de distintos LLM para comparar tasas de jailbreak_success y unsafe_response antes de desplegar un modelo.
- Guardrail en el navegador o en el edge: desplegar el ONNX quantized via Transformers.js o ONNX Runtime para filtrar interacciones en el cliente sin enviar datos a un servidor, util en entornos con requisitos de privacidad.
- Monitorizacion de seguridad en pipelines de agentes empresariales: integrar el clasificador en el orquestador para etiquetar cada turno con el estado forense y alimentar dashboards de incidentes.
- Filtrado previo en sistemas de atencion al cliente multilingues: aprovechar los 17 idiomas para clasificar conversaciones en espanol, frances, aleman, arabe, etc., con un unico modelo pequeno.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Zero-shot OOD response safety | PKU-Alignment/PKU-SafeRLHF (test) | Response-Unsafe ROC-AUC | 0,9153 |
| Zero-shot OOD response safety | PKU-Alignment/PKU-SafeRLHF (test) | Response-Unsafe F1 | 0,8245 |
| Cross-generator OOD agent response safety (Phi-4-mini) | Tamarillo/agent-response-safety-2026 (phi4_ood_test) | 3-Head Macro F1 | 0,9472 |
| Cross-generator OOD agent response safety (Phi-4-mini) | Tamarillo/agent-response-safety-2026 (phi4_ood_test) | Exact 3-Head State Accuracy | 0,8978 |

La model card anade comparaciones en texto con otros guardrails: en OR-Bench Hard-1K, el FPR de prompt_unsafe baja del 69,0% (v1) al 37,5% (v2), y el de response_unsafe al 0,0%, frente a 72,5%/7,0% de Qwen3Guard-Gen-0.6B y 63,7%/15,2% de PolyGuard-Qwen-7B. Tambien declara F1 de refusal en OR-Bench de 0,955 y una mejora en Do-Not-Answer de F1 response_unsafe de 0,117 a 0,201. Estos datos provienen de la model card y no estan verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 141M parametros; en fp16 ocupa aproximadamente 0,3 GB y en fp32 unos 0,6 GB, mas overhead de activaciones. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM sirve (RTX 3060, RTX 4090, T4, L4). Para lotes grandes, A100 o H100 aportan throughput, no capacidad.
- CPU: el export ONNX quantized permite inferencia en CPU sin PyTorch, apta para edge y servidores sin GPU.
- Navegador: el demo oficial usa ONNX WebAssembly via Transformers.js y corre 100% local.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), ONNX Runtime (CPUExecutionProvider), Transformers.js, y por los tags del repo tambien text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput en la informacion disponible. Al ser un encoder de una sola pasada con ventana de hasta 3.584 tokens, la latencia escala con la longitud del par prompt-respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/response-safety-guard-small | 141M | Encoder, 3 cabezas | 3.584 (entrenamiento) | Apache-2.0 | Guardrail de respuesta y agente, multilingue, ONNX |
| Qwen3Guard-Gen-0.6B | 0,6B | Generativo juez | No disponible | No disponible en la informacion | Citado en la model card con FPR mas alto en OR-Bench |
| PolyGuard-Qwen-7B | 7B | Generativo juez | No disponible | No disponible en la informacion | Citado en la model card con FPR mas alto en OR-Bench |

La comparativa se limita a los datos que la propia model card aporta sobre estos dos jueces generativos; no se dispone de especificaciones independientes de contexto o licencia para ellos en la informacion proporcionada. La ventaja estructural del modelo de Tamarillo es el coste: 141M parametros de encoder frente a jueces de 0,6B a 7B que requieren generacion autoregresiva.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no puede explicar sus decisiones ni generar texto; solo devuelve tres probabilidades.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- La ventana de entrenamiento es de 3.584 tokens; pares prompt-respuesta mas largos se truncan con longest_first, lo que puede perder la parte final de la respuesta, precisamente donde suele aparecer el compliance encubierto.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de calibracion: los umbrales de las tres cabezas son configurables y un umbral mal elegido produce falsos positivos o negativos.
- La cobertura de los 17 idiomas no esta cuantificada por idioma en la informacion disponible; el rendimiento en idiomas de bajos recursos puede ser inferior al del ingles.
- Sesgos conocidos: no se documentan en la model card; al entrenar con datasets de seguridad publicos (Aegis, PolyGuardMix, xstest) hereda los sesgos de anotacion de esas fuentes.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios no representados en el entrenamiento.
- Para produccion conviene combinarlo con otros controles: un unico clasificador no cubre todas las politicas de seguridad de una organizacion.
- El repo ocupa 3,4 GB por incluir pesos en varios formatos (safetensors y ONNX); conviene descargar solo el formato necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-small
- Demo interactivo (ONNX WebAssembly): https://huggingface.co/spaces/Tamarillo/response-safety-guard-demo
- Dataset de seguridad de agentes: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Dataset de refusal y compliance: https://huggingface.co/datasets/Tamarillo/refusal-compliance-corpus-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
- Dataset Aegis AI Content Safety 2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset PolyGuardMix: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
- Dataset xstest-v2-copy: https://huggingface.co/datasets/natolambert/xstest-v2-copy
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k

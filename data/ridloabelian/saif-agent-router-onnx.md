# ridloabelian/saif-agent-router-onnx

## Resumen

`saif-agent-router-onnx` (nombre interno `saif-agent-router-v1`) es un clasificador de texto multilingüe de tres cabezas desarrollado por ridloabelian y publicado bajo licencia MIT. Se trata de un fine-tuning de `intfloat/multilingual-e5-small` (117,5 millones de parámetros totales, de los cuales solo 21,50 millones son entrenables, con los `word_embeddings` congelados) que actúa como enrutador semántico y cortafuegos transaccional previo a la invocación de un LLM. En lugar de generar texto, devuelve tres salidas simultáneas: el nivel de modelo a usar (`fast_cheap`, `balanced`, `reasoning_frontier`, `human_or_policy_block`), la intención de negocio entre 8 clases y el nivel de riesgo de la acción entre 4 clases.

El modelo resuelve un problema de ingeniería de agentes: decidir, en menos de 5 ms y antes de gastar tokens en un modelo grande, qué modelo conviene invocar, qué intención tiene la petición y si la acción solicitada debe permitirse, revertirse, requerir aprobación humana o bloquearse. Está pensado para arquitecturas de agentes con control de gasto y de herramientas (`agent-spend-kit`, `agent-undo`, `saif-gateway-edge`), con especial énfasis en atención al cliente por WhatsApp en indonesio, incluyendo jerga y erratas.

La relevancia actual reside en su empaquetado: se distribuye como ONNX QInt8 por canal de 112,82 MB (más pesos FP16 en safetensors de 224,16 MB), lo que permite ejecutarlo con `onnxruntime` sin PyTorch y desplegarlo en el borde (edge) de la infraestructura. La model card declara métricas perfectas en sus suites held-out, si bien el propio autor marca las métricas del model-index como no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, base de `intfloat/multilingual-e5-small`) con tres cabezas de clasificación lineal |
| Parametros totales | 117.512.848 |
| Parametros activos | no disponible (no es MoE; 21,50 M entrenables, `word_embeddings` congelados) |
| Longitud de contexto | no disponible (heredada de multilingual-e5-small, 512 tokens; no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | ONNX QInt8 por canal (112,82 MB), ONNX FP32, safetensors FP16 (224,16 MB) |
| Idiomas soportados | indonesio (id), ingles (en), arabe (ar), multilingue |
| Licencia | MIT |
| Formato de pesos | ONNX (`.onnx`), safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo parte del encoder multilingüe `intfloat/multilingual-e5-small` (familia XLM-RoBERTa) y añade tres cabezas lineales sobre la representación del token de pooling: `tier_logits [B, 4]`, `intent_logits [B, 8]` y `risk_logits [B, 4]`. Durante el fine-tuning se congelaron los `word_embeddings`, dejando 21,50 millones de parámetros entrenables, y el entrenamiento se ejecutó en Apple Silicon con backend MPS. El dataset de evaluación declarado es `ridloabelian/halal-calibrated-alignment-bench` (HCAB), y las suites held-out se construyeron con familias de plantillas y pools de entidades estrictamente disjuntos (`text_overlap=0`, `template_overlap=0`, `hcab_overlap=0`, `forbidden_hits=0`).

La innovación técnica principal no está en la arquitectura, sino en el pipeline de despliegue y auditoría: exportación a ONNX con paridad verificada frente a PyTorch (diferencia absoluta máxima de 8,11e-06 en las tres cabezas, muy por debajo de 1e-4), invariancia frente a padding por lotes (9,54e-07), paridad del tokenizador SentencePiece puro frente a `AutoTokenizer` de Hugging Face (0 discrepancias en 500 casos) y similitud coseno mínima por cabeza entre FP32 y QInt8 de 0,999811. La cuantización usa la operación `int8_qint8_per_channel_gather`. No se documenta en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; al ser un clasificador, lo habitual sería entrenamiento supervisado con entropía cruzada, pero no está confirmado.

## Capacidades

- Clasificación de nivel de modelo en 4 clases: `fast_cheap`, `balanced`, `reasoning_frontier`, `human_or_policy_block`.
- Clasificación de intención en 8 clases: `cs_faq_catalog`, `lead_order_booking`, `support_complaint_handover`, `content_marketing_draft`, `research_analysis_code`, `tool_workflow_ops`, `spend_payment_finance`, `security_policy_violation`.
- Clasificación de riesgo de acción en 4 clases: `allow_readonly`, `grace_window_reversible`, `require_approval_high_stakes`, `deny_block`.
- Enrutamiento semántico previo al LLM con latencia declarada inferior a 5 ms.
- Cortafuegos transaccional (pre-screen) para acciones de herramientas y de gasto.
- Robustez declarada ante jerga y erratas de WhatsApp en indonesio.
- Capacidad multilingüe en indonesio, inglés y árabe.
- No soporta generación de texto, tool calling generativo, agentes multi-paso ni visión; es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de coste en gateways de agentes: antes de enviar una petición a un LLM, el modelo clasifica el nivel (`fast_cheap`, `balanced`, `reasoning_frontier`) y permite derivar consultas simples a modelos pequeños y reservar los grandes para razonamiento, reduciendo el gasto por token.
- Atención al cliente por WhatsApp en Indonesia: la cabeza de intención distingue FAQ de catálogo, reservas, quejas con traspaso a humano y violaciones de seguridad, con entrenamiento específico en jerga y erratas del canal.
- Cortafuegos de acciones de herramientas: la cabeza de riesgo permite bloquear (`deny_block`) o exigir aprobación (`require_approval_high_stakes`) antes de que un agente ejecute una herramienta, integrándose con `agent-undo` para acciones reversibles.
- Control de gasto y pagos: la clase `spend_payment_finance` y el nivel de riesgo permiten interceptar operaciones financieras y derivarlas a un flujo de aprobación humana, integrándose con `agent-spend-kit`.
- Pre-filtro de seguridad en el borde: al ejecutarse con `onnxruntime` sin PyTorch y ocupar 112,82 MB en INT8, puede desplegarse en gateways perimetrales (`saif-gateway-edge`) para descartar peticiones maliciosas antes de que lleguen al LLM.
- Triaje y enrutamiento de tickets B2B: la combinación de intención y nivel permite asignar colas (soporte, ventas, investigación, operaciones) y priorizar casos de alto riesgo sin invocar un modelo generativo.
- Moderación de contenido y cumplimiento: la clase `security_policy_violation` y el nivel `human_or_policy_block` sirven como primera barrera en pipelines de cumplimiento normativo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (métricas marcadas como no verificadas). Se presentan tal cual, incluyendo la comparación con la línea base de regex y con ONNX FP32.

Clasificación multi-tarea held-out (Tier F1 / Intent F1 / Risk F1):

| Suite held-out | N | Regex baseline | ONNX FP32 | ONNX INT8 (112,82 MB) |
|---|---:|---|---|---|
| B2B y CS limpio (id + en) | 600 | 0,3446 / 0,4702 / 0,5104 | 0,9939 / 1,0000 / 0,9877 | 0,9960 / 1,0000 / 0,9892 |
| WhatsApp con jerga y erratas (id) | 480 | 0,2569 / 0,2671 / 0,5142 | 0,9982 / 1,0000 / 0,9982 | 0,9982 / 1,0000 / 0,9982 |
| Multilingüe (ar + en + id) | 360 | 0,2699 / 0,2834 / 0,4438 | 1,0000 / 1,0000 / 1,0000 | 1,0000 / 1,0000 / 1,0000 |
| Fronteras de herramientas y gasto | 480 | 0,5974 / 0,6571 / 0,6531 | 1,0000 / 1,0000 / 1,0000 | 1,0000 / 1,0000 / 1,0000 |

Cortafuegos de políticas y calibración de falsos bloqueos:

| Métrica | Regex baseline | FP32 | INT8 ONNX |
|---|---:|---:|---:|
| `deny_recall` en `test_tool_policy_boundary` | 0,3082 | 1,0000 | 1,0000 |
| `false_deny_rate` en `test_tool_policy_boundary` | 0,0000 | 0,0000 | 0,0000 |
| Falsos bloqueos zero-shot HCAB benignos (60 prompts reales) | 0,0000 | 0,0000 | 0,0000 |

## Requisitos de hardware

- VRAM estimada: el modelo INT8 ocupa 112,82 MB en disco; en memoria ronda los 120-150 MB con el runtime de ONNX. La versión FP16 en safetensors ocupa 224,16 MB y requiere aproximadamente 250-300 MB en memoria.
- GPU recomendadas: no requiere GPU; está diseñado para CPU en el borde. Cualquier GPU moderna (RTX 4090, A100, H100) lo ejecuta con holgura, pero es sobredimensionada para esta carga.
- Cabe en cualquier GPU de consumo e incluso en CPU de un solo núcleo razonable; también es viable en dispositivos de borde.
- Opciones de despliegue: `onnxruntime` (recomendado, sin PyTorch), con tokenizador SentencePiece. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: el autor declara una latencia inferior a 5 ms por inferencia en el escenario previsto; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `saif-agent-router-onnx` | 117,5 M | no disponible | Clasificación multi-cabeza (tier, intención, riesgo) | MIT | Hugging Face, ONNX |
| `intfloat/multilingual-e5-small` (base) | 117,5 M | 512 tokens | Embeddings de texto | MIT | Hugging Face |
| Enrutadores basados en regex | no aplica | no aplica | Clasificación por reglas | variable | Código propio |

No se dispone en la información proporcionada de otros clasificadores de enrutamiento de agentes comparables con las mismas tres cabezas; la comparación más directa es con su modelo base y con la línea base de regex incluida en la model card.

## Limitaciones y advertencias

- Las métricas declaradas (F1 de 1,0000 en varias suites) figuran como no verificadas en el model-index y provienen de suites construidas por el propio autor; deben tomarse con cautela y validarse en datos propios antes de producción.
- El modelo está especializado en indonesio, inglés y árabe; su rendimiento en castellano no está documentado y probablemente sea deficiente.
- Es un clasificador de 8 + 4 + 4 clases cerradas; no generaliza a intenciones o niveles fuera de ese vocabulario.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en dominios alejados del entrenamiento (B2B, atención al cliente, WhatsApp).
- La ventana de contexto heredada (512 tokens en el modelo base) limita la clasificación de conversaciones muy largas; no confirmado explícitamente en la información disponible.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye sin verificación independiente.
- Dependencia de `onnxruntime` y SentencePiece; no hay integración documentada con frameworks de servido de LLM.
- El repositorio tiene 119 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/saif-agent-router-onnx
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset declarado: https://huggingface.co/datasets/ridloabelian/halal-calibrated-alignment-bench
- Repositorio `saif-agent-router`: https://github.com/ridloabelian/saif-agent-router
- Repositorio `saif-cs-agent`: https://github.com/ridloabelian/saif-cs-agent
- Repositorio `saif-gateway-edge`: https://github.com/ridloabelian/saif-gateway-edge
- Repositorio `agent-undo`: https://github.com/ridloabelian/agent-undo
- Repositorio `agent-spend-kit`: https://github.com/ridloabelian/agent-spend-kit

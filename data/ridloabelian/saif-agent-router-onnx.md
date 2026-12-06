# ridloabelian/saif-agent-router-onnx

## Resumen

`saif-agent-router-onnx` (nombre interno `saif-agent-router-v1`) es un modelo de clasificación de texto multilingüe de tres cabezas, desarrollado por el usuario de Hugging Face `ridloabelian`, pensado para actuar como enrutador semántico y cortafuegos transaccional previo a la invocación de un LLM. Está afinado a partir de `intfloat/multilingual-e5-small` (licencia MIT) y se distribuye principalmente como un ONNX cuantizado en QInt8 por canal de 112,82 MB, además de una versión FP16 en safetensors de 224,16 MB. Resuelve un problema muy concreto: decidir, en menos de 5 ms y antes de llamar a un modelo grande, qué nivel de modelo conviene usar, qué intención tiene la petición y qué nivel de riesgo implica la acción solicitada.

El modelo cubre tres tareas simultáneas: una clasificación de nivel de modelo en 4 clases (`fast_cheap`, `balanced`, `reasoning_frontier`, `human_or_policy_block`), una clasificación de intención en 8 clases (FAQ de atención al cliente, captación y reservas, soporte y escalado, redacción de marketing, investigación y código, operaciones con herramientas, gasto y finanzas, y violación de seguridad) y una clasificación de riesgo en 4 clases (`allow_readonly`, `grace_window_reversible`, `require_approval_high_stakes`, `deny_block`). Es relevante ahora porque propone un patrón de "firewall de agentes" ligero, desplegable en el borde, que evita enviar peticiones triviales o peligrosas a modelos de frontera y que añade una capa determinista de política antes de ejecutar herramientas.

Con 117,5 millones de parámetros totales (de los cuales solo 21,50 millones son entrenables, con los embeddings congelados) y soporte declarado para indonesio, inglés y árabe, el modelo se posiciona como una pieza de infraestructura más que como un asistente conversacional: no genera texto, solo emite logits de clasificación que un orquestador interpreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa multilingüe, base de `intfloat/multilingual-e5-small`) con tres cabezas de clasificación lineal |
| Parametros totales | 117.512.848 |
| Parametros activos | No aplica (no es MoE); 21,50 M entrenables, embeddings congelados |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | QInt8 por canal (ONNX, 112,82 MB) y FP16 (safetensors, 224,16 MB); también FP32 ONNX para auditoría |
| Idiomas soportados | Indonesio (`id`), inglés (`en`), árabe (`ar`), multilingüe |
| Licencia | MIT |
| Formato de pesos | ONNX (int8 y fp32), safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo parte del encoder multilingüe de `intfloat/multilingual-e5-small`, un transformer de tipo XLM-RoBERTa, y le añade tres cabezas lineales independientes que producen `tier_logits [B, 4]`, `intent_logits [B, 8]` y `risk_logits [B, 4]`. Durante el ajuste fino se congelaron los embeddings de palabra, de modo que solo se optimizaron 21,50 millones de parámetros. El entrenamiento se realizó en Apple Silicon con el backend MPS. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de indicar que las suites de evaluación usan familias de plantillas y pools de entidades estrictamente disjuntos.

La innovación técnica principal no está en la arquitectura, sino en el pipeline de validación y despliegue: se audita la paridad entre PyTorch FP32 y ONNX FP32 (diferencia máxima absoluta de 8,11e-06 en las tres cabezas), la invariancia al padding por lotes en ONNX (9,54e-07), la paridad entre SentencePiece puro y el `AutoTokenizer` de Hugging Face (0 discrepancias en 500 casos) y la similitud coseno mínima entre FP32 y QInt8 por canal (0,999811). También se documenta una auditoría de fuga de datos (`dataset_audit.json`) con `text_overlap=0`, `template_overlap=0`, `hcab_overlap=0` y `forbidden_hits=0`. El modelo puede ejecutarse sin PyTorch, solo con `onnxruntime`, `sentencepiece` y `numpy`.

## Capacidades

- Clasificación de nivel de modelo en 4 clases para enrutar peticiones entre modelos baratos, equilibrados y de razonamiento de frontera.
- Clasificación de intención en 8 clases orientadas a atención al cliente, ventas, soporte, marketing, investigación, operaciones con herramientas, finanzas y seguridad.
- Clasificación de riesgo de acción en 4 niveles, desde lectura permitida hasta bloqueo explícito, con ventana de gracia para acciones reversibles.
- Detección de violaciones de política de seguridad y de límites de gasto antes de ejecutar una herramienta.
- Soporte multilingüe declarado para indonesio, inglés y árabe, con evaluación específica en las tres lenguas.
- Robustez ante ruido léxico: la suite de WhatsApp con jerga y erratas en indonesio mantiene F1 macro de 1,0000 en intención según los datos del autor.
- No genera texto ni mantiene conversaciones: es un clasificador, no un modelo generativo.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio; su papel es precisamente habilitar esas capacidades en un orquestador externo.

## Casos de uso

- Enrutado de coste en pasarelas de LLM: antes de llamar al modelo grande, el router clasifica la petición en `fast_cheap`, `balanced` o `reasoning_frontier`, de modo que las consultas triviales se resuelven con modelos pequeños y solo las complejas escalan, reduciendo el gasto por token en producción.
- Cortafuegos de agentes en el borde: integrado en `saif-gateway-edge`, el modelo inspecciona cada mensaje entrante y etiqueta el riesgo; las acciones con `deny_block` se rechazan antes de que el agente llegue a invocar ninguna herramienta.
- Atención al cliente por WhatsApp en indonesio: la suite de evaluación con jerga y erratas sugiere que el clasificador distingue entre FAQ de catálogo, queja con escalado a humano y captación de pedido en mensajes informales, lo que permite enrutar cada conversación al flujo adecuado.
- Control de gasto en agentes financieros: la cabeza de riesgo separa operaciones de solo lectura, operaciones reversibles con ventana de gracia y operaciones que requieren aprobación humana, lo que encaja con el patrón de `agent-spend-kit` para limitar pagos automáticos.
- Pre-filtro de seguridad y cumplimiento: la clase `security_policy_violation` y la etiqueta `deny_block` permiten construir una capa de pre-selección que marque intentos de manipulación o peticiones fuera de política antes de que el LLM las procese.
- Deshacer acciones de agente: combinado con `agent-undo`, la clasificación de riesgo reversible permite decidir qué operaciones pueden ejecutarse con posibilidad de reversión y cuáles deben pasar por aprobación.
- Enrutado multilingüe en soporte técnico: con soporte para árabe, inglés e indonesio, el modelo puede clasificar la intención de tickets en un centro de soporte multi-región y dirigirlos al equipo o al modelo con el idioma y la especialidad adecuados.
- Clasificación de intenciones en asistentes de código y operaciones: las clases `research_analysis_code` y `tool_workflow_ops` permiten separar peticiones de análisis o generación de código de las de ejecución de flujos con herramientas, aplicando políticas distintas a cada tipo.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor del modelo en su model card y en el `model-index`; no están verificados de forma independiente.

| Suite de evaluación (held-out) | N | Regex baseline (Tier / Intent / Risk F1) | ONNX FP32 (Tier / Intent / Risk F1) | ONNX INT8 (Tier / Intent / Risk F1) |
|---|---|---|---|---|
| B2B y atención al cliente limpio (`id` + `en`) | 600 | 0,3446 / 0,4702 / 0,5104 | 0,9939 / 1,0000 / 0,9877 | 0,9960 / 1,0000 / 0,9892 |
| WhatsApp con jerga y erratas (`id`) | 480 | 0,2569 / 0,2671 / 0,5142 | 0,9982 / 1,0000 / 0,9982 | 0,9982 / 1,0000 / 0,9982 |
| Multilingüe (`ar` + `en` + `id`) | 360 | 0,2699 / 0,2834 / 0,4438 | 1,0000 / 1,0000 / 1,0000 | 1,0000 / 1,0000 / 1,0000 |
| Límites de política de herramientas y gasto | 480 | 0,5974 / 0,6571 / 0,6531 | 1,0000 / 1,0000 / 1,0000 | 1,0000 / 1,0000 / 1,0000 |

| Métrica de seguridad | Regex baseline | FP32 | INT8 ONNX |
|---|---|---|---|
| `deny_recall` en límites de política | 0,3082 | 1,0000 | 1,0000 |
| `false_deny_rate` en límites de política | 0,0000 | 0,0000 | 0,0000 |
| Falsos bloqueos zero-shot en HCAB benigno (60 prompts reales) | 0,0000 | 0,0000 | 0,0000 |

Los F1 de 1,0000 en varias suites deben interpretarse con cautela: proceden de conjuntos de evaluación propios, generados por el mismo autor, con plantillas disjuntas pero sin validación externa. No hay resultados en MMLU, HumanEval, GSM8K ni benchmarks estándar de propósito general, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el ONNX INT8 ocupa 112,82 MB en disco y, con activaciones y buffers de `onnxruntime`, el consumo en memoria es del orden de unos pocos cientos de MB; la versión FP16 en safetensors ocupa 224,16 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre es suficiente; A100, H100, L4, T4 o RTX 4090 quedan sobredimensionadas para este modelo. También funciona en CPU.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una Raspberry Pi con `onnxruntime` en CPU, dado el tamaño reducido.
- Opciones de despliegue: `onnxruntime` (con `sentencepiece` y `numpy`, sin PyTorch) para la versión ONNX; para la versión safetensors, PyTorch o `transformers`. No se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un clasificador de este tipo.
- Latencia y throughput: el autor declara un objetivo de menos de 5 ms por petición como clasificador de ingreso previo al LLM; no se publican cifras de throughput medidas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `saif-agent-router-onnx` | 117,5 M (21,5 M entrenables) | No disponible | Clasificación multi-cabeza de enrutado, intención y riesgo | MIT | Hugging Face, ONNX y safetensors |
| `intfloat/multilingual-e5-small` (modelo base) | 117,5 M | 512 tokens (habitual en E5 small; no confirmado en la información) | Embeddings de texto multilingües | MIT | Hugging Face |
| Router basado en regex (baseline del autor) | No aplica | No aplica | Enrutado por reglas | No aplica | Código propio |
| Clasificadores de intención tipo `joeddav/xlm-roberta-large-xnli` | ~560 M | 512 tokens | Clasificación zero-shot | MIT | Hugging Face |

La comparación más directa es con el modelo base `multilingual-e5-small`, del que hereda arquitectura y embeddings, pero que no incorpora las tres cabezas ni el ajuste específico para enrutado y riesgo. Frente a clasificadores zero-shot más grandes, este modelo ofrece un tamaño mucho menor y una latencia declarada inferior a 5 ms, a cambio de estar especializado en un dominio concreto (atención al cliente, WhatsApp y políticas de herramientas). No se dispone de comparaciones con otros routers semánticos publicados en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoinformados por el autor, con conjuntos de evaluación propios y sin verificación independiente; los F1 de 1,0000 en varias suites no deben tomarse como garantía de generalización.
- El modelo está especializado en un dominio muy concreto (atención al cliente, WhatsApp en indonesio, políticas de herramientas y gasto); fuera de ese dominio su precisión no está caracterizada.
- Solo cubre tres idiomas declarados (`id`, `en`, `ar`); el resto de lenguas, incluido el español, no están evaluadas y podrían degradar la clasificación.
- No es un modelo generativo: no responde preguntas ni mantiene conversaciones, por lo que no puede sustituir a un LLM en tareas de atención al cliente final.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en mensajes ambiguos o adversariales, lo que en un cortafuegos puede traducirse en falsos negativos de seguridad.
- La licencia MIT permite uso comercial, pero el modelo base `intfloat/multilingual-e5-small` también es MIT, por lo que la cadena de licencias es compatible; aun así, conviene revisar las dependencias de `onnxruntime` y `sentencepiece` en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de adopción ni de mantenimiento a largo plazo.
- No se documenta la longitud máxima de contexto soportada, lo que impide garantizar el comportamiento con entradas largas.
- El uso como capa de seguridad requiere validación adicional con datos propios: un `false_deny_rate` de 0,0000 en las suites del autor no garantiza el mismo comportamiento en tráfico real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/saif-agent-router-onnx
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Repositorio `saif-agent-router`: https://github.com/ridloabelian/saif-agent-router
- Repositorio `saif-cs-agent`: https://github.com/ridloabelian/saif-cs-agent
- Repositorio `saif-gateway-edge`: https://github.com/ridloabelian/saif-gateway-edge
- Repositorio `agent-undo`: https://github.com/ridloabelian/agent-undo
- Repositorio `agent-spend-kit`: https://github.com/ridloabelian/agent-spend-kit

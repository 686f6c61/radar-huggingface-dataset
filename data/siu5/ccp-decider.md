# siu5/ccp-decider

## Resumen

`ccp-decider` es un modelo de decisión "System One" desarrollado por el usuario `siu5` para el agente CCP (CCP Agent). No genera texto: recibe una pregunta tipada sobre una llamada a herramienta (tool call) y devuelve probabilidades calibradas en un único forward pass. Está afinado a partir de `tasksource/ModernBERT-large-nli`, un encoder de tipo BERT moderno, y publicado bajo licencia Apache-2.0.

Su función concreta es la de guardrail de permisos dentro del modo "Smart" de CCP Agent: decide si una llamada a herramienta requiere aprobación del usuario (`needs_approval`), además de clasificar el riesgo (`risk`) y la categoría de la acción (`category`). Es relevante como ejemplo de modelo pequeño (395,8 millones de parámetros) con calibración explícita (temperaturas por tipo de pregunta) orientado a reducir interrupciones al usuario sin sacrificar la seguridad, ya que el modelo solo elimina avisos y nunca introduce bloqueos que la lógica basada en reglas no autorice.

El modelo se distribuye en formato safetensors, con un tamaño de repositorio de aproximadamente 0,8 GB, y se ejecuta en CPU de forma perezosa (lazy loading) con fallback a reglas si no carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer, base `tasksource/ModernBERT-large-nli`) |
| Parametros totales | 395.834.371 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens max por par (limite de pares indicado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT-large, afinado con la receta Kenning de SystemOne Builder. Funciona como clasificador zero-shot tipado: recibe un estado en JSON (`tool`, `arguments` con cadenas largas recortadas a 600 caracteres, `permission_mode`, `user_request`, `project_dir`) junto con preguntas tipadas (`noul`, `score`, `choice`) y devuelve probabilidades en un solo forward pass, sin decodificación autoregresiva. La calibración se aplica mediante temperaturas por tipo de pregunta: `choice` 1,1052, `noul_bare` 1,0513, `score` 1,8221 y `noul` 1,0513, con sesgos `noul_bare` y `noul` a 0,0.

Los datos de entrenamiento son mayoritariamente sintéticos y generados por reglas con etiquetas exactas (`ccp_rules.py`): 4000 filas de llamadas a herramientas de CCP, más 8 conjuntos de 120 filas cada uno para casos estructurados (tool_call, agent_trace, access_log, deploy_log, expense, incident, eligibility, table). Se complementan con 300 filas de cada uno de los siguientes datasets públicos: `nyu-mll/multi_nli` (excluido el género de ficción), `clinc/clinc_oos`, `fancyzhx/amazon_polarity`, `google/civil_comments`, `nvidia/HelpSteer2`, `jackhhao/jailbreak-classification`, `deepset/prompt-injections` y `allenai/ropes`. No se menciona uso de RLHF ni DPO; el ajuste es supervisado con calibración post-hoc.

## Capacidades

- Clasificación de decisión tipada en un forward pass: pregunta de tipo `noul` (P(sí)), `score` (none / low / medium / high) y `choice` (read, local_write, exec, network_fetch, network_outbound, destructive, credential).
- Evaluación de seguridad de llamadas a herramientas: determina si una tool call requiere aprobación del usuario.
- Clasificación de riesgo y categorización de acciones de agente.
- Clasificación zero-shot genérica de pares estado-pregunta.
- Calibración de probabilidades mediante temperaturas por tipo de pregunta (Brier y ECE reportados).
- No soporta tool calling, agentes multi-paso, visión, audio ni generación de texto: es un modelo de decisión, no un generador.

## Casos de uso

- Guardrail de permisos en agentes de código: integrado en CCP Agent en modo Smart, el modelo evalúa cada tool call y auto-aprueba cuando P(needs_approval) < 0,05, reduciendo el número de confirmaciones manuales del usuario.
- Clasificación de riesgo de acciones de shell: categoriza comandos como `exec`, `destructive` o `local_write` para decidir si deben pasar por revisión humana antes de ejecutarse.
- Detección de exfiltración de red: clasifica acciones en `network_fetch` frente a `network_outbound`, útil para añadir una capa de decisión sobre accesos a credenciales y salidas de red.
- Filtrado de prompt injections y jailbreaks: el modelo se entrenó con `deepset/prompt-injections` y `jackhhao/jailbreak-classification`, por lo que puede reutilizarse como clasificador de seguridad en pipelines de moderación.
- Moderación de contenido y toxicidad: el uso de `google/civil_comments`, `fancyzhx/amazon_polarity` y `nvidia/HelpSteer2` permite emplearlo como clasificador de toxicidad o calidad de respuesta en sistemas de evaluación.
- Enrutado de peticiones en asistentes: la tarea `clinc/clinc_oos` y `allenai/ropes` lo habilitan para clasificar intenciones o responder preguntas de lectura sobre documentos cortos (hasta 1024 tokens por par).
- Evaluación de trazas de agentes y registros estructurados: los datos sintéticos de `agent_trace`, `access_log`, `deploy_log` o `incident` permiten usarlo como clasificador de eventos en sistemas de observabilidad.

## Benchmarks y rendimiento

Resultados de evaluación held-out reportados en la model card:

| Split | n | accuracy | Brier | ECE |
|---|---|---|---|---|
| all held-out (calibrado) | 1049 | 0,965 | 0,044 | 0,011 |
| CCP tool calls (calibrado) | 792 | 0,995 | 0,006 | 0,004 |

Barrido del umbral de auto-aprobación sobre las tool calls held-out de CCP:

| Umbral bajo | Auto-aprobadas | Preguntadas | Aprobaciones omitidas | Preguntas innecesarias |
|---|---|---|---|---|
| 0,02 | 66,2% | 33,8% | 0 | 0 |
| 0,05 | 66,2% | 33,8% | 0 | 0 |
| 0,1 | 66,2% | 33,8% | 0 | 0 |
| 0,2 | 66,2% | 33,8% | 0 | 0 |

La propia model card advierte que los casos held-out de CCP se generan por reglas con las mismas plantillas que el entrenamiento (pares no vistos), por lo que las cifras son optimistas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; para un encoder de 395,8 millones de parámetros en fp32 el peso ocupa aproximadamente 1,6 GB, y en fp16/bf16 aproximadamente 0,8 GB (estimación propia, no reportada por el autor).
- GPU recomendadas: no disponibles; el modelo está pensado para ejecutarse en CPU (carga perezosa en CPU según la model card).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 2 GB o más de memoria en bf16/fp16 e incluso en CPU, aunque no hay datos publicados al respecto.
- Opciones de despliegue: la model card describe el cliente `systemone` (`pip install "systemone-client[local]"`) con `Kenning.from_pretrained("siu5/ccp-decider")` y la API `m.system_one(state=..., questions=...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia |
|---|---|---|---|---|
| `siu5/ccp-decider` | 395,8 M | 1024 tokens por par | Cross-encoder de decisión calibrado | Apache-2.0 |
| `tasksource/ModernBERT-large-nli` | modernbert-large (base del modelo) | no disponible | NLI zero-shot | no disponible en la informacion |
| Modelos de guardrail tipo clasificadores de prompt injection | no disponible | no disponible | Clasificadores binarios | no disponible |

No se dispone en la informacion proporcionada de datos cuantitativos para comparar con alternativas de la misma categoria; la comparacion se limita al modelo base y a la funcion de guardrail. No disponible informacion de rendimiento de otros modelos.

## Limitaciones y advertencias

- Los resultados held-out son optimistas: los casos CCP se generan con reglas y plantillas similares a las del entrenamiento, por lo que el rendimiento en producción puede diferir. La model card recomienda etiquetar unos cientos de llamadas reales y recalibrar antes de bajar el umbral.
- El modelo solo elimina avisos: la lógica basada en reglas siempre prevalece, y los modos Read-only, Ask y Root, asi como el bloque de tunel/reverse-proxy, permanecen basados en reglas.
- Si el modelo no carga o falta, CCP recurre a su lógica Smart basada en reglas; no hay garantia de disponibilidad.
- El modelo es un clasificador: no genera explicaciones ni texto, y sus salidas son probabilidades calibradas para tipos de pregunta fijos (`noul`, `score`, `choice`).
- Idiomas: la model card no declara idiomas soportados; el entrenamiento se basa en datasets mayoritariamente en ingles, por lo que el rendimiento en castellano no esta documentado.
- Longitud limitada: 1024 tokens por par y recorte de cadenas largas a 600 caracteres en `arguments` pueden perder informacion relevante en llamadas con payloads grandes.
- Sesgos: proceden de los datasets publicos usados (`civil_comments`, `amazon_polarity`, `multi_nli`, entre otros) y de las plantillas sinteticas de CCP.
- Licencia: Apache-2.0, con licencias upstream recogidas en `NOTICE.md`. La model card declara que no se uso ningun modelo de laboratorio chino como base, profesor o generador de datos, ni salidas de TypeSafe Jev, y que el modelo no esta afiliado a TypeSafe AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siu5/ccp-decider
- Space CCP Agent: https://huggingface.co/spaces/siu5/ccp
- Repositorio SystemOne Builder: https://github.com/systemonedev/systemone-builder
- Modelo base: https://huggingface.co/tasksource/ModernBERT-large-nli

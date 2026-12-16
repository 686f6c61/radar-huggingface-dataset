# prithivMLmods/NVIDIA-Nemotron-3.5-Decision-8B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-GGUF es la distribucion en formato GGUF del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16, un modelo denso de 8.489.553.920 parametros (8,49B) especializado en toma de decisiones estructuradas, publicado por NVIDIA Corporation el 15 de diciembre de 2026 y empaquetado en GGUF por el usuario prithivMLmods. No es un modelo generativo al uso: procesa un contexto de evidencia (`state`, texto o JSON) junto con hasta 512 preguntas estructuradas (`choice`, booleano `noul` o `score` ordenado) y devuelve logits de opciones, probabilidades y puntuaciones de confianza en un unico forward pass.

Su relevancia practica radica en que sustituye cadenas de clasificadores y llamadas a modelos generativos por una unica pasada determinista, con una ventana de contexto de 131.072 tokens. Soporta dos modos de operacion: modo de precision por pregunta (`state_sees_own_question`) y modo de rendimiento con estado compartido (`state_sees_no_questions`). Se distribuye bajo licencia OpenMDW 1.1 y esta pensado para enrutamiento de modelos, seleccion de herramientas, triaje y comprobaciones de politicas.

El repositorio GGUF incluye cuantizaciones desde BF16 (17 GB) hasta Q3_K_M (4,24 GB), ademas de un export NVFP4 (7,1 GB) orientado a hardware NVIDIA Blackwell, y expone la API `/v1/systemone` de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion bidireccional (backbone Ministral 3, `nvidia/Nemotron-Labs-Diffusion-8B`) |
| Parametros totales | 8.489.553.920 (8,49B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16, NVFP4, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q3_K_L, Q3_K_M |
| Idiomas soportados | Ingles y multilingue |
| Licencia | OpenMDW License Agreement v1.1 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en BF16 y NVFP4 |
| Preguntas por pasada | Hasta 512 preguntas estructuradas |
| Tipos de pregunta | `choice`, `noul` (booleano), `score` (ordenado) |
| Modos de inferencia | `state_sees_own_question` (precision) y `state_sees_no_questions` (rendimiento) |
| Pipeline declarado | feature-extraction |
| Libreria | transformers (>=5.23.0 con `trust_remote_code=True`), llama.cpp, vLLM, SGLang |

## Arquitectura y entrenamiento

El modelo parte de un backbone transformer denso con atencion bidireccional derivado de Ministral 3 (`nvidia/Nemotron-Labs-Diffusion-8B`), en lugar de una arquitectura autoregresiva causal. Esta eleccion encaja con su funcion: el modelo no genera texto libre ni emplea decodificacion difusiva iterativa, sino que codifica el estado y las preguntas y emite logits sobre las opciones en una sola pasada. La ventana de 131.072 tokens permite incluir evidencias extensas (documentos, trazas, historiales de conversacion) como `state`.

El entrenamiento consistio en un ajuste supervisado (SFT) sobre mas de 19 millones de ejemplos de decision en ingles y multilingue. La model card no detalla la composicion exacta del dataset ni menciona fases de RLHF o DPO. La innovacion tecnica destacable es el propio formato de decision: hasta 512 preguntas por pasada con dos modos de visibilidad del estado, lo que permite amortizar el coste de codificar el contexto cuando se evaluan muchas preguntas sobre la misma evidencia.

## Capacidades

- Clasificacion y decision estructurada: responde preguntas de tipo `choice`, booleanas (`noul`) y de puntuacion ordenada (`score`), devolviendo logits, probabilidades y confianza.
- Evaluacion por lotes: hasta 512 preguntas en un unico forward pass sobre el mismo estado.
- Dos modos de operacion: precision por pregunta (el estado ve la pregunta concreta) y rendimiento con estado compartido (el estado no ve las preguntas).
- Enrutamiento de modelos y seleccion de herramientas ("When2Call").
- Triaje y comprobaciones de politicas sobre evidencia textual o JSON.
- Capacidades multilingues (ingles y multilingue).
- Integracion con API estructurada: endpoint `/v1/systemone` en llama.cpp y `/v1/systemone` y `/v1/decisions` en SGLang.
- No es un modelo de generacion de texto libre ni de razonamiento conversacional; su salida son decisiones y puntuaciones.

## Casos de uso

- Enrutamiento de peticiones entre modelos: dado el mensaje de un usuario como `state`, preguntar con tipo `choice` que modelo o nivel de capacidad debe atenderlo. El modelo devuelve probabilidades por opcion en una sola pasada, lo que reduce la latencia frente a un clasificador generativo.
- Seleccion de herramientas en agentes: con el historial y la peticion como `state`, evaluar preguntas booleanas (`noul`) del tipo "¿requiere llamar a una herramienta?" y preguntas `choice` sobre que herramienta usar, aprovechando el modo de estado compartido para evaluar decenas de herramientas en una pasada.
- Triaje de tickets de soporte: clasificar el mensaje del cliente en equipos o prioridades mediante preguntas `choice`, como muestra el ejemplo de la model card con una reclamacion de doble cobro.
- Comprobaciones de politicas y moderacion: evaluar con preguntas booleanas si una salida o una accion cumple una politica, usando `score` para ordenar severidad.
- Evaluacion de evidencia larga: con 131.072 tokens de contexto, incluir contratos, informes o trazas completas como `state` y responder hasta 512 preguntas de auditoria sobre el mismo documento.
- Filtrado previo en pipelines de datos: puntuar con `score` la relevancia o calidad de candidatos antes de pasarlos a un modelo generativo, reduciendo el coste de inferencia aguas abajo.
- Despliegue en local con llama.cpp: servir el modelo cuantizado con `llama-server` y consultar `/v1/systemone` desde servicios internos sin depender de GPU de datacenter, usando Q4_K_M o Q5_K_M en GPUs de consumo.

## Benchmarks y rendimiento

Los resultados publicados corresponden al hermano NVFP4 del modelo, evaluado en modo de rendimiento (`state_sees_no_questions`):

| Benchmark | Resultado | Notas |
|---|---|---|
| Artificial Analysis Decision Index v2.1 | 66 | Evaluado via el hermano NVFP4 en modo throughput |
| When2Call (dentro del indice anterior) | 95% | Porcentaje de acierto |
| Decision Index 0.4.1 (Full score) | 56,53 | — |
| Decision Index 0.4.1 (public index) | 70,61 | — |

No se han publicado en la informacion disponible resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) ni mediciones especificas de las cuantizaciones GGUF frente al BF16.

## Requisitos de hardware

- VRAM estimada para inferencia segun el archivo: BF16 ~17 GB; NVFP4 ~7,1 GB; Q8_0 ~9,03 GB; Q6_K ~6,97 GB; Q5_K_M ~6,06 GB; Q5_K_S ~5,92 GB; Q4_K_M ~5,2 GB; Q3_K_L ~4,57 GB; Q3_K_M ~4,24 GB. Hay que sumar el espacio para la cache KV, que crece con la ventana de 131.072 tokens.
- GPU recomendadas: NVIDIA Ampere o posteriores para el modelo base; NVFP4 requiere NVIDIA Blackwell (RTX Pro 6000, RTX 50-series, B200, B300) y soporte del motor de inferencia.
- GPU de consumo: Q4_K_M (5,2 GB) y Q3_K_M (4,24 GB) caben en GPUs de 8 GB de VRAM si se limita el contexto; Q5_K_M y Q6_K encajan en GPUs de 8-12 GB con contextos moderados.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con `-ngl 99` para descargar capas en GPU), transformers >=5.23.0 con `trust_remote_code=True`, vLLM y SGLang (`/v1/systemone` y `/v1/decisions`).
- Latencia y throughput: no disponibles en la informacion proporcionada. El modo `state_sees_no_questions` esta disenado para maximizar throughput al compartir la codificacion del estado entre preguntas.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos de decision estructurada en la informacion proporcionada. Como referencia interna, el propio modelo se distribuye en dos variantes de precision (BF16 y NVFP4) y en nueve cuantizaciones GGUF; la model card no incluye comparaciones con alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B (BF16) | 8,49B | 131.072 | OpenMDW 1.1 | BF16 |
| NVIDIA-Nemotron-3.5-Decision-8B (NVFP4) | 8,49B | 131.072 | OpenMDW 1.1 | NVFP4 |
| Este repositorio (GGUF) | 8,49B | 131.072 | OpenMDW 1.1 | GGUF (9 cuantizaciones) |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; cualquier uso fuera de decision estructurada requiere otro modelo.
- Los benchmarks publicados (Decision Index) se midieron con el hermano NVFP4 en modo de rendimiento, no con las cuantizaciones GGUF de este repositorio; el rendimiento de Q3 y Q4 puede degradarse.
- Las cuantizaciones bajas (Q3_K_M, Q3_K_L) estan marcadas por el autor como de calidad baja o "usable"; para produccion se recomienda Q5_K_M o superior.
- NVFP4 solo es aprovechable en hardware Blackwell con soporte del motor; en otras GPUs se usara BF16 o GGUF.
- Requiere `trust_remote_code=True` en transformers, lo que implica ejecutar codigo del repositorio.
- La model card no detalla sesgos conocidos ni tasas de alucinacion; al tratarse de un modelo de decision, el riesgo principal es la calibracion de probabilidades y la confianza en las opciones.
- El soporte multilingue esta declarado pero no cuantificado; el entrenamiento se describe como "ingles y multilingue" sin desglose.
- Restricciones de licencia: OpenMDW 1.1; deben revisarse sus terminos antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el empaquetado GGUF es de un tercero (prithivMLmods), no de NVIDIA; conviene validar la fidelidad de las cuantizaciones frente al BF16 oficial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/NVIDIA-Nemotron-3.5-Decision-8B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Backbone citado en la model card: `nvidia/Nemotron-Labs-Diffusion-8B` (referencia sin URL en la informacion disponible)
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo o demos adicionales.

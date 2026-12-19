# urakozz/NemoChonk-Nano-95B-A7B-Preview-W4A16-g64-AutoRound

## Resumen

NemoChonk-Nano-95B-A7B-Preview-W4A16-g64-AutoRound es una cuantizacion del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario urakozz en Hugging Face. Se trata de un checkpoint Mixture-of-Experts (MoE) de 95B parametros totales con 7B activos, segun indica el sufijo A7B de su nombre, en el que se han cuantizado a int4 las 224 proyecciones lineales de los 32 bloques gated-delta (wq, wk, wv, wo_gate, wo, w_decay y w_beta de cada bloque).

El modelo base ya se distribuye con sus expertos enrutados en MXFP4 y la mayoria de sus lineales en FP8; el grupo bf16 mas grande que un token lee son precisamente las proyecciones gated-delta, 3,9 GB. Esta version las sustituye por lineales int4 (1,06 GB) con esquema W4A16, grupo 64, simetrico y rotacion Hadamard de 128, dejando el resto de tensores byte a byte igual que el release. El checkpoint completo ocupa 60,4 GB frente a los 63,3 GB del original.

Su relevancia es doble: por un lado reduce el peso de la parte bf16 mas pesada del modelo; por otro, esta disenado especificamente para el motor de inferencia B70 (Intel Arc Pro B70 / B65), y ningun otro runtime lee los lineales int4 rotados junto con los tensores MXFP4 y FP8 del release tal cual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bloques gated-delta (arquitectura base de Mistral; detalles finos no disponibles) |
| Parametros totales | 95B (segun nombre del modelo) |
| Parametros activos | 7B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 int4 grupo 64 simetrico (AutoRound/GPTQ) en 224 lineales gated-delta; MXFP4 en expertos enrutados; FP8 en el resto de lineales segun el release |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors en layout consolidado de Mistral (consolidated-0000i-of-00005.safetensors, consolidated.safetensors.index.json, params.json, tekken.json) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95B parametros totales y 7B activos que combina expertos enrutados (distribuidos en MXFP4) con 32 bloques gated-delta cuyas proyecciones lineales (wq, wk, wv, wo_gate, wo, w_decay, w_beta) eran el mayor grupo bf16 leido por token. Esta version no reentrena el modelo: aplica AutoRound 0.18.0 (commit 15cf7e9b5ab2 mas dos commits locales: carga de dataset en cache y recomputo de expertos MoE) con esquema W4A16, grupo 64, simetrico, 400 iteraciones por bloque, batch 8 y semilla 42. Los bloques se ajustaron en orden, cada uno sobre la salida cuantizada del anterior, mediante una reimplementacion en PyTorch puro del codigo de serving de referencia de los creadores (commit 16916ca8d880), verificada bloque a bloque. La calibracion uso 960 secuencias de una mezcla documentada en nemochonk_gdn_recipe.json con las licencias de cada dataset.

La innovacion tecnica principal es la rotacion Hadamard previa a la cuantizacion: el peso almacenado es W' = W R, con R diagonal por bloques de 128 (H_128 / sqrt(128) en orden Sylvester) sobre la entrada. En tiempo de inferencia el runtime rota la activacion (x' = x R) antes del GEMM int4, y el peso desquantizado multiplicado por R^T recupera W. Las proyecciones wq, wk, wv, wo_gate, w_decay y w_beta comparten la rotacion de la entrada normalizada del bloque, mientras que wo lee la salida rotada de o_norm. El empaquetado es auto_round:auto_gptq sin act-order: qweight int32 [in/8, out] con 8 codigos por palabra, scales fp16 [in/64, out] y qzeros todos 0x77777777 (simetrico), con w = (q - 8) * scale. El export pasa una comprobacion estructural: el conjunto empaquetado y las escalas estan completos y cada peso desempaquetado, rotado de vuelta, queda a menos de 1,5 pasos int4 del release o recortado en un codigo extremo (error maximo sin recorte: 0,94 pasos).

## Capacidades

- Generacion de texto y razonamiento en el modelo base (capacidades heredadas del release de Mistral; no se detallan en la informacion disponible).
- Tool calling / function calling: el autor evalua llamadas a herramientas parseadas desde el formato `[TOOL_CALLS]name[ARGS]{json}` y validadas contra el esquema JSON de cada herramienta.
- Capacidad de agente multi-paso: inferida del soporte de tool calling y del formato de llamadas, aunque no se documenta explicitamente.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: no disponibles (no se mencionan modo thinking, vision ni audio).
- Cuantizacion selectiva: el modelo conserva los expertos MXFP4 y los lineales FP8 del release, y solo las proyecciones gated-delta pasan a int4.

## Casos de uso

- Serving en Intel Arc Pro B70 / B65: el caso de uso previsto por el autor es ejecutar este checkpoint en el motor B70, donde los lineales int4 rotados se leen junto con los tensores MXFP4 y FP8 del release. Es el unico runtime soportado segun la model card.
- Reduccion de huella de memoria en despliegues MoE: al pasar las proyecciones gated-delta de 3,9 GB en bf16 a 1,06 GB en int4, el checkpoint completo baja de 63,3 GB a 60,4 GB, lo que facilita encajar el modelo en nodos con memoria limitada.
- Evaluacion de cuantizacion de bajo rango en modelos recurrentes/hibridos: el autor publica metricas de KL y acuerdo top-1 frente al release, utiles para investigadores que estudian el impacto de int4 en el estado recurrente de los bloques gated-delta.
- Agentes con tool calling: el modelo mantiene 29/30 llamadas parseables y 29/30 validas contra esquema (frente a 29/29 del release) en 30 respuestas greedy con herramientas, por lo que es adecuado para pipelines de agentes que requieran llamadas a funciones estructuradas.
- Sustitucion de pesos en un servidor vLLM fork: el autor evalua el modelo sirviendolo con el fork de vLLM de los creadores, de modo que puede integrarse en infraestructura existente que ya sirva el release, siempre que el runtime soporte la rotacion Hadamard.
- Investigacion sobre rotaciones Hadamard en cuantizacion: el checkpoint sirve como referencia reproducible de un esquema W4A16 con rotacion de 128 y empaquetado auto_gptq sin act-order.

## Benchmarks y rendimiento

El autor no publica benchmarks clasicos (MMLU, HumanEval, GSM8K). Publica metricas de fidelidad frente al release, evaluadas en 64 muestras retenidas de la mezcla de calibracion (103.398 posiciones de siguiente token), sirviendo el release con el fork de vLLM de los creadores frente al mismo servidor con los lineales gated-delta sustituidos por los int4 (desquantizados y rotados de vuelta a bf16):

| Tokens | Posiciones | KL mean | KL p99 | Acuerdo top-1 |
|---|---|---|---|---|
| Respuestas del propio modelo | 55.018 | 0,0103 | 0,104 | 96,2 % |
| Texto de prompt (usuario, sistema, salida de herramienta) | 48.380 | 0,561 | 7,75 | 75,2 % |
| Todos | 103.398 | 0,268 | 5,50 | 86,4 % |

Suelo de ruido (release contra si mismo, mismas posiciones):

| Release contra si mismo | Posiciones | KL mean | KL p99 | Acuerdo top-1 |
|---|---|---|---|---|
| Respuestas del propio modelo | 55.018 | 0,0021 | 0,025 | 98,4 % |
| Texto de prompt | 48.380 | 0,324 | 6,22 | 83,7 % |
| Todos | 103.398 | 0,153 | 3,84 | 91,5 % |

Tool calls (30 respuestas greedy con herramientas):

| | Respuestas que llaman a herramienta | Llamadas | Parseables | Validas contra esquema | Respuestas con todas las llamadas validas |
|---|---|---|---|---|---|
| Release | 17/30 | 29 | 29 | 29 | 17 |
| Con lineales int4 | 18/30 | 30 | 29 | 29 | 17 |

El autor senala que en texto de prompt la distribucion es plana y el KL esta sobrestimado (se calcula con las top-100 log-probabilidades de cada lado), y que la mayor parte de la brecha en prompt es ruido entre ejecuciones; la diferencia atribuible a los lineales int4 es la distancia entre ambas tablas. Al desglosar por posicion, ambas tablas tienen la misma forma, por lo que el error int4 no se acumula a traves del estado recurrente. Reemplazar w_decay y w_beta int4 por los bf16 del release no cambia nada medible (respuestas: KL 0,0102, top-1 96,1 %).

## Requisitos de hardware

- VRAM estimada: el checkpoint completo pesa 60,4 GB; se necesita memoria suficiente para cargar los tensores MXFP4, FP8 e int4 del release, mas el coste de activaciones y KV cache (no cuantificado en la informacion disponible).
- GPU recomendadas: el autor indica que el modelo esta hecho para el motor B70 (Intel Arc Pro B70 / B65). La evaluacion de calidad se realizo en una H100 con el fork de vLLM de los creadores, ejecutando los lineales FP8 y MXFP4 con activaciones sin cuantizar.
- GPU de consumo: no disponible; no se menciona soporte en RTX 4090 u otras consumer.
- Opciones de despliegue: exclusivamente el motor B70 segun el autor ("no other runtime reads the rotated int4 linears beside the release's MXFP4 and FP8 tensors as is"). El fork de vLLM de los creadores se uso para la evaluacion, pero con los lineales int4 desquantizados y rotados de vuelta a bf16, no en su forma int4 nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| urakozz/NemoChonk-Nano-95B-A7B-Preview-W4A16-g64-AutoRound | 95B totales / 7B activos (segun nombre) | no disponible | int4 gated-delta + MXFP4 + FP8 | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas, 0 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (release) | 95B totales / 7B activos (segun nombre) | no disponible | MXFP4 expertos + FP8 lineales + bf16 gated-delta | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo release | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa es con el release original: este checkpoint reduce el peso de 63,3 GB a 60,4 GB y sustituye 3,9 GB de bf16 por 1,06 GB de int4, con un acuerdo top-1 del 96,2 % en las respuestas del propio modelo y KL 0,0103 frente al release (suelo de ruido 0,0021). No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad de runtime muy restringida: solo el motor B70 (Intel Arc Pro B70 / B65) lee los lineales int4 rotados junto con los tensores MXFP4 y FP8 del release; otros runtimes no pueden cargar el checkpoint tal cual.
- Los pesos int4 estan pre-rotados con Hadamard de 128; cualquier runtime debe rotar la activacion antes del GEMM int4 y aplicar R^T al desquantizar, o los resultados seran incorrectos.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" con terminos propios; deben revisarse antes de uso comercial.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base es un LLM y el autor no publica evaluaciones de factualidad.
- En texto de prompt (no generado por el modelo) el acuerdo top-1 baja al 75,2 % frente al release, aunque el autor atribuye la mayor parte de la brecha a ruido entre ejecuciones del propio release.
- Las metricas de calidad se obtuvieron con los lineales int4 desquantizados y rotados a bf16 en H100, no con la ruta int4 nativa del motor B70, por lo que el rendimiento en produccion con int4 nativo no esta medido en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint reciente (creado el 19 de diciembre de 2026) sin validacion de la comunidad.
- Idiomas soportados, longitud de contexto y sesgos conocidos: no disponibles en la informacion proporcionada.
- El fork de vLLM usado en la evaluacion no es bit-reproducible entre ejecuciones, lo que introduce ruido en cualquier comparacion.

## Enlaces

- Hugging Face: https://huggingface.co/urakozz/NemoChonk-Nano-95B-A7B-Preview-W4A16-g64-AutoRound
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de AutoRound: https://github.com/intel/auto-round (referenciado en la model card, commit 15cf7e9b5ab2)
- Fork de vLLM de los creadores: no disponible como URL en la informacion proporcionada (commit 16916ca8d880 citado en la model card)

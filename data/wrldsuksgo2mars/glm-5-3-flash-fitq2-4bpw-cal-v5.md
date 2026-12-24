# wrldsuksgo2mars/GLM-5.3-Flash-FITQ2-4bpw-cal-v5

## Resumen

GLM-5.3-Flash-FITQ2-4bpw-cal-v5 es una cuantizacion de 4 bits del modelo zai-org/GLM-5.3-Flash-BF16, un transformer de tipo mixture-of-experts (MoE) con torre de vision y capacidad image-text-to-text. La publica el usuario wrldsuksgo2mars y no es un modelo entrenado desde cero, sino un checkpoint derivado: mantiene la arquitectura y los pesos del modelo base, recomprimidos con el esquema FITQ 2.0 que desarrolla el proyecto cuteafd.

El checkpoint empaqueta 43.573.676.014 parametros en 45 shards de safetensors que suman 163.432.284.516 bytes (152,2 GiB). El objetivo de la cuantizacion es reducir el coste de despliegue del modelo BF16 manteniendo una fidelidad alta: el reparto adaptativo de anchos de codigo da una media de 4,0046 bits por peso ponderados y 3,9389 bpw en los expertos enrutados, con anchos que van de `fq2p5` a `fq6` segun la sensibilidad de cada matriz.

Es relevante ahora porque muestra un caso extremo de especializacion del ecosistema de cuantizacion: el modelo no es cargable con Transformers, vLLM ni llama.cpp, sino unicamente con el loader FITQ 2.0 de cuteafd, que interpreta codigos trellis empaquetados descritos en `fitq_manifest.json`. Sirve como referencia tecnica para estudios de cuantizacion de MoE con torre de vision congelada en BF16, pero no es un checkpoint de produccion en el momento de su publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts con 42 capas MoE (3-44), capa MTP empaquetada (45), nucleo denso y torre de vision |
| Parametros totales | 43.573.676.014 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 (fq2p5, fq3, fq3p5, fq4, fq4p5, fq5, fq6), plain8, int8row para embeddings; torre de vision en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (45 shards) con manifiesto FITQ 2.0 (`fitq_manifest.json`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo MoE multimodal: 42 capas de expertos enrutados (capas 3 a 44) con 288 expertos por capa, cada uno con matrices gate/up/down, lo que totaliza 37.152 matrices de expertos, mas una capa MTP (multi-token prediction) empaquetada en la posicion 45 con 864 matrices de expertos adicionales. El nucleo denso tiene 322 matrices lineales y una matriz `lm_head`, a los que se anaden routers, normas y otros tensores nativos (947 tensores en total). La torre de vision se conserva exacta en BF16 (347 tensores, 124 matrices lineales marcadas como exactas). El embedding de tokens tiene forma [154880, 4096] y se cuantiza con `int8row` (filas de 8 bits con escalas FP16 por fila).

La cuantizacion se realizo con la herramienta cuteafd MCQ en el commit 33dbf9cc0e41 y el codificador FITQ 2.0 de tpurtell/GPTQModel en el commit bc982122b6f7. El mapa de anchos tiene `target_bpw` 4,0, `blended_bpw` 4,004626, `expert_bpw` 3,938873 y `max_layer_codes` 3; el reparto por capas asigna `fq3p5`/`fq4`/`fq4p5` a las capas 3-4, 7, 19-30 y 33-35; `fq4`/`fq4p5`/`fq5` a las capas 5-6 y 8-18; `fq3`/`fq3p5`/`fq4` a las capas 31-32, 36-41 y 44; `fq2p5`/`fq3`/`fq3p5` a las capas 42-43; y `fq4` uniforme a la capa MTP 45. El nucleo denso usa `fq6` (196 matrices, incluida `lm_head`) y `plain8` (127 matrices).

La calibracion se hizo sobre el dataset publico `wrldsuksgo2mars/agentic-quant-panel-v5` en el commit daf732cd9b1e, con 2.322 registros y 1.894.806 tokens repartidos en ocho dominios: chat (620 registros, 262.132 tokens), code (40 registros, 293.889 tokens), exam (259 registros, 228.261 tokens), long_context (10 registros, 222.313 tokens), multilingual (676 registros, 217.413 tokens), raw (197 registros, 162.207 tokens), structured (366 registros, 239.721 tokens) y tools (154 registros, 268.870 tokens). Las matrices cuantizadas emplean una rotacion de ancho 128 (`format.rotation=128`, `tile_order=input_major`), con 237 registros de signo de entrada (`block=128`) y escalas de fila en FP32. Los contratos numericos del proceso son `fp32-products-k128-fp64-sum-fp32-storage-v1` para la covarianza, `smooth-bayesian-global-prior-all-stages-v5` para el blend de Hessian, `native-gamma-linear-all-stages-v2` para la ponderacion de expertos, `natural-corpus-with-global-prior-v4` para el orden de filas, `expert-ascending-index-add-fp32-v1` para el orden de suma y 32.768 muestras previas por experto. El autor no documenta en la ficha datos de entrenamiento del modelo base ni si hubo RLHF o DPO en su entrenamiento original.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat propia (`chat_template.jinja`) que admite `add_generation_prompt`, `date_string` y `reasoning_effort`.
- Razonamiento: el modelo base es de tipo thinking y la plantilla incluye el parametro `reasoning_effort`, aunque el checkpoint cuantizado usa etiquetas think que se emiten como parte de la salida.
- Vision: el pipeline es image-text-to-text y la torre de vision se conserva exacta en BF16, por lo que las capacidades de comprension de imagen del modelo base deberian mantener una fidelidad alta.
- Generacion de codigo y matemematicas: el dataset de calibracion incluye dominios code y exam como proxies, aunque no hay resultados de evaluacion publicados para el checkpoint.
- Tool calling y function calling: el dataset de calibracion incluye 154 registros del dominio tools, pero la ficha no documenta evaluacion de tool calling en el modelo cuantizado.
- Razonamiento multi-paso y agentes: implicito en el modelo base GLM-5.3-Flash; no hay evaluaciones publicadas para este checkpoint.
- MTP (multi-token prediction): la capa 45 se mantiene cuantizada con `fq4` y permite el entrenamiento/inferencia con prediccion multi-token del modelo base.
- Multilingue: la calibracion incluye 676 registros multilingues, pero el Hub no lista idiomas disponibles para este modelo.

## Casos de uso

- Investigacion en cuantizacion de MoE: usar el checkpoint como referencia para medir el impacto de un reparto adaptativo de anchos (fq2p5-fq6) frente a cuantizaciones uniformes de 4 bits en un modelo de mas de 43.000 millones de parametros, comparando los errores por modulo que el autor publica en `per-module-errors.csv`.
- Servido multimodal en CuteAFD: integrar el checkpoint como backend de un pipeline image-text-to-text cuando ya se dispone de la infraestructura CuteAFD y se quiere reducir el peso en disco frente a la version BF16 (152,2 GiB frente al original).
- Evaluacion de sesgos en VLMs grandes: los anchos `fq2p5`/`fq3` en las capas 42-43 permiten estudiar como la perdida de precision en capas profundas afecta a tareas de razonamiento visual y conclusiones sobre el texto generado.
- Validacion de calibracion por dominio: el dataset `agentic-quant-panel-v5` cubre chat, code, exam, long_context, multilingual, raw y structured; permite reproducir el experimento con otros corpus y comparar los errores por modulo reportados.
- Baseline de referencia en benchmark de inferencia cuantizada: una vez el autor publique los resultados de fidelidad (marcados como pendientes), este checkpoint servira como caso de estudio de compromiso entre bpw y precision en modelos MoE con torre de vision.
- Desarrollo de loaders FITQ 2.0: el repo incluye `fitq_manifest.json` (39.007 registros de tensores, `weights_sha256` 699cba74c5e2), `cuteafd.json` y `reply-ref-00001-of-00001.safetensors` (medias de entrada de down-projection por capa, 42 capas, F32), utiles para probar implementaciones nuevas del loader o de la rotacion de ancho 128.
- Reproducibilidad de senales de cuantizacion: los 237 registros de signo de entrada (`block=128`) y el archivo de referencia de reply permiten auditar si un runtime externo interpreta los codigos trellis igual que CuteAFD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los "fidelity benchmarks" y el servido en vivo en CuteAFD estan pendientes y se anadiran en una version posterior.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 163.432.284.516 bytes (152,2 GiB) sin el README. Para carga en memoria debe preverse al menos ~152-160 GiB de VRAM o RAM de sistema si se descarga por capas; no hay datos de picos de memoria activa.
- GPU recomendadas: no hay datos del autor. Por el tamano del paquete, orientativamente requiere un nodo multi-GPU de gran memoria (clase H100 80 GB, A100 80 GB o B200) para alojarlo entero; cualquier configuracion con menos de ~160 GB de memoria agregada exigira offload o carga selectiva.
- Caben en consumer GPU: no. Ni una RTX 4090 (24 GB) ni una RTX 5090 (32 GB) pueden alojar el conjunto completo; solo cabrian capas sueltas si se implementa un loader con sharding manual.
- Opciones de despliegue: exclusivamente CuteAFD con el loader FITQ 2.0, referenciado en https://github.com/tpurtell/cuteafd. Transformers, vLLM, llama.cpp, Ollama y TGI no pueden cargar el repositorio directamente porque los pesos no estan en un formato compatible.
- Latencia y throughput: no disponibles. El autor marca el servido en vivo como pendiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Runtime |
|---|---|---|---|---|---|
| GLM-5.3-Flash-FITQ2-4bpw-cal-v5 (este) | 43.573.676.014 | no disponible | MIT | safetensors + manifest FITQ 2.0 | solo CuteAFD |
| zai-org/GLM-5.3-Flash-BF16 (base) | no disponible en la ficha | no disponible | MIT (segun license_link del repo base) | safetensors BF16 | Transformers, vLLM (segun repo base) |
| Cuantizaciones GGUF / EXL3 del modelo base | no disponible | no disponible | no disponible | GGUF, exl3 | llama.cpp, EXL3 |

La comparativa con otras cuantizaciones de 4 bits del mismo modelo base no esta disponible en la informacion proporcionada: el repo no enlaza a alternativas GGUF, AWQ, GPTQ ni EXL3 del mismo GLM-5.3-Flash.

## Limitaciones y advertencias

- El checkpoint no es cargable con Transformers, vLLM, llama.cpp, Ollama, TGI ni ningun runtime estandar. Solo funciona con el loader FITQ 2.0 de CuteAFD y los archivos `fitq_manifest.json` y `cuteafd.json`; cualquier intento con otro runtime fallara.
- Los procesos de cuantizacion dependen de contratos numericos muy especificos (covarianza fp32 con sumas fp64, blend de Hessian smooth-bayesian-global-prior v5, suma por indice ascendente de expertos); un runtime propio debe replicarlos exactamente o los resultados diferiran.
- No hay evaluaciones de fidelidad ni benchmarks publicados; el autor marca los benchmarks como pendientes, por lo que no existe evidencia objetiva de la perdida de precision frente al modelo base BF16.
- El reparto asigna codigos `fq2p5` a las capas 42-43 y `fq3` a las capas 31-32, 36-41 y 44; es previsible una mayor degradacion en esas capas que el autor no ha medido todavia.
- La torre de vision se mantiene en BF16 exacto, mientras que el resto del modelo esta cuantizado; la mezcla de precisiones puede requerir mas memoria de la estimada por el tamaño del paquete cuando se procesan imagenes.
- La licencia MIT proviene de la del modelo base (`license_link` apunta a zai-org/GLM-5.3-Flash-BF16); el uso comercial debe atenerse al texto de esa licencia, no a resumenes externos.
- El modelo no publica lista de idiomas soportados en el Hub; la calibracion cubre 676 registros multilingues, pero no hay evaluacion por idioma.
- La calibracion se realizo con 2.322 registros y 1,9 millones de tokens y el dominio long_context solo tiene 10 registros (222.313 tokens); la fidelidad en contextos largos no esta medida.
- El repo no documenta datos de entrenamiento del modelo base, sesgos conocidos ni tasas de alucinacion; hay que remitirse a la ficha del modelo base para esos datos.
- El modelo usa etiquetas think en la generacion; los clientes que consuman las salidas deben parsearlas correctamente para separar razonamiento y respuesta final.
- Las descargas y likes son 0 en el momento de la consulta y el repo se creo el 24 de diciembre de 2026; no hay senales de uso en comunidad ni de mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/GLM-5.3-Flash-FITQ2-4bpw-cal-v5
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16/blob/a5b45eb41df6402735dedc900be14a42e8d5e538/LICENSE
- Dataset de calibracion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v5
- Runtime CuteAFD: https://github.com/tpurtell/cuteafd
- Codificador FITQ 2.0 (fork de GPTQModel): https://github.com/tpurtell/GPTQModel

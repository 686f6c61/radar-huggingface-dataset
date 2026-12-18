# ricdomolm/mochi-sft-lora

## Resumen

Mochi SFT LoRA es un conjunto de adaptadores LoRA de ajuste supervisado (SFT) para el modelo base Marin-Mochi-535B-A23B, un modelo de mezcla de expertos (MoE) de 535.000 millones de parametros totales y 23.000 millones activos, desarrollado por open-athena. El repositorio, publicado por ricdomolm, contiene dos adaptadores completos (uno tras 6.000 millones de tokens de SFT y otro tras 2.000 millones adicionales sobre otros datos, 8.000 millones en total) y una cabeza de prediccion multi-token (MTP) opcional que acelera la inferencia.

El ajuste se ha realizado sobre el dataset sintetico `ricdomolm/deepseek-synthetic` y esta orientado a agentes y razonamiento, con soporte de tool calling y modo de razonamiento mediante etiquetas think. Los adaptadores no pueden cargarse como LoRA convencional en vLLM ni PEFT: incorporan factores por experto y un reescalado que preserva la norma, por lo que deben fusionarse con los pesos base antes de servir el modelo.

Su relevancia radica en que ofrece una receta reproducible de SFT y despliegue para un MoE de gran escala con cuantizacion NVFP4 por experto, cache KV en FP8 con offloading a CPU y decodificacion especulativa mediante MTP, todo integrado en un fork especifico de vLLM mantenido por la comunidad Marin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (grug_moe) sobre transformer, con atencion lineal y mamba mixer segun los ops de compilacion del fork de vLLM |
| Parametros totales | 535.000 millones (modelo base) |
| Parametros activos | 23.000 millones (modelo base) |
| Longitud de contexto | Hasta 131.072 tokens en entrenamiento; `--max-model-len 132000` en el ejemplo de servicio |
| Tipos de cuantizacion | NVFP4 (por experto, recomendado), MXFP8 (por experto), FP8 para cache KV y para la cabeza MTP; pesos base en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (adaptadores BF16); el merge produce un checkpoint BF16 con los nombres y shards del base |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tamano del repo | 140,6 GB |
| Adaptador `6b/` | 48 GB (SFT sobre 6.000 millones de tokens, BF16) |
| Adaptador `6b-plus-2b/` | 92 GB (8.000 millones de tokens en total, BF16) |
| Cabeza MTP `mtp-head/` | 0,8 GB |
| Modelo base | open-athena/Marin-Mochi-535B-A23B, revision `step-393491` |
| Dataset de SFT | ricdomolm/deepseek-synthetic |
| Libreria declarada | vLLM (fork de Marin) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 535.000 millones de parametros con 23.000 millones activos por token. La configuracion de servicio del fork de vLLM referencia operadores especificos de esta arquitectura (`grug_moe_short_conv`, `mamba_mixer2`, `linear_attention`, `unified_mla_attention_with_output`), lo que indica una arquitectura hibrida que combina atencion con capas de tipo mamba y atencion lineal, ademas de convoluciones cortas dentro del bloque MoE. El router se ejecuta en BF16 (`router_bf16: true`) y existe una opcion de fusion de rutado y de convolucion corta.

El entrenamiento consiste en dos fases de SFT sobre el checkpoint base `step-393491`: primero 6.000 millones de tokens y despues 2.000 millones adicionales sobre datos distintos, para un total de 8.000 millones. El dataset utilizado es `ricdomolm/deepseek-synthetic`. La model card no detalla la composicion del dataset ni si hubo RLHF o DPO; solo indica que el ajuste esta orientado a agentes y razonamiento. Se entreno con contextos de hasta 131.072 tokens.

Como innovacion destacable, el repositorio incluye una cabeza MTP (multi-token prediction) entrenada sobre el adaptador de 6.000 millones de tokens, que se usa como modelo borrador en decodificacion especulativa con 3 tokens especulativos, muestreo greedy en el borrador y rechazo estandar. La model card indica que la cabeza MTP cambia la velocidad pero no la distribucion muestreada. Tambien se proporciona `kv_scales.json` con escalas para la cache KV en FP8 y un parser propio (`snowball_parser.py`) para razonamiento y tool calls en vLLM.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat propia (`chat_template.jinja`).
- Modo de razonamiento: el modelo emite su cadena de razonamiento en un campo separado de la respuesta, gestionado por el parser `snowball` de vLLM (etiquetas think).
- Tool calling y function calling: soporte nativo con `--enable-auto-tool-choice` y parser `snowball`.
- Orientado a agentes: la model card menciona explicitamente el escenario de agentes multi-turno, con recomendacion de fijar cada sesion a una GPU para no perder el prefix caching entre turnos.
- Contexto largo de hasta 131.072 tokens, adecuado para conversaciones multi-turno y documentos extensos.
- Decodificacion especulativa mediante cabeza MTP opcional para reducir latencia.
- Capacidades multilingues: solo ingles declarado.
- No se declaran capacidades de vision, audio ni generacion de imagenes.

## Casos de uso

- Agentes conversacionales multi-turno: el modelo puede mantener sesiones largas gracias a su ventana de 131.072 tokens y al prefix caching de vLLM; la model card recomienda fijar cada sesion a una GPU con la cabecera `X-data-parallel-rank` para conservar la cache entre turnos.
- Automatizacion con tool calling: integrable en pipelines donde el modelo decide que funcion invocar (APIs, bases de datos, busquedas) gracias al parser `snowball` y a `--enable-auto-tool-choice`.
- Razonamiento paso a paso en tareas complejas: el modo de razonamiento separa la traza interna de la respuesta final, lo que facilita auditar el proceso en aplicaciones de analisis o resolucion de problemas.
- Asistentes de codigo y soporte tecnico en ingles: el ajuste sobre datos sinteticos orientados a razonamiento y agentes lo hace adecuado para tareas de generacion y explicacion de codigo, aunque no se publican benchmarks que lo confirmen.
- Servicio de alto rendimiento con cuantizacion agresiva: con NVFP4 por experto, cache KV en FP8 y offloading de 160 GiB de KV a CPU por GPU, puede desplegarse en 4x B200 con data parallelism 4 y expert parallelism para servir hasta 64 secuencias concurrentes.
- Evaluacion de tecnicas de decodificacion especulativa: la cabeza MTP incluida permite medir el impacto de la especulacion (3 tokens) sobre latencia sin cambiar la distribucion de muestreo, util en experimentos de serving.
- Fine-tuning posterior sobre el modelo fusionado: el script `merge.py` produce un checkpoint BF16 estandar con los nombres de tensor del base, que puede servir como punto de partida para nuevos ajustes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una prueba funcional de humo (pregunta "How many primes are there below 100?" con respuesta esperada 25) y no reporta MMLU, HumanEval, GSM8K ni metricas comparativas.

## Requisitos de hardware

- Inferencia: la model card indica que se necesitan 4x B200 para servir el modelo fusionado. El checkpoint base ocupa 1,07 TB en disco y cada modelo fusionado otros 1,07 TB.
- Memoria: con cuantizacion NVFP4 por experto y cache KV en FP8, el ejemplo usa `--gpu-memory-utilization 0.93` y `--kv-offloading-size 160`, que fija 160 GiB de memoria host por GPU para la cache KV.
- Alternativa de precision: con MXFP8 por experto se recomienda `--gpu-memory-utilization 0.965` y `--max-num-seqs 16`, ya que deja menos espacio para cache KV.
- No cabe en GPU de consumo (RTX 4090, etc.): el modelo base tiene 535.000 millones de parametros y requiere un nodo multi-GPU de clase数据中心 (4x B200).
- Proceso de merge: solo CPU, con `torch` y `numpy`; aproximadamente 40 minutos con 32 CPUs y 240 GB de RAM. Se puede reducir `--workers` con menos memoria y usar `--resume` tras interrupciones.
- Despliegue: exclusivamente mediante el fork de Marin de vLLM (PR #146, que incluye #144), con tensor parallelism 1, data parallelism 4, expert parallelism, backend all2all `flashinfer_nvlink_one_sided` y compilacion con CUDA graphs `FULL_AND_PIECEWISE`.
- Latencia y throughput: no se publican cifras concretas; la cabeza MTP con 3 tokens especulativos esta pensada para mejorar la velocidad de servicio, pero no se cuantifica la mejora.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a otros MoE de gran escala. Los datos de los modelos alternativos no estan en la informacion proporcionada, asi que se indican solo los del modelo descrito.

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Marin-Mochi-535B-A23B + SFT LoRA (este) | 535B / 23B | 131.072 tokens | openmdw-1.1 | Hugging Face, requiere fork de vLLM |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los adaptadores no se pueden cargar como LoRA en vLLM ni PEFT: incluyen factores por experto y un reescalado que preserva la norma, y el fork de Marin no soporta LoRA para esta arquitectura. Es obligatorio fusionarlos con `merge.py` antes de servir.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas de razonamiento, codigo o matematicas no esta verificado mas alla de la prueba de humo.
- Riesgo de alucinacion no cuantificado: al ser un modelo de 535B ajustado con datos sinteticos, no hay evaluaciones de fidelidad factual en la informacion disponible.
- Requisitos de hardware muy elevados (4x B200, 1,07 TB de disco por checkpoint), lo que limita su uso a entornos de investigacion o produccion con infraestructura de clase数据中心.
- El despliegue depende de un fork especifico de vLLM (PR #146) y de opciones de configuracion no estandar (`grugmoe`, `snowball`); cambios en el fork pueden romper la receta.
- La cabeza MTP es opcional y solo se entreno sobre el adaptador de 6.000 millones de tokens; no hay datos de su comportamiento con el adaptador de 8.000 millones.
- La licencia openmdw-1.1 debe revisarse para uso comercial; la model card no detalla restricciones adicionales.
- El muestreo recomendado es temperature 1.0 y top_p 0.95; desviarse puede degradar la calidad, segun la model card.
- Sesgos conocidos: no se documentan en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ricdomolm/mochi-sft-lora
- Modelo base: https://huggingface.co/open-athena/Marin-Mochi-535B-A23B
- Fork de vLLM de Marin: https://github.com/marin-community/vllm
- PR #146 (cabeza MTP): https://github.com/marin-community/vllm/pull/146
- PR #144 (cuantizacion por experto y opciones grugmoe): https://github.com/marin-community/vllm/pull/144
- PR #145 (fijacion de sesiones y reutilizacion de cache): https://github.com/marin-community/vllm/pull/145
- Dataset de SFT: https://huggingface.co/datasets/ricdomolm/deepseek-synthetic

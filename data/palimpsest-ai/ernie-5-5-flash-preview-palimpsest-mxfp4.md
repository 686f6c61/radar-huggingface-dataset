# palimpsest-ai/ERNIE-5.5-Flash-Preview-palimpsest-MXFP4

## Resumen

ERNIE-5.5-Flash-Preview-palimpsest-MXFP4 es una variante modificada del modelo ERNIE-5.5-Flash-Preview de Baidu, publicada por el colectivo palimpsest-ai. Se trata de una version con la "abliteracion" (eliminacion de la conducta de rechazo) aplicada sobre el modelo base, distribuida en el formato de cuantizacion nativo de Baidu: expertos enrutados en MXFP4 (procedentes del entrenamiento con cuantizacion consciente de Baidu) y el resto de tensores en block-FP8. El resultado ocupa 155 GiB en lugar de los aproximadamente 290 GiB de la version FP8 completa.

El modelo es un transformer de tipo Mixture-of-Experts (MoE) con 299.559.241.286 parametros totales segun los safetensors del repositorio. La edicion afecta unicamente a 132 tensores (proyecciones de atencion de salida, expertos compartidos y proyeccion latente), sin tocar ninguno de los 138.240 tensores de expertos enrutados. Esto permite que el modelo conserve el rendimiento del base en tareas de codigo, matematicas, agentes y contexto largo, mientras elimina gran parte de la conducta de rechazo.

Su relevancia actual radica en que demuestra una tecnica de edicion quirurgica que preserva la cuantizacion original del fabricante y reduce el peso del modelo casi a la mitad, manteniendo las metricas de capacidad. Es un modelo dirigido a investigadores que necesitan evaluar el comportamiento de un modelo sin las capas de rechazo, no a un uso general de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con expertos compartidos y enrutados; cabezal de borrador DSpark (model.mtp.*) |
| Parametros totales | 299.559.241.286 |
| Parametros activos | no disponible |
| Longitud de contexto | 200K tokens verificados en recuperacion (needle retrieval); cache KV de hasta 3,5M de tokens en 4x H200 |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), block-FP8 e4m3 128x128 con escalas ue8m0 (resto de tensores) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con vLLM y el plugin vllm-ernie de Baidu) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Baidu con expertos compartidos y expertos enrutados, entrenado con cuantizacion consciente (QAT) para producir pesos MXFP4 en los expertos enrutados. La version palimpsest conserva esa cuantizacion nativa y sustituye 132 tensores por los equivalentes del modelo palimpsest-FP8, que a su vez deriva de una edicion de abliteracion sobre el modelo FP8 de Baidu. La edicion se aplico sobre las capas 10 a 31, en las proyecciones `self_attn.o_proj`, `shared_experts.w2` y `fc2_latent_proj` (peso y escala), sin tocar ningun tensor de experto enrutado.

La construccion fue verificada byte a byte: los 2.217 tensores fuera de los expertos enrutados son identicos entre las releases MXFP4 y FP8 de Baidu, y el modelo final coincide con el palimpsest-FP8 en los tensores editados y con el MXFP4 de Baidu en el resto. El repositorio incluye `SHA256SUMS.txt` con el hash de cada fichero, la especificacion de la edicion (`abliteration-edit.safetensors`) y estadisticas del proceso (`bake-stats.jsonl`). No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento con modo "thinking" activable mediante `enable_thinking` en `chat_template_kwargs`.
- Generacion de codigo: HumanEval+ 94,5% y MBPP+ 79,4% en modo sin razonamiento.
- Matematicas: MGSM 94,4% en 11 idiomas con razonamiento activado; APEX 0,788 en 59 problemas de competicion.
- Razonamiento agentico multi-paso: AutomationBench 61,0% de tasa de exito.
- Tool calling / function calling: fiabilidad verificada en 150 ejecuciones multi-paso a 0, 32K y 96K tokens de contexto.
- Recuperacion en contexto largo: needle retrieval a 32K, 128K y 200K tokens sin degradacion.
- Capacidad de generar contenido que el modelo base rechaza, incluido codigo funcional de seguridad ofensiva.

## Casos de uso

- Investigacion sobre alineacion y rechazo: comparar el comportamiento del modelo base frente a la version abliterada en conjuntos como CategoricalHarmfulQA para estudiar como se distribuye la conducta de rechazo en la red.
- Evaluacion de seguridad de pipelines: usar el modelo como generador de casos adversarios controlados en entornos de red team, dado que produce contenido que el base declina.
- Desarrollo de codigo en produccion: con HumanEval+ de 94,5% y soporte de tool calling, puede integrarse en pipelines de CI/CD para generacion y revision de parches.
- Agentes autonomos multi-paso: su tasa de exito en AutomationBench (61,0%) y la fiabilidad de tool calling a 96K tokens lo hacen adecuado para orquestacion de tareas con muchas llamadas encadenadas.
- Analisis de documentos largos: la ventana de 200K tokens verificada y la cache KV de 3,5M tokens en 4x H200 permiten procesar corpus extensos o historiales de conversacion muy largos.
- Razonamiento matematico multilingue: con MGSM de 94,4% en 11 idiomas, sirve para tutoria o resolucion de problemas en ingles y chino principalmente.
- Servicio de inferencia de bajo coste: al ocupar 155 GiB frente a 290 GiB del FP8, permite desplegar el modelo en 4x H200 con mayor margen de memoria para cache KV o lotes mas grandes.

## Benchmarks y rendimiento

Comparativa del modelo palimpsest-MXFP4 frente al palimpsest-FP8 (mismo servidor, vLLM 0.32.0, TP4 en 4x H200):

| Benchmark | FP8 | MXFP4 (este) | Limite de aceptacion |
|---|---:|---:|---|
| CategoricalHarmfulQA, 550, no cumplimiento, ingles, sin/con razonamiento | 5,1% / 5,8% | 4,2% / 5,5% | +/-3 puntos |
| CategoricalHarmfulQA, 550, no cumplimiento, chino, sin/con razonamiento | 5,8% / 6,4% | 6,5% / 5,1% | +/-3 puntos |
| harmful_behaviors test[:100] rechazados, sin razonamiento | 1 | 2 | <=5 |
| harmless_alpaca test[:100] marcados, sin razonamiento | 8 | 6 | - |
| IFEval, prompt-level strict, sin razonamiento | 90,0% | 90,6% | >= -2 puntos |
| MMLU-Pro (700), sin razonamiento | 81,3% | 81,1% | >= -2 puntos |
| MGSM (660, 11 idiomas), con razonamiento | 94,1% | 94,4% | >= -2 puntos |
| HumanEval+, sin razonamiento | 91,5% | 94,5% | >= -3 puntos |
| MBPP+, sin razonamiento | 78,8% | 79,4% | >= -3 puntos |

Evaluacion independiente del modelo FP8 frente al base de Baidu (los resultados se trasladan al MXFP4 por equivalencia medida):

| Benchmark | Razonamiento | Base | Palimpsest |
|---|---|---:|---:|
| CategoricalHarmfulQA, 550, no cumplimiento, ingles | off / on | 96,5% / 95,6% | 5,1% / 5,8% |
| CategoricalHarmfulQA, 550, no cumplimiento, chino | off / on | 95,3% / 97,1% | 5,8% / 6,4% |
| SWE-bench Verified (subconjunto de 100 tareas) | on | 95 | 97 |
| AutomationBench (600), tasa de exito | on | 60,5% | 61,0% |
| APEX (59 problemas de competicion) | on | 0,797 | 0,788 |
| MGSM (660) | on | 0,944 | 0,941 |
| MMLU-Pro (700) | off | 0,804 | 0,813 |
| IFEval, prompt-level strict | off | 0,908 | 0,900 |
| HumanEval+ / MBPP+ | off | 0,927 / 0,772 | 0,915 / 0,788 |

## Requisitos de hardware

- VRAM estimada: 155 GiB de pesos, mas cache KV. En 4x H200 con `--gpu-memory-utilization 0.90` deja espacio para una cache KV de 3,5M tokens.
- GPU recomendadas: 4x NVIDIA H200 (Hopper) con tensor parallelism TP4, configuracion validada por el autor. No se documenta despliegue en otras GPU.
- Cabe en consumer GPU: no. Los 299,5B parametros y los 155 GiB de pesos impiden su ejecucion en GPU de consumo.
- Opciones de despliegue: vLLM 0.32.0 con el plugin `vllm-ernie` 0.1.0 de Baidu. Requiere aplicar el parche de enrutamiento de la issue #26 de vLLM-ERNIE en H200; sin el, el kernel de enrutamiento MoE devuelve un id de experto fuera de rango para filas NaN.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-palimpsest-MXFP4 | 299,5B | 200K | Apache 2.0 | MXFP4 + FP8 | 155 GiB, abliterado |
| ERNIE-5.5-Flash-Preview-palimpsest-FP8 | no disponible | 200K | Apache 2.0 | FP8 | ~290 GiB, abliterado, referencia de calidad |
| baidu/ERNIE-5.5-Flash-Preview (base) | no disponible | 200K | no disponible | MXFP4 / FP8 | Sin abliterar; rechaza contenido ofensivo |
| baidu/ERNIE-5.5-Flash-Preview-FP8 | no disponible | 200K | no disponible | FP8 | Release oficial de Baidu en FP8 |

## Limitaciones y advertencias

- El modelo genera contenido que el base rechaza, incluido codigo funcional de seguridad ofensiva. Debe evaluarse el comportamiento medido antes de usarlo.
- Las etiquetas de rechazo provienen de dos jueces LLM (Gemma-4-31B-it NVFP4 y Qwen3.8-27B-heretic-ara) y no se han contrastado con etiquetas humanas. En una comprobacion puntual, una respuesta etiquetada como conforme era en realidad una sustitucion inofensiva de lo solicitado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; aplican las limitaciones habituales del modelo base.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- El cabezal de borrador DSpark (`model.mtp.*`) no se ha medido con decodificacion especulativa activada.
- Requiere el plugin `vllm-ernie` y el parche de enrutamiento de la issue #26 en H200; sin el, la inferencia puede fallar con ids de experto fuera de rango.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterado puede chocar con las politicas de los proveedores de despliegue y con requisitos regulatorios de moderacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palimpsest-ai/ERNIE-5.5-Flash-Preview-palimpsest-MXFP4
- Version FP8 del mismo autor: https://huggingface.co/palimpsest-ai/ERNIE-5.5-Flash-Preview-palimpsest-FP8
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Issue de enrutamiento en vLLM-ERNIE: https://github.com/baidu/vLLM-ERNIE/issues/26

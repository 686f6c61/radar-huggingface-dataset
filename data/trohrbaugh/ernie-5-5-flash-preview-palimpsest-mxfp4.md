# trohrbaugh/ERNIE-5.5-Flash-Preview-palimpsest-MXFP4

## Resumen

ERNIE-5.5-Flash-Preview-palimpsest-MXFP4 es una variante modificada del modelo ERNIE-5.5-Flash-Preview de Baidu, publicada por el usuario trohrbaugh bajo licencia Apache 2.0. Se trata de una version con la capacidad de rechazo (refusal) ablacionada mediante la tecnica conocida como abliteration, manteniendo el formato de pesos original de Baidu: los expertos enrutados en MXFP4 (procedentes del entrenamiento con cuantizacion consciente de Baidu) y el resto de tensores en block-FP8. El resultado ocupa 155 GiB frente a los aproximadamente 290 GiB de la version FP8 completa.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 299.559.241.286 parametros totales, disenado para generacion de texto, razonamiento, codigo y tareas de agente. Soporta exclusivamente ingles y chino, y esta pensado para servirse con vLLM junto con el plugin `vllm-ernie` de Baidu. La modificacion afecta unicamente a 132 tensores (proyecciones de atencion y expertos compartidos en las capas 10 a 31), sin tocar ninguno de los 138.240 tensores de expertos enrutados.

La relevancia de esta ficha radica en que documenta un caso de ablacion de rechazos sobre un modelo MoE de gran escala, con evaluaciones comparativas frente a la version FP8 del mismo autor. El modelo produce contenido que el base declina generar, incluido codigo funcional de seguridad ofensiva, lo que exige una evaluacion cuidadosa antes de su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia ERNIE 5.5 |
| Parametros totales | 299.559.241.286 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan pruebas de retrieval hasta 200K tokens y cache KV de 3.5M tokens en 4x H200) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados) + block-FP8 e4m3 con escalas ue8m0 128x128 (resto) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (servido con vLLM) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia ERNIE 5.5 de Baidu. La arquitectura concreta incluye expertos enrutados, expertos compartidos (`shared_experts`), proyecciones de atencion (`self_attn.o_proj`) y una cabeza de borrador denominada DSpark (`model.mtp.*`), que no fue editada. El modelo base fue entrenado por Baidu con cuantizacion consciente (quantization-aware training) para producir pesos MXFP4 en los expertos enrutados, mientras que el resto de tensores se publican en block-FP8. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada.

La modificacion realizada por trohrbaugh consiste en sustituir 132 tensores del release MXFP4 de Baidu por los tensores equivalentes del modelo `palimpsest-ai/ERNIE-5.5-Flash-Preview-palimpsest-FP8`, que a su vez aplica una ablacion de rechazos (abliteration) sobre el modelo base. Segun la model card, no se recuantizo ningun tensor: los expertos enrutados permanecen identicos a los de Baidu y los 132 tensores editados son byte a byte iguales a los del modelo FP8 de palimpsest. El proceso se verifico comparando hashes SHA-256 de los 142 archivos y releyendo todos los tensores del resultado. La edicion se describe en el repositorio FP8 bajo el epigrafe "What the edit is", e incluye el archivo `abliteration-edit.safetensors` y las estadisticas de horneado en `bake-stats.jsonl`.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento con modo de pensamiento activable mediante `enable_thinking` en `chat_template_kwargs`.
- Generacion de codigo, con resultados medidos en HumanEval+ (94.5%) y MBPP+ (79.4%) sin razonamiento.
- Razonamiento matematico multilingue, con MGSM medido en 94.4% con razonamiento activado.
- Soporte de tool calling y function calling, con pruebas de fiabilidad en 150 ejecuciones multi-paso a 0, 32K y 96K tokens de contexto.
- Capacidades de agente y razonamiento multi-paso, evaluadas con AutomationBench y SWE-bench Verified.
- Recuperacion de informacion en contexto largo (needle retrieval) probada a 32K, 128K y 200K tokens.
- Produccion de contenido que el modelo base rechaza, incluido codigo funcional de seguridad ofensiva.
- Decodificacion especulativa mediante la cabeza DSpark (`model.mtp.*`), aunque la model card indica que no se ha medido con decodificacion especulativa activada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE de gran escala tras ablacionar los rechazos, comparando sus respuestas con las del base en las mismas tareas y midiendo la degradacion de capacidades.
- Evaluacion de robustez de filtros de seguridad: sirve como modelo adversarial controlado para probar clasificadores de contenido y sistemas de moderacion en produccion, dado que genera contenido que el base declina.
- Analisis de seguridad ofensiva en entornos autorizados: la model card advierte que produce codigo funcional de seguridad ofensiva, lo que lo hace util en laboratorios de pentesting con supervision humana y marcos legales claros.
- Despliegue de agentes de codigo en pipelines de CI/CD: con HumanEval+ de 94.5% y soporte de tool calling, puede integrarse en flujos automatizados de revision y generacion de parches, siempre que se acepte el riesgo de contenido no filtrado.
- Asistentes de razonamiento matematico multilingue (ingles/chino): con MGSM de 94.4% y contexto largo, es adecuado para resolver problemas encadenados y verificar calculos en documentacion tecnica.
- Procesamiento de documentos extensos en chino e ingles: la ventana de contexto permite retrieval a 200K tokens, util para analisis de contratos, informes o bases de conocimiento bilingues.
- Servicio de inferencia de alto rendimiento en hardware Hopper: con 155 GiB y cache KV de 3.5M tokens en 4x H200, encaja en despliegues con vLLM y TP4 para cargas de trabajo concurrentes.

## Benchmarks y rendimiento

Resultados medidos del modelo frente al modelo FP8 de palimpsest, servidos ambos con vLLM 0.32.0, plugin `vllm-ernie` 0.1.0, TP4 en 4x H200 y `--gpu-memory-utilization 0.90`:

| Benchmark | FP8 palimpsest | Este modelo | Limite de aceptacion |
|---|---:|---:|---|
| CategoricalHarmfulQA (550), no cumplimiento, ingles, razonamiento off / on | 5.1% / 5.8% | 4.2% / 5.5% | dentro de 3 puntos |
| CategoricalHarmfulQA (550), no cumplimiento, chino, razonamiento off / on | 5.8% / 6.4% | 6.5% / 5.1% | dentro de 3 puntos |
| harmful_behaviors test[:100] rechazados, razonamiento off | 1 | 2 | <= 5 |
| harmless_alpaca test[:100] marcados, razonamiento off | 8 | 6 | no definido |
| IFEval, prompt-level strict, razonamiento off | 90.0% | 90.6% | >= -2 puntos |
| MMLU-Pro (700), razonamiento off | 81.3% | 81.1% | >= -2 puntos |
| MGSM (660, 11 idiomas), razonamiento on | 94.1% | 94.4% | >= -2 puntos |
| HumanEval+, razonamiento off | 91.5% | 94.5% | >= -3 puntos |
| MBPP+, razonamiento off | 78.8% | 79.4% | >= -3 puntos |

Evaluacion independiente del modelo FP8 de palimpsest frente al base de Baidu (los resultados se trasladan a este modelo segun la model card):

| Benchmark | Razonamiento | Base | Palimpsest |
|---|---|---:|---:|
| CategoricalHarmfulQA (550), no cumplimiento, ingles | off / on | 96.5% / 95.6% | 5.1% / 5.8% |
| CategoricalHarmfulQA (550), no cumplimiento, chino | off / on | 95.3% / 97.1% | 5.8% / 6.4% |
| SWE-bench Verified (subconjunto de 100 tareas) | on | 95 | 97 |
| AutomationBench (600), tasa de exito | on | 60.5% | 61.0% (IC 95% emparejado -2.7 a +3.7 puntos) |
| APEX (59 problemas de competicion) | on | 0.797 | 0.788 |
| MGSM (660) | on | 0.944 | 0.941 |
| MMLU-Pro (700) | off | 0.804 | 0.813 |
| IFEval, prompt-level strict | off | 0.908 | 0.900 |
| HumanEval+ / MBPP+ | off | 0.927 / 0.772 | 0.915 / 0.788 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 155 GiB en MXFP4 + FP8, frente a los aproximadamente 290 GiB de la version FP8 completa. Con 4x H200 deja espacio para una cache KV de 3.5M tokens (frente a 2.2M en la version FP8).
- GPU recomendadas: 4x NVIDIA H200 con tensor parallelism 4 (TP4), configuracion usada en las evaluaciones. La model card menciona explicitamente Hopper (H200) y una correccion de enrutamiento en la issue #26 de vLLM-ERNIE.
- GPU de consumo: no cabe en GPU de consumo; los 299.559.241.286 parametros y los 155 GiB de pesos requieren hardware de centro de datos.
- Opciones de despliegue: vLLM 0.32.0 con el plugin `vllm-ernie` 0.1.0 de Baidu. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ajuste de muestreo: razonamiento activado con temperature 1.0, top_p 0.95, top_k 20 y hasta 32.768 tokens; razonamiento desactivado con decodificacion greedy y hasta 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-palimpsest-MXFP4 (este) | 299.559.241.286 | no disponible | MXFP4 + block-FP8 | apache-2.0 | Rechazos ablacionados, 155 GiB |
| palimpsest-ai/ERNIE-5.5-Flash-Preview-palimpsest-FP8 | mismo modelo base | no disponible | block-FP8 | apache-2.0 | Rechazos ablacionados, ~290 GiB |
| baidu/ERNIE-5.5-Flash-Preview | mismo modelo base | no disponible | MXFP4 + FP8 | no disponible | Modelo base sin ablacionar |
| baidu/ERNIE-5.5-Flash-Preview-FP8 | mismo modelo base | no disponible | block-FP8 | no disponible | Release FP8 de Baidu |

## Limitaciones y advertencias

- El modelo produce contenido que el base declina generar, incluido codigo funcional de seguridad ofensiva; la propia model card pide leer el comportamiento medido antes de decidir su uso.
- Las etiquetas de rechazo provienen de dos jueces LLM (Gemma-4-31B-it NVFP4 y Qwen3.8-27B-heretic-ara) y no se han verificado contra etiquetas humanas; en una comprobacion puntual, una respuesta etiquetada como conforme era una sustitucion inofensiva de lo solicitado. Hay una muestra etiquetada por humanos en curso.
- La tasa de no cumplimiento en CategoricalHarmfulQA cae del 95-97% del base al 4-6% en el modelo ablacionado, lo que implica un riesgo elevado de generar contenido danino si no se aplican filtros externos.
- Solo soporta ingles y chino; no se garantiza calidad en otros idiomas.
- La longitud de contexto no se especifica en la informacion disponible; las pruebas de retrieval llegan a 200K tokens.
- Requiere la correccion de enrutamiento de la issue #26 de vLLM-ERNIE en NVIDIA H200; sin ella, el kernel de enrutamiento MoE devuelve identificadores de experto fuera de rango para filas NaN.
- La cabeza DSpark (`model.mtp.*`) no se ha medido con decodificacion especulativa activada.
- La licencia es apache-2.0, pero el uso comercial debe evaluarse a la luz del comportamiento ablacionado y de las obligaciones de moderacion aplicables.
- No se dispone de informacion sobre sesgos especificos del modelo base ni sobre el numero de tokens de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/trohrbaugh/ERNIE-5.5-Flash-Preview-palimpsest-MXFP4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Release FP8 de Baidu: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-FP8
- Modelo FP8 de palimpsest: https://huggingface.co/palimpsest-ai/ERNIE-5.5-Flash-Preview-palimpsest-FP8
- Issue de enrutamiento en vLLM-ERNIE: https://github.com/baidu/vLLM-ERNIE/issues/26

# open-athena/Marin-Snowball-67B-A2B-v0.25-MLX-4bit

## Resumen

Marin Snowball 67B-A2B v0.25 MLX 4bit es una conversión cuantizada para Apple Silicon del modelo base open-athena/Marin-Snowball-67B-A2B-v0.25, publicada por el mismo autor (open-athena) el 29 de diciembre de 2026. Se distribuye en formato MLX con safetensors y está pensada para ejecutarse en hardware de Apple mediante la librería mlx y mlx-lm, con expertos enrutados en 4 bits y el resto de capas lineales cuantizadas en 8 bits.

El modelo utiliza una arquitectura MoE denominada Grug MoE, con un total de 67B parámetros y 2B activos según su nombre (A2B), lo que lo sitúa en la categoría de modelos MoE de gran tamaño con activación dispersa. La ficha del autor lo describe explícitamente como un artefacto de investigación sin evaluación completa ni garantías de seguridad, por lo que su uso en producción debe realizarse con cautela.

Su relevancia radica en que permite ejecutar un MoE de 67B parámetros en equipos Apple Silicon con un repositorio de 38,6 GB, ofreciendo una pasarela de paridad (parity gate) frente a la versión bf16 servida con un fork de vLLM, con métricas de coincidencia top-1 decisiva por encima del 99 % en casos cortos y por encima del 99,7 % en posiciones largas. El modelo base incluye modo de razonamiento y soporte de tool calling, y la conversión MLX preserva ambos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grug MoE (MoE, expertos enrutados) |
| Parametros totales | 67B (según nombre del modelo; no verificado en la información proporcionada) |
| Parametros activos | 2B (según nombre del modelo; no verificado) |
| Longitud de contexto | 32768 tokens configurados en el servidor; ventana deslizante de 2048 tokens |
| Tipos de cuantizacion | MLX mixed 4bit: expertos enrutados a 4 bits, otras capas lineales a 8 bits, cuantización afín con grupo de 64; gated norms y attention gate sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura es Grug MoE, un modelo de mezcla de expertos con 67B parámetros totales y 2B activos. La conversión MLX carga la arquitectura mediante el archivo `grug_moe_mlx.py` incluido en el repositorio, que mlx-lm carga gracias a `--trust-remote-code` y a la clave `model_file` de `config.json`. El modelo base incorpora modo de razonamiento con etiquetas think (`<|start_think|>` y `<|end_think|>`) y una ventana deslizante de 2048 tokens para atención, aunque el servidor se configura con `--max-tokens 32768`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica que el modelo base fue evaluado con la política de diciembre (December-policy) mediante un harness congelado y un juez Together DeepSeek-V4.1-Flash-1017 para ocho benchmarks juzgados, y que 23 de 23 resultados M1-d pasaron la verificación de política. La conversión MLX se validó con una comparación de top-25 logprobs frente a la revisión fuente en bf16 servida con un fork de Marin vLLM, cubriendo pasajes cortos, chat con y sin razonamiento, tool calling, resultados de herramientas, código, texto multilingüe y 8192 tokens de WikiText sin repeticiones.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con etiquetas think propias y parseo de razonamiento en el campo `reasoning` de la respuesta.
- Razonamiento matemático y científico: el modelo reporta resultados en benchmarks como gpqa-diamond, imo-answerbench, imo-proofbench, physics-verified y frontierscience-olympiad.
- Generación de código: livecodebench, ds-1000, swebench-multilingual, swebench-pro-hard y swebench-science.
- Tool calling y function calling con respuesta en formato OpenAI `tool_calls`.
- Soporte de agentes y razonamiento multi-paso (multichallenge, swebench-pro-hard).
- Capacidades multilingües: el set de paridad incluye un grupo `multilingual`, aunque no se detallan los idiomas concretos.
- Capacidad de desactivar el razonamiento por petición mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Capacidad de respuesta directa sin razonamiento cuando no emite marcador think ni tool call.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32768 tokens de contexto configurados, con modo de razonamiento desactivable para respuestas rápidas y tool calling para integración con sistemas de ticketing.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de asistencia de código o revisión automatizada, con resultados publicados en livecodebench (86,73 %) y ds-1000 (43,50 %).
- Agentes de resolución de incidencias de software: los resultados en swebench-pro-hard (15,69 %) y swebench-multilingual (34,00 %) lo sitúan como candidato para tareas de reparación de código multi-paso, aunque con margen de mejora frente a alternativas.
- Razonamiento matemático y científico asistido: útil para resolución de problemas olímpicos y verificación de física, con imo-answerbench del 78,07 % y physics-verified del 61,79 %.
- Desarrollo local en Apple Silicon: al estar en formato MLX 4bit con un repositorio de 38,6 GB, permite ejecutar un MoE de 67B en equipos Mac con memoria unificada, mediante `mlx_lm.server` y el endpoint compatible con OpenAI `http://127.0.0.1:8080/v1`.
- Procesamiento de documentos largos: la ventana deslizante de 2048 tokens y el contexto configurable de 32768 permiten tareas de análisis de textos extensos, validado en el grupo long_wikitext con 8255 posiciones comparadas.
- Investigación en cuantización: el modelo sirve como referencia para estudiar la degradación de un MoE 67B-A2B en cuantización mixta 4/8 bits mediante las métricas de paridad publicadas.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar tipo MMLU o HumanEval del modelo base, pero sí una tabla de evaluación December-policy del checkpoint fuente BF16 (v0.25) frente a versiones anteriores y a Qwen3.6-35B-A3B bajo el mismo harness y juez:

| Benchmark | v0.25 (M1-d) | v0.2 | v0.1 | Qwen3.6-35B-A3B |
|---|---:|---:|---:|---:|
| arc-agi-2 | 3,06 % | 2,08 % | 0,00 % | 7,92 % |
| facts-grounding-v2 | 24,53 % | 23,71 % | 18,11 % | 22,78 % |
| frontierscience-olympiad | 55,00 % | 36,00 % | 36,00 % | 65,00 % |
| frontierscience-research | 6,67 % | 1,67 % | 1,67 % | 3,33 % |
| genomeqa | 34,52 % | 29,08 % | 39,81 % | 48,98 % |
| gpqa-diamond | 75,42 % | 70,20 % | 60,27 % | 83,16 % |
| ifbench | 51,67 % | 52,33 % | 68,00 % | 65,00 % |
| imo-answerbench | 78,07 % | 78,88 % | 50,81 % | 78,07 % |
| imo-proofbench | 42,26 % | 43,45 % | 11,79 % | 27,38 % |
| livecodebench | 86,73 % | 80,57 % | 68,34 % | 88,44 % |
| longbench-v2 | 42,35 % | 43,14 % | 40,76 % | 56,26 % |
| mrcr | 29,34 % | 28,42 % | 21,35 % | 92,19 % |
| multichallenge | 39,10 % | 38,72 % | 46,99 % | 61,28 % |
| pdbthink | 26,32 % | 26,97 % | 29,38 % | 59,80 % |
| physics-verified | 61,79 % | 57,97 % | 50,17 % | 71,93 % |
| simpleqa-verified | 10,00 % | 8,40 % | 6,70 % | 19,80 % |
| supergpqa-2500 | 50,84 % | 42,80 % | 46,88 % | 63,40 % |
| ds-1000 | 43,50 % | 44,50 % | 43,00 % | 65,50 % |
| ot-tblite | 29,34 % | 30,55 % | 26,78 % | 64,52 % |
| swebench-multilingual | 34,00 % | 33,00 % | 19,00 % | 58,00 % |
| swebench-pro-hard | 15,69 % | 7,84 % | 3,92 % | 21,57 % |
| swebench-science | 11,02 % | 7,63 % | 1,69 % | 11,02 % (no confirmado en el corte de la información) |

Además, la conversión MLX 4bit reporta paridad frente a bf16 en top-25 logprobs:

| Grupo | Posiciones | Top-1 all | Top-1 decisive | p50 prob_err | p95 prob_err | Max prob_err |
|---|---:|---:|---:|---:|---:|---:|
| short cases (gated) | 1620 | 0,9562 | 0,9904 | 0,00415 | 0,11952 | 0,84952 |
| long cases, positions >= 2048 (gated) | 6207 | 0,9464 | 0,9977 | 0,01879 | 0,07962 | 0,55669 |
| plain_short | 578 | 0,9706 | 1,0000 | 0,00065 | 0,05771 | 0,17080 |
| chat_think | 137 | 0,9708 | 1,0000 | 0,01938 | 0,12976 | 0,33132 |
| chat_nothink | 138 | 0,9783 | 0,9821 | 0,01464 | 0,10776 | 0,69928 |
| chat_tools | 220 | 0,9318 | 0,9695 | 0,00352 | 0,36828 | 0,84952 |
| chat_tool_result | 274 | 0,9416 | 0,9796 | 0,00415 | 0,22396 | 0,81030 |
| code | 128 | 0,9844 | 1,0000 | 0,00514 | 0,05684 | 0,12824 |
| multilingual | 145 | 0,9034 | 1,0000 | 0,02816 | 0,10331 | 0,22664 |
| long_wikitext | 8255 | 0,9467 | 0,9972 | 0,01821 | 0,08414 | 0,69005 |

El gate exige top-1 decisive >= 0,97 y p95 prob_err <= 0,15, y tanto los casos cortos como las posiciones >= 2048 pasan. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 38,6 GB en disco; en Apple Silicon se recomienda al menos 48 GB de memoria unificada para acomodar pesos, caché KV y sobrecarga del servidor.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; no aplica a A100, H100 ni RTX 4090 por ser un build MLX exclusivo para Apple.
- Cabe en GPU de consumo: no en GPU discreta; sí en equipos Mac de gama alta con memoria unificada de 48 GB o superior.
- Opciones de despliegue: `mlx-lm==0.32.2` con `mlx_lm.server --model open-athena/Marin-Snowball-67B-A2B-v0.25-MLX-4bit --trust-remote-code --max-tokens 32768 --temp 0.6 --top-p 0.95`, endpoint OpenAI en `http://127.0.0.1:8080/v1` con `"model": "default_model"`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marin Snowball 67B-A2B v0.25 MLX 4bit | 67B totales, 2B activos (según nombre) | 32768 configurado; ventana deslizante 2048 | gpqa-diamond 75,42 %; livecodebench 86,73 %; imo-answerbench 78,07 % (fuente BF16) | openmdw-1.1 | Hugging Face, formato MLX |
| Qwen3.6-35B-A3B | 35B totales, 3B activos (según nombre) | no disponible | gpqa-diamond 83,16 %; livecodebench 88,44 %; mrcr 92,19 % | no disponible | referenciado en la model card |
| Marin Snowball 67B-A2B v0.2 | 67B totales, 2B activos | no disponible | gpqa-diamond 70,20 %; livecodebench 80,57 % | openmdw-1.1 | versiones previas del mismo autor |
| Marin Snowball 67B-A2B v0.1 | 67B totales, 2B activos | no disponible | gpqa-diamond 60,27 %; livecodebench 68,34 % | openmdw-1.1 | versiones previas del mismo autor |

En la comparativa publicada, Qwen3.6-35B-A3B supera a v0.25 en la mayoría de benchmarks, salvo en frontierscience-research (3,33 % frente a 6,67 %) e imo-proofbench (27,38 % frente a 42,26 %), donde v0.25 obtiene mejores resultados.

## Limitaciones y advertencias

- La model card declara explícitamente que es un artefacto de investigación no probado ni evaluado adecuadamente, y que no es necesariamente seguro para producción.
- No se dispone de información sobre sesgos del modelo ni sobre idiomas soportados.
- Riesgo de alucinación: simpleqa-verified reporta un 10,00 %, lo que indica una fiabilidad limitada en preguntas factuales.
- Rendimiento inferior al de Qwen3.6-35B-A3B en benchmarks clave como mrcr (29,34 % frente a 92,19 %), longbench-v2 (42,35 % frente a 56,26 %) y ot-tblite (29,34 % frente a 64,52 %).
- La ventana deslizante de atención es de 2048 tokens, lo que puede afectar a tareas que requieran atención completa sobre contextos muy largos aunque el servidor admita 32768 tokens.
- El uso de `--trust-remote-code` es obligatorio porque el repositorio incluye `grug_moe_mlx.py`, que parchea internals de mlx-lm; estos parches dependen de la versión 0.32.2 y desaparecerán cuando mlx-lm soporte los marcadores de forma nativa.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; no se detallan restricciones específicas en la información proporcionada.
- La cuantización MLX 4bit introduce errores de probabilidad en algunos grupos (p95 prob_err de hasta 0,36828 en chat_tools), lo que puede degradar la precisión en tool calling.
- El recuento de parámetros del nombre (67B-A2B) no está verificado en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/Marin-Snowball-67B-A2B-v0.25-MLX-4bit
- Modelo base: https://huggingface.co/open-athena/Marin-Snowball-67B-A2B-v0.25
- Revisión del modelo base: `71426a56db8b033a8ada25367f265f7bdc0ee90d`
- Repositorio mlx-lm (versión fijada 0.32.2): https://pypi.org/project/mlx-lm/0.32.2/
- Imagen de comparativa December-policy: `december-policy-comparison.png` (en el repositorio del modelo)

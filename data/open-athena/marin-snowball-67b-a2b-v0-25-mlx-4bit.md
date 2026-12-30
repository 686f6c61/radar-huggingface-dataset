# open-athena/Marin-Snowball-67B-A2B-v0.25-MLX-4bit

## Resumen

Marin Snowball 67B-A2B v0.25 en formato MLX 4-bit es una conversion cuantizada del checkpoint base `open-athena/Marin-Snowball-67B-A2B-v0.25`, publicada por el usuario open-athena. El modelo emplea una arquitectura MoE denominada Grug MoE (etiquetas `grug-moe`, `grug_moe`), con aproximadamente 67B de parametros totales y 2B activos por token, disenada para ejecutarse en Apple Silicon mediante la libreria `mlx-lm` en su version 0.32.2. La build combina cuantizacion de 4 bits en los expertos enrutados con 8 bits en el resto de capas lineales cuantizadas, con grupo de cuantizacion de tamano 64 y cuantizacion afin.

El interes practico de esta publicacion es que permite ejecutar un modelo MoE de 67B parametros totales en equipos con memoria unificada de Apple Silicon, algo inviable en bf16 (que requeriria del orden de 130 GB). El repositorio ocupa 38,6 GB. La model card documenta una verificacion de paridad frente a la version bf16 servida con un fork de vLLM propio, comparando logprobs top-25 en cada posicion del prompt, con puertas de calidad superadas en los casos cortos y en las posiciones mas alla de la ventana deslizante de 2048 tokens.

Es relevante ahora porque combina tres elementos poco habituales: arquitectura MoE de ratio de activacion muy bajo (2B de 67B), soporte explicito de modo razonamiento con marcadores propios de think y soporte de tool calling con el formato estandar de OpenAI `tool_calls`. No obstante, el propio autor la declara como artefacto de investigacion no evaluada de forma completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grug MoE (MoE con atencion y ventana deslizante de 2048 tokens; detalles internos no disponibles) |
| Parametros totales | 67B (segun el ID del modelo; recuento no verificado en la ficha) |
| Parametros activos | 2B (segun el ID del modelo; no verificado) |
| Longitud de contexto | Ventana deslizante de 2048 tokens; el servidor se configura con `--max-tokens 32768` |
| Tipos de cuantizacion | 4 bits en expertos enrutados, 8 bits en el resto de capas lineales cuantizadas, cuantizacion afin con grupo de tamano 64; normas con compuerta y gate de atencion sin cuantizar |
| Idiomas soportados | no disponible (la paridad incluye un caso multilingue, sin listado de idiomas) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors para MLX (`mlx`), requiere `--trust-remote-code` con `grug_moe_mlx.py` |

Otros datos de la ficha: tamano del repositorio 38,6 GB, libreria `mlx`, modelo base `open-athena/Marin-Snowball-67B-A2B-v0.25` (revision `71426a56db8b033a8ada25367f265f7bdc0ee90d`), pipeline no disponible, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-29.

## Arquitectura y entrenamiento

La informacion disponible describe el modelo como un Mixture of Experts denominado Grug MoE, con 67B de parametros totales y 2B activos por token, lo que implica un ratio de activacion de aproximadamente 3%. La model card menciona una ventana deslizante de 2048 tokens, ya que las pruebas de paridad incluyen casos con 8192 tokens de WikiText que superan dicha ventana. La implementacion de la arquitectura reside en el archivo `grug_moe_mlx.py` incluido en el repositorio (SHA-256 `78b1712fb9210d5b3c45ed45fc675a36d37d0b16b59bcbfd33e65db2c72e5aaa`), que ensena a `mlx-lm` 0.32.2 los marcadores de razonamiento de tipo think y permite al servidor interpretar una respuesta en modo pensamiento como campo `reasoning` hasta el cierre del bloque de pensamiento.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo ajuste con RLHF, DPO u otras tecnicas de alineamiento. La model card menciona una evaluacion con politica de diciembre ("December-policy") usando un arnes congelado, 23 resultados M1-d con verificacion de politica, ocho benchmarks juzgados con un juez "Together DeepSeek-V4.1-Flash-1017" y comparacion frente a las versiones v0.2 y v0.1 del modelo. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal; la ventana deslizante de 2048 tokens es el unico mecanismo de eficiencia en contexto explicitamente documentado.

## Capacidades

- Generacion de texto autoregresiva con modo razonamiento activable y desactivable mediante `enable_thinking` en `chat_template_kwargs`.
- Razonamiento multi-paso: la model card muestra resultados en `arc-agi-2`, `frontierscience-olympiad`, `imo-answerbench` e `imo-proofbench`, indicativos de capacidad de resolucion de problemas complejos.
- Codigo: `livecodebench` 86,73%, `ds-1000` 43,50%, `swebench-multilingual` 34,00%, `swebench-pro-hard` 15,69%.
- Matematicas: `imo-answerbench` 78,07%, `imo-proofbench` 42,26%.
- Tool calling y function calling con devolucion en formato OpenAI `tool_calls`; la paridad cubre los casos `chat_tools` y `chat_tool_result`.
- Soporte de agentes y tareas sobre repositorios (SWE-bench, Terminus-Bench 2 con `tb2` 17,11%).
- Capacidades multilingues parciales: la paridad incluye un caso multilingue (top-1 global 0,9034, top-1 decisivo 1,0000), aunque no se publica la lista de idiomas.
- Razonamiento sobre contexto largo: la paridad se verifico en posiciones mas alla de 2048 tokens y la configuracion del servidor admite `--max-tokens 32768`.
- No se documentan capacidades de vision, audio ni generacion de imagenes.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac de gama alta: el modelo expone `tool_calls` en formato OpenAI y puede conectarse a un servidor `mlx_lm.server` en `http://127.0.0.1:8080/v1` con `"model": "default_model"`, lo que permite integrarlo en extensiones de editor sin salida a la nube.
- Automatizacion de tareas de mantenimiento de repositorios: sus puntuaciones en `swebench-multilingual` (34%) y `swebench-pro-hard` (15,69%) lo hacen adecuado para asistir en correcciones acotadas dentro de un pipeline, con revision humana obligatoria.
- Resolucion asistida de problemas de matematicas y fisica: `frontierscience-olympiad` 55%, `imo-answerbench` 78,07% y `physics-verified` 61,79% lo situan como herramienta de apoyo en tareas formativas con verificacion posterior.
- Prototipado de agentes con razonamiento explotable: el modo pensamiento devuelve el razonamiento en el campo `reasoning` y puede desactivarse por peticion, lo que permite separar el rastro de razonamiento de la respuesta final en sistemas con auditoria.
- Generacion y depuracion de codigo cientifico y de analisis: `ds-1000` 43,50% y `livecodebench` 86,73% permiten usar el modelo en cuadernos y scripts de ciencia de datos en local.
- Evaluacion de pipeline de inferencia en Apple Silicon: la ficha incluye tablas de paridad frente a bf16 en vLLM, utile para equipos que quieran medir el error introducido por la cuantizacion 4-bit y 8-bit antes de adoptarla.
- Resumen y consulta de documentos extensos en local: con ventana deslizante de 2048 tokens y servidor configurable hasta 32768 tokens, sirve para recuperacion sobre textos largos como WikiText y documentos tecnicos, aunque con cuidado por la perdida de precision mas alla de 2048 tokens.

## Benchmarks y rendimiento

Resultados publicados en la model card para la version BF16 de origen, con arnes de diciembre, juez Together DeepSeek-V4.1-Flash-1017 en los ocho benchmarks juzgados, y comparados con v0.2 y v0.1:

| Benchmark | v0.25 (M1-d) | v0.2 | v0.1 |
|---|---:|---:|---:|
| arc-agi-2 | 3,06% | 2,08% | 0,00% |
| facts-grounding-v2 | 24,53% | 23,71% | 18,11% |
| frontierscience-olympiad | 55,00% | 36,00% | 36,00% |
| frontierscience-research | 6,67% | 1,67% | 1,67% |
| genomeqa | 34,52% | 29,08% | 39,81% |
| gpqa-diamond | 75,42% | 70,20% | 60,27% |
| ifbench | 51,67% | 52,33% | 68,00% |
| imo-answerbench | 78,07% | 78,88% | 50,81% |
| imo-proofbench | 42,26% | 43,45% | 11,79% |
| livecodebench | 86,73% | 80,57% | 68,34% |
| longbench-v2 | 42,35% | 43,14% | 40,76% |
| mrcr | 29,34% | 28,42% | 21,35% |
| multichallenge | 39,10% | 38,72% | 46,99% |
| pdbthink | 26,32% | 26,97% | 29,38% |
| physics-verified | 61,79% | 57,97% | 50,17% |
| simpleqa-verified | 10,00% | 8,40% | 6,70% |
| supergpqa-2500 | 50,84% | 42,80% | 46,88% |
| ds-1000 | 43,50% | 44,50% | 43,00% |
| ot-tblite | 29,34% | 30,55% | 26,78% |
| swebench-multilingual | 34,00% | 33,00% | 19,00% |
| swebench-pro-hard | 15,69% | 7,84% | 3,92% |
| swebench-science | 11,02% | 7,63% | 1,69% |
| tb2 | 17,11% | 14,34% | 10,86% |

Cambio apareado equiponderado frente a v0.2: +2,67 puntos porcentuales (IC 95% +1,60 a +3,75). De las 23 familias, 5 mejoraron, 0 empeoraron y 18 tuvieron intervalos que incluian cero.

Paridad de la conversion MLX 4-bit frente a la version bf16 servida en el fork de vLLM (logprobs top-25 en cada posicion y 64 tokens de continuacion voraz por caso):

| Grupo | Posiciones | Top-1 global | Top-1 decisivo | p50 prob_err | p95 prob_err | max prob_err |
|---|---:|---:|---:|---:|---:|---:|
| short cases (gated) | 1620 | 0,9562 | 0,9904 | 0,00415 | 0,11952 | 0,84952 |
| long cases, pos >= 2048 (gated) | 6207 | 0,9464 | 0,9977 | 0,01879 | 0,07962 | 0,55669 |
| plain_short | 578 | 0,9706 | 1,0000 | 0,00065 | 0,05771 | 0,17080 |
| chat_think | 137 | 0,9708 | 1,0000 | 0,01938 | 0,12976 | 0,33132 |
| chat_nothink | 138 | 0,9783 | 0,9821 | 0,01464 | 0,10776 | 0,69928 |
| chat_tools | 220 | 0,9318 | 0,9695 | 0,00352 | 0,36828 | 0,84952 |
| chat_tool_result | 274 | 0,9416 | 0,9796 | 0,00415 | 0,22396 | 0,81030 |
| code | 128 | 0,9844 | 1,0000 | 0,00514 | 0,05684 | 0,12824 |
| multilingual | 145 | 0,9034 | 1,0000 | 0,02816 | 0,10331 | 0,22664 |
| long_wikitext | 8255 | 0,9467 | 0,9972 | 0,01821 | 0,08414 | 0,69005 |

Puerta de aceptacion: top-1 decisivo >= 0,97 y p95 prob_err <= 0,15. Superada en short cases (0,9904 y 0,11952) y en long cases >= 2048 (0,9977 y 0,07962). El grupo `chat_tools` presenta un p95 de 0,36828, fuera de la puerta, aunque no es un grupo sometido a la misma.

SHA-256 de la build: `04d9afdb821b314e64cf1f08d7f9be9aa29f44a4843afff8cf64d6046fd65d91`. SHA-256 de la golden: `2bcc89a9f7250b3752dff960d66eb926b51073e4df92a2a1656d0d67d396157a`.

## Requisitos de hardware

- Tamano del repositorio y de los pesos: 38,6 GB en 4-bit/8-bit. Para cargar el modelo completo en memoria unificada conviene disponer de holgura adicional para KV cache y buffers de trabajo; el autor no publica cifras de VRAM o de memoria unificada requerida.
- Plataforma objetivo: Apple Silicon. El formato es MLX y la libreria de ejecucion es `mlx-lm`. No hay pesos GGUF publicados en esta ficha.
- GPU recomendadas: no disponible. La model card no detalla modelos concretos (M1/M2/M3/M4 Max o Ultra) que se hayan probado, ni las cifras de rendimiento en cada uno.
- Cabe en GPU de consumo: no disponible. El modelo es de clase 67B totales y 38,6 GB en disco, por lo que las GPUs de consumo con 24 GB no son candidatas evidentes; no se han publicado mediciones al respecto.
- Opciones de despliegue: `mlx-lm==0.32.2` con `mlx_lm.server` y la bandera `--trust-remote-code`, escuchando en `http://127.0.0.1:8080/v1`; el ejemplo de la model card usa `uvx --from mlx-lm==0.32.2 mlx_lm.server --model open-athena/Marin-Snowball-67B-A2B-v0.25-MLX-4bit --trust-remote-code --max-tokens 32768 --temp 0.6 --top-p 0.95`. El checkpoint BF16 de origen se sirve con un fork de vLLM propio de Marin.
- Parametros de generacion recomendados: temperatura 0,6 y top-p 0,95, coincidentes con los valores por defecto de la version de origen.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos de terceros en la informacion disponible. La unica comparativa contrastada es con las versiones anteriores del mismo linaje:

| Version | Parametros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marin Snowball 67B-A2B v0.25 (esta ficha, MLX 4-bit) | 67B / 2B | Ventana deslizante 2048; servidor hasta 32768 | +2,67 pp apareados frente a v0.2 en 23 familias | openmdw-1.1 | Hugging Face, formato MLX |
| Marin Snowball 67B-A2B v0.2 (BF16) | No disponible en esta ficha | No disponible | Base de comparacion (valor -2,67 pp) | openmdw-1.1 (segun linaje) | Hugging Face, bf16 |
| Marin Snowball 67B-A2B v0.1 (BF16) | No disponible en esta ficha | No disponible | Mejor que v0.25 en `ifbench` (68,00% vs 51,67%) y `multichallenge` (46,99% vs 39,10%) | openmdw-1.1 (segun linaje) | Hugging Face, bf16 |

Modelos comparables de terceros con el mismo rango de parametros y licencia abierta: no disponible.

## Limitaciones y advertencias

- La model card declara explicitamente que se trata de un "research artifact" no probado de forma adecuada y que puede no ser seguro en produccion. Uso bajo responsabilidad del usuario.
- Riesgo de alucinacion: las puntuaciones en `simpleqa-verified` (10,00%) y `facts-grounding-v2` (24,53%) son bajas en tareas de fidelidad factual, lo que indica una fiabilidad limitada para datos verificables.
- Rendimiento bajo en tareas agenticas y de razonamiento visual/abstracto: `arc-agi-2` 3,06%, `tb2` 17,11%, `swebench-pro-hard` 15,69%.
- Regresiones frente a versiones previas: `ifbench` cae de 68,00% (v0.1) a 51,67% (v0.25) y `genomeqa` de 39,81% a 34,52%.
- Contexto efectivo limitado: la arquitectura usa ventana deslizante de 2048 tokens; la paridad a partir de esa posicion muestra error de probabilidad mayor (p95 0,07962 frente a 0,11952 en corto, pero con p50 de 0,01879 frente a 0,00415), lo que debe tenerse en cuenta al usar el servidor con `--max-tokens 32768`.
- La cuantizacion introduce desviaciones de probabilidad: en `chat_tools` el p95 de error es 0,36828 y el maximo 0,84952, aunque la puerta se mida sobre `short cases` y `long cases`.
- Requiere `--trust-remote-code`: la carga ejecuta `grug_moe_mlx.py` del repositorio, con acceso a codigo arbitrario. Debe revisarse el SHA-256 del archivo antes de ejecutarlo en entornos compartidos.
- El parche de marcadores de razonamiento depende de internals de `mlx-lm` 0.32.2; la model card indica que estas modificaciones desapareceran cuando `mlx-lm` soporte los marcadores. Mantener fijada la version.
- El modelo a veces razona sin emitir el marcador de inicio de pensamiento, segun la model card, lo que puede afectar a parsers propios.
- Licencia openmdw-1.1: no se detallan en esta ficha las condiciones para uso comercial; debe consultarse el texto completo de la licencia antes de desplegar.
- Idiomas soportados: no disponible; la paridad multilingue es de un unico caso (145 posiciones) y con el top-1 global mas bajo del conjunto (0,9034).
- 0 descargas y 0 likes al momento de la consulta: trazabilidad y uso comunitario muy limitados, lo que reduce la validacion por terceros.

## Enlaces

- Repositorio HF de esta conversion: https://huggingface.co/open-athena/Marin-Snowball-67B-A2B-v0.25-MLX-4bit
- Modelo base (BF16): https://huggingface.co/open-athena/Marin-Snowball-67B-A2B-v0.25
- Resultados apareados de benchmarks (marin-logbooks): https://github.com/marin-community/marin-logbooks/issues/191#issuecomment-8179940395
- Repositorio de la comunidad Marin: https://github.com/marin-community
- Libreria de inferencia: `mlx-lm` 0.32.2 (https://pypi.org/project/mlx-lm/0.32.2/)
- Licencia: openmdw-1.1 (texto no enlazado en la informacion proporcionada)
- Paper, blog y demo: no disponible

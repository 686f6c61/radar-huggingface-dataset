# WinterCharm/nanobranch-qwen38-qwen4

## Resumen

NanoBranch v0.1.0 (`qwen38-qwen4`) es un paquete de prediccion de ramas a nivel de token (TPBP, *Token-Primitive Branch Predictor*) orientado a decodificacion especulativa, publicado por el usuario WinterCharm para los modelos Qwen/Qwen3.8-Flash-Next y Qwen/Qwen4-35B-A3B. No es un modelo de lenguaje generativo: es un artefacto auxiliar de decodificacion compuesto por dos planos, un DAWG BPE canonico minimizado (`nanobranch-qwen38-qwen4.dawg.npz`) y una BP-DAG en formato `NBD1` v2 (`nanobranch-qwen38-qwen4.nbdag`), que se acopla al tokenizador del modelo objetivo para adelantar tokens sin gastar VRAM.

Su relevancia tecnica radica en que ofrece aceleracion de decodificacion sin coste en memoria de GPU: el paquete ocupa unos 12,61 MiB en mmap sobre L2/SLC de CPU, con una latencia de consulta de 2,38 µs p50 (2,71 µs p95) medida en Apple M5 Max, y sin canibalizar ancho de banda de GPU. El autor declara caracteristicas de decodificacion sin perdida: 100,000% de coincidencia bit a bit en decodificacion greedy y rechazo de masa puntual exacto en decodificacion con muestreo.

El paquete esta verificado contra el vocabulario de los modelos objetivo (248.320 tokens, 248.044 base y 33 especiales) mediante 16/16 hashes centinela FNV-1a de `NBD1`, y se distribuye con licencia Apache 2.0. El repositorio de Hugging Face ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de prediccion de ramas (DAWG BPE + BP-DAG `NBD1` v2); modelos objetivo con arquitectura Hybrid GDN + QSA Sparse MoE |
| Parametros totales | No disponible (artefacto de prediccion, no un modelo neuronal con pesos propios) |
| Parametros activos | No disponible (los modelos objetivo son MoE; el paquete no aplica) |
| Longitud de contexto | No disponible (heredada del modelo objetivo, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible en la metadata del repo; el corpus incluye texto EN/FR/DE/ES/IT/PT/ZH |
| Licencia | Apache 2.0 (incluye concesion de patentes de la seccion 3 y retaliacion defensiva) |
| Formato de pesos | `.nbdag` (BP-DAG binaria `NBD1` v2) y `.dawg.npz` (DAWG BPE en NumPy); libreria `nanobranch` |

## Arquitectura y entrenamiento

El paquete consta de dos planos. El plano 1 es un DAWG (grafo aciclico deterministico de palabras) BPE canonico minimizado a partir del tokenizador `hf_tokenizer_json` con `gpt2_bytelevel`: reduce de 591.554 a 137.729 nodos (factor 4,30x), ocupa 4,41 MiB y conserva una biyeccion de 5.063/5.063. El plano 2 es la BP-DAG en formato `NBD1` v2, con 12,61 MiB, 116.987 portales, 298.689 nodos, 27.363 nodos compartidos y 3.723 cruces canalizados. La instruccion de consulta es una primitiva a nivel de token que se ejecuta en CPU con mmap sobre L2/SLC, sin DRAM adicional ni ancho de banda de GPU.

El entrenamiento o construccion del predictor parte de un corpus publico de 29.622.391 tokens (25.117.964 de entrenamiento y 4.504.427 de validacion, con 0 coincidencias de 12-gramas), compilado a partir de 111.431.689 caracteres y 34.945 documentos. Las fuentes incluyen CPython stdlib y 27 repositorios open source permisivos (FastAPI, Pydantic, pytest, MLX, llama.cpp, TensorFold, etc.), siete datasets de Hugging Face con licencia Apache-2.0/MIT (s1K-1.1, Bespoke-Stratos-17k, hermes_reasoning_tool_use, hermes-function-calling-v1, NuminaMath-CoT, synthetic_text_to_sql, finance-alpaca) y prosa y contenido multilingue de dominio publico. El autor declara cero datos privados y cero plantillas sinteticas. La verificacion de compatibilidad con el vocabulario se realiza con 16 hashes centinela FNV-1a (`NBD1`) antes de habilitar el borrador, y hay un `sha256` de prueba del tokenizador (`06b9509352d2...a0e523`).

## Capacidades

- Prediccion de ramas a nivel de token para decodificacion especulativa en los modelos Qwen/Qwen3.8-Flash-Next y Qwen/Qwen4-35B-A3B.
- Decodificacion declarada como matematicamente sin perdida: 100,000% de coincidencia bit a bit en greedy y rechazo de masa puntual exacto en muestreo.
- Consulta de vocabulario con latencia de 2,38 µs p50 y 2,71 µs p95 en CPU (Apple M5 Max), sin consumo de VRAM.
- Verificacion automatica de seguridad de vocabulario mediante 16 centinelas FNV-1a que rechazan tokenizadores incompatibles antes del borrador.
- Soporte de integracion declarado en `llama.cpp`, TensorFold, `mlx-vlm`, `mlx-lm` y Exo.
- No es un modelo de proposito general: no genera texto, no razona, no ejecuta tool calling ni agentes por si mismo. Su funcion es acelerar la inferencia de los modelos objetivo.

## Casos de uso

- Aceleracion de decodificacion local en macOS con Apple Silicon: al ocupar 12,61 MiB en mmap de CPU y no tocar la memoria de GPU unificada, el paquete se integra en `mlx-lm` o `mlx-vlm` para reducir el coste por token en Mac con chip M-series sin penalizacion de VRAM.
- Servidores de inferencia con `llama.cpp` en produccion: la opcion de compilacion `-DLLAMA_NANOBRANCH=ON` y el tipo `--spec-type nanobranch` permiten activar la prediccion de ramas como complemento del borrador especulativo, manteniendo el resultado greedy identico bit a bit.
- Generacion de codigo asistida: el mayor `wake_prec` del paquete se observa en flujos de codigo, documentacion, LaTeX y JSON (83,5% en la evaluacion doble ciego de 99,2K tokens), por lo que es util en pipelines de autocompletado y CI/CD donde la salida es sintacticamente predecible.
- Razonamiento con cadenas de pensamiento: el paquete declara soporte para etiquetas think (`(248068, 248069)`), lo que permite adelantar tokens en modos de razonamiento de los modelos Qwen objetivo.
- Despliegue en entornos con memoria restringida (portatiles o GPUs de consumo): al no consumir ancho de banda de GPU, se puede combinar con modelos cuantizados sin reducir el presupuesto de VRAM dedicado al modelo.
- Experimentacion en investigacion sobre decodificacion especulativa: el repo incluye codigo y metricas reproducibles sobre corpus publico (s1K, Bespoke-Stratos, NuminaMath) para comparar estrategias de borrador sin necesidad de infraestructura de GPU.
- Uso en flujos de SQL y JSON estructurado: los datasets de generacion SQL y tool-calling forman parte del corpus y el paquete esta orientado a dominios muy predecibles sintacticamente, donde la precision de primer paso es mayor.

## Benchmarks y rendimiento

El autor publica metricas de simulacion CPU (`libnanobranch`, 1-lane ROB) sobre M5 Max. La tabla compara el paquete `nanobranch-qwen38-qwen4` frente a la linea base `NO-DAG`.

| Suite de evaluacion | Paquete | BP-DAG hit | s1_prec | acc/100 | wake_prec | tok/step (sim_speedup) |
|---|---|---:|---:|---:|---:|---:|
| Generaciones reales Qwen3.8 (4,7K tok, ciego) | NO-DAG | — | — | — | — | 1,207 (1,1579x) |
| | nanobranch-qwen38-qwen4 | 6,21% | 61,8% | 6,03 | 79,1% | 1,252 (1,1900x) |
| Codigo/docs/LaTeX/JSON doble ciego (99,2K tok) | NO-DAG | — | — | — | — | 1,287 (1,2165x) |
| | nanobranch-qwen38-qwen4 | 5,87% | 64,3% | 6,17 | 83,5% | 1,324 (1,2411x) |
| Flujos mixtos 5 dominios (41,0K tok) | NO-DAG | — | — | — | — | 1,264 (1,1963x) |
| | nanobranch-qwen38-qwen4 | 6,36% | 62,4% | 6,60 | 87,2% | 1,312 (1,2300x) |
| v3 publico 12 dominios held-out (53,4K tok) | NO-DAG | — | — | — | — | 1,192 (1,1475x) |
| | nanobranch-qwen38-qwen4 | 6,41% | 67,5% | 6,84 | 89,1% | 1,237 (1,1799x) |

Desglose de portales en held-out (post-poda):

| Tipo de portal | Hits | Precision paso 1 | Media aceptados/hit |
|---|---:|---:|---:|
| `P_LEX3` | 8.084 | 70,6% | 1,13 |
| `P_HYB_MID` | 593 | 72,7% | 1,09 |
| `P_HYB_LEFT` | 1.667 | 66,4% | 0,97 |
| `P_LEX2` | 2.088 | 65,0% | 0,99 |

Metricas globales held-out declaradas: `hit=6,12%`, `s1_prec=69,2%`, `acc/hit=1,08`, `acc/100=6,63`, `wake_prec=90,3%`.

No se han publicado resultados de benchmarks tipicos de modelo (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM adicional: 0 MiB en GPU. El paquete usa ~12,61 MiB de mmap en L2/SLC de CPU (plano 2) mas 4,41 MiB del DAWG BPE.
- Latencia de consulta: 2,38 µs p50 y 2,71 µs p95 en CPU Apple M5 Max.
- GPU recomendadas: cualquiera que ejecute el modelo objetivo (Qwen/Qwen3.8-Flash-Next o Qwen/Qwen4-35B-A3B). El paquete no impone requisitos de GPU; el autor lo ha calibrado sobre Apple M5 Max.
- En consumer GPU: si, el paquete cabe en cualquier configuracion porque vive en CPU. Que el modelo objetivo quepa depende de su tamano y cuantizacion (no disponible).
- Opciones de despliegue: `llama.cpp` (compilando con `-DLLAMA_NANOBRANCH=ON` y `--spec-type nanobranch`), TensorFold, `mlx-lm`, `mlx-vlm`, Exo, y la libreria Python `nanobranch` (`NanoBranchBPDAG`, `NanoBranchPredictor`, `download_pack`).
- Throughput estimado: los datos de simulacion muestran incrementos de `tok/step` de entre 1,19x y 1,23x sobre la linea base `NO-DAG`, con `sim_speedup` de 1,1799x a 1,2411x segun la suite. El throughput absoluto en produccion no esta disponible.

## Comparativa con modelos similares

No se dispone de datos publicados para comparar este paquete con alternativas equivalentes (por ejemplo, borradores especulativos tipo EAGLE, Medusa, Lookahead Decoding o `ngram` en `llama.cpp`) en la informacion proporcionada. La siguiente tabla recoge unicamente lo declarado por el autor sobre este paquete y sobre la linea base interna `NO-DAG`; las celdas de alternativas externas se marcan como no disponibles.

| Caracteristica | nanobranch-qwen38-qwen4 | NO-DAG (linea base propia) | Borradores especulativos externos |
|---|---|---|---|
| Tamano en disco | 12,61 MiB + 4,41 MiB | 0 MiB | no disponible |
| Coste en VRAM | 0 MiB | 0 MiB | no disponible |
| Latencia de consulta | 2,38 µs p50 (CPU) | no aplica | no disponible |
| tok/step (codigo/docs, doble ciego) | 1,324 | 1,287 | no disponible |
| wake_prec (doble ciego) | 83,5% | no aplica | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- El artefacto es especifico de los tokenizadores de Qwen/Qwen3.8-Flash-Next y Qwen/Qwen4-35B-A3B. Si el tokenizador objetivo cambia (version, vocabulario o especiales), la verificacion por sentinelas rechazara la activacion; es un comportamiento seguro pero inhabilita el acelerador hasta regenerar el paquete.
- Las cifras de rendimiento publicadas (hits de 5,87%-6,41% y `tok/step` de 1,237-1,324) son bajas en terminos absolutos: la mejora de velocidad declarada es de entre 1,18x y 1,24x en simulacion, y no se han validado en produccion real sobre GPU ni con modelos cuantizados.
- Las mediciones se han realizado en Apple M5 Max con costes ROB calibrados para ese chip; el rendimiento en otras arquitecturas (x86, servidores con GPU dedicadas) no esta disponible.
- El repositorio tiene 0 descargas y 0 likes, tamano 0,0 GB y fue creado y actualizado el 2026-12-30: no hay evidencia publica de uso independiente ni de auditoria externa.
- El paquete declara 100,000% de coincidencia bit a bit en greedy y rechazo exacto en muestreo, pero esa garantia depende de la implementacion del motor anfitrion (`llama.cpp`, mlx, etc.) y no se ha verificado de forma independiente.
- La licencia Apache 2.0 permite uso comercial con atribucion y concesion de patentes, pero el usuario debe revisar la seccion 3 (terminos de patente) y la clausula de retaliacion defensiva antes de integrarlo en un producto.
- No hay informacion sobre sesgos, alucinacion o limites de idioma propios, porque el artefacto no genera contenido; esas cuestiones dependen de los modelos Qwen subyacentes.
- El modelo base Qwen/Qwen4-35B-A3B aparece listado en la metadata y en la model card, pero la especificacion de arquitectura del paquete se refiere a `native_mtp=False`; no se detalla como afecta a modelos con MTP nativo.
- No se proporcionan resultados de benchmarks tipicos (MMLU, HumanEval, GSM8K) ni informacion sobre requisitos de contexto; la ficha no puede avalar calidad de generacion del modelo subyacente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WinterCharm/nanobranch-qwen38-qwen4
- Codigo e integraciones (GitHub): https://github.com/wintercharm/nanobranch
- Modelo base 1: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base 2: https://huggingface.co/Qwen/Qwen4-35B-A3B

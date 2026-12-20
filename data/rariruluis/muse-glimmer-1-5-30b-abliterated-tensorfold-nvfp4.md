# rariruluis/Muse-Glimmer-1.5-30B-abliterated-TensorFold-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-abliterated-TensorFold-NVFP4 es un checkpoint cuantizado de solo texto derivado de la familia Muse Glimmer 1.5 30B de Meta Superintelligence Labs, pasando por la variante "abliterated" de mrfakename y por una cuantizacion NVFP4 W4A4 publicada por el usuario rariruluis. El modelo conserva la arquitectura y la tokenizacion del original, pero sustituye 416 matrices (attention y MLP en 52 capas) por pesos NVFP4, reduciendo el peso de GPU de 55.709.561.856 bytes a 19.536.704.512 bytes sin entrenamiento adicional.

Su relevancia es fundamentalmente de infraestructura: es una receta reproducible de inferencia 4-bit en GPU Blackwell (SM 120) con decodificacion especulativa mediante un modelo auxiliar DFlash-2, que en las mediciones del autor alcanza 145,86 tok/s de mediana en generacion general frente a 75,73 tok/s de una configuracion llama.cpp Q4_K previa. No es un modelo de proposito general: requiere un formato propietario (`tensorfold_nvfp4_v1`), parches de TensorFold y hardware Blackwell, y no carga en Transformers estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas (attention + MLP), arquitectura heredada de Muse Glimmer 1.5 30B (tipo `muse_glimmer` en config.json) |
| Parametros totales | 16.845.652.096 segun metadatos del Hub; el nombre comercial indica 30B y el autor reporta 55.709.561.856 bytes en BF16 para los pesos de texto |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.048.576 tokens (configuracion de servidor por defecto: 1.048.576 x 2 slots) |
| Tipos de cuantizacion | NVFP4 W4A4: valores E2M1 con escala E4M3 cada 16 elementos, empaquetados en U8, mas escala FP32 al final de cada matriz; activaciones de entrada cuantizadas a NVFP4 en inferencia. Embeddings, capa de salida, normalizaciones y KV cache en BF16; residuales y acumulacion en FP32 |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; el benchmark del autor incluye tareas de traduccion) |
| Licencia | Apache 2.0, sujeta ademas a Muse Glimmer Usage Policy; uso no previsto para menores de 18 anos |
| Formato de pesos | safetensors en 12 shards, formato propietario `tensorfold_nvfp4_v1`; incluye SHA256SUMS |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 52 capas con bloques de attention y MLP, heredado de Muse Glimmer 1.5 30B. La variante de mrfakename elimina el encoder de vision y los adaptadores, por lo que el checkpoint resultante es exclusivamente de texto y no acepta entradas de imagen o video. Sobre esa base BF16, rariruluis convirtio 416 matrices (attention y MLP de las 52 capas) a NVFP4 y anadio cuantizacion de activaciones a 4 bits (W4A4), sin ningun tipo de entrenamiento posterior ni ajuste fino.

La innovacion tecnica esta en el stack de inferencia, no en el modelo: el formato `tensorfold_nvfp4_v1` con escalas E4M3 por grupo de 16 elementos y escala FP32 por matriz, junto con un kernel parcheado de TensorFold para SM 120 (Blackwell) y decodificacion especulativa con el modelo auxiliar DFlash-2 de Meta. El autor reporta que el checkpoint no es cargable con Transformers estandar, ModelOpt ni TensorFold sin parchear. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo original uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con modo de razonamiento controlable mediante `reasoning_effort` (el autor lo evalua en `low`).
- Razonamiento multi-paso y tareas de recuperacion sobre contextos muy largos: el autor verifico correctamente la recuperacion de codigo de referencia en una entrada de 1.030.925 tokens con dos peticiones concurrentes.
- Traduccion: el benchmark del autor incluye un lote de 24 tareas de traduccion.
- Llamada a herramientas: la model card advierte de "llamadas a herramientas no intencionadas" en la variante abliterated, lo que implica que el modelo soporta tool calling pero con riesgo de invocaciones espurias.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Sin capacidad de vision ni de audio: el encoder visual y los adaptadores fueron eliminados en la variante de texto.
- Decodificacion especulativa con modelo auxiliar DFlash-2 para acelerar la generacion (capacidad del stack de inferencia, no del modelo en si).

## Casos de uso

- Recuperacion sobre repositorios de codigo completos: con 1.048.576 tokens de contexto, el modelo puede indexar un monorepo o una base de codigo extensa en una sola pasada y responder preguntas de localizacion, como demuestra la prueba del autor con 1.030.925 tokens de entrada.
- Traduccion por lotes en servidor: el autor procesa 24 tareas de traduccion en 22,942 segundos con W4A4 + DFlash-2, frente a 33,976 segundos con llama.cpp Q4_K, lo que lo hace adecuado para pipelines de traduccion masiva en una sola GPU Blackwell.
- Asistentes conversacionales de baja latencia: el TTFT de 75,7 ms en prompt corto y 86,79 tok/s de generacion permiten interfaces de chat interactivas con respuesta percibida como inmediata.
- Procesamiento de documentos largos con dos slots concurrentes: la configuracion por defecto de 1.048.576 x 2 slots permite atender dos peticiones de contexto extremo en paralelo, util para analisis de contratos, informes o expedientes.
- Generacion de codigo asistida en IDE con tool calling: el modelo puede integrarse en flujos de edicion donde invoque herramientas, aunque la advertencia sobre llamadas no intencionadas obliga a validar cada invocacion antes de ejecutarla.
- Investigacion sobre cuantizacion 4-bit en Blackwell: el checkpoint y la receta sirven como referencia reproducible para medir el impacto de W4A4 con escalas E4M3 y decodificacion especulativa frente a Q4_K o W4A16.
- Servicio interno con control de acceso: el `serve.sh` del autor escucha solo en loopback y exige API key, lo que encaja en despliegues internos de un solo nodo con datos sensibles.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad, no de calidad. Entorno: RTX PRO 6000 Blackwell Max-Q 96 GB x 1, limite de 300 W, TensorFold `c1b50a18`, parche `67ec6530a08b`, CUDA 13.1.1, temperatura 0, `reasoning_effort=low`, sin cache de entrada. Medianas de 6 repeticiones.

| Configuracion | TTFT corto (ms) | Gen. corto (tok/s) | TTFT 2 peticiones (ms) | Gen. 2 pet. (tok/s) | Total 2 pet. (tok/s) | TTFT largo (ms) | Gen. largo (tok/s) | 24 tareas (s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| llama.cpp Q4_K (b13494) | 292,9 | 78,99 | 373,2 | 72,21 | 113,88 | 1.251,5 | 76,39 | 33,976 |
| TensorFold EXL3 | 275,7 | 43,69 | 491,8 | 37,50 | 63,45 | 1.916,4 | 41,33 | 58,136 |
| TensorFold W4A16 | 230,5 | 48,63 | 413,6 | 41,08 | 70,41 | 1.551,5 | 45,71 | 51,238 |
| W4A4 sin especulacion (control) | 87,1 | 71,60 | 139,2 | 67,63 | 124,33 | 436,6 | 66,24 | 28,980 |
| W4A4 + DFlash-2 (produccion) | 75,7 | 86,79 | 131,8 | 78,28 | 140,49 | 427,5 | 105,61 | 22,942 |

Mediana de velocidad en 6 tareas de generacion general: 75,73 tok/s en la configuracion anterior y 145,86 tok/s con W4A4 + DFlash-2 (1,93x). Prompts cortos de unos 400 tokens y largos de unos 3.688 tokens, con 96 tokens generados en cada caso. El TTFT mide el primer evento SSE no vacio, incluyendo el razonamiento. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU obligatoria: NVIDIA Blackwell con compute capability SM 120 (por ejemplo, RTX PRO 6000 Blackwell). El formato `tensorfold_nvfp4_v1` y los parches de TensorFold no funcionan en generaciones anteriores.
- VRAM: el proceso de GPU consume 52.104 MiB tras el arranque en el entorno de validacion, incluyendo el modelo auxiliar DFlash-2, KV cache BF16 de 1.048.576 tokens x 2 slots y espacio de trabajo. El peso del modelo son 19.536.704.512 bytes; el resto es KV, auxiliar y buffers.
- No cabe en GPU de consumo: ni RTX 4090 (24 GB) ni RTX 5090 (32 GB) disponen de VRAM ni de SM 120 compatible con el kernel.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI en su estado actual. Requiere compilar TensorFold con el parche indicado (`build.sh` del repositorio del autor) y arrancar con `serve.sh`, que escucha en loopback y exige API key.
- Modelo auxiliar: DFlash-2 debe descargarse por separado desde `meta-models/Muse-Glimmer-1.5-30B-assistant`.
- Latencia y throughput: ver la tabla de benchmarks; en el mejor caso, TTFT de 75,7 ms y 105,61 tok/s en prompt largo con decodificacion especulativa. En la prueba de contexto extremo, dos peticiones de 1.030.925 tokens tardaron aproximadamente 17 y 33 minutos respectivamente, incluyendo espera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated-TensorFold-NVFP4 (este) | 16.845.652.096 en metadatos; 30B nominal | 1.048.576 | NVFP4 W4A4, `tensorfold_nvfp4_v1` | 145,86 tok/s mediana (W4A4 + DFlash-2) | Apache 2.0 + Usage Policy | Hugging Face, requiere build parcheado |
| Muse-Glimmer-1.5-30B-abliterated (mrfakename) | 30B nominal | No disponible en la informacion | BF16 | No disponible | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (Meta Superintelligence Labs) | 30B nominal | No disponible en la informacion | BF16, incluye vision | No disponible | Apache 2.0 + Usage Policy | Hugging Face (meta-models) |
| Configuracion llama.cpp Q4_K del mismo modelo | 30B nominal | No disponible | GGUF Q4_K | 75,73 tok/s mediana | Apache 2.0 | Local, via llama.cpp b13494 |

La comparativa se limita a variantes del mismo modelo base porque no se han proporcionado datos de modelos externos equivalentes. La diferencia clave entre las tres variantes es el formato de pesos y el stack de inferencia, no la arquitectura.

## Limitaciones y advertencias

- La variante abliterated modifica el comportamiento de rechazo del modelo original: pueden aparecer salidas danosas, respuestas inexactas y llamadas a herramientas no intencionadas. Las evaluaciones de seguridad del modelo original no son aplicables.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados en la informacion disponible.
- El checkpoint no carga en Transformers estandar, ModelOpt ni TensorFold sin parchear; el formato `tensorfold_nvfp4_v1` es especifico de esta receta.
- Requiere GPU Blackwell SM 120 y un modelo auxiliar adicional; el consumo real de VRAM (52.104 MiB) supera ampliamente el tamano del peso (19,5 GB) por la KV cache de 1.048.576 tokens x 2 slots en BF16.
- Sin soporte de imagen ni video tras eliminar el encoder visual y los adaptadores.
- La model card no declara idiomas soportados; el rendimiento multilingue no esta verificado.
- Las mediciones de velocidad comparan configuraciones con ajuste base y parametros de inferencia distintos, y se truncaron por numero de tokens generados, no por calidad de respuesta; no son una evaluacion de calidad.
- Licencia Apache 2.0 con Muse Glimmer Usage Policy adicional y restriccion de uso a mayores de 18 anos; revisar ambas antes de un despliegue comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- El autor recomienda control de acceso, inspeccion de salidas y confirmacion humana en operaciones criticas con herramientas externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rariruluis/Muse-Glimmer-1.5-30B-abliterated-TensorFold-NVFP4
- Modelo base (abliterated): https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated
- Revision concreta del modelo base: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated/tree/ab706eaaf09371da243405ac1c270a35347b28ca
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo auxiliar DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/tree/f8417c127ef82fd30337acd210ea2a89c9f9f65c
- Repositorio de la receta (parches, build, benchmarks): https://github.com/rluisr/Muse-Glimmer-1.5-30B-tensorfold-receipe
- Registro de mediciones: https://github.com/rluisr/Muse-Glimmer-1.5-30B-tensorfold-receipe/tree/main/results
- Instrucciones de arranque: https://github.com/rluisr/Muse-Glimmer-1.5-30B-tensorfold-receipe#起動

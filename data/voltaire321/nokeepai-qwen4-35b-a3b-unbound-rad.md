# voltaire321/nokeepai-qwen4-35b-a3b-unbound-rad

## Resumen

voltaire321/nokeepai-qwen4-35b-a3b-unbound-rad es una conversion al formato propietario Radiance (`.rad`) del modelo nokeepai/Qwen4-35B-A3B-Unbound, un transformer de mezcla de expertos (MoE) de la familia Qwen4. La conversion la firma el usuario voltaire321 y utiliza la libreria radiance junto con la herramienta `llama-toolchest`. El artefacto resultante pesa 54,52 GiB y esta pensado para servirse en un nodo con paralelismo de tensor `tp=2` y una ventana de contexto declarada de 1.048.576 tokens.

El interes tecnico de esta ficha reside en la receta de cuantizacion: el checkpoint se comprime a int8 en todas las proyecciones lineales del tronco (con rotacion Hadamard por bloques de 128 a lo largo de la dimension K), los 256 expertos enrutados por capa se cuantizan tambien a int8 rotado, las matrices de mezcla de hyper-connections y la cabeza MTP pasan a FP8 E4M3 y la tabla n-grama a E4M3 con escala fija. La cuantizacion es data-free (no se lee ningun conjunto de calibracion), lo cual abarata la reproducibilidad de la conversion.

La publicacion tiene 0 descargas y 0 likes en el momento de la consulta y no declara licencia ni idiomas soportados, por lo que debe tratarse como un artefacto experimental de un tercero sobre un modelo base ajeno, no como una release lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe` en checkpoint, mapeado a `qwen4exp_fp8` en runtime): 40 capas, hidden 2048, 256 expertos de 512 con top-8, delta net, n-gram layer (PLE), hyper-connections `hc_lowrank` 256 y capa MTP |
| Parametros totales | 35B (según denominacion del modelo base; no se detalla desglose) |
| Parametros activos | ~3B (según denominacion "A3B"; no se detalla desglose) |
| Longitud de contexto | 1.048.576 tokens (objetivo de layout; `max-model-len: 1048576`) |
| Tipos de cuantizacion | int8 rotado por bloques de 128 (tronco y expertos), FP8 E4M3 con escalas f32 (hyper-connections y MTP), E4M3 con escala fija (tabla n-grama), u2 (draft head MTP); bf16 en router, shared expert gate, indexer QSA, proyecciones a/b del delta net, normas, embedding, inyeccion PLE y vision tower |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Radiance `.rad` (54,52 GiB por fichero `iq8r`); libreria `radiance` |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen4 y usa una topologia MoE con 40 capas, dimension oculta 2048, 256 expertos enrutados de 512 columnas cada uno con top-8, una capa "delta net" (linear attention) y una "n-gram layer" PLE (probablemente de prompt look-up embeddings) con tabla de 160M filas por 128. Incorpora hyper-connections de bajo rango (`hc_lowrank` 256), un tower de vision y una cabeza MTP (multi-token prediction) con un draft head de 2 bits para decodificacion especulativa. La receta indica que la arquitectura sirve en runtime bajo `qwen4exp_fp8`, la misma que Qwen3.8-Flash-Next.

La conversion no entrena nada: es puramente de formato y precision. Se parte del release en bf16 y se aplica round-to-nearest con busqueda de escala sobre int8 simetrico (-127..127), con una escala bf16 por (fila, 128 de K) y rotacion Hadamard (FWHT-128) en todas las lineas del tronco, en los expertos y en las proyecciones key/value de la capa n-grama. Las matrices `hc_down` (forma [256, 8192], escala por 128 columnas) y `hc_up` ([8192, 256], escala por 64) se dejan en E4M3 con escalas f32, igual que `mtp.fc_hidden` y `mtp.fc_embedding`. La tabla `ple_ngram` se guarda en E4M3 con una escala bf16 unica fijada a 8,72802734375e-3 (absmax medido previamente sobre 128 shards bf16: 2,296875), lo que deja 1,70x de margen. El `lm_head` se cuantiza a int8 sin rotar y el draft head MTP a 2 bits con escala f16. No se lee ningun conjunto de calibracion en ningun paso. La conversión usa la imagen `stilldeadcode/radiance:2.13.0` y el fichero `qwen4-35b-a3b-iq8r.recipe`.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de alta eficiencia (top-8 sobre 256 expertos).
- Razonamiento multi-paso y soporte de deltas lineales para secuencias largas.
- Ventana declarada de 1.048.576 tokens con KV cache en i8, pensada para contextos masivos.
- Capa de atencion delta net (linear attention) integrada en el tronco.
- MTP (multi-token prediction) con draft head de 2 bits, habilitando decodificacion especulativa.
- Vision: el checkpoint conserva un tower de vision en bf16.
- Tabla n-grama PLE (160M x 128) para memoria de prompt.
- Tool calling y function calling: no se documenta explicitamente en la informacion disponible.
- Soporte de agentes: no se documenta explicitamente.
- Idiomas: no disponible.
- Thinking mode: no se menciona en la informacion disponible.

## Casos de uso

- Analisis de codigo en repo completo: la ventana de 1.048.576 tokens permite cargar un repositorio entero en un solo prompt y pedir auditorias o refactors sin chunking.
- Generacion de documentacion tecnica sobre ficheros extensos (logs, dumps, actas), aprovechando el contexto largo y el KV cache int8 para reducir huella de memoria.
- Decodificacion especulativa en servicio: la cabeza MTP integrada permite levantar un speculator en el mismo despliegue Radiance y mejorar el throughput en generacion de codigo o resumen.
- Asistente sobre bases de conocimiento con documentos de 500k-1M tokens, donde otras ventanas de 128k requieren RAG y perderian coherencia global.
- Rag con reordenamiento por ventana larga: el modelo puede reordenar cientos de chunks con contexto amplio y luego comprimir a una respuesta.
- Evaluacion comparativa de cuantizaciones: el artefacto sirve como referencia de calidad de la receta `iq8r` frente a bf16 y a otras cuantizaciones mediante KLD y Top-1 Agreement.
- Prototipado de inferencia multimodal sobre documentos con imagenes: el tower de vision permanece en bf16, asi que se puede usar en tareas de VQA simples sin reentrenar.
- Despliegue interno con `tp=2` en un nodo con dos GPUs de 80 GB: el fichero de 54,52 GiB cabe con holgura y permite `max-num-seqs: 8` con KV cache i8 segun la receta de servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la verificacion de calidad de la cuantizacion mediante divergencia KL frente al checkpoint de referencia (presumiblemente bf16):

| Metrica | Valor |
|---|---|
| Mean KLD | 0,0157 |
| Median KLD | 0,0062 |
| p99 KLD | 0,1454 |
| Top-1 Agreement | 94,16% |
| Posiciones evaluadas | 1131 |

## Requisitos de hardware

- VRAM estimada: el fichero `nokeepai-qwen4-35b-a3b-unbound-iq8r.rad` ocupa 54,52 GiB; con KV cache i8 y overhead de activaciones, el despliegue cabe en dos GPUs de 80 GB con `tp=2`.
- GPU recomendadas: 2x A100 80GB o 2x H100 80GB, dado el layout `tp=2` que asume la receta. Una sola GPU de 80GB no cubre la suma de pesos + KV cache en configuraciones de secuencias largas.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) ni en GPUs consumer actuales sin una version mas agresivamente cuantizada, que no esta publicada.
- Opciones de despliegue: el unico backend documentado es Radiance (imagen `stilldeadcode/radiance:2.13.0`, `tp: 2`, `max-num-seqs: 8`, `kv-cache-dtype: i8`). No hay conversion publicada a GGUF ni soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican medidas concretas. La receta declara `max-num-seqs: 8` y la cabeza MTP habilitada para especulacion.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Los modelos de referencia mas cercanos por arquitectura serian Qwen3.8-Flash-Next (misma arquitectura `qwen4exp`) y el propio base `nokeepai/Qwen4-35B-A3B-Unbound` en bf16; ninguno de los dos tiene ficha con datos de rendimiento en la fuente consultada, por lo que no es posible tabular comparaciones numericas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| voltaire321/nokeepai-qwen4-35b-a3b-unbound-rad | 35B totales / ~3B activos (segun nombre) | 1.048.576 | no disponible | Radiance `.rad` (int8/FP8/E4M3/u2) |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B totales / ~3B activos | no disponible | no disponible | bf16 (presumiblemente safetensors) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: ni el fichero ni la model card especifican terminos de uso comercial. Debe verificarse la licencia del modelo base antes de cualquier despliegue productivo.
- Cero traccion publica (0 descargas, 0 likes) y origen en un usuario individual: no hay evidencia de revisiones independientes de la receta ni del empaquetado.
- La verificacion de calidad se limita a 1131 posiciones y a una sola metrica (KLD y Top-1 Agreement frente a bf16). Es una muestra pequena para garantizar comportamiento en contextos de 1M tokens o en tareas de agentes.
- Formato propietario `.rad`: no hay soporte conocido en ecosistemas estandar (vLLM, llama.cpp, TGI, Ollama). La portabilidad queda atada a Radiance.
- La precision de la tabla n-grama depende de una escala fija calculada de antemano; cambios en el modelo base invalidarian esa calibracion y exigirian regenerar la receta.
- La decomposition de parametros (35B / ~3B activos) proviene solo del nombre del modelo base; no hay ficha que confirme el desglose.
- No hay evidencia de benchmarks de razonamiento, codigo o matematicas, ni de comportamiento multilingue, ni de evaluacion de sesgos o alucinacion.
- El KV cache en i8 y 1M de contexto introducen riesgo de perdida de fidelidad en razonamiento largo; conviene validar empiricamente la tarea concreta antes de asumir ventana completa.
- El tower de vision permanece en bf16 y no se documenta que tareas VLM estan soportadas.

## Enlaces

- Hugging Face: https://huggingface.co/voltaire321/nokeepai-qwen4-35b-a3b-unbound-rad
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Repositorio Radiance: https://git.radiance.stilldeadco.de/radiance/radiance-ro

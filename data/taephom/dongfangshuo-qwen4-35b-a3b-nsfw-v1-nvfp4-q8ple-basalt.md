# Taephom/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-NVFP4-Q8PLE.basalt

## Resumen

El modelo `Taephom/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-NVFP4-Q8PLE.basalt` es una conversion cuantizada, en formato Basalt v2, del modelo base `dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1`, un fine-tune NSFW orientado a generacion de texto en chino e ingles. Lo publica el usuario Taephom el 25 de diciembre de 2026 y acumula 1545 descargas con un unico like. Su objetivo es ofrecer el modelo en un unico fichero compatible con el runtime Basalt, manteniendo los expertos enrutados (MoE) en NVFP4 sin perdida y elevando la tabla PLE de n-gramas a `Q8_0`.

La nomenclatura 35B-A3B indica un modelo de mezcla de expertos con aproximadamente 35 mil millones de parametros totales y del orden de 3 mil millones activos por token, aunque la model card no explicita esas cifras de forma numerica. La arquitectura combina capas densas con un bloque de expertos MoE (40 capas x 256 expertos segun la descripcion de los tensores), mas un tower de vision y un drafter MTP para decodificacion especulativa. El contexto maximo soportado en la configuracion de referencia es de 128 000 tokens con KV cache en `int8`.

Es relevante ahora porque demuestra que un modelo de ~35B en MoE con cuantizacion NVFP4 y tabla PLE en `Q8_0` (21,76 GB frente a 11,52 GB en `IQ4_NL`) puede cargarse en 16 GB de VRAM gracias a un offload de ~19,9 GiB en memoria del sistema, alcanzando unos 120 tok/s en una RTX 5060 Ti, un dato de referencia util para despliegues en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques MoE; mezcla de capas densas (Attention, Gated DeltaNet, shared experts) y expertos enrutados; incluye tower de vision y drafter MTP |
| Parametros totales | ~35B (segun nomenclatura del modelo; cifra exacta no disponible) |
| Parametros activos | ~3B (segun nomenclatura "35B-A3B"; cifra exacta no disponible) |
| Longitud de contexto | 128 000 tokens (contexto maximo configurado en el ejemplo de uso; no disponible si proviene del modelo base o es limite fijo) |
| Tipos de cuantizacion | NVFP4 (E2M1 con escalas UE4M3) para expertos enrutados; Q8_0 para tabla PLE; int8 para backbone denso, `lm_head`, matrices hyper-connection en `hc_fp8`; `q2_0` en los expertos del MTP drafter; BF16 en tensores pequenos (router, norms, conv1d) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | other (revisar condiciones; etiqueta `not-for-all-audiences` y contenido NSFW) |
| Formato de pesos | Basalt v2 (`.basalt`), fichero unico de 44 073 094 894 bytes (41,05 GiB) |
| Hash SHA256 | `50f726371afdaf07a9b142ae2d43d9eadf6c716dba2164ecbe2f23623fa5b92a` |
| Tamanio del repositorio | 44,1 GB |
| Runtime requerido | Basalt 0.8.0 o superior |

## Arquitectura y entrenamiento

Se trata de un MoE con expertos enrutados repartidos en 40 capas x 256 expertos, segun el desglose de conversion del autor. Los expertos enrutados ocupan 16,875 GiB y se importan de forma bit-exacta desde los `nvfp4-pack-quantized` del checkpoint fuente (calibrado con `requires_calibration_data: true`), sin dequantizar y requantizar: los `weight_packed` en E2M1 y los `weight_scale` en UE4M3 se transfieren tal cual a los bloques NVFP4 nativos de Basalt, con `1.0 / weight_global_scale` almacenado en el tail FP32. El backbone no experto se cuantiza una sola vez desde BF16: `dense_i8` (1,323 GiB) para atencion, Gated DeltaNet y shared experts; `head_i8` (0,475 GiB) para `lm_head`; `hc_fp8` (0,329 GiB) para las matrices hyper-connection; y `dense` (0,121 GiB) para gates del router, norms, conv1d y tensores pequenos.

El fichero incluye tambien un drafter MTP (`mtp/*`, 0,252 GiB) convertido desde `model_mtp.safetensors`, con 31 tensores BF16, expertos MTP en `q2_0` y un `draft_vocab`, asi como un tower de vision (`vision/*`, 0,856 GiB) convertido desde `model.visual.*` con `mmproj` y `text_vocab`. El componente DFlash2 no esta incluido (`Has DFlash2: False`). Una etapa posterior sustituye `per_layer_token_embd.weight` de forma `[128, 160003584]` desde `IQ4_NL` a `Q8_0`, extrayendola byte a byte de `Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Q4_K_M-imatrix.gguf`; el resto de secciones se conserva identica a la conversion NVFP4 original.

No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. Si se documentan los parametros de muestreo recomendados del `recipe.json` upstream: `reasoning_effort="low"`, `temperature=0.72`, `top_p=0.92`, `top_k=40`, `min_p=0.05`, `repetition_penalty=1.03`, `presence_penalty=0.05`.

## Capacidades

- Generacion de texto en chino e ingles, con capacidad de razonamiento estructurado mediante etiquetas think (el modelo usa un formato de "thinking" que conviene respetar con el parche de encoding indicado por el autor).
- Capacidad de vision: el fichero incluye el tower de vision, y la configuracion de ejemplo activa `vision: dynamic`.
- Decodificacion especulativa integrada con drafter MTP (`drafter: mtp`), con una tasa de aceptacion aproximada del 40 % reportada por el autor.
- Soporte de contexto extendido hasta 128 000 tokens con KV cache cuantizado a `int8`.
- No se documenta en la model card soporte de tool calling, function calling ni uso como agente multi-paso.
- Modelo orientado a contenido NSFW y etiquetado como `not-for-all-audiences`, lo que sugiere un fine-tune orientado a dominios de contenido adulto, sin que la model card detalle la composicion exacta de los datos.

## Casos de uso

- Generacion de rol y ficcion interactiva en chino o ingles: el contexto de 128 000 tokens permite mantener conversaciones largas con memoria de turnos previos. Requiere aplicar el parche de `qwen4_encoding.py` para que el modelo conserve el formato de etiquetas think entre turnos.
- Despliegue local en hardware de consumo: con `kv: int8` y el drafter MTP, el autor reporta 19,9 GiB cargados en 16 s y unos 120 tok/s en una RTX 5060 Ti de 16 GB con 32 GB de RAM, lo que lo hace viable para estaciones de trabajo domesticas sin GPU de datacenter.
- Prototipado de analisis multimodal ligero: el tower de vision incluido permite procesar imagenes junto a texto, util para descripcion de imagenes o dialogos sobre contenido visual, aunque no se detalla la calidad ni el formato soportado.
- Investigacion sobre cuantizacion NVFP4: el fichero sirve como caso de estudio reproducible de conversion bit-exacta de expertos MoE a NVFP4 con preserves de precisión en capas sensibles, y de sustitucion controlada de la tabla PLE a `Q8_0`.
- Evaluacion de decodificacion especulativa: la integracion de MTP con una tasa de aceptacion del 40 % permite medir el impacto en throughput de la especulacion en modelos MoE cuantizados.
- Benchmark de latencia para memoria offload: el caso "cabe en 16 GB con 19,9 GiB cargados" sirve para validar estrategias de offload en runtimes Basalt y comparar con cuantizaciones GGUF alternatives.
- Pruebas de consistencia de thinking: el autor documenta tres parches necesarios en Basalt (`qwen4_encoding.py`) para evitar que se omita el bloque think; util para quien integre este modelo en SillyTavern u otros clientes que no reenvian `reasoning_content`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Solo se reporta una medida de throughput:

| Metrica | Valor | Hardware | Configuracion |
|---|---|---|---|
| Memoria cargada | 19,9 GiB | RTX 5060 Ti 16 GB + 32 GB RAM + i5-12600KF | KV `int8`, contexto 128K, drafter MTP, vision dynamic |
| Tiempo de carga | ~16 s | mismo equipo | - |
| Velocidad de decodificacion | ~120 tok/s | mismo equipo | - |
| Tasa de aceptacion MTP | ~40 % | mismo equipo | - |

No hay comparativa con variantes GGUF del mismo modelo ni con otros fines-tunes de la misma familia en los datos disponibles.

## Requisitos de hardware

- VRAM para inferencia: el autor reporta 19,9 GiB cargados en 16 GB de VRAM con 32 GB de RAM, lo que implica offload parcial a memoria del sistema; el fichero `.basalt` ocupa 41,05 GiB en disco y la tabla PLE en `Q8_0` suma 21,76 GB, por lo que en configuraciones sin offload la huella es notablemente mayor.
- GPU recomendadas: RTX 5060 Ti 16 GB (configuracion probada por el autor), con margen por encima de 16 GB en GPUs como RTX 4090, A100 o H100 para mantener todo en VRAM y evitar offload.
- Cabe en GPU de consumo: si, en el caso medido (RTX 5060 Ti 16 GB con RAM adicional), con un rendimiento de ~120 tok/s.
- Runtimes/opciones de despliegue: Basalt 0.8.0 o superior (formato nativo `.basalt`); no se indica compatibility con vLLM, llama.cpp, Ollama o TGI para este fichero concreto (el autor menciona solo un "Working Reference Jinja Template (for GGUF / llama.cpp / LM Studio Clients)", pero sin completarlo en la model card).
- Latencia y throughput: ~120 tok/s en decodificacion en el hardware referido; no se reporta latencia de prefilling ni throughput para lotes mayores.
- KV cache: `int8` en la configuracion probada, con `max-context` de 128 000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1` | ~35B (A3B), BF16 original | no disponible | no disponible | other (upstream) | Hugging Face, modelo base |
| `Taephom/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-NVFP4-Q8PLE.basalt` | ~35B (A3B), cuantizado NVFP4 + Q8_0 PLE | 128K con KV int8 | ~120 tok/s decodificacion en RTX 5060 Ti 16 GB + 32 GB RAM | other | Hugging Face, 1545 descargas |
| `Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Q4_K_M-imatrix.gguf` (origen de la tabla PLE) | ~35B (A3B), GGUF en Q4_K_M | no disponible | no disponible | other | Referenciado en la model card; no se detalla su disponibilidad publica |

La comparativa se limita a variantes del mismo modelo base, ya que no hay datos de otros modelos de la misma clase NSFW y tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido NSFW: la model card incluye la etiqueta `not-for-all-audiences`; el modelo esta afinado para contenido adulto y no es apto para despliegues abiertos ni para uso con publico general sin filtrado adicional.
- Licencia `other`: no se especifican los terminos concretos, por lo que antes de uso comercial es necesario revisar la licencia del modelo base `dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1` y del runtime Basalt.
- Idiomas limitados a chino e ingles; no hay informacion sobre calidad en castellano u otros idiomas.
- No se publican benchmarks estandar, por lo que las afirmaciones de calidad del modelo base no estan verificadas numericamente en la model card.
- Riesgo de alucinacion no caracterizado en los datos; el modelo de base es un fine-tune NSFW sin datos de RLHF visibles.
- El formato de thinking requiere un parche manual del runtime Basalt (`serve/models/qwen4_encoding.py`, tres ediciones concretas: forzar `reasoning_effort = "low"`, anadir salto de linea tras `THINK_O`, y omitir bloques think vacios en turnos historicos). Sin este parche, el modelo puede omitir el formato de razonamiento o perderlo a partir del segundo turno.
- El runtime minimo es Basalt 0.8.0; no se documenta compatibilidad con llama.cpp, vLLM u otros motores para este fichero.
- El fichero `.basalt` pesa 41,05 GiB y la tabla PLE en `Q8_0` aporta 21,76 GB, por lo que el espacio en disco y la RAM para offload son requisitos practicos relevantes.
- En la model card se menciona un "Working Reference Jinja Template" para clientes GGUF/llama.cpp/LM Studio, pero el fragmento no se incluye completo en la informacion disponible.
- La cuantizacion de los expertos es bit-exacta respecto al checkpoint NVFP4 calibrado, pero no se documenta la perdida de calidad frente al modelo BF16 original.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Taephom/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-NVFP4-Q8PLE.basalt
- Modelo base: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1
- Checkpoint GGUF de origen de la tabla PLE (referenciado, sin URL explicita): `Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Q4_K_M-imatrix.gguf`
- No se proporcionan enlaces a papers, blogs, repositorios ni demos en la informacion disponible.

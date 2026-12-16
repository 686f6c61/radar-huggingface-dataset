# tirex2001/Qwen4-35B-A3B-DACAN

## Resumen

Qwen4-35B-A3B-DACAN es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario tirex2001 para ejecutarse en el motor de inferencia DACAN. Se trata de un transformer MoE (mixture of experts) con 40 capas, 256 expertos enrutados por capa y top-8 activos, cuyos pesos se almacenan en una mezcla de NVFP4 (expertos gate/up/down con escalas FP32 por matriz) y Q8_0 (proyecciones densas, embeddings, salida y la tabla PLE). El repositorio ocupa 45,9 GB y los metadatos del Hub declaran 55.518.096.512 parametros totales.

El modelo esta pensado para despliegue local en GPUs de consumo con memoria limitada: el autor reporta mediciones en dos RTX 2080 Ti de 22 GB (sm75), alcanzando 127,6-128,8 tok/s en decodificacion y 3.610-3.871 tok/s en prefill con un usuario. La ventana de contexto nativa registrada en metadatos es de 1.048.576 tokens, aunque el propio autor advierte que se trata de un dato de metadatos y no de una longitud medida ni de un volumen que quepa por si solo en VRAM.

Su relevancia radica en que demuestra una via de cuantizacion mixta NVFP4/Q8_0 para modelos MoE grandes en hardware sin soporte nativo de FP4 (sm75), ademas de incluir un cabezal MTP (multi-token prediction) para decodificacion especulativa y un proyector de vision separado. La licencia del cuantizado es Apache 2.0, si bien los expertos NVFP4 quedan bajo NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos enrutados, top-8) |
| Parametros totales | 55.518.096.512 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (metadatos; no medido) |
| Tipos de cuantizacion | NVFP4 (expertos), Q8_0 (densas, embeddings, salida, PLE), BF16/F16/F32 (tensores sensibles) |
| Idiomas soportados | en, ru |
| Licencia | Apache 2.0 (base y cuantizado); NVIDIA Open Model License (expertos NVFP4) |
| Formato de pesos | GGUF (dos shards) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 40 capas y 256 expertos enrutados por capa, de los cuales se activan los 8 principales (top-8). La cuantizacion de tirex2001 parte de los pesos BF16 originales, no de un GGUF ya existente, y aplica NVFP4 a las proyecciones gate/up/down de los expertos con una escala FP32 por cada una de las 30.720 matrices. La tabla PLE (160.003.584 filas x 128 valores) se almacena en Q8_0 con 21.760.487.424 bytes y puede residir en RAM del sistema. Las proyecciones densas, embeddings y salida usan Q8_0, con tensores sensibles en BF16/F16/F32 segun el mapa de tipos incluido en el repositorio.

El autor no documenta en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base Qwen/Qwen4-35B-A3B y no estan disponibles en la informacion proporcionada. Como innovaciones tecnicas destacables, el repositorio incluye un cabezal MTP (multi-token prediction) para decodificacion especulativa que propone hasta dos tokens adelante y el modelo principal los verifica en una pasada, con tasas de aceptacion del 71-100 % segun la version del cabezal. Tambien se distribuye un proyector de vision (`mmproj/mmproj-Qwen4-35B-A3B-Q8_0.gguf`, 614.194.208 bytes) que, junto al encoder `dacan-vision` del motor, habilita entrada de imagenes.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Razonamiento y modo de pensamiento (thinking) con presupuesto configurable (`reasoning_budget_tokens`).
- Soporte de tool calling / function calling, aunque el formato nativo del modelo esta roto y requiere el parser de DACAN con `tool_call_recovery` para recuperar cinco formas de llamada.
- Razonamiento multi-paso y uso de agentes, con la advertencia de que con herramientas adjuntas y thinking activado se observaron 32/32 fallos por bucles a lo largo de un dia.
- Capacidad de vision condicionada: requiere el encoder `dacan-vision` y el proyector `mmproj` del repositorio; el modelo no ve imagenes por si solo.
- Decodificacion especulativa mediante cabezal MTP (hasta 2 tokens de borrador, verificados por el modelo principal).
- Contexto largo de hasta 1.048.576 tokens segun metadatos, con opcion de KV residente en RAM (`--kv-resident`).
- No se documentan capacidades de audio ni de generacion de codigo especificas mas alla de las propias de un LLM general.

## Casos de uso

- Asistente conversacional local en ruso e ingles: el modelo gestiona dialogos multi-turno con contexto largo (hasta 1M tokens en metadatos) y puede ejecutarse en dos RTX 2080 Ti de 22 GB a ~128 tok/s, adecuado para estaciones de trabajo sin GPUs de datacenter.
- Procesamiento de documentos extensos: con 131.072 tokens de contexto por slot y KV residente en RAM, permite analizar contratos, informes o libros completos en una sola pasada, a costa de 34 GB de RAM fijada y ~289 s de arranque.
- Agentes con tool calling en entornos controlados: integrado en el motor DACAN con `tool_call_recovery`, puede invocar funciones y recuperar llamadas mal formadas, siempre que se fije `reasoning_budget_tokens: 4096` y `repeat_stop_tokens: 64` para mitigar bucles.
- Generacion de texto en produccion con requisitos de memoria ajustados: la cuantizacion NVFP4/Q8_0 permite servir un MoE de ~55B parametros en 22 GB de VRAM por tarjeta, con opcion de un solo slot o `--batch 2`.
- Analisis de imagenes con el proyector `mmproj`: en escenarios que requieran descripcion o extraccion de informacion de imagenes, el modelo puede combinarse con el encoder `dacan-vision` del motor, aunque no se han publicado mediciones de velocidad de vision.
- Aceleracion de inferencia mediante decodificacion especulativa: el cabezal MTP (`mtp-q8-small/` o `mtp-q2/`) permite reducir latencia en decodificacion con tasas de aceptacion del 71-100 %, util en servicios interactivos con prompts de 4K y respuestas de 128 tokens.
- Correccion de fugas de escritura en ruso: con una prohibicion de logits sobre tokens CJK (-100 al id) se eliminan los caracteres hieroglificos que el modelo base inserta ocasionalmente en texto ruso, a cambio de ~24 % de velocidad en respuestas cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). El autor solo reporta mediciones de rendimiento de inferencia en su hardware:

| Medicion | Valor |
|---|---|
| Decode, 2x RTX 2080 Ti 22 GB, 1 usuario | 127,6-128,8 tok/s |
| Prefill, 2x RTX 2080 Ti 22 GB | 3.610-3.871 tok/s |
| Decode con `--batch 2` (2 usuarios) | 13-105 tok/s en total |
| 1 tarjeta 22 GB, 128k contexto | 82,6 tok/s (RSS 38,7 GB) |
| 1 tarjeta 22 GB, 256k contexto | 77,9 tok/s (RSS 42,3 GB) |
| 1 tarjeta 22 GB, 512k contexto | 83,3 tok/s (RSS 45,2 GB) |
| 1 tarjeta 22 GB, 1M contexto | 78,8 tok/s (RSS 50,9 GB) |
| MTP q2, aceptacion de borrador | 81-100 % (111,5-123,6 tok/s) |
| MTP q8, aceptacion de borrador | 71-77 % (117,7-124,3 tok/s) |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 45,9 GB; en configuracion de dos tarjetas de 22 GB (44 GB totales) el modelo cabe con la tabla PLE en RAM del sistema. En una sola tarjeta de 22 GB, el RSS reportado va de 38,7 GB (128k) a 50,9 GB (1M), lo que implica volcado a RAM.
- GPUs recomendadas: el autor valida dos RTX 2080 Ti de 22 GB (sm75). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en dos RTX 2080 Ti de 22 GB; en una sola tarjeta de 22 GB funciona con contexto reducido y apoyo en RAM.
- Opciones de despliegue: motor DACAN (`dacan --native <shard 1> ... --serve`), con soporte para arquitectura `qwen4exp`, tokenizer `qwen4` (BPE con ignore_merges), expertos NVFP4 y escalas de experto. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 127,6-128,8 tok/s en decode y 3.610-3.871 tok/s en prefill con dos RTX 2080 Ti; 13-105 tok/s con dos usuarios concurrentes; ~100 tok/s por slot con KV residente en RAM.
- Arranque: ~289 s con 1M x 2 slots a traves de RAM (`--kv-resident 131072`), con 34 GB de RAM fijada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-DACAN | 55.518.096.512 (metadatos) | 1.048.576 (metadatos) | Apache 2.0 + NVIDIA Open Model License | GGUF en Hugging Face, motor DACAN |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | Hugging Face (pesos BF16) |
| Qwen4-35B-A3B-Russian-Fix-LoRA | no disponible | no disponible | no disponible | Adaptador LoRA en Hugging Face |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA | no disponible | no disponible | no disponible | Adaptador LoRA en Hugging Face |

No se dispone de datos de parametros activos, contexto ni rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo base inserta ocasionalmente caracteres hieroglificos (CJK) en texto ruso; el autor atribuye la causa a los pesos y propone una prohibicion de logits sobre tokens CJK (-100 al id), con un coste de ~24 % de velocidad en respuestas cortas y solo con un slot.
- Con herramientas adjuntas y modo thinking activado se observaron 32/32 fallos por bucles a lo largo de un dia, independientemente de la longitud del prompt; se recomienda `reasoning_budget_tokens: 4096` y `repeat_stop_tokens: 64`.
- El formato nativo de tool calling esta roto (`<tool_call>read_file>`, `17=browser_vision({"…"})`, `terminal<command>…`); solo el parser de DACAN con `tool_call_recovery` recupera cinco formas.
- La decodificacion fusionada `DACAN_QFUSE` esta desactivada en este cuantizado: activada, la respuesta colapsa en repeticiones tras ~500 palabras.
- El contexto de 1.048.576 tokens es un dato de metadatos, no una longitud medida ni un volumen que quepa en VRAM por si solo.
- El modelo no ve imagenes por si mismo; requiere el encoder `dacan-vision` y el proyector `mmproj`, y no se han publicado mediciones de velocidad de vision.
- El cabezal MTP no forma parte del conjunto principal y `SHA256SUMS` del directorio principal no lo cubre; `mtp-q2/` tiene su propio `SHA256SUMS`.
- Restricciones de licencia: la base y el cuantizado son Apache 2.0, pero los expertos NVFP4 estan bajo NVIDIA Open Model License, lo que puede afectar al uso comercial.
- El motor DACAN es necesario para ejecutar el modelo (arquitectura `qwen4exp`, tokenizer `qwen4`, expertos NVFP4 y escalas); no se documenta compatibilidad con otros motores.
- Solo se soportan ingles y ruso; no hay datos sobre otros idiomas.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K), por lo que el rendimiento en tareas concretas no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/tirex2001/Qwen4-35B-A3B-DACAN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor DACAN (GitHub): https://github.com/tirex999/DACAN
- Releases de DACAN: https://github.com/tirex999/DACAN/releases
- README del motor (seccion de vision): https://github.com/tirex999/DACAN#images-vision
- LoRA Russian-Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA

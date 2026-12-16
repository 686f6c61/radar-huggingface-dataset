# tirex2001/Qwen4-35B-A3B-Swift-DACAN

## Resumen

Qwen4-35B-A3B-Swift-DACAN es una cuantizacion de los pesos oficiales de Qwen/Qwen4-35B-A3B (revision 849378c8db0d4537b7c6731738147378729d8920), un modelo MoE de tipo texto con 55.518.096.512 parametros almacenados y 35.000 millones nominales en el nombre, donde "A3B" indica aproximadamente 3.000 millones de parametros activos por token. La publica el usuario tirex2001 y esta pensada para ejecutarse en el motor DACAN (MIT), no en llama.cpp ni en vLLM. El modelo base lo desarrolla Qwen (Alibaba), y esta ficha describe la variante cuantizada, no el modelo original.

La cuantizacion mezcla NVFP4 para los expertos enrutados (40 capas x 256 expertos, top-8, con una escala FP32 por cada una de las 30.720 matrices) y Q8_0 para las proyecciones densas, embeddings y salida, con tensores sensibles en BF16/F16/F32 segun un mapa de tipos. La tabla PLE (160.003.584 filas x 128 valores, 21.760.487.424 bytes en Q8_0) puede residir en RAM del sistema. El repo ocupa 45,9 GB y se distribuye en dos shards GGUF que forman un unico modelo.

Su relevancia practica es que permite servir un MoE de este tamano en hardware consumer antiguo: el autor reporta 127,6-128,8 tok/s de decodificacion y 3.610-3.871 tok/s de prefill con dos RTX 2080 Ti de 22 GB (sm75), y hasta 78,8-83,3 tok/s en una sola tarjeta de 22 GB con contextos de 128k a 1M. La metadata declara 1.048.576 tokens de contexto nativo, aunque el propio autor advierte que es un dato de metadata, no una longitud medida ni un volumen que quepa por si solo en VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4exp` en el motor DACAN), 40 capas x 256 expertos enrutados, top-8 |
| Parametros totales | 55.518.096.512 (metadatos del Hub); nominal 35B en el nombre del modelo |
| Parametros activos | ~3B (indicado por "A3B"; no se detalla el desglose exacto) |
| Longitud de contexto | 1.048.576 tokens en metadata (no medido; el autor lo califica de dato de metadata) |
| Tipos de cuantizacion | NVFP4 (expertos gate/up/down, con escala FP32 por matriz), Q8_0 (PLE, proyecciones densas, embeddings, salida), BF16/F16/F32 para tensores sensibles |
| Idiomas soportados | en, ru (segun la model card y los tags) |
| Licencia | Apache 2.0 para el base y la cuantizacion; NVIDIA Open Model License para los expertos NVFP4; DACAN (motor) MIT |
| Formato de pesos | GGUF en dos shards; incluye carpeta `mmproj/` (vision) y cabezas MTP (`mtp-q8-small/`, `mtp-q2/`) separadas |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE): 40 capas con 256 expertos enrutados y top-8 por token, lo que explica que 55.500 millones de parametros almacenados se reduzcan a unos 3.000 millones activos por token en inferencia. Esta cuantizacion concreta no se genero a partir de un GGUF preexistente, sino directamente desde los pesos BF16 oficiales, y las GPU no participaron en la creacion de los pesos. Los expertos enrutados se guardan en NVFP4 con una escala FP32 por cada una de las 30.720 matrices; la tabla PLE (160.003.584 filas x 128 valores, 21.760.487.424 bytes) y las proyecciones densas, embeddings y salida usan Q8_0, con un mapa de tipos (`quant-types.json`) que asigna BF16/F16/F32 a los tensores sensibles.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el base uso RLHF o DPO; esa informacion corresponde al modelo original Qwen/Qwen4-35B-A3B y no aparece en la informacion proporcionada. Como innovaciones tecnicas destacables de esta distribucion: decodificacion especulativa mediante una cabeza MTP (multi-token prediction) que propone hasta dos tokens por adelantado y que el modelo principal verifica en una pasada, con dos variantes (`mtp-q8-small/`, 855 MB, y `mtp-q2/`, 226 MB) y un vocabulario de borrador compartido (`mtp-draft-vocab.bin`); y una ruta de vision opcional que requiere el encoder `dacan-vision` del motor y el proyector `mmproj/mmproj-Qwen4-35B-A3B-Q8_0.gguf` (Q8_0, 614.194.208 bytes).

## Capacidades

- Generacion de texto conversacional en ingles y ruso, con soporte de conversaciones multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think) y presupuesto de razonamiento configurable (`reasoning_budget_tokens`).
- Llamada a herramientas (tool calling / function calling), aunque el formato nativo del modelo es propio y esta roto: el autor documenta salidas como `read_file>`, `17=browser_vision(...)` o `terminal<command>...`, y el parser de DACAN con `tool_call_recovery` recupera cinco de esas formas a `tool_calls` normales.
- Vision, pero solo de forma indirecta: el modelo no ve imagenes por si mismo; requiere el encoder `dacan-vision` y el proyector `mmproj`.
- Decodificacion especulativa opcional mediante la cabeza MTP (solo acelera la decodificacion; el texto final no cambia porque los borradores incorrectos se descartan).
- Contexto largo declarado de hasta 1.048.576 tokens, con modos de KV en RAM (`--kv-resident`) para superar la VRAM de la GPU.
- Capacidad multilingue limitada a ingles y ruso; el autor advierte de fugas de escritura extranjera (jeroglificos insertados en texto ruso) que se tratan con un ban de logits sobre tokens CJK o con LoRAs de la comunidad.

## Casos de uso

- Atencion al cliente automatizada en ruso o ingles: el modelo gestiona conversaciones multi-turno con contexto muy largo (hasta 1M tokens declarados) y puede mantener el historial completo de un cliente en una sola ventana, con la advertencia de aplicar el ban de tokens CJK si el texto de salida es en ruso.
- Generacion de codigo en produccion con tool calling: aunque el formato de llamadas nativo esta roto, el parser con `tool_call_recovery` del motor DACAN lo normaliza a `tool_calls`, lo que permite integrarlo en pipelines de CI/CD o en agentes que invocan herramientas.
- Asistentes agenticos con razonamiento multi-paso: el modo de pensamiento con `reasoning_budget_tokens: 4096` y `repeat_stop_tokens: 64` mitiga los bucles observados cuando se combinan thinking y herramientas (32/32 fallos en un dia de pruebas sin esas medidas).
- Analisis de documentos extensos en una sola tarjeta de 22 GB: con `--kv-resident 131072` y KV en RAM, el autor reporta arranques y respuestas a ~100 tok/s con 34 GB de RAM fijada y ~289 s de arranque, util para resumir o consultar corpus de cientos de miles de tokens.
- Clasificacion y generacion de texto en lote sobre hardware consumer: dos RTX 2080 Ti de 22 GB dan 127,6-128,8 tok/s en decodificacion de un usuario y 3.610-3.871 tok/s de prefill, suficiente para tareas de extraccion o etiquetado por lotes.
- Despliegue con vision en entornos con una sola GPU: combinando el proyector `mmproj` y el encoder `dacan-vision`, se puede usar para descripcion de imagenes o lectura de documentos escaneados, aunque el autor no publica mediciones de velocidad de vision.
- Aceleracion de inferencia con decodificacion especulativa: la cabeza MTP q8 (aceptacion de borrador del 71-77%) o q2 (81-100%) mantiene la velocidad en ~111-124 tok/s en el banco del autor, util cuando se necesita mas throughput sin cambiar de hardware.
- Prototipado de agentes con navegador o terminal: el modelo emite llamadas a herramientas de tipo `browser_vision` o `terminal`, que el parser de DACAN puede recuperar, aunque el formato debe validarse en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos numericos son mediciones de rendimiento del autor en su propio banco:

| Escenario | Hardware | Resultado |
|---|---|---|
| Decodificacion, 1 usuario | 2x RTX 2080 Ti 22 GB (sm75), CUDA 13, driver 620.70.10 | 127,6-128,8 tok/s |
| Prefill, 1 usuario | 2x RTX 2080 Ti 22 GB | 3.610-3.871 tok/s |
| 2 usuarios (`--batch 2`) | 2x RTX 2080 Ti 22 GB | 13-105 tok/s en total; punto de trabajo 131.072 de contexto |
| 1M x 2 slots con KV en RAM | 2x RTX 2080 Ti 22 GB | ~100 tok/s por slot; 34 GB de RAM fijada; ~289 s de arranque |
| Contexto 128k | 1x 22 GB, `--threads 32` | 82,6 tok/s (RSS 38,7 GB) |
| Contexto 256k | 1x 22 GB | 77,9 tok/s (RSS 42,3 GB) |
| Contexto 512k | 1x 22 GB | 83,3 tok/s (RSS 45,2 GB) |
| Contexto 1M | 1x 22 GB | 78,8 tok/s (RSS 50,9 GB) |
| MTP q2 (greedy, 4K prompt / 128 tokens) | 2x RTX 2080 Ti 22 GB | 111,5-123,6 tok/s, aceptacion 81-100% |
| MTP q8 (greedy, 4K prompt / 128 tokens) | 2x RTX 2080 Ti 22 GB | 117,7-124,3 tok/s, aceptacion 71-77% |
| Decodificacion fusionada (`DACAN_QFUSE`) | 2x RTX 2080 Ti 22 GB | 97-115 tok/s, pero colapsa en repeticiones tras ~500 palabras; sin fusion 115-119 tok/s |

## Requisitos de hardware

- VRAM estimada: el repo pesa 45,9 GB; con dos tarjetas de 22 GB (44 GB) entra el modelo base, y el autor usa configuraciones de 1 y 2 GPU de 22 GB. La tabla PLE (21,76 GB en Q8_0) puede residir en RAM del sistema, lo que reduce la VRAM necesaria a costa de memoria principal.
- GPU recomendadas: el autor valida dos RTX 2080 Ti de 22 GB (sm75) y una sola tarjeta de 22 GB; no se publican mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en RTX 2080 Ti de 22 GB (una o dos). No hay datos para otras consumer.
- Opciones de despliegue: exclusivamente el motor DACAN (`dacan --native <shard 1> ... --serve`), que soporta la arquitectura `qwen4exp`, el tokenizer `qwen4` (BPE con ignore_merges), expertos NVFP4 y sus escalas. No hay soporte documentado en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; en una sola tarjeta de 22 GB se mantienen 77,9-83,3 tok/s entre 128k y 1M de contexto, con RSS creciente de 38,7 a 50,9 GB.
- Integridad: verificacion con `sha256sum -c SHA256SUMS`; la carpeta `mtp-q8-small/` tiene su propio `SHA256SUMS` y el directorio principal no cubre la cabeza MTP.
- Vision: requiere el encoder `dacan-vision` (incluido en el archivo del motor, releases de DACAN) y el proyector `mmproj/mmproj-Qwen4-35B-A3B-Q8_0.gguf`; no hay mediciones de velocidad de vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / motor | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Swift-DACAN (esta ficha) | 55,5B almacenados, ~3B activos | 1.048.576 en metadata | Apache 2.0 + NVIDIA Open Model License (expertos NVFP4) | Solo DACAN (MIT); GGUF en 2 shards | Cuantizacion NVFP4/Q8_0 para RTX 2080 Ti de 22 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | No disponible en la informacion | Apache 2.0 | Pesos BF16 originales | Modelo de referencia del que deriva esta cuantizacion |
| Qwen4-35B-A3B-Russian-Fix-LoRA | Adaptador sobre el base | No disponible | No disponible | LoRA de la comunidad | Corrige las fugas de escritura extranjera en ruso |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA | Adaptador sobre el base | No disponible | No disponible | LoRA de la comunidad | Tratamiento alternativo de las fugas multilingues |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta cuantizacion con el modelo base ni con alternativas de otros fabricantes; la comparativa se limita a parametros, contexto declarado, licencia y disponibilidad.

## Limitaciones y advertencias

- La decodificacion fusionada (`DACAN_QFUSE`) del motor provoca colapso en repeticiones tras ~500 palabras en esta cuantizacion; el autor recomienda desactivarla (sin ella la velocidad es 115-119 tok/s frente a 97-115 tok/s).
- Cuando se adjuntan herramientas a la peticion, los bucles van al razonamiento: el autor registra 32/32 fallos de este tipo con thinking + tools en un dia de pruebas, a cualquier longitud de prompt. Mitigaciones: `reasoning_budget_tokens: 4096` y `repeat_stop_tokens: 64`.
- El formato nativo de tool calling esta roto (`read_file>`, `17=browser_vision(...)`, `terminal<command>...`); solo el parser con `tool_call_recovery` de DACAN recupera cinco de esas formas.
- El base inserta jeroglificos en texto ruso por causa de los propios pesos; el tratamiento documentado es un ban de logits sobre tokens CJK (-100 al id), con 30/30 respuestas limpias en una medicion de 30x120 tokens a costa de ~24% de velocidad en respuestas cortas, y solo con un slot. Existen dos LoRAs de la comunidad como alternativa.
- La longitud de contexto de 1.048.576 tokens es metadata, no una longitud medida ni un volumen que quepa por si solo en VRAM; con KV en RAM el arranque ronda los 289 s y consume 34 GB de RAM fijada.
- La cuantizacion solo funciona con el motor DACAN; no hay soporte documentado en llama.cpp, Ollama, vLLM ni TGI, lo que limita la portabilidad.
- Los expertos NVFP4 estan sujetos a la NVIDIA Open Model License, distinta de la Apache 2.0 del base y de la cuantizacion; conviene revisar las condiciones para uso comercial.
- La cabeza MTP no forma parte del conjunto principal y el `SHA256SUMS` del directorio principal no la cubre; hay que verificar `mtp-q8-small/SHA256SUMS` por separado.
- No hay mediciones de velocidad de vision ni benchmarks de calidad (MMLU, HumanEval, GSM8K u otros); no es posible evaluar la perdida de calidad de la cuantizacion frente al base con los datos disponibles.
- El modelo no ve imagenes por si mismo: sin el encoder `dacan-vision` y el proyector `mmproj`, las capacidades de vision no estan disponibles.
- Idiomas soportados limitados a ingles y ruso; no hay informacion sobre otros idiomas.
- El repo tiene 720 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tirex2001/Qwen4-35B-A3B-Swift-DACAN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor DACAN (repositorio): https://github.com/tirex999/DACAN
- Releases del motor DACAN (incluye `dacan-vision`): https://github.com/tirex999/DACAN/releases
- Seccion de vision del README del motor: https://github.com/tirex999/DACAN#images-vision
- LoRA Russian-Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Mapa de tipos de cuantizacion: `./quant-types.json` (en el repositorio)
- Licencia: `./LICENSE` (en el repositorio)

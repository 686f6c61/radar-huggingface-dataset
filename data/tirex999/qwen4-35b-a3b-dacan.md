# tirex999/Qwen4-35B-A3B-DACAN

## Resumen

Qwen4-35B-A3B-DACAN es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario tirex999 y disenada especificamente para el motor de inferencia DACAN. Se trata de un modelo MoE (Mixture of Experts) con 40 capas y 256 expertos enrutados por capa, con top-8 activos, cuantizado a NVFP4 para las proyecciones de los expertos y Q8_0 para el resto de tensores densos, embeddings y salida. El modelo base tiene 55.518.096.512 parametros en total segun los metadatos del Hub.

La ficha destaca por su enfoque en hardware de gama consumer antigua: el autor reporta mediciones de rendimiento en dos RTX 2080 Ti de 22 GB (arquitectura Turing, sm75), con velocidades de decodificacion de 127,6-128,8 tok/s y prefill de 3.610-3.871 tok/s. El modelo declara una longitud de contexto nativa de 1.048.576 tokens, aunque el propio autor advierte que se trata de un dato de metadatos y no de una longitud medida ni de un volumen que quepa en VRAM por si solo.

La relevancia de esta publicacion radica en la combinacion de un modelo MoE grande con cuantizacion NVFP4 y un motor de inferencia dedicado que permite ejecutarlo en GPUs sin soporte nativo de FP4, ademas de incluir un cabezal MTP (multi-token prediction) para decodificacion especulativa y un proyector de vision separado. La licencia es Apache 2.0 para el modelo base y la cuantizacion, con los expertos NVFP4 bajo NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 40 capas x 256 expertos enrutados, top-8 |
| Parametros totales | 55.518.096.512 (metadatos del Hub) |
| Parametros activos | no disponible (top-8 de 256 expertos por capa) |
| Longitud de contexto | 1.048.576 tokens (metadatos nativos; no medido) |
| Tipos de cuantizacion | NVFP4 (expertos gate/up/down, escala FP32 por matriz), Q8_0 (PLE, proyecciones densas, embeddings, salida), BF16/F16/F32 para tensores sensibles |
| Idiomas soportados | en, ru |
| Licencia | Apache 2.0 (base y cuantizacion); NVIDIA Open Model License (expertos NVFP4) |
| Formato de pesos | GGUF (dos shards que forman un solo modelo) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 40 capas y 256 expertos enrutados por capa, activando los 8 principales (top-8). La cuantizacion NVFP4 se aplica a las proyecciones gate, up y down de los expertos, con una escala FP32 por cada una de las 30.720 matrices. El bloque PLE (160.003.584 filas x 128 valores) se almacena en Q8_0 con 21.760.487.424 bytes y puede residir en RAM del sistema. Las proyecciones densas, embeddings y salida usan Q8_0, con tensores sensibles en BF16/F16/F32 segun el mapa de tipos incluido en el repositorio.

La cuantizacion se realizo desde los pesos BF16 originales, no desde un GGUF ya existente, y las tarjetas graficas no participaron en la creacion de los pesos. El modelo base es Qwen/Qwen4-35B-A3B (revision 849378c8db0d4537b7c6731738147378729d8920). Se incluye un cabezal MTP (multi-token prediction) como drafter de decodificacion especulativa, entrenado junto con el modelo base, que propone hasta dos tokens por adelantado y el modelo principal los verifica en una pasada. Tambien se proporciona un proyector de vision separado (mmproj-Qwen4-35B-A3B-Q8_0.gguf, 614.194.208 bytes) que requiere el encoder dacan-vision del motor DACAN. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Razonamiento multi-paso mediante modo de pensamiento (thinking mode), con la advertencia de que los bucles de razonamiento aparecen cuando se adjuntan herramientas a la peticion (32/32 fallos en un dia de pruebas con thinking+tools).
- Soporte de tool calling / function calling, aunque el formato de llamada del modelo es propio y defectuoso; el parser de DACAN con tool_call_recovery recupera cinco formas hacia tool_calls normales.
- Capacidades de agente y razonamiento multi-paso, con la salvedad de los bucles mencionados.
- Vision (procesamiento de imagenes) mediante el encoder dacan-vision y el proyector mmproj incluido en el repositorio; el modelo no ve imagenes por si solo.
- Decodificacion especulativa mediante cabezal MTP (dos versiones: mtp-q8-small y mtp-q2).
- Capacidades multilingues limitadas a ingles y ruso; el modelo base a veces inserta caracteres CJK en texto ruso (causa en los pesos), tratable con un ban de logits CJK o con LoRAs comunitarias.

## Casos de uso

- Atencion al cliente automatizada en ruso e ingles: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana nativa de 1.048.576 tokens, aunque en produccion conviene limitar el contexto efectivo a 131.072 tokens con dos slots para mantener el rendimiento.
- Generacion de codigo en produccion: soporta tool calling, aunque el formato de llamada requiere el parser de recuperacion de DACAN; puede integrarse en pipelines de CI/CD para tareas de generacion y revision de codigo en entornos con GPUs consumer.
- Despliegue en hardware de gama consumer: el modelo esta optimizado para ejecutarse en dos RTX 2080 Ti de 22 GB con el motor DACAN, lo que permite inferencia local a ~128 tok/s en decodificacion, adecuado para prototipado y desarrollo sin acceso a GPUs de datacenter.
- Razonamiento asistido con herramientas: con reasoning_budget_tokens: 4096 y repeat_stop_tokens: 64, el modelo puede ejecutar tareas de razonamiento con llamadas a herramientas, aunque el autor reporta bucles en el 100% de los casos con thinking+tools en sus pruebas.
- Procesamiento de documentos con vision: mediante el proyector mmproj y el encoder dacan-vision, el modelo puede analizar imagenes en flujos de extraccion de informacion, aunque no se han publicado mediciones de velocidad de vision.
- Inferencia con contexto extendido en RAM: con --kv-resident 131072, el modelo puede manejar contextos de hasta 1M tokens por slot usando 34 GB de RAM fijada, adecuado para analisis de documentos largos con un coste de arranque de ~289 s.
- Decodificacion acelerada con MTP: el cabezal MTP permite decodificacion especulativa con aceptacion de draft del 71-100%, util para reducir latencia en generacion de texto en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor proporciona mediciones de rendimiento de inferencia en su hardware:

| Medicion | Valor |
|---|---|
| Decodificacion (2x RTX 2080 Ti 22 GB, 1 usuario) | 127,6-128,8 tok/s |
| Prefill (2x RTX 2080 Ti 22 GB, 1 usuario) | 3.610-3.871 tok/s |
| Decodificacion (2 usuarios, --batch 2) | 13-105 tok/s total |
| Decodificacion 1x RTX 2080 Ti 22 GB, 128k contexto | 82,6 tok/s (RSS 38,7 GB) |
| Decodificacion 1x RTX 2080 Ti 22 GB, 256k contexto | 77,9 tok/s (RSS 42,3 GB) |
| Decodificacion 1x RTX 2080 Ti 22 GB, 512k contexto | 83,3 tok/s (RSS 45,2 GB) |
| Decodificacion 1x RTX 2080 Ti 22 GB, 1M contexto | 78,8 tok/s (RSS 50,9 GB) |
| MTP q2 (aceptacion de draft) | 81-100% |
| MTP q8 (aceptacion de draft) | 71-77% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor reporta ejecucion en dos RTX 2080 Ti de 22 GB (44 GB totales) y en una sola RTX 2080 Ti de 22 GB con contexto de hasta 1M tokens usando RAM del sistema (RSS de 38,7 a 50,9 GB).
- GPU recomendadas: RTX 2080 Ti de 22 GB (sm75) es el hardware de referencia del autor; no se han publicado mediciones en A100, H100 u otras GPUs.
- Cabe en GPU consumer: si, en RTX 2080 Ti de 22 GB (una o dos unidades).
- Opciones de despliegue: motor DACAN (unico motor soportado segun el autor, requiere arquitectura qwen4exp, tokenizer qwen4 y soporte de expertos NVFP4); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: decodificacion de 127,6-128,8 tok/s y prefill de 3.610-3.871 tok/s en dos RTX 2080 Ti; en una sola tarjeta, 77,9-83,3 tok/s segun contexto.
- RAM del sistema: 34 GB de RAM fijada para 1M x 2 slots con --kv-resident 131072; arranque de ~289 s.
- Almacenamiento: el repositorio ocupa 45,9 GB.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo base Qwen/Qwen4-35B-A3B es la referencia natural, pero no se han incluido datos de benchmarks ni especificaciones de alternativas en la informacion disponible.

## Limitaciones y advertencias

- El modelo base inserta ocasionalmente caracteres CJK (hieroglifos) en texto ruso; la causa esta en los pesos. El tratamiento recomendado es un ban de logits CJK (-100 al id), con un coste de ~24% de velocidad en respuestas cortas, o el uso de LoRAs comunitarias (Russian-Fix-LoRA, Multilingual-Fix-LoRA).
- Los bucles de razonamiento aparecen cuando se adjuntan herramientas a la peticion: el autor reporta 32/32 fallos en un dia de pruebas con thinking+tools, a cualquier longitud de prompt. Se recomienda reasoning_budget_tokens: 4096 y repeat_stop_tokens: 64.
- El formato de tool calling del modelo es propio y defectuoso; requiere el parser de DACAN con tool_call_recovery para recuperar cinco formas hacia tool_calls normales.
- La decodificacion fusionada (DACAN_QFUSE) esta desactivada en esta cuantizacion: con ella, tras ~500 palabras la respuesta colapsa en repeticiones; sin ella, las mismas peticiones responden limpiamente y sin perdida de velocidad (115-119 vs 97-115 tok/s).
- La longitud de contexto de 1.048.576 tokens es un dato de metadatos, no una longitud medida ni un volumen que quepa en VRAM por si solo.
- El cabezal MTP no esta cubierto por el SHA256SUMS del directorio principal; mtp-q2 tiene su propio SHA256SUMS y mtp-q8-small requiere verificacion separada.
- La vision requiere el encoder dacan-vision del motor DACAN y el proyector mmproj; no se han publicado mediciones de velocidad de vision.
- Restricciones de licencia: el modelo base y la cuantizacion son Apache 2.0, pero los expertos NVFP4 estan bajo NVIDIA Open Model License, lo que puede imponer condiciones adicionales para uso comercial.
- El modelo solo soporta ingles y ruso; no hay soporte declarado para otros idiomas.
- El motor DACAN es el unico soportado segun el autor; no hay confirmacion de compatibilidad con vLLM, llama.cpp, Ollama u otros motores.
- El modelo requiere dos shards GGUF que forman un solo modelo; el primer shard se pasa al loader y el segundo debe permanecer junto a el.

## Enlaces

- Hugging Face: https://huggingface.co/tirex999/Qwen4-35B-A3B-DACAN
- Motor DACAN (GitHub): https://github.com/tirex999/DACAN
- Releases de DACAN: https://github.com/tirex999/DACAN/releases
- README del motor (seccion de vision): https://github.com/tirex999/DACAN#images-vision
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Russian-Fix: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA

# Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix

## Resumen

Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix es una cuantizacion del modelo multimodal google/gemma-4-31B-it, publicada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores Tenstorrent Tensix (NPUs) mediante los formatos block-floating-point bfloat4_b y bfloat8_b del stack tt-metal/ttnn. El modelo base es un image-text-to-text de 31B parametros desarrollado por Google (Gemma Team), y esta version reempaqueta sus pesos para que puedan cargarse directamente en hardware Tensix, manteniendo atencion en bfloat8_b y las capas MLP en bfloat4_b.

El problema que resuelve es la falta de formatos nativos para NPUs Tenstorrent en el ecosistema habitual de cuantizacion (GGUF, AWQ, GPTQ): aqui se ofrece un checkpoint que respeta el layout TILE_LAYOUT y el empaquetado bfloat4_b/bfloat8_b que tt-metal espera, con scripts de empaquetado y verificacion incluidos. La carpeta principal bfp4-mlp ocupa 23,534 GB empaquetada frente a 61,39 GB del checkpoint BF16 original, con una divergencia media de KL de 0,05998 respecto a BF16 y un top-1 del 92,25% sobre 8.048 posiciones de texto ingles y coreano.

Es relevante ahora porque permite desplegar un modelo de 31B multimodal en aceleradores Tenstorrent sin reentrenar ni recalibrar, y porque el checkpoint tambien es cargable desde transformers con `AutoModelForCausalLM` en bfloat16, lo que facilita validacion previa en GPU antes de mover los pesos a la NPU. La licencia declarada es Apache 2.0, heredada del modelo base segun su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 31B (segun el identificador del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLP en bfloat4_b; atencion en bfloat8_b; LM head, embeddings, norms y torre de vision en bf16 (carpeta bfp4-mlp) |
| Idiomas soportados | no disponible como lista oficial; la evaluacion cubre ingles y coreano |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con index json), empaquetado para ttnn/tt-metal; tambien cargable con transformers |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo base google/gemma-4-31B-it, no un modelo entrenado desde cero. La receta aplicada es block-floating-point: las matrices de las capas MLP se almacenan en bfloat4_b y las de atencion en bfloat8_b, mientras que el LM head, los embeddings, las normas y los componentes de vision permanecen en bf16. Segun la model card, el empaquetado se realiza con las herramientas `pack_tensix.py` y `verify_grid.py` del repositorio tensix-bfp-gptq (commit 5c52065), que generan tensores en TILE_LAYOUT listos para `ttnn.as_tensor` con `ttnn.bfloat4_b` sobre DRAM del dispositivo Tensix.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovacion arquitectonica interna de Gemma 4 (tipo de atencion, uso de decodificacion especulativa u otras optimizaciones); la model card solo remite al informe tecnico arXiv:2607.02770. La innovacion destacable de esta publicacion es el propio formato de cuantizacion block-floating-point para NPU, con verificacion de round-trip bit a bit entre `ttnn.to_torch` y el tensor original.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`), tal como se demuestra en el ejemplo de la model card.
- Procesamiento image-text-to-text: el pipeline declarado es image-text-to-text y la torre de vision se conserva en bf16 dentro del checkpoint cuantizado.
- Razonamiento y respuesta a instrucciones, heredados del modelo base it (instruction-tuned).
- Capacidades multilingues: la evaluacion de la cuantizacion cubre texto en ingles y coreano, lo que confirma soporte al menos para esos idiomas; la lista completa de idiomas no esta disponible.
- Inferencia en hardware Tenstorrent Tensix mediante ttnn/tt-metal, con empaquetado nativo de matrices en bfloat4_b y bfloat8_b.
- Carga y ejecucion alternativa en GPU/CPU via transformers con `dtype="bfloat16"` y `device_map="auto"`.
- Soporte de tool calling, function calling y flujos de agente multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta bfp4-mlp en una NPU Tensix con ttnn para servir un modelo de 31B multimodal con 23,5 GB de pesos empaquetados, reduciendo la huella de memoria frente a los 61,39 GB en BF16.
- Validacion previa en GPU: usar el mismo checkpoint con transformers en bfloat16 para comparar salidas y medir la degradacion (KL 0,05998, top-1 92,25%) antes de migrar la carga de trabajo a la NPU.
- Asistente multimodal de documentacion tecnica: procesar capturas de pantalla, diagramas o figuras junto con texto gracias a la torre de vision conservada en bf16.
- Generacion asistida de codigo y explicaciones: emplear el modelo como backend de un asistente de programacion, aprovechando su naturaleza instruction-tuned y su tamano de 31B.
- Procesamiento de texto multilingue ingles-coreano: atencion al cliente o resumen de contenido en esos idiomas, que son los cubiertos por la evaluacion publicada.
- Investigacion en cuantizacion para NPUs: utilizar el par de scripts `pack_tensix.py` y `verify_grid.py` como referencia reproducible para estudiar el impacto de bfloat4_b en capas MLP frente a bfloat8_b en atencion.
- Benchmarking de hardware: comparar throughput y latencia de Tensix frente a GPU sobre el mismo checkpoint y la misma plantilla de chat, con una metrica de fidelidad ya establecida (KL y top-1).

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media a BF16 | Top-1 (%) |
|---|---|---|---|
| bfp4-mlp (este repo) | 23,534 | 0,05998 | 92,25 |
| BF16 (google/gemma-4-31B-it) | 61,39 | 0 | 100 |
| Q4_K_M (llama.cpp) | 18,687 | 0,05170 | 92,69 |

Las metricas de KL y top-1 se calculan sobre 8.048 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano) usando la plantilla de chat. El Q4_K_M se genero desde el mismo checkpoint con llama.cpp v0.9.0 (commit cd959bae) sin importance matrix, con sha256 b33a01989e939a8fbfc00ea0d8a91fb3bdf64460498c2a4ee0ce0783b76aa73e. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM para inferencia: 23,534 GB de pesos empaquetados en bfp4-mlp; en BF16 el checkpoint completo ocupa 61,39 GB, por lo que en GPU se necesita al menos esa cantidad mas overhead de activaciones y cache KV.
- Hardware objetivo: NPUs Tenstorrent Tensix con soporte tt-metal/ttnn para bfloat4_b y bfloat8_b; el ejemplo de la model card abre el dispositivo con `ttnn.open_device(device_id=0)` y asigna `ttnn.DRAM_MEMORY_CONFIG`.
- GPU recomendadas para la ruta transformers: no especificadas en la informacion proporcionada; por tamano, un checkpoint BF16 de 61,39 GB exige GPUs de 80 GB (A100/H100) o configuraciones multi-GPU con `device_map="auto"`.
- Consumer GPU: no cabe en GPUs de 24 GB en BF16; la unica ruta consumer seria una cuantizacion adicional tipo Q4_K_M (18,687 GB) fuera de este repositorio.
- Opciones de despliegue: transformers (ruta documentada), ttnn/tt-metal en Tensix (ruta objetivo), llama.cpp solo como referencia comparativa del Q4_K_M.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix | 31B | no disponible | safetensors bfp4-mlp para Tensix; tambien transformers | apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-31B-it (BF16) | 31B | no disponible | safetensors BF16 | apache-2.0 | Hugging Face |
| Q4_K_M del mismo checkpoint (llama.cpp) | 31B | no disponible | GGUF, 18,687 GB | apache-2.0 | Generado localmente con llama.cpp v0.9.0 |

La comparativa se limita al mismo modelo base en distintos formatos porque la informacion proporcionada no incluye datos de modelos alternativos de otros desarrolladores. En fidelidad medida, Q4_K_M obtiene mejor KL (0,05170) y top-1 (92,69%) que bfp4-mlp (0,05998 y 92,25%), pero solo bfp4-mlp esta empaquetado para ejecutarse de forma nativa en Tensix.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda todos los sesgos y limitaciones del modelo base google/gemma-4-31B-it, que no se detallan en la informacion proporcionada.
- Riesgo de alucinacion propio de un modelo de lenguaje de 31B; la cuantizacion anade una degradacion medible (KL 0,05998, top-1 92,25% frente a BF16).
- La evaluacion de fidelidad cubre solo 8.048 posiciones de ingles y coreano; el comportamiento en otros idiomas o en dominios especializados no esta verificado.
- El checkpoint esta pensado para Tensix: fuera de ese hardware requiere cargar en bfloat16, lo que anula la ventaja de memoria y exige GPUs de gran capacidad.
- La lista oficial de idiomas soportados y la longitud de contexto no estan disponibles; no deben asumirse valores del modelo base sin verificacion.
- Licencia Apache 2.0 declarada segun la model card del modelo base, pero el repositorio del modelo base no incluye fichero LICENSE, por lo que el texto estandar se aporta en este repositorio; conviene revisar NOTICE y LICENSE de la carpeta bfp4-mlp antes de uso comercial.
- Los scripts `pack_tensix.py` y `verify_grid.py` se distribuyen sin cambios desde tensix-bfp-gptq en el commit 5c52065; cualquier modificacion posterior del repositorio de origen no esta reflejada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Checkpoint BF16 de referencia: https://huggingface.co/google/gemma-4-31B-it/tree/842da3794eaa0b77d5f08bae87a17459d91ff475
- Codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/5c52065fffec88021a0703a1bfe5266e4c674711
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/5c52065fffec88021a0703a1bfe5266e4c674711/tools
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770

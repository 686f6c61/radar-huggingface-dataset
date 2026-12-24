# ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-txt

## Resumen

Qwen3.8-27B-NVFP4-GPTQ-txt es una version cuantizada en NVFP4 (4 bits en pesos y activaciones) del modelo multimodal Qwen/Qwen3.8-27B, publicada por ThakiCloud con la libreria llm-compressor mediante una pasada GPTQ oneshot sobre 1.024 muestras de calibracion solo de texto. El checkpoint ocupa 30,14 GB en disco frente a los 55,59 GB del original en bf16, lo que supone una reduccion de 1,84x. No es una cuantizacion exhaustiva: solo el stack MLP esta en NVFP4, mientras que 511 modulos permanecen en bf16, incluidos los 336 de las proyecciones de atencion lineal, los 64 de las proyecciones q/k/v/o de atencion estandar, el lm_head y 110 modulos de la torre de vision.

El modelo mantiene el pipeline image-text-to-text del base, con arquitectura híbrida de atencion (48 capas con atencion lineal y 16 con atencion estandar, segun los modulos reportados) y decodificacion con razonamiento previo extenso. Con max_model_len de 32.768 tokens y soporte declarado de ingles y coreano, se orienta a despliegue en vLLM sobre GPUs Blackwell (B200) con aceleracion FP4 nativa.

La relevancia inmediata del repo es doble: por un lado ofrece una ruta de servicio mas rapida que bf16 (1,44x a batch 1 y 1,49x a saturacion en un B200) sin degradacion medible en MMMU (0,8577 frente a 0,8455 en 246 items emparejados, p=0,453). Por otro, el propio autor advierte de que existe un build mejor para produccion, ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN, con atencion en FP8, 22,90 GB y 1,641x frente a bf16. Este checkpoint se conserva como evidencia de un resultado nulo de calibracion multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion hibrida: 48 capas con atencion lineal (linear_attn) y 16 con atencion estandar; torre de vision integrada |
| Parametros totales | 27B (segun denominacion del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (max_model_len usado en la harness de evaluacion) |
| Tipos de cuantizacion | NVFP4 (4 bits en pesos y activaciones) en el stack MLP; bf16 en el resto. Producida con GPTQ oneshot de llm-compressor y formatos compressed-tensors |
| Idiomas soportados | Ingles y coreano (declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, compatible con vLLM); tamano del repo 30,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es un LLM multimodal de 27B con torre de vision y una arquitectura de atencion mixta: el checkpoint cuantizado revela 48 capas cuyo bloque de atencion es lineal (7 proyecciones por capa, 336 modulos en total) y 16 capas con atencion estandar completa (q, k, v y o, 64 modulos). La cuantizacion aplicada por ThakiCloud es selectiva: la pasada GPTQ produce NVFP4 unicamente sobre las capas MLP, dejando explicitamente fuera de la cuantizacion (lista de 511 modulos ignorados) todas las proyecciones de atencion del modelo de lenguaje, el lm_head y los 110 modulos de la torre de vision. Por este motivo la reduccion de tamano es de 1,84x y no del orden de 3x que daria una cuantizacion completa a 4 bits.

La calibracion se realizo sobre 1.024 muestras exclusivamente de texto, con `multimodal: false` registrado en `quantize_meta.json`. El repo hermano Qwen3.8-27B-NVFP4-GPTQ-mm usa exactamente la misma receta, tamano y receta de bits, pero calibrado con texto e imagenes; el par se publica porque en otro modelo vision-lenguaje la calibracion multimodal movio MMMU 1,89 puntos porcentuales, mientras que en este no se detecta diferencia. No se dispone de informacion sobre numero de tokens de entrenamiento del base, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con un comportamiento de razonamiento previo muy extenso: el autor documenta mas de 12.000 caracteres de razonamiento antes de responder y recomienda max_new_tokens de 16.384 en tareas complejas.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) mediante torre de vision mantenida en bf16.
- Razonamiento matematico y de problemas, con cambios medibles reportados por el autor al comparar recetas de cuantizacion.
- Analisis multimodal tipo MMMU: seleccion multiple y preguntas abiertas (53 items abiertos quedaron excluidos de la evaluacion publicada).
- Servido con vLLM en GPU Blackwell con soporte nativo de FP4 y modo de compilacion VLLM_COMPILE con CUDA graphs completos y parciales.
- Multilinguismo limitado a ingles y coreano segun la model card.
- Compatible con transformers y con el formato compressed-tensors.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos con imagenes en produccion: el modelo procesa texto e imagenes con hasta 32.768 tokens de contexto, un tamano adecuado para informes con varias paginas e ilustraciones. Su cuantizacion reduce el coste de servir frente al bf16 manteniendo precision equivalente en MMMU.
- Evaluacion academica multimodal automatizada: con 0,8577 en MMMU-val sobre 246 items emparejados y extraccion de respuesta sin fallos en las tres ramas medidas, sirve para pipelines de evaluacion de examenes de seleccion multiple con imagenes.
- Servicio de alto rendimiento en granja de GPUs: en un B200 con max_num_seqs=256 alcanza 3.186 tokens de salida por segundo a concurrencia 128 frente a 2.141 en bf16, por lo que es adecuado para endpoints con muchas peticiones simultaneas.
- Inferencia de bajo presupuesto de memoria: 30,14 GB de pesos permiten servirlo con menos memoria que el bf16 de 55,59 GB, aunque el autor recomienda para este objetivo el build FP8ATTN de 22,90 GB.
- Investigacion sobre cuantizacion NVFP4: el repo, junto a su hermano `-mm`, permite reproducir comparaciones controladas de recetas de cuantizacion (FP4 en MLP, FP8 en atencion, calibracion con o sin imagenes) sobre la misma harness.
- Integracion en transformers con el pipeline image-text-to-text para prototipado de aplicaciones conversacionales con imagenes en ingles o coreano.
- Razonamiento largo con imagenes en tareas de matematica o problemas complejos, siempre que se configure un limite de generacion alto (el autor usa 16.384 tokens nuevos) para evitar truncar el razonamiento previo.

## Benchmarks y rendimiento

Throughput en un B200, configuracion comun a todas las ramas: max_num_seqs=256, max_model_len=32768, gpu_memory_utilization=0.90, VLLM_COMPILE y CUDAGraphMode.FULL_AND_PIECEWISE. Entrada 2048 tokens, salida 256, mediana de tres repeticiones.

| Concurrencia | Qwen3.8-27B (bf16) | Este build | Aceleracion |
|---|---|---|---|
| 1 | 86,5 tok/s | 126,3 tok/s | 1,46x |
| 8 | 565,4 tok/s | 814,4 tok/s | 1,44x |
| 32 | 1.382,4 tok/s | 2.013,1 tok/s | 1,46x |
| 128 | 2.141,4 tok/s | 3.186,2 tok/s | 1,49x |

Calidad en MMMU validation, solo seleccion multiple, 246 items emparejados con veredicto en las tres ramas, temperatura 0, max_new_tokens=16384, correccion por codigo y test de McNemar:

| Build | MMMU-val MC (246 emparejados) | Frente a bf16 | McNemar |
|---|---|---|---|
| Qwen3.8-27B (bf16, 55,59 GB) | 0,8455 | — | — |
| Este build (30,14 GB) | 0,8577 | +1,2 pp | p = 0,453 (7 pares discordantes) |

El autor califica el resultado como ausencia de diferencia detectable, no como mejora, y advierte de que n=246 solo puede demostrar la falta de un efecto grande. La extraccion de respuesta fallo en 0 items en las tres ramas. El build recomendado para servicio, ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN, ocupa 22,90 GB y alcanza 1,641x frente a bf16 (1,675x con `--kv-cache-dtype fp8`).

## Requisitos de hardware

- VRAM estimada: no disponible como cifra directa. Los pesos ocupan 30,14 GB, por lo que la inferencia requiere al menos esa cantidad mas la cache KV y el espacio de activaciones. Con gpu_memory_utilization=0.90 en un B200 y max_model_len=32768, la harness reserva la mayor parte de la memoria de la GPU.
- GPU recomendadas: NVIDIA Blackwell B200, la unica plataforma sobre la que hay mediciones publicadas y la que soporta NVFP4 nativo. En generaciones anteriores (Hopper) el soporte de FP4 via compressed-tensors no esta documentado en la informacion disponible.
- Cabe en GPU de consumo: no disponible. Un checkpoint de 30,14 GB solo cabria en tarjetas de 32 GB o mas, y no hay datos de ejecucion en RTX 5090 ni similares.
- Opciones de despliegue: vLLM es el unico motor documentado, con las opciones VLLM_COMPILE y CUDAGraphMode.FULL_AND_PIECEWISE usadas en las pruebas. Compatibilidad con llama.cpp, Ollama o TGI no esta indicada.
- Latencia y throughput: ver tabla de benchmarks. El autor publica tokens de salida por segundo para concurrencia 1, 8, 32 y 128 en B200.
- Recomendacion del autor: para servicio productivo elegir ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN (22,90 GB, 1,641x) en lugar de este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (bf16) | 27B | 55,59 GB | no disponible en la informacion | MMMU-val MC 0,8455; base de throughput 1,00x | Apache 2.0 |
| ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-txt (este) | 27B | 30,14 GB | 32.768 | MMMU-val MC 0,8577; 1,44-1,49x | Apache 2.0 |
| ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN | 27B | 22,90 GB | no disponible en la informacion | 1,641x frente a bf16; 1,675x con KV cache FP8 | Apache 2.0 (heredada) |
| ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-mm | 27B | 30,14 GB | 32.768 (misma harness) | Mismo throughput (diferencia <0,002) | Apache 2.0 |
| RadixArk/Qwen3.8-27B-NVFP4 | 27B | no disponible | no disponible | no disponible | no disponible |

La diferencia clave frente a RadixArk/Qwen3.8-27B-NVFP4 es la receta: RadixArk usa modelopt con precision mixta, atencion en FP8 y MLP en NVFP4 con KV cache FP8, mientras que este checkpoint deja las atenciones en bf16.

## Limitaciones y advertencias

- La cuantizacion solo afecta al MLP; toda la atencion del modelo de lenguaje y la torre de vision permanecen en bf16, de modo que el ahorro de memoria es moderado (1,84x) y no un 3-4x.
- El autor recomienda explicitamente no usar este build para servir y optar por FP8ATTN.
- El resultado de calidad se mide con n=246 en MMMU solo seleccion multiple: puede mostrar la ausencia de un efecto grande, no de uno pequeno. No hay datos publicados de otras tareas ni del comportamiento en preguntas abiertas.
- El modelo genera razonamiento muy extenso (mas de 12.000 caracteres antes de responder), por lo que hay que fijar max_new_tokens amplio; con 512 tokens los resultados se degradan de forma severa y generaron cifras invalidas retiradas de la model card.
- En la evaluacion con juez, un fallo del servidor de juez se convierte en puntuacion 0 sin distinguir de un modelo incorrecto; los pipelines propios deben instrumentar deteccion de errores de judge.
- No hay informacion sobre sesgos, seguridad ni filtrado de contenido del base.
- Idiomas soportados limitados a ingles y coreano segun la model card; el comportamiento en castellano no esta documentado.
- Compatibilidad de hardware restringida en la practica a Blackwell con vLLM para obtener la aceleracion FP4.
- El recuento de parametros de 27B procede de la denominacion del modelo y no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-txt
- Build recomendado para servicio: https://huggingface.co/ThakiCloud/Qwen3.8-27B-NVFP4-FP8ATTN
- Repo hermano calibrado con imagenes: https://huggingface.co/ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-mm
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Receta comparable de RadixArk: https://huggingface.co/RadixArk/Qwen3.8-27B-NVFP4
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.

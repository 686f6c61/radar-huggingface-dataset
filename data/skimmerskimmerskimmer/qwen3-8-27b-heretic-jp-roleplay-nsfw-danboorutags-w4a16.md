# skimmerskimmerskimmer/Qwen3.8-27B-Heretic-JP-Roleplay-NSFW-DanbooruTags-W4A16

## Resumen

Qwen3.8-27B-Heretic-JP-Roleplay-NSFW-DanbooruTags-W4A16 es una cuantizacion GPTQ de 4 bits (esquema W4A16) del modelo sss22213/Qwen3.8-27B-Heretic-JP-Roleplay-NSFW-DanbooruTags, un derivado de la familia Qwen3.5 orientado a generacion de texto conversacional, roleplay en japones y etiquetado estilo Danbooru. El autor de la cuantizacion es skimmerskimmerskimmer, que publica el checkpoint en formato compressed-tensors/SafeTensors listo para servirse con vLLM.

El modelo conserva la arquitectura multimodal image-text-to-text del checkpoint base (tag qwen3_5), aunque la cuantizacion solo esta pensada para inferencia de texto; las capas sensibles y los modulos de vision quedan sin cuantizar. El repo ocupa 26,8 GB, coherente con un checkpoint de unos 27B parametros en INT4 mas los modulos no cuantizados en BF16.

Su relevancia es limitada pero concreta: permite ejecutar un modelo de ~27B en una GPU de 48 GB (A40) con precision efectiva INT4, algo inviable en BF16 con ese presupuesto de memoria. El modelo esta marcado como not-for-all-audiences por su contenido NSFW y roleplay, y no se han publicado evaluaciones de calidad ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, tag qwen3_5), image-text-to-text |
| Parametros totales | ~27B (segun el nombre del checkpoint; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 16384 tokens en la configuracion de vLLM recomendada por el autor |
| Tipos de cuantizacion | GPTQ INT4, esquema W4A16, formato compressed-tensors; capas sensibles y modulos de vision sin cuantizar |
| Idiomas soportados | no disponible (el nombre del checkpoint sugiere enfasis en japones) |
| Licencia | Apache-2.0 |
| Formato de pesos | SafeTensors (compressed-tensors / GPTQ) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion GPTQ del modelo base sss22213/Qwen3.8-27B-Heretic-JP-Roleplay-NSFW-DanbooruTags, que a su vez pertenece a la familia Qwen3.5 con soporte image-text-to-text. No se dispone de detalles del entrenamiento original: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO. El autor remite a la model card del modelo original para esos datos.

En cuanto a la cuantizacion, se aplico GPTQ en esquema W4A16 (pesos en INT4, activaciones en BF16) con un dataset de calibracion de 128 muestras de HuggingFaceH4/ultrachat_200k, longitud maxima de calibracion de 1024 tokens y hardware objetivo NVIDIA A40 de 48 GB. Las capas sensibles y los modulos de vision permanecen sin cuantizar, lo que explica que el repo pese 26,8 GB frente a los ~54 GB que ocuparia un checkpoint BF16 equivalente.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a roleplay.
- Enfoque en japones (segun el nombre del checkpoint) y etiquetado estilo Danbooru.
- Arquitectura image-text-to-text en el modelo base, aunque la cuantizacion solo esta destinada a inferencia de texto y la calidad de vision no se ha evaluado.
- Compatibilidad con vLLM mediante el backend compressed-tensors.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; solo se infiere japones por el nombre.

## Casos de uso

- Roleplay conversacional en japones: el modelo esta ajustado especificamente para este escenario y su ventana de 16384 tokens permite mantener conversaciones multi-turno largas con contexto de personaje.
- Generacion de etiquetas Danbooru: util para anotar imagenes o describir escenas con vocabulario de tags, aunque la calidad del modulo de vision no ha sido evaluada por el autor.
- Servicio de chat self-hosted con vLLM: el checkpoint esta empaquetado en compressed-tensors y el autor proporciona el comando exacto de `vllm serve` con `--max-model-len 16384` y `--gpu-memory-utilization 0.92`.
- Despliegue en GPU de 48 GB: al ser W4A16, cabe en una A40 o en GPUs consumer de gama alta con 24 GB o mas, reduciendo coste frente a BF16.
- Prototipado de personajes o bots conversacionales con contenido para adultos: el checkpoint esta marcado como not-for-all-audiences y puede usarse en entornos controlados.
- Investigacion sobre cuantizacion GPTQ de modelos multimodales: sirve como referencia de un esquema W4A16 con capas sensibles y vision sin cuantizar, calibrado con ultrachat_200k.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la calidad de inferencia de vision y downstream no ha sido evaluada, y que la calidad puede diferir del checkpoint BF16 original.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 26,8 GB en disco; en inferencia con vLLM y `--gpu-memory-utilization 0.92` encaja en una GPU de 48 GB (A40, objetivo declarado por el autor). Con 24 GB puede requerir reducir `--max-model-len` o el limite de secuencias concurrentes.
- GPU recomendadas: NVIDIA A40 (48 GB) como hardware objetivo; A100/H100 de 40-80 GB para mayor margen; RTX 4090 (24 GB) posible con contexto reducido.
- GPU consumer: cabe en RTX 4090 y tarjetas de 24 GB o mas ajustando la longitud de contexto; no cabe en GPUs de 16 GB sin reducir contexto o cuantizar mas.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors` es la via recomendada por el autor. Otros backends (llama.cpp, Ollama, TGI) no estan documentados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-JP-Roleplay-NSFW-DanbooruTags-W4A16 (este) | ~27B | 16384 | GPTQ W4A16 | Apache-2.0 | Cuantizacion de un derivado de Qwen3.5 orientado a roleplay JP/NSFW |
| sss22213/Qwen3.8-27B-Heretic-JP-Roleplay-NSFW-DanbooruTags | ~27B | no disponible | BF16 | Apache-2.0 | Modelo base sin cuantizar; mayor huella de memoria |
| Otros derivados de Qwen3.5 27B | ~27B | no disponible | BF16 / INT8 / INT4 | Apache-2.0 | No se dispone de datos especificos en la informacion proporcionada |

No hay datos de rendimiento comparativo publicados para estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Contenido NSFW: el checkpoint esta marcado como not-for-all-audiences y orientado a roleplay para adultos; no es apto para productos dirigidos al publico general.
- Calidad degradada por cuantizacion: el autor advierte de que la calidad puede diferir del checkpoint BF16 original.
- Vision sin evaluar: aunque la arquitectura base es image-text-to-text, la calidad de inferencia multimodal no ha sido evaluada.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares que permitan comparar objetivamente.
- Idiomas no declarados: la model card no lista idiomas soportados; el enfasis en japones se infiere del nombre.
- Sesgos y alucinaciones: no documentados por el autor; al ser un derivado de roleplay, el riesgo de deriva de personaje y de contenido inapropiado es alto.
- Licencia Apache-2.0: permite uso comercial, pero el contenido NSFW y la ausencia de evaluaciones hacen recomendable revision legal y de seguridad antes de produccion.
- Dependencia de vLLM: el formato compressed-tensors esta pensado para vLLM; otros motores de inferencia pueden no soportarlo.

## Enlaces

- Hugging Face: https://huggingface.co/skimmerskimmerskimmer/Qwen3.8-27B-Heretic-JP-Roleplay-NSFW-DanbooruTags-W4A16
- Modelo base: https://huggingface.co/sss22213/Qwen3.8-27B-Heretic-JP-Roleplay-NSFW-DanbooruTags
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k

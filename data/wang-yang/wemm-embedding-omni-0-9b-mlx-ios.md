# wang-yang/WeMM-Embedding-Omni-0.9B-MLX-iOS

## Resumen

WeMM-Embedding-Omni-0.9B-MLX-iOS es una conversion cuantizada en formato MLX del modelo multimodal de embeddings WeMM-Embedding-Omni-0.9B (Tencent), disenada para busqueda texto-a-imagen e imagen-a-imagen en dispositivo (iPhone) mediante mlx-swift. El modelo parte de Qwen3.5-0.8B como backbone de lenguaje, al que WeMM anade una actualizacion de bajo rango; en esta version esa diferencia se almacena como un LoRA sin fusionar de rango 128 en lugar de integrarse en los pesos.

La relevancia de esta ficha radica en su enfoque de cuantizacion mixta: el tower de vision se cuantiza a 6 bits, el embedding de tokens a 3 bits, las capas lineales del modelo de lenguaje a 4 bits y el LoRA a 4 bits, con el resto de tensores en float16. El resultado ocupa 523,7 MB en disco y mantiene un rendimiento de recuperacion texto-a-imagen R@1 de 80,14 en Flickr30K-CN, ligeramente por encima de la referencia BF16 (80,00) y muy superior a la version previa con pesos fusionados en 4 bits (78,60).

El modelo esta orientado a despliegue local en iOS con requisitos de memoria reducidos, lo que lo hace adecuado para aplicaciones de recuperacion multimodal sin conexion a servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tower de vision ViT + modelo de lenguaje Qwen3.5-0.8B con LoRA de rango 128) |
| Parametros totales | 0.9B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: ViT 6-bit grupo 64, embedding de tokens 3-bit grupo 64, lineales del LM 4-bit grupo 64, LoRA 4-bit grupo 64, resto float16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX): model.safetensors (392 MB), vision.safetensors (85 MB), lora.safetensors (46 MB) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada de WeMM-Embedding-Omni-0.9B, cuyo componente de lenguaje coincide con Qwen3.5-0.8B mas una actualizacion de bajo rango. En esta version MLX, la actualizacion se mantiene separada: las capas lineales del modelo de lenguaje son los pesos originales de Qwen3.5-0.8B en 4 bits, y la diferencia de WeMM respecto a Qwen3.5 se almacena como un LoRA de rango 128 sin fusionar, obtenido mediante SVD truncada por capa de (WeMM − Qwen3.5). Cada lineal listada en la configuracion calcula W x + B (A x), por lo que el LoRA debe aplicarse; el modelo de lenguaje por si solo equivale al Qwen3.5-0.8B original.

No hubo reentrenamiento: los cambios respecto a los modelos base consisten en sustituir los pesos lineales del LM por los de Qwen3.5-0.8B, almacenar la diferencia como LoRA de rango 128, cuantizar los pesos segun la tabla especificada, convertir los tensores no cuantizados a float16 (las GPU A15 y anteriores no tienen bf16 nativo), separar el tower de vision en su propio archivo y anadir `prompt_ids.json` con los ids fijos de tokens especiales del prompt de imagen para poder embeber imagenes sin cargar el tokenizer. La tabla de embedding de tokens esta pensada para leerse fila a fila desde el archivo mapeado en memoria en lugar de cargarse completa.

## Capacidades

- Generacion de embeddings multimodales para recuperacion texto-a-imagen e imagen-a-imagen.
- Extraccion de embeddings de 256 dimensiones (ultimo estado oculto del token `` final, primeras 256 dimensiones, normalizado L2).
- Procesamiento de imagenes mediante tower de vision ViT cuantizado a 6 bits.
- Procesamiento de texto mediante Qwen3.5-0.8B con LoRA de rango 128.
- Ejecucion en dispositivo en iOS mediante mlx-swift, con pesos mapeados en memoria.
- Carga independiente del tower de vision (archivo `vision.safetensors` separado que puede cargarse y liberarse de forma autonoma).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking en la informacion disponible.

## Casos de uso

- Busqueda visual en el dispositivo en iOS: la aplicacion puede embeber las fotos del usuario y las consultas de texto localmente para recuperacion texto-a-imagen sin enviar datos a la nube, gracias a que el modelo ocupa 523,7 MB y usa mlx-swift.
- Recuperacion imagen-a-imagen en galerias locales: el tower de vision separado en `vision.safetensors` permite cargarlo y liberarlo segun necesidad, util para indexar bibliotecas de fotos grandes por lotes.
- Clasificacion y etiquetado automatico de imagenes en apps de gestion documental: los embeddings de 256 dimensiones permiten agrupar y buscar capturas de documentos o recibos escaneados sin infraestructura de servidor.
- Filtrado de contenido en apps de mensajeria: comparar la imagen recibida contra un conjunto de embeddings de referencia precalculados para detectar contenido no deseado antes de mostrarlo.
- Asistentes de accesibilidad: dado que el modelo no requiere tokenizer para embeber imagenes (usa `prompt_ids.json`), puede integrarse en apps que describen o buscan imagenes en tiempo real con baja latencia en dispositivos A15 o superiores.
- Recomendacion de productos visual: embeber el catalogo de imagenes de producto y las consultas en lenguaje natural del usuario para sugerir articulos similares en aplicaciones de comercio electronico con privacidad local.
- Deduplicacion de imagenes en bibliotecas personales: comparar embeddings imagen-a-imagen para detectar fotos duplicadas o casi identicas sin subir archivos a un servidor.

## Benchmarks y rendimiento

Evaluacion en Flickr30K-CN (1000 imagenes / 5000 captions, embeddings de 256 dimensiones, mlx-swift en Mac):

| Modelo | Text→image R@1 | R@5 | R@10 | cos vs BF16 (imagen) | cos vs BF16 (texto) |
|---|---|---|---|---|---|
| Modelo base BF16 (referencia) | 80,00 | 94,70 | 97,50 | 1 | 1 |
| Version previa: LM fusionado 4-bit (commit 14ed583b) | 78,60 | — | — | 0,979 | 0,981 |
| Este modelo: Qwen3.5 LM 4-bit + LoRA r128 4-bit | 80,14 | 94,68 | 97,40 | 0,974 | 0,977 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Tamano en disco: 523,7 MB (model.safetensors 392 MB + vision.safetensors 85 MB + lora.safetensors 46 MB).
- VRAM/RAM estimada para inferencia: no disponible de forma explicita; el diseno apunta a ejecucion en dispositivo en iPhone con pesos mapeados en memoria y lectura fila a fila de la tabla de embeddings.
- GPU recomendadas: orientado a Apple Silicon en iPhone (A15 y posteriores, que carecen de bf16 nativo, de ahi el uso de float16 para tensores no cuantizados) y Mac con mlx-swift.
- Cabe en GPU de consumo: si, en dispositivos Apple Silicon; no se documenta soporte para GPU NVIDIA.
- Opciones de despliegue: mlx-swift (iOS/macOS), libreria MLX de Apple; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@1 texto→imagen (Flickr30K-CN) | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B MLX-iOS (este) | 0.9B | no disponible | 80,14 | Apache-2.0 | MLX safetensors cuantizado |
| WeMM-Embedding-Omni-0.9B BF16 (base) | 0.9B | no disponible | 80,00 | Apache-2.0 | safetensors BF16 |
| WeMM-Embedding-Omni-0.9B LM fusionado 4-bit (version previa) | 0.9B | no disponible | 78,60 | Apache-2.0 | MLX safetensors cuantizado |
| Qwen3.5-0.8B | 0.8B | no disponible | no disponible (no es modelo de retrieval multimodal) | Apache-2.0 | safetensors |

No se dispone de datos de otros modelos comparables de recuperacion multimodal en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo de lenguaje por si solo equivale al Qwen3.5-0.8B original: si no se aplica el LoRA (`lora.safetensors`), no se obtienen embeddings de WeMM. Es imprescindible aplicar el LoRA segun la configuracion (`W x + B (A x)`).
- Los tensores no cuantizados se convierten a float16 porque las GPU A15 y anteriores no tienen bf16 nativo; en hardware mas moderno puede haber una ligera perdida de precision frente a bf16.
- La similitud coseno frente a la referencia BF16 es de 0,974 (imagen) y 0,977 (texto), lo que indica pequenas desviaciones en los embeddings respecto al modelo sin cuantizar.
- El alcance del recuento de parametros (0.9B) no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero se mantienen las atribuciones de ambos modelos base (WeMM-Embedding-Omni, Copyright 2026 Tencent; Qwen3.5-0.8B, Copyright 2026 Alibaba Cloud), que deben conservarse en los archivos LICENSE y LICENSE-Qwen3.5.
- El modelo esta orientado exclusivamente a extraccion de embeddings para recuperacion; no se documentan capacidades generativas, de razonamiento ni de tool calling.
- El despliegue esta limitado al ecosistema MLX (mlx-swift en iOS/macOS); no hay soporte documentado para otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/wang-yang/WeMM-Embedding-Omni-0.9B-MLX-iOS
- Modelo base WeMM: https://huggingface.co/Tencent/WeMM-Embedding-Omni-0.9B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B

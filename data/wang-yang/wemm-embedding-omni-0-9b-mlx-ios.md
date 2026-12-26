# wang-yang/WeMM-Embedding-Omni-0.9B-MLX-iOS

## Resumen

WeMM-Embedding-Omni-0.9B-MLX-iOS es una conversion cuantizada en formato MLX del modelo multimodal de embeddings WeMM-Embedding-Omni-0.9B (Tencent), disenada para ejecutar busqueda texto→imagen e imagen→imagen directamente en un iPhone mediante mlx-swift. El paquete combina la torre de vision de WeMM, el modelo de lenguaje Qwen3.5-0.8B con sus pesos de atencion y MLP sin modificar, y un LoRA de rango 128 extraido de la diferencia entre WeMM y Qwen3.5 que aporta la capacidad de embedding.

La relevancia de esta ficha radica en que demuestra una tecnica poco habitual: separar el ajuste fino de WeMM como LoRA no fusionado y cuantizar base y LoRA por separado, lo que ademas de reducir el tamano permite recuperar la generacion de texto de Qwen3.5-0.8B simplemente descartando el LoRA. El paquete pesa 523,7 MB en pesos (543,8 MB la carpeta completa con tokenizer) y mantiene un R@1 de 80,14 en Flickr30K-CN frente al 80,00 de la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ViT de vision + LM Qwen3.5-0.8B con LoRA de rango 128) |
| Parametros totales | 0,9B nominales segun el nombre del paquete; recuento no verificado |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Vision tower 6-bit group 64; token embedding 3-bit group 64; lineales LM 4-bit group 64; LoRA A/B 4-bit group 64; tensores no cuantizados en float16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (WeMM-Embedding-Omni, (C) 2026 Tencent; Qwen3.5-0.8B, (C) 2026 Alibaba Cloud) |
| Formato de pesos | safetensors (MLX): `model.safetensors`, `vision.safetensors`, `lora.safetensors` |

## Arquitectura y entrenamiento

El modelo es un ensamblaje de tres componentes. La torre de vision proviene de WeMM (ViT cuantizado a 6 bits, group 64) y se distribuye en un archivo separado, `vision.safetensors`, para poder cargarla o descartarla de forma independiente. El modelo de lenguaje son los pesos originales de Qwen3.5-0.8B en atencion y MLP cuantizados a 4 bits, con los tensores no lineales (norms, conv, 0,34 MB) y la tabla de tokens tomados de WeMM por su casi identidad con los de Qwen3.5. El LoRA contiene la diferencia WeMM − Qwen3.5 sobre 150 lineales, obtenida por SVD truncada a rango 128 (el codo exacto de la diferencia esta en rango 160).

No hubo reentrenamiento: el LoRA se extrae de un ajuste ya existente de WeMM sobre Qwen3.5-0.8B y se aplica en tiempo de inferencia como `W x + B (A x)`. El embedding se obtiene del ultimo estado oculto del token especial `` al final de la secuencia, tomando las primeras 256 dimensiones y normalizando L2. Se incluye `prompt_ids.json` con los ids fijos del prompt de imagen para poder embeber imagenes sin cargar el tokenizer, y la tabla de tokens esta pensada para leerse fila a fila desde el archivo mapeado en memoria en lugar de cargarse completa.

## Capacidades

- Generacion de embeddings multimodales para busqueda texto→imagen e imagen→imagen.
- Recuperacion cross-modal: alinear representaciones de texto e imagen en un espacio comun de 256 dimensiones.
- Ejecucion en dispositivo (on-device) en iPhone mediante mlx-swift, sin conexion a servidor.
- Generacion de texto y captioning de imagenes al descartar el LoRA (capacidad heredada de Qwen3.5-0.8B; no evaluada en este paquete cuantizado).
- Separacion modular de componentes: torre de vision, LM y LoRA cargables de forma independiente.
- No se documenta soporte de tool calling, agentes, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Busqueda de fotos en la galeria del iPhone: indexar el catalogo local con embeddings de imagen y consultar en lenguaje natural gracias al espacio compartido de 256 dimensiones, con inferencia completamente local.
- Deduplicacion y agrupacion de imagenes: calcular similitud coseno entre embeddings de imagen para detectar duplicados o agrupar fotos de un mismo evento en una app de gestion de galeria.
- Clasificacion automatica de contenido en dispositivo: etiquetar imagenes por similitud contra un conjunto de referencias sin enviar datos privados a la nube.
- Asistente de accesibilidad: dado un texto dictado por el usuario, recuperar la imagen relevante de su biblioteca local mediante busqueda texto→imagen.
- Captioning opcional en dispositivo: descartando `lora.safetensors` se recupera la generacion de Qwen3.5-0.8B para describir imagenes, util como funcion secundaria en la misma app (calidad no evaluada con la cabeza de 3 bits).
- Prototipado de pipelines de recuperacion multimodal: usar el paquete en Mac con mlx-swift como banco de pruebas antes de llevar la app a iOS, aprovechando los mismos archivos.
- Aplicaciones offline en entornos sin conectividad: el paquete de ~544 MB cabe en el almacenamiento del telefono y no requiere red para embeber.

## Benchmarks y rendimiento

Evaluacion en Flickr30K-CN (1000 imagenes, 5000 captions, embeddings de 256 dimensiones, mlx-swift en Mac):

| Modelo | Text→image R@1 | R@5 | R@10 | cos vs BF16 (imagen) | cos vs BF16 (texto) |
|---|---|---|---|---|---|
| Base BF16 (referencia) | 80,00 | 94,70 | 97,50 | 1 | 1 |
| Version anterior (LM WeMM fusionado 4-bit, commit 14ed583b) | 78,60 | — | — | 0,979 | 0,981 |
| Este modelo (Qwen3.5 LM 4-bit + LoRA r128 4-bit) | 80,14 | 94,68 | 97,40 | 0,974 | 0,977 |

La generacion de texto de este paquete cuantizado no ha sido evaluada.

## Requisitos de hardware

- VRAM/RAM: los pesos ocupan 523,7 MB (392 MB LM + 85 MB vision + 46 MB LoRA) mas 20 MB de `tokenizer.json`; la huella en memoria puede reducirse mapeando la tabla de tokens en lugar de cargarla.
- Dispositivo objetivo: iPhone con mlx-swift; los tensores no cuantizados se emiten en float16 porque las GPU A15 y anteriores no tienen bf16 nativo.
- GPU de escritorio: no se documentan GPU recomendadas; la evaluacion se hizo en Mac con mlx-swift.
- Cabe en GPU de consumo con holgura por el tamano del paquete, aunque no se especifican modelos concretos en la informacion disponible.
- Opciones de despliegue: mlx-swift en iOS/macOS como via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Flickr30K-CN R@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B-MLX-iOS (este) | 0,9B aprox. | No disponible | 80,14 (cuantizado MLX) | Apache-2.0 | Hugging Face (mlx, safetensors) |
| WeMM-Embedding-Omni-0.9B (Tencent, BF16) | 0,9B aprox. | No disponible | 80,00 | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B | 0,8B | No disponible | No disponible (modelo generativo, no de embeddings) | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos de embeddings multimodales cuantizados para iOS en la informacion proporcionada.

## Limitaciones y advertencias

- La generacion de texto del paquete cuantizado no ha sido evaluada; la cabeza de salida esta atada al token embedding en 3 bits, por lo que la calidad de captioning puede degradarse (el autor propone una cabeza separada de 4-6 bits, de 60-100 MB, como solucion).
- La cabeza MTP de Qwen3.5 no esta incluida.
- El LoRA debe aplicarse obligatoriamente para obtener embeddings de WeMM; sin el, el modelo es esencialmente Qwen3.5-0.8B original.
- El recuento de parametros del nombre del paquete (0.9B) no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.
- El embedding se limita a las primeras 256 dimensiones del ultimo estado oculto del token ``; usos que requieran otra dimensionalidad exigiran recalcular.
- Teniendo en cuenta el origen del modelo base (modelo chino de Tencent/Qwen), la composicion de idiomas y los sesgos no estan documentados; la ficha no dispone de informacion sobre idiomas soportados ni sesgos conocidos.
- La licencia Apache-2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; hay que conservar los archivos `LICENSE` y `LICENSE-Qwen3.5`.
- Paquete orientado a mlx-swift; no se documenta compatibilidad con otros runtimes.
- Modelo de reciente publicacion (diciembre de 2026) con 74 descargas y sin likes: comunidad y validacion externa muy escasas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wang-yang/WeMM-Embedding-Omni-0.9B-MLX-iOS
- Modelo base WeMM-Embedding-Omni-0.9B: https://huggingface.co/Tencent/WeMM-Embedding-Omni-0.9B
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B

# wojciechdrezek/x1emb-qwen3-embedding-4b-fp8

## Resumen

x1emb-qwen3-embedding-4b-fp8 es una versión cuantizada en FP8 del modelo de embeddings Qwen3-Embedding-4B, desarrollado por el equipo Qwen de Alibaba y redistribuido por el usuario wojciechdrezek. El modelo original es un transformer denso de 4.022 millones de parámetros diseñado para generar representaciones vectoriales de texto (embeddings) de 2.560 dimensiones, orientado a tareas de recuperación de información, búsqueda semántica y clustering. Esta variante concreta almacena las capas lineales del decodificador en FP8 (e4m3) y el resto de tensores en fp16, con el objetivo de reducir el tamaño del checkpoint y permitir su ejecución en GPUs sin núcleos tensoriales FP8, como la NVIDIA T4.

La relevancia de esta ficha radica en que no se trata de un checkpoint estándar de `transformers`, sino de un formato específico pensado para el backend `qwen3_embed` de la imagen `gpu-qu` de vespaai/tritonserver, que incorpora su propio kernel FP8 para T4. El autor reporta una concordancia de coseno media de 0,9977 frente al modelo original en fp16 sobre 2.000 textos de producto, lo que indica una degradación mínima en la calidad de los vectores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decodificador de Qwen3-Embedding-4B) |
| Parametros totales | 4.022.880.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la receta de vectores trunca a 256 tokens |
| Tipos de cuantizacion | FP8 (e4m3) en 252 capas lineales del decodificador; fp16 en el resto de tensores |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors), con escalas `weight_scale` en F32 por canal de salida |

## Arquitectura y entrenamiento

El modelo base, Qwen3-Embedding-4B, es un transformer denso de 4.022 millones de parámetros perteneciente a la familia Qwen3, ajustado específicamente para generar embeddings de texto. Esta variante no reentrena el modelo: aplica una cuantización post-entrenamiento sobre las capas lineales del decodificador (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj), que se almacenan en FP8 e4m3 con escala por canal de salida calculada como `s = amax / 448` y redondeo al par más cercano mediante `torch.float8_e4m3fn`. Cada peso FP8 lleva asociada una escala `weight_scale` en F32. En tiempo de ejecución, los pesos se decodifican a fp16 de forma exacta (todo valor e4m3 es representable en fp16) y la aritmética se realiza en fp16.

La receta de generación de vectores no utiliza instrucción: el tokenizador añade `<|endoftext|>`, se trunca a 256 tokens con padding a la izquierda, se toma el estado oculto de la última posición y se normaliza L2, produciendo vectores de 2.560 dimensiones. El autor no documenta datos de entrenamiento, número de tokens, ni si hubo RLHF o DPO, ya que la cuantización no modifica el entrenamiento del modelo base.

## Capacidades

- Generación de embeddings de texto de 2.560 dimensiones, normalizados L2, para búsqueda semántica, recuperación y clustering.
- Procesamiento de textos de hasta 256 tokens según la receta documentada (truncado con padding a la izquierda).
- Ejecución en GPUs sin núcleos tensoriales FP8 (NVIDIA T4) gracias a la decodificación a fp16 en tiempo de ejecución.
- Compatibilidad con el backend `qwen3_embed` de la imagen `gpu-qu` de vespaai/tritonserver, que dispone de kernel FP8 propio para T4.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes, visión ni audio; el modelo es exclusivamente de embeddings.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda semántica en catálogos de producto: el modelo genera vectores normalizados de 2.560 dimensiones que permiten indexar descripciones y consultas en un motor vectorial (por ejemplo, Vespa o FAISS) para recuperar productos relevantes por similitud de coseno, con la ventaja de ejecutarse en T4 mediante FP8.
- Recomendación por similitud de contenido: al comparar embeddings de artículos o documentos, se pueden construir sistemas de recomendación basados en vecinos más cercanos sin necesidad de GPU de gama alta.
- Deduplicación y clustering de textos: la normalización L2 y la dimensión fija facilitan agrupar documentos similares mediante k-means o DBSCAN sobre los vectores generados.
- Clasificación zero-shot mediante prototipos: comparando el embedding de un texto con embeddings de etiquetas precalculadas se puede clasificar sin entrenamiento adicional.
- RAG (generación aumentada por recuperación): el modelo actúa como codificador de consultas y pasajes en un pipeline RAG, siempre que los fragmentos se mantengan dentro del límite de 256 tokens documentado.
- Migración de infraestructura a T4: equipos que ya disponen de NVIDIA T4 pueden desplegar esta variante FP8 para reducir el uso de memoria frente al checkpoint fp16 original, manteniendo una concordancia de coseno media de 0,9977 según el autor.
- Evaluación de calidad de cuantización: el pack incluye `qwen3_embed_pack.json` y `release.json` con hashes SHA-256, útil para auditorías de reproducibilidad en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es la concordancia con el modelo original fp16: coseno medio de 0,9977 sobre 2.000 textos de producto.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,4 GB en disco; el checkpoint FP8 con escalas F32 y el resto en fp16 requiere aproximadamente 4-5 GB de VRAM en carga, aunque la decodificación a fp16 en tiempo de ejecución puede elevar el pico de memoria según el backend.
- GPU recomendadas: NVIDIA T4 (objetivo declarado del autor, sin núcleos FP8), así como cualquier GPU con al menos 8 GB de VRAM; A100, H100 y RTX 4090 son compatibles pero no son el objetivo de la cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti), siempre que el backend soporte la decodificación FP8 a fp16.
- Opciones de despliegue: backend `qwen3_embed` de la imagen `gpu-qu` (vespaai/tritonserver) con kernel FP8 para T4. No es un checkpoint drop-in de `transformers`, por lo que vLLM, llama.cpp, Ollama o TGI no están soportados de forma directa según la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| x1emb-qwen3-embedding-4b-fp8 | 4.022 M | no disponible (receta a 256 tokens) | safetensors FP8/fp16 | Apache-2.0 | Hugging Face, backend gpu-qu |
| Qwen/Qwen3-Embedding-4B | 4.022 M | no disponible en esta ficha | safetensors fp16 | Apache-2.0 | Hugging Face, transformers |
| Alternativas de embeddings de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa más relevante es con el modelo base Qwen/Qwen3-Embedding-4B en fp16: misma arquitectura y parámetros, pero esta variante reduce el tamaño en disco a 4,4 GB y añade compatibilidad con T4 a costa de un formato no estándar y una concordancia de coseno de 0,9977. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint drop-in de `transformers`: requiere el backend `qwen3_embed` de la imagen `gpu-qu` de vespaai/tritonserver con su kernel FP8 para T4.
- La receta de vectores trunca a 256 tokens, lo que limita la representación de documentos largos; no se documenta la longitud de contexto máxima del modelo base.
- La cuantización FP8 introduce una pequeña degradación: concordancia de coseno media de 0,9977 frente al original fp16, medida solo sobre 2.000 textos de producto.
- No se documentan idiomas soportados ni sesgos conocidos en la información disponible.
- El modelo está orientado exclusivamente a embeddings; no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base Qwen3-Embedding-4B y del backend gpu-qu antes de desplegar en producción.
- El número de descargas (59) y likes (0) indica un modelo poco validado por la comunidad; conviene realizar pruebas propias antes de adoptarlo.
- El autor no proporciona benchmarks estándar (MMLU, MTEB, etc.), por lo que la evaluación de calidad queda limitada al dato de concordancia reportado.

## Enlaces

- Hugging Face: https://huggingface.co/wojciechdrezek/x1emb-qwen3-embedding-4b-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Backend gpu-qu (vespaai/tritonserver): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada

# wojciechdrezek/x1emb-qwen3-embedding-4b-fp8

## Resumen

x1emb-qwen3-embedding-4b-fp8 es una conversión del modelo de embeddings Qwen3-Embedding-4B, desarrollado por el equipo Qwen de Alibaba, publicada por el usuario wojciechdrezek. El cambio principal respecto al original es la cuantización de las capas lineales del decodificador a FP8 (formato e4m3) manteniendo el resto de tensores en fp16, con el objetivo de reducir el peso del modelo y permitir su ejecución en GPUs sin tensor cores de FP8, en concreto la NVIDIA T4.

El modelo base es un transformer de 4.022.880.256 parámetros (aproximadamente 4B) orientado a la generación de embeddings de texto de 2.560 dimensiones, con truncación a 256 tokens, padding a la izquierda y normalización L2 del estado oculto de la última posición. No incorpora instrucción en el prompt: el tokenizador añade el token de fin de texto y se toma el último hidden state.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue específico para el servidor de modelos QU (imagen vespaai/tritonserver gpu-qu), que ejecuta el modelo con su propio kernel FP8 para T4. No es un checkpoint compatible directamente con transformers, por lo que su utilidad práctica queda restringida a ese entorno. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3), modelo de embeddings |
| Parametros totales | 4.022.880.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la receta de vectores trunca a 256 tokens) |
| Tipos de cuantizacion | FP8 e4m3 en 252 capas lineales del decodificador (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), escala por canal de salida; resto de tensores en fp16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) con escalas weight_scale en F32; incluye x1emb_pack.json y release.json |
| Dimension de embedding | 2.560 |
| Modelo base | Qwen/Qwen3-Embedding-4B (revision 5cf2132abc99cad020ac570b19d031efec650f2b) |
| Tamano del repo | 4,4 GB |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint Qwen3-Embedding-4B, un transformer decoder de aproximadamente 4B parámetros adaptado a la producción de embeddings de texto. La modificación introducida por el autor no altera la arquitectura ni el entrenamiento: se limita a reemplazar los pesos de las capas lineales del decodificador por versiones cuantizadas a FP8 e4m3, con una escala por canal de salida calculada como s = amax / 448 y redondeo al par más cercano (cast a torch float8_e4m3fn). Cada peso FP8 lleva asociada una escala weight_scale en F32, una por canal de salida, en 252 capas lineales.

En tiempo de ejecución, los pesos de cada capa se decodifican a fp16, operación que es exacta porque todo valor e4m3 es representable en fp16, y la aritmética se realiza en fp16. El autor reporta una concordancia con el modelo original fp16 de coseno medio 0,9977 sobre 2.000 textos de producto. La receta de vectores es fija: sin instrucción, el tokenizador añade el token de fin de texto, truncación a 256 tokens, padding a la izquierda, y se toma el estado oculto de la última posición normalizado en L2, con 2.560 dimensiones. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de embeddings de texto de 2.560 dimensiones para búsqueda semántica, recuperación y similitud entre textos.
- Receta de inferencia fija: truncación a 256 tokens, padding a la izquierda, último hidden state y normalización L2.
- No soporta tool calling ni function calling: es un modelo de embeddings, no generativo.
- No soporta razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de visión ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución en GPUs sin tensor cores FP8 (NVIDIA T4) mediante kernel propio del servidor QU.

## Casos de uso

- Búsqueda semántica en catálogos de producto: el modelo genera vectores normalizados de 2.560 dimensiones que permiten indexar descripciones y recuperar resultados por similitud de coseno; el autor valida la conversión precisamente sobre textos de producto.
- Deduplicación y clustering de documentos: los embeddings permiten agrupar textos similares en pipelines de limpieza de datos, con la ventaja de un peso menor en disco (4,4 GB) frente al checkpoint fp16.
- Sistemas de recomendación basados en contenido: representar ítems y preferencias de usuario como vectores para calcular afinidad, aprovechando la normalización L2 incluida en la receta.
- Moderación y clasificación de textos: usar los embeddings como entrada de clasificadores ligeros (regresión logística, kNN) en lugar de un modelo generativo, con menor coste de inferencia.
- Despliegue en hardware legacy: servir embeddings en instancias con T4 mediante el servidor QU (vespaai/tritonserver gpu-qu), que aporta el kernel FP8 necesario y evita requerir GPUs con soporte nativo de FP8.
- Filtrado previo en pipelines RAG: generar embeddings de chunks de 256 tokens o menos para recuperación inicial antes de un reranking, siempre que el entorno sea el servidor QU compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es la concordancia con el modelo original fp16: coseno medio de 0,9977 sobre 2.000 textos de producto.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 4,4 GB; en ejecución los pesos se decodifican a fp16 por capa, por lo que el consumo de memoria se aproxima al de un modelo de 4B en fp16 (del orden de 8 GB para pesos) más overhead de activaciones y del kernel.
- GPU objetivo: NVIDIA T4, que carece de tensor cores FP8 y es el motivo declarado de esta conversión.
- GPUs con soporte FP8 nativo (H100, L40S, RTX 4090 con FP8 vía software) no necesitan esta conversión y pueden usar el checkpoint original.
- No es un checkpoint drop-in para transformers: requiere el servidor QU (vespaai/tritonserver gpu-qu) con su kernel FP8 propio.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| x1emb-qwen3-embedding-4b-fp8 | 4,02B | truncado a 256 tokens en la receta | safetensors FP8/fp16 | Apache-2.0 | Solo servidor QU con kernel FP8 |
| Qwen/Qwen3-Embedding-4B | 4,02B | no disponible | safetensors fp16 | Apache-2.0 | transformers estándar |
| Otros modelos de embeddings de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada. Frente a su modelo base, la única diferencia medible es el formato de pesos y la pérdida de compatibilidad con transformers.

## Limitaciones y advertencias

- No es un checkpoint drop-in para transformers: está diseñado para el servidor QU y su kernel FP8 para T4; fuera de ese entorno no es utilizable directamente.
- La decodificación a fp16 en tiempo de ejecución implica que el ahorro de memoria en inferencia es parcial; el beneficio principal es el tamaño en disco y la viabilidad en T4.
- La receta fija truncación a 256 tokens, por lo que textos más largos pierden información; no se debe asumir una ventana de contexto mayor sin verificar el modelo base.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos en similitud semántica por la cuantización; el autor reporta coseno medio 0,9977, no identidad exacta.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar la atribución al modelo base de Qwen.
- El repositorio no tiene descargas ni likes y fue creado en 2026-12-10; no hay evidencia de uso en producción ni mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/wojciechdrezek/x1emb-qwen3-embedding-4b-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Servidor QU (vespaai/tritonserver gpu-qu): no disponible como enlace directo en la información proporcionada

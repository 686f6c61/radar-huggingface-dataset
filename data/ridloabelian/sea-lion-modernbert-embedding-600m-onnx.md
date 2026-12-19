# ridloabelian/SEA-LION-ModernBERT-Embedding-600M-ONNX

## Resumen

SEA-LION-ModernBERT-Embedding-600M-ONNX es una exportación comunitaria a ONNX del modelo de embeddings `aisingapore/SEA-LION-ModernBERT-Embedding-600M`, desarrollado originalmente por AI Singapore (Sea-Lion) y cuantizado por el usuario `ridloabelian`. El modelo base es un `ModernBertModel` de 611,6 millones de parámetros con `hidden_size=1024`, 28 capas y un vocabulario de 262.144 tokens, pensado para generar representaciones vectoriales de frases y pasajes en contextos multilingües del sudeste asiático.

El problema que resuelve es doble: por un lado, ofrece embeddings de alta calidad para 11 idiomas (inglés, indonesio, malayo, tailandés, vietnamita, tagalo, jemer, laosiano, birmano, tamil y chino); por otro, esta exportación ONNX facilita el despliegue en entornos sin GPU o con GPU limitada mediante variantes FP32, FP16 y una cuantización selectiva INT8 que preserva la geometría de los embeddings. Es relevante ahora porque el modelo base está optimizado para `sentence-transformers` y este paquete añade pooling de atención con máscara directamente en el grafo ONNX, eliminando dependencias de PyTorch en producción.

La licencia MIT del modelo base se mantiene en esta exportación, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertModel (transformer encoder con GeGLU en los bloques MLP) |
| Parametros totales | 611,6 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8192 tokens |
| Tipos de cuantizacion | FP32, FP16, Selective-INT8 (QUInt8 con per_channel=True, reduce_range=False, MatMulConstBOnly=True) |
| Idiomas soportados | en, id, km, lo, ms, my, ta, th, tl, vi, zh |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx + model.onnx_data, model_fp16.onnx, model_int8.onnx) |
| Tamano del repositorio | 4,5 GB |
| Dimension de embedding | 1024 |
| Pooling | mean pooling con máscara de atención exacta, sin normalización L2 integrada |
| Libreria | onnxruntime |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo base es un `ModernBertModel` de 28 capas con `hidden_size=1024` y un vocabulario de 262.144 tokens, diseñado específicamente para tareas de embedding mediante `sentence-transformers`. Cada bloque MLP utiliza unidades lineales con compuerta (GeGLU): `mlp.Wi` se divide en dos mitades, una pasa por GELU y se multiplica con la otra antes de proyectarse con `mlp.Wo`. Esta arquitectura es sensible a la cuantización porque las activaciones que entran en las 28 proyecciones `mlp.Wo` presentan valores atípicos de gran magnitud.

La exportación ONNX añade al grafo un pooling de media con máscara de atención exacta que replica la configuración upstream (`pooling_mode_mean_tokens: true`, `include_prompt: true`, sin normalización L2), de modo que la salida `sentence_embedding` tiene forma `[batch_size, 1024]` directamente. La cuantización Selective-INT8 mantiene 84 nodos sensibles en FP32 (las 28 proyecciones `mlp.Wo` y 56 `MatMul` dinámicos de atención) y cuantiza `attn.Wqkv`, `attn.Wo`, `mlp.Wi` y la tabla de embeddings `Gather` de 262K tokens. La cuantización naive QUInt8 sobre todos los nodos degrada la geometría de los embeddings (`min_cos = 0.965634`, `max_abs_diff = 0.873240`), por lo que se descartó.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de embeddings de frases y pasajes con pooling de media y máscara de atención integrada en el grafo ONNX.
- Soporte multilingüe para 11 idiomas: inglés, indonesio, jemer, laosiano, malayo, birmano, tamil, tailandés, tagalo, vietnamita y chino.
- Búsqueda semántica y recuperación de información (evaluado con NDCG@10 sobre consultas y pasajes).
- Similitud semántica textual (STS) con correlación Pearson y Spearman.
- Extracción de características para pipelines de `sentence-transformers` y `text-embeddings-inference`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un modelo de embeddings, no generativo.

## Casos de uso

- Búsqueda semántica multilingüe en el sudeste asiático: el modelo puede indexar documentos en indonesio, malayo, tailandés, vietnamita y otros idiomas y recuperar pasajes relevantes para consultas en cualquiera de ellos, gracias a su ventana de 8192 tokens y a su entrenamiento multilingüe.
- Sistemas de recomendación basados en contenido: se pueden generar embeddings de catálogos de productos o artículos y calcular similitud coseno para recomendar ítems relacionados sin necesidad de GPU.
- Clasificación de textos por similitud: comparar la representación de un texto con prototipos de clase para tareas de clasificación zero-shot o few-shot en idiomas del sudeste asiático.
- Deduplicación y agrupación de documentos: agrupar noticias, reseñas o tickets de soporte por similitud semántica en entornos con CPU, usando la variante Selective-INT8 (800,91 MB, 2,89x más rápida en CPU que PyTorch FP32).
- RAG (generación aumentada por recuperación) en producción: integrar el modelo en pipelines de `text-embeddings-inference` o `onnxruntime` para indexar y recuperar fragmentos de documentos en varios idiomas sin depender de PyTorch.
- Atención al cliente automatizada: generar embeddings de consultas de usuarios en indonesio, malayo o tailandés para enrutarlas a la base de conocimiento o al agente adecuado, con latencia de 104,68 ms para 39 tokens en CPU de 8 vCPU.
- Moderación de contenido y detección de duplicados en foros: comparar publicaciones nuevas contra una base de embeddings existente para identificar contenido repetido o similar en múltiples idiomas.

## Benchmarks y rendimiento

El autor publica benchmarks de paridad frente a PyTorch FP32 sobre un conjunto multilingüe de 32 textos (inglés, indonesio formal/jerga/contexto largo, malayo, tailandés, vietnamita, tagalo, jemer, laosiano, birmano, tamil y chino), 12 pares STS y 12 consultas de recuperación sobre 24 pasajes, en un host x86_64 de 8 vCPU con `onnxruntime 1.32.0` y `CPUExecutionProvider`:

| Variante | Tamano (MB) | Cos media vs PT | Cos minima vs PT | Max Abs Diff | STS Pearson / Spearman | Retrieval NDCG@10 (Top-1 Agree) | Latencia CPU (39 tok / 225 tok) |
|---|---|---|---|---|---|---|---|
| PyTorch FP32 (ref) | — | 1,000000 | 1,000000 | 0,0 | — | 1,0000 (1,0000) | 302,79 ms / — |
| ONNX FP32 | 2.334,07 | 1,000000 | 1,000000 | 2,0e-6 | 1,000000 / 1,000000 | 1,0000 (1,0000) | 120,25 ms / 667,91 ms |
| ONNX FP16 | 1.167,49 | 1,000000 | 1,000000 | 0,003499 | 1,000000 / 1,000000 | 1,0000 (1,0000) | 126,25 ms / 688,41 ms |
| ONNX Selective-INT8 | 800,91 | 0,999303 | 0,998770 | 0,158251 | 0,999981 / 1,000000 | 1,0000 (1,0000) | 104,68 ms / 507,12 ms |
| Naive QUInt8 (ablación, no publicada) | 584,32 | 0,975251 | 0,965634 | 0,873240 | 0,998058 / 0,979021 | 1,0000 (1,0000, rank ρ=0,970797) | 102,49 ms / 566,50 ms |

Barrido de ablación de cuantización sobre la sonda multilingüe de 32 textos:

| Candidato | Tipo de peso | Per-Channel | Nodos FP32 excluidos | Tamano (MB) | Cos media | Cos minima | Max Abs Diff |
|---|---|---|---|---|---|---|---|
| naive_quint8_ablation | QUInt8 | False | 0 | 584,32 | 0,975251 | 0,965634 | 0,873240 |
| naive_quint8_perchannel_ablation | QUInt8 | True | 0 | 585,84 | 0,976785 | 0,967391 | 0,809860 |
| selective_quint8_fp32_mlp_wo (publicado) | QUInt8 | True | 84 (dyn_attn + mlp.Wo) | 800,91 | 0,999303 | 0,998770 | 0,158251 |
| selective_quint8_fp32_attn_mlp_wo | QUInt8 | True | 112 (+ attn.Wo) | 884,73 | 0,999329 | 0,998701 | 0,223070 |
| selective_qint8_fp32_attn_mlp_wo | QInt8 | True | 112 (+ attn.Wo) | 884,62 | 0,999341 | 0,998881 | 0,120171 |
| selective_quint8_fp32_attn_mlp_wo_top4 | QUInt8 | True | 120 (+ top-4 capas) | 982,05 | 0,999488 | 0,998856 | 0,224340 |
| selective_quint8_fp32_mlp_all_attn_wo | QUInt8 | True | 140 (+ mlp.Wi + attn.Wo) | 1.314,43 | 0,999527 | 0,999198 | 0,109929 |

La model card menciona además una evaluación en dos benchmarks públicos no restringidos de Hugging Face comparando Selective-INT8 frente a FP16, pero los resultados numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de los pesos ONNX varía entre 800,91 MB (Selective-INT8), 1.167,49 MB (FP16) y 2.334,07 MB (FP32), a lo que hay que sumar memoria de activaciones y el contexto de hasta 8192 tokens.
- GPU recomendadas: no disponible; la model card menciona que FP16 es ideal para GPU y WebGPU, pero no especifica modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM para las variantes FP16 o INT8, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: `onnxruntime` (CPUExecutionProvider verificado), `text-embeddings-inference` y endpoints de Hugging Face (`endpoints_compatible`).
- Latencia y throughput estimados: en CPU de 8 vCPU x86_64 con `onnxruntime 1.32.0`, la variante Selective-INT8 tarda 104,68 ms para 39 tokens y 507,12 ms para 225 tokens; FP32 tarda 120,25 ms y 667,91 ms; FP16 tarda 126,25 ms y 688,41 ms. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| SEA-LION-ModernBERT-Embedding-600M-ONNX (este) | 611,6 M | 8192 | 11 idiomas SEA + en + zh | MIT | ONNX (FP32/FP16/INT8) | NDCG@10 = 1,0000 vs ref en el conjunto de prueba |
| aisingapore/SEA-LION-ModernBERT-Embedding-600M | 611,6 M | 8192 | 11 idiomas SEA + en + zh | MIT | PyTorch / safetensors | Modelo de referencia; paridad verificada con la exportación ONNX |
| Modelos de embeddings multilingües genéricos (p. ej. familia BGE-M3 o E5) | no disponible | no disponible | multilingüe amplio | variable | PyTorch, ONNX | no disponible en la información proporcionada |

La comparativa con alternativas de la misma categoría no está desarrollada en la información disponible; el único punto de comparación documentado es el modelo base en PyTorch, frente al cual la exportación ONNX Selective-INT8 mantiene una similitud coseno media de 0,999303 y una latencia 2,89x inferior en CPU.

## Limitaciones y advertencias

- La cuantización Selective-INT8 introduce un `max_abs_diff` de 0,158251 frente a PyTorch FP32, aunque la similitud coseno mínima se mantiene en 0,998770; para aplicaciones que requieran paridad numérica estricta conviene usar FP32 o FP16.
- La cuantización naive QUInt8 degrada gravemente la geometría de los embeddings (`min_cos = 0,965634`) y no se publica; no debe reproducirse esa configuración sin validar.
- El pooling integrado en el grafo ONNX no aplica normalización L2; si el pipeline aguas abajo espera vectores normalizados, hay que normalizarlos explícitamente.
- El modelo está entrenado para 11 idiomas del sudeste asiático más inglés y chino; no hay datos sobre su rendimiento en otros idiomas.
- El vocabulario de 262.144 tokens implica que la tabla de embeddings `Gather` es un componente pesado; la cuantización de esa tabla puede afectar a la representación de tokens poco frecuentes.
- La model card no documenta sesgos conocidos ni tasas de alucinación (no aplica al ser un modelo de embeddings, pero sí la posible amplificación de sesgos en la recuperación).
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base pertenece a AI Singapore y conviene verificar la atribución requerida.
- El repositorio tiene 4,5 GB y solo 46 descargas y 1 like en el momento de la consulta; es una exportación comunitaria con validación limitada frente a un modelo oficial.
- No se han publicado resultados de benchmarks independientes en la información disponible más allá de los del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/SEA-LION-ModernBERT-Embedding-600M-ONNX
- Modelo base: https://huggingface.co/aisingapore/SEA-LION-ModernBERT-Embedding-600M
- Configuración de pooling upstream: https://huggingface.co/aisingapore/SEA-LION-ModernBERT-Embedding-600M/blob/main/1_Pooling/config.json
- Blog técnico sobre la cuantización Selective-INT8: https://huggingface.co/blog/ridloabelian/avoiding-modernbert-geglu-collapse-in-dynamic-int8
- Paper referenciado en los tags: arxiv:2606.03027

# ridloabelian/SEA-LION-ModernBERT-Embedding-600M-ONNX

## Resumen

SEA-LION-ModernBERT-Embedding-600M-ONNX es una exportación comunitaria a ONNX del modelo de embeddings `aisingapore/SEA-LION-ModernBERT-Embedding-600M`, desarrollado originalmente por AI Singapore dentro de la familia SEA-LION. Se trata de un modelo de representación de frases (sentence embeddings) basado en la arquitectura ModernBERT, con 611,6 M de parámetros, dimensión oculta de 1024, 28 capas y una ventana de contexto de hasta 8192 tokens. Su propósito es generar vectores densos de 1024 dimensiones para búsqueda semántica, recuperación y tareas de similitud textual en lenguas del sudeste asiático y asiáticas, además de inglés.

El aporte de esta ficha comunitaria no es un modelo nuevo, sino un conjunto de grafos ONNX optimizados para inferencia en CPU y GPU: variantes FP32, FP16 y una cuantización INT8 selectiva diseñada específicamente para evitar la degradación que sufre ModernBERT al cuantizar los bloques MLP con GeGLU. La variante INT8 reduce el tamaño un 65,7 % respecto a FP32 y acelera la inferencia en CPU unas 2,89 veces frente a PyTorch FP32, manteniendo una paridad de coseno media de 0,999303.

Es relevante porque permite desplegar un modelo multilingüe de embeddings de 600 M en entornos con recursos limitados (servidores CPU, WebGPU, edge) sin depender de PyTorch, con grafos que ya incorporan el pooling de media con máscara de atención y producen directamente el vector `sentence_embedding`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (`ModernBertModel`), transformer encoder con atención de secuencia completa y GeGLU en los bloques MLP |
| Parámetros totales | 611,6 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 8192 tokens |
| Tipos de cuantización | FP32, FP16 y Selective-INT8 (QUInt8 per-channel, `reduce_range=False`, `MatMulConstBOnly=True`) |
| Idiomas soportados | en, id, km, lo, ms, my, ta, th, tl, vi, zh |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model.onnx` + `onnx/model.onnx_data`, `onnx/model_fp16.onnx`, `onnx/model_int8.onnx`) |
| Dimensión de salida | 1024 |
| Tamaño de vocabulario | 262 144 |
| Pooling | media con máscara de atención exacta (`pooling_mode_mean_tokens: true`, `include_prompt: true`), sin normalización L2 integrada |
| Librería | onnxruntime |
| Pipeline | feature-extraction |
| Tamaño del repositorio | 4,5 GB |

## Arquitectura y entrenamiento

El modelo base es un encoder ModernBERT de 28 capas con `hidden_size=1024` y un vocabulario de 262 144 tokens, pensado para secuencias largas de hasta 8192 tokens. Cada bloque MLP emplea unidades lineales con compuerta (GeGLU): la proyección `mlp.Wi` se divide, se aplica GELU a una mitad como compuerta y se multiplica por la otra antes de la proyección de salida `mlp.Wo`. Esta estructura es la que condiciona la estrategia de cuantización del export ONNX.

Las exportaciones ONNX incluyen el pooling de media con máscara de atención equivalente al `1_Pooling/config.json` del modelo original, de modo que el grafo devuelve directamente `sentence_embedding` con forma `[batch_size, 1024]`. No se han publicado en la información disponible detalles sobre el corpus de entrenamiento del modelo original (número de tokens, composición del dataset) ni sobre si se aplicó RLHF, DPO o ajuste contrastivo específico.

La innovación técnica destacable de esta exportación es la cuantización selectiva: en cuantización dinámica post-entrenamiento ingenua con QUInt8 sobre todos los nodos MatMul/Gemm/Gather, las activaciones que entran en las 28 proyecciones `mlp.Wo` presentan valores atípicos de gran magnitud que degradan la geometría de los embeddings (coseno mínimo 0,965634, diferencia absoluta máxima 0,873240). La variante `selective_quint8_fp32_mlp_wo` mantiene 84 nodos sensibles en FP32 (28 proyecciones `mlp.Wo` y 56 MatMul dinámicos de atención) y cuantiza `attn.Wqkv`, `attn.Wo`, `mlp.Wi` y la tabla de embeddings de 262K tokens (nodo Gather), logrando coseno mínimo 0,998770 y diferencia absoluta máxima 0,158251.

## Capacidades

- Generación de embeddings de frases de 1024 dimensiones con pooling de media enmascarado integrado en el grafo ONNX.
- Similitud semántica textual (STS) y recuperación de información multilingüe en 11 idiomas: inglés, indonesio, malayo, tailandés, vietnamita, tagalo, jemer, lao, birmano, tamil y chino.
- Procesamiento de secuencias largas de hasta 8192 tokens, adecuado para documentos, artículos y pasajes extensos.
- Extracción de características (`feature-extraction`) compatible con `sentence-transformers` en el modelo original.
- Inferencia mediante `onnxruntime` con `CPUExecutionProvider`, y variante FP16 orientada a GPU y WebGPU.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles, según las etiquetas del repositorio.
- No dispone de tool calling, capacidades de agente, modo de razonamiento ni modalidades de visión o audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica multilingüe en el sudeste asiático: indexar documentos en indonesio, malayo, tailandés, vietnamita o tagalo y recuperar pasajes relevantes para consultas en cualquiera de los idiomas soportados, aprovechando la ventana de 8192 tokens para fragmentos largos.
- RAG (retrieval-augmented generation) en producción: usar la variante INT8 en servidores CPU para generar embeddings de chunks de documentos y alimentar un índice vectorial, con un coste de memoria de unos 800 MB y latencia de 104,68 ms para 39 tokens y 507,12 ms para 225 tokens en un host x86_64 de 8 vCPU.
- Deduplicación y agrupación de contenidos: calcular similitud coseno entre artículos, tickets o reseñas en varios idiomas para detectar duplicados o clusterizar temáticamente.
- Moderación y clasificación de texto: generar embeddings de mensajes de usuario y entrenar clasificadores ligeros encima para detección de spam, toxicidad o categorización de soporte, con la ventaja de cubrir 11 idiomas con un solo modelo.
- Sistemas de recomendación basados en contenido: representar ítems y perfiles de usuario como vectores de 1024 dimensiones y recuperar los más similares mediante búsqueda aproximada.
- Despliegue en entornos sin PyTorch: integrar el grafo ONNX en servicios escritos en C++, Rust, Go o Java mediante onnxruntime, o en el navegador con WebGPU usando la variante FP16.
- Evaluación de paridad en pipelines existentes: emplear la variante FP32 como referencia numérica (diferencia absoluta máxima de 2e-6 frente a PyTorch FP32) para validar migraciones desde el modelo original.

## Benchmarks y rendimiento

Evaluación frente a PyTorch FP32 del modelo original sobre un conjunto multilingüe de 32 textos de paridad (inglés, indonesio formal/jerga/contexto largo, malayo, tailandés, vietnamita, tagalo, jemer, lao, birmano, tamil y chino), 12 pares STS cross-lingual y 12 consultas de recuperación sobre 24 pasajes, en un host x86_64 de 8 vCPU con onnxruntime 1.32.0 y `CPUExecutionProvider`:

| Variante | Tamaño (MB) | Coseno medio vs PT | Coseno mínimo vs PT | Diferencia abs. máxima | STS Pearson / Spearman | NDCG@10 recuperación (Top-1 agree) | Latencia CPU (39 tok / 225 tok) |
|---|---|---|---|---|---|---|---|
| PyTorch FP32 (referencia) | — | 1,000000 | 1,000000 | 0,0 | — | 1,0000 (1,0000) | 302,79 ms / — |
| ONNX FP32 | 2 334,07 | 1,000000 | 1,000000 | 2,0e-6 | 1,000000 / 1,000000 | 1,0000 (1,0000) | 120,25 ms / 667,91 ms |
| ONNX FP16 | 1 167,49 | 1,000000 | 1,000000 | 0,003499 | 1,000000 / 1,000000 | 1,0000 (1,0000) | 126,25 ms / 688,41 ms |
| ONNX Selective-INT8 | 800,91 | 0,999303 | 0,998770 | 0,158251 | 0,999981 / 1,000000 | 1,0000 (1,0000) | 104,68 ms / 507,12 ms |
| Naive QUInt8 (ablación, no distribuida) | 584,32 | 0,975251 | 0,965634 | 0,873240 | 0,998058 / 0,979021 | 1,0000 (1,0000, rank ρ=0,970797) | 102,49 ms / 566,50 ms |

Barrido de ablaciones de cuantización sobre la sonda multilingüe de 32 textos:

| Candidato | Tipo de peso | Per-channel | Nodos FP32 excluidos | Tamaño (MB) | Coseno medio | Coseno mínimo | Diferencia abs. máxima |
|---|---|---|---|---|---|---|---|
| `naive_quint8_ablation` | QUInt8 | No | 0 | 584,32 | 0,975251 | 0,965634 | 0,873240 |
| `naive_quint8_perchannel_ablation` | QUInt8 | Sí | 0 | 585,84 | 0,976785 | 0,967391 | 0,809860 |
| `selective_quint8_fp32_mlp_wo` (distribuida) | QUInt8 | Sí | 84 (`dyn_attn` + `mlp.Wo`) | 800,91 | 0,999303 | 0,998770 | 0,158251 |
| `selective_quint8_fp32_attn_mlp_wo` | QUInt8 | Sí | 112 (+ `attn.Wo`) | 884,73 | 0,999329 | 0,998701 | 0,223070 |
| `selective_qint8_fp32_attn_mlp_wo` | QInt8 | Sí | 112 (+ `attn.Wo`) | 884,62 | 0,999341 | 0,998881 | 0,120171 |
| `selective_quint8_fp32_attn_mlp_wo_top4` | QUInt8 | Sí | 120 (+ top-4 capas) | 982,05 | 0,999488 | 0,998856 | 0,224340 |
| `selective_quint8_fp32_mlp_all_attn_wo` | QUInt8 | Sí | 140 (+ `mlp.Wi` + `attn.Wo`) | 1 314,43 | 0,999527 | 0,999198 | 0,109929 |

## Requisitos de hardware

- Inferencia en CPU: la variante INT8 (800,91 MB) es la recomendada para servidores sin GPU; en un host x86_64 de 8 vCPU registra 104,68 ms para 39 tokens y 507,12 ms para 225 tokens.
- VRAM estimada para GPU: aproximadamente 2,3 GB en FP32, 1,2 GB en FP16 y 0,8 GB en INT8, más el overhead de activaciones para secuencias de hasta 8192 tokens.
- GPU recomendadas: la variante FP16 está pensada para GPU y WebGPU; cabe en tarjetas consumer como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, así como en A100 y H100 para despliegues de mayor volumen.
- Cabe en consumer GPU: sí, en cualquier GPU con al menos 2-3 GB de VRAM libre en FP16.
- Opciones de despliegue: `onnxruntime` (Python, C++, Rust, Go, Java), WebGPU en navegador con la variante FP16, `text-embeddings-inference` y endpoints compatibles según las etiquetas del repositorio.
- Latencia y throughput: las latencias medidas en CPU están en la tabla de benchmarks; no se han publicado datos de throughput en GPU en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| SEA-LION-ModernBERT-Embedding-600M-ONNX (esta ficha) | 611,6 M | 8192 | 11 (SEA + en + zh) | MIT | ONNX (FP32/FP16/INT8) | Export comunitario con cuantización selectiva |
| aisingapore/SEA-LION-ModernBERT-Embedding-600M | 611,6 M | 8192 | 11 (SEA + en + zh) | MIT | PyTorch / safetensors | Modelo original; referencia de paridad numérica |
| Multilingual E5 (base/large) | 278 M / 560 M | 512 | multilingüe | MIT | PyTorch, ONNX comunitario | Contexto mucho menor; sin optimización INT8 específica para GeGLU |
| BGE-M3 | 568 M | 8192 | multilingüe (más de 100) | MIT | PyTorch, ONNX comunitario | Mayor cobertura de idiomas, pero sin variante INT8 selectiva documentada |

No se dispone de resultados de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo exclusivamente de embeddings: no genera texto ni admite instrucciones conversacionales.
- La variante INT8 introduce una diferencia absoluta máxima de 0,158251 frente a PyTorch FP32; para aplicaciones que exijan paridad numérica estricta conviene usar FP32 o FP16.
- La cuantización ingenua QUInt8 sobre todos los nodos degrada gravemente la geometría de los embeddings (coseno mínimo 0,965634); no debe sustituirse la variante selectiva por una cuantización genérica sin validar.
- La cobertura lingüística se limita a los 11 idiomas declarados; el rendimiento en otras lenguas no está documentado.
- No se han publicado en la información disponible datos sobre sesgos del modelo original, tasas de alucinación en tareas de recuperación ni evaluación en dominios especializados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada es 2026-12-16; se trata de una exportación comunitaria sin validación externa amplia.
- La licencia MIT del modelo base se mantiene en la exportación, pero conviene verificar los términos del modelo original antes de uso comercial en producción.
- El pooling integrado no aplica normalización L2; si el índice vectorial la requiere, debe normalizarse la salida `sentence_embedding` aguas abajo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ridloabelian/SEA-LION-ModernBERT-Embedding-600M-ONNX
- Modelo base: https://huggingface.co/aisingapore/SEA-LION-ModernBERT-Embedding-600M
- Configuración de pooling del modelo base: https://huggingface.co/aisingapore/SEA-LION-ModernBERT-Embedding-600M/blob/main/1_Pooling/config.json
- Referencia arXiv indicada en las etiquetas: arxiv:2606.03027 (no se ha podido verificar el contenido en la información disponible)

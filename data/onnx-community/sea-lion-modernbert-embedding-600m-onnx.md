# onnx-community/SEA-LION-ModernBERT-Embedding-600M-ONNX

## Resumen

SEA-LION-ModernBERT-Embedding-600M-ONNX es la exportación a ONNX del modelo de embeddings `aisingapore/SEA-LION-ModernBERT-Embedding-600M`, desarrollado por AI Singapore como parte de la familia SEA-LION (South-East Asian Languages In One Network). El modelo original se basa en la arquitectura ModernBERT y está entrenado para generar representaciones vectoriales de frases y pasajes en 11 idiomas del sudeste asiático y asiáticos, incluyendo inglés, indonesio, malayo, tailandés, vietnamita, tagalo, jemer, lao, birmano, tamil y chino. Esta versión ONNX la publica la comunidad `onnx-community` en tres variantes (FP32, FP16 y Selective-INT8) para ejecución con ONNX Runtime en CPU, GPU y WebGPU.

El modelo resuelve tareas de sentence similarity, retrieval semántico y clasificación basada en embeddings en contextos multilingües del sudeste asiático, una región tradicionalmente infrarrepresentada en los modelos de embeddings de propósito general. Con 611,6 millones de parámetros, `hidden_size=1024`, 28 capas y una longitud de contexto de hasta 8192 tokens, ofrece una ventana amplia para documentos largos. La variante Selective-INT8 reduce el tamaño un 65,7 % respecto a FP32 y acelera la inferencia en CPU 2,89 veces frente a PyTorch FP32, manteniendo una paridad de coseno media de 0,999303 con la referencia.

Su relevancia actual radica en que permite desplegar un modelo de embeddings multilingüe de calidad en infraestructura sin GPU, con cuantización diseñada específicamente para evitar el colapso de las proyecciones GeGLU de ModernBERT, un problema conocido en la cuantización dinámica ingenua de esta arquitectura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional con GeGLU en los bloques MLP) |
| Parámetros totales | 611,6 M (`hidden_size=1024`, `num_hidden_layers=28`, `vocab_size=262144`) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8192 tokens |
| Tipos de cuantización | FP32, FP16, Selective-INT8 (QUInt8 per-channel con nodos sensibles en FP32) |
| Idiomas soportados | en, id, km, lo, ms, my, ta, th, tl, vi, zh |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model.onnx` + `onnx/model.onnx_data`, `onnx/model_fp16.onnx`, `onnx/model_int8.onnx`) |
| Librería | onnxruntime |
| Pipeline | feature-extraction (sentence-transformers) |
| Tamaño del repositorio | 4,5 GB |

## Arquitectura y entrenamiento

El modelo base es `ModernBertModel` con 611,6 millones de parámetros, 28 capas ocultas, dimensión oculta de 1024 y un vocabulario de 262 144 tokens. ModernBERT emplea gated linear units (GeGLU) en cada bloque MLP (`mlp.Wi` con split y gate GELU hacia `mlp.Wo`) y atención bidireccional completa, lo que permite procesar secuencias de hasta 8192 tokens. La exportación ONNX incluye exactamente el mismo pooling que el original: mean pooling con máscara de atención (`pooling_mode_mean_tokens: true`, `include_prompt: true`), sin normalización L2 incorporada, produciendo un vector `sentence_embedding` de forma `[batch_size, 1024]`.

La innovación técnica principal de esta exportación es la cuantización Selective-INT8. En ModernBERT, las activaciones que entran en las 28 proyecciones `mlp.Wo` presentan valores atípicos de gran magnitud, de modo que una cuantización dinámica QUInt8 ingenua sobre todos los nodos `MatMul`/`Gemm`/`Gather` degrada la geometría de los embeddings (coseno mínimo de 0,965634 y diferencia absoluta máxima de 0,873240). La variante publicada mantiene 84 nodos sensibles en FP32 (28 proyecciones `mlp.Wo` y 56 `MatMul` de atención dinámica) y cuantiza `attn.Wqkv`, `attn.Wo`, `mlp.Wi` y la tabla de embeddings de 262 000 tokens (`Gather`), con `QUInt8`, `per_channel=True`, `reduce_range=False` y `MatMulConstBOnly=True`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica y retrieval.
- Soporte multilingüe en 11 idiomas: inglés, indonesio, malayo, tailandés, vietnamita, tagalo, jemer, lao, birmano, tamil y chino.
- Mean pooling con máscara de atención integrado en el grafo ONNX, con salida directa de vectores de 1024 dimensiones.
- Contexto largo de hasta 8192 tokens, adecuado para documentos extensos.
- Ejecución en CPU, GPU y WebGPU mediante ONNX Runtime.
- Compatible con `text-embeddings-inference` y con endpoints.
- No dispone de tool calling, agentes, modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Búsqueda semántica multilingüe en el sudeste asiático: el modelo genera embeddings para consultas y corpus en 11 idiomas, permitiendo recuperación cross-lingual (por ejemplo, consulta en inglés sobre documentos en indonesio o tailandés) gracias a su entrenamiento multilingüe y su contexto de 8192 tokens.
- Sistemas de recomendación de contenido: se usan los vectores de 1024 dimensiones para calcular similitud entre artículos, productos o publicaciones en distintos idiomas, con la variante INT8 para servir en CPU a bajo coste.
- Clasificación de textos y detección de temas: los embeddings sirven como características para clasificadores ligeros en pipelines de moderación o enrutamiento de tickets en centros de atención al cliente regionales.
- Deduplicación y agrupamiento de documentos: el contexto largo permite embeber pasajes completos y agrupar documentos casi duplicados en repositorios multilingües.
- RAG en infraestructura sin GPU: la variante Selective-INT8 (800,91 MB, 104,68 ms para 39 tokens y 507,12 ms para 225 tokens en CPU de 8 vCPU) permite desplegar retrieval en servidores x86 convencionales.
- Búsqueda en aplicaciones web en el navegador: la variante FP16 (1167,49 MB) o INT8 pueden ejecutarse con WebGPU/ONNX Runtime Web para búsqueda semántica local sin backend.
- Análisis de similitud entre pares de frases para evaluación de traducción o paráfrasis en idiomas del sudeste asiático, con paridad de Pearson/Spearman de 0,999981 en la variante INT8.

## Benchmarks y rendimiento

Evaluación de paridad frente a PyTorch FP32 sobre un conjunto multilingüe de 32 textos (indonesio y 11 idiomas del sudeste asiático), 12 pares STS cross-lingual y 12 consultas de retrieval sobre 24 pasajes, en host x86_64 de 8 vCPU con `onnxruntime 1.32.0` y `CPUExecutionProvider`:

| Variante | Tamaño (MB) | Coseno medio vs PT | Coseno mínimo vs PT | Diferencia absoluta máxima | STS Pearson / Spearman | Retrieval NDCG@10 (Top-1) | Latencia CPU (39 tok / 225 tok) |
|---|---|---|---|---|---|---|---|
| PyTorch FP32 (ref) | — | 1,000000 | 1,000000 | 0,0 | — | 1,0000 (1,0000) | 302,79 ms / — |
| ONNX FP32 | 2334,07 | 1,000000 | 1,000000 | 2,0e-6 | 1,000000 / 1,000000 | 1,0000 (1,0000) | 120,25 ms / 667,91 ms |
| ONNX FP16 | 1167,49 | 1,000000 | 1,000000 | 0,003499 | 1,000000 / 1,000000 | 1,0000 (1,0000) | 126,25 ms / 688,41 ms |
| ONNX Selective-INT8 | 800,91 | 0,999303 | 0,998770 | 0,158251 | 0,999981 / 1,000000 | 1,0000 (1,0000) | 104,68 ms / 507,12 ms |
| Naive QUInt8 (ablación, no publicada) | 584,32 | 0,975251 | 0,965634 | 0,873240 | 0,998058 / 0,979021 | 1,0000 (1,0000, ρ=0,970797) | 102,49 ms / 566,50 ms |

Barrido de ablación de cuantización (sonda multilingüe de 32 textos):

| Candidato | Tipo de peso | Per-channel | Nodos FP32 excluidos | Tamaño (MB) | Coseno medio | Coseno mínimo | Diferencia abs. máx. |
|---|---|---|---|---|---|---|---|
| naive_quint8_ablation | QUInt8 | No | 0 | 584,32 | 0,975251 | 0,965634 | 0,873240 |
| naive_quint8_perchannel_ablation | QUInt8 | Sí | 0 | 585,84 | 0,976785 | 0,967391 | 0,809860 |
| selective_quint8_fp32_mlp_wo (publicada) | QUInt8 | Sí | 84 (dyn_attn + mlp.Wo) | 800,91 | 0,999303 | 0,998770 | 0,158251 |
| selective_quint8_fp32_attn_mlp_wo | QUInt8 | Sí | 112 (+ attn.Wo) | 884,73 | 0,999329 | 0,998701 | 0,223070 |
| selective_qint8_fp32_attn_mlp_wo | QInt8 | Sí | 112 (+ attn.Wo) | 884,62 | 0,999341 | 0,998881 | 0,120171 |
| selective_quint8_fp32_attn_mlp_wo_top4 | QUInt8 | Sí | 120 (+ top-4 capas) | 982,05 | 0,999488 | 0,998856 | 0,224340 |
| selective_quint8_fp32_mlp_all_attn_wo | QUInt8 | Sí | 140 (+ mlp.Wi + attn.Wo) | 1314,43 | 0,999527 | 0,999198 | 0,109929 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB para FP32, 1,2 GB para FP16 y 0,8 GB para Selective-INT8, según el tamaño de los ficheros ONNX.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16/INT8; H100, A100 o RTX 4090 para lotes grandes y contexto de 8192 tokens.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060 o superiores para FP16/INT8; en GPUs integradas o WebGPU con la variante INT8.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider, CUDAExecutionProvider, WebGPU), `text-embeddings-inference`, endpoints compatibles, y exportación adicional a otros runtimes.
- Latencia y throughput estimados: en CPU de 8 vCPU x86_64, 104,68 ms para 39 tokens y 507,12 ms para 225 tokens con Selective-INT8; 120,25 ms y 667,91 ms con FP32. No hay datos de throughput en GPU en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SEA-LION-ModernBERT-Embedding-600M-ONNX | 611,6 M | 8192 | 11 (SEA + en + zh) | MIT | ONNX, Hugging Face |
| aisingapore/SEA-LION-ModernBERT-Embedding-600M | 611,6 M | 8192 | 11 | MIT | PyTorch/safetensors, Hugging Face |
| bge-m3 | no disponible en la información | no disponible | multilingüe | MIT | Hugging Face |
| multilingual-e5-large | no disponible en la información | no disponible | multilingüe | MIT | Hugging Face |

La comparativa con bge-m3 y multilingual-e5-large se incluye como referencia de categoría (embeddings multilingües), pero los datos concretos de parámetros y contexto no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Selective-INT8 introduce una diferencia absoluta máxima de 0,158251 frente a FP32; aunque el coseno medio es 0,999303, aplicaciones sensibles a la geometría exacta deberían usar FP16 o FP32.
- La cuantización dinámica ingenua de ModernBERT degrada gravemente los embeddings por los valores atípicos en las proyecciones GeGLU; no se recomienda cuantizar manualmente sin excluir los nodos sensibles.
- El modelo está orientado a embeddings, no a generación de texto; no soporta tool calling, agentes ni razonamiento multi-paso.
- La cobertura lingüística se limita a los 11 idiomas listados; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación no aplica directamente al ser un modelo de representación, pero los embeddings pueden reflejar sesgos presentes en los datos de entrenamiento del modelo base.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base `aisingapore/SEA-LION-ModernBERT-Embedding-600M`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una exportación comunitaria reciente y poco validada por la comunidad.
- La información sobre el entrenamiento del modelo base (tokens, dataset, RLHF/DPO) no está disponible en la documentación proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/onnx-community/SEA-LION-ModernBERT-Embedding-600M-ONNX
- Modelo base: https://huggingface.co/aisingapore/SEA-LION-ModernBERT-Embedding-600M
- Configuración de pooling del modelo base: https://huggingface.co/aisingapore/SEA-LION-ModernBERT-Embedding-600M/blob/main/1_Pooling/config.json
- Blog técnico sobre la cuantización: https://huggingface.co/blog/ridloabelian/avoiding-modernbert-geglu-collapse-in-dynamic-int8
- Fichero de evaluación de paridad: https://huggingface.co/onnx-community/SEA-LION-ModernBERT-Embedding-600M-ONNX/blob/main/eval_parity.json

# ridloabelian/nusarag-mmbert-embed-onnx

## Resumen

nusarag-mmbert-embed-onnx es un modelo de embeddings de frases (dense retriever) especializado en recuperación de información para RAG en indonesio, con cobertura de lenguas regionales (javanés, sondanés), malayo e inglés. Lo desarrolla el usuario independiente ridloabelian a partir de jhu-clsp/mmBERT-small, un modelo de arquitectura ModernBERT con 140.493.696 parámetros y tamaño oculto de 384 dimensiones. Resuelve un problema concreto: los retrievers densos habituales para indonesio truncan a 128-512 tokens y fallan en documentos largos (pasajes regulatorios de más de 800 palabras) y en consultas coloquiales con abreviaturas extremas o mezcla de código.

El modelo combina Matryoshka Representation Learning (dimensiones anidadas de 384, 256, 128 y 64) con entrenamiento InfoNCE sobre negativos duros, y se distribuye en dos formatos: pesos SentenceTransformers en FP16 y un ONNX cuantizado selectivamente a QUInt8 de 162,85 MB pensado para navegador y edge. La ventana de contexto nativa es de 8.192 tokens gracias a RoPE, lo que permite indexar documentos completos sin truncar.

Es relevante ahora porque demuestra que un modelo pequeño (140 M de parámetros) puede superar a alternativas mayores en dominios específicos cuando se entrena con datos representativos del registro real de los usuarios, y porque ofrece un camino práctico de despliegue en CPU con latencia de 26,4 ms por consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer bidireccional, base jhu-clsp/mmBERT-small) |
| Parametros totales | 140.493.696 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (contexto nativo con RoPE) |
| Tipos de cuantizacion | FP16 (safetensors), QUInt8 selectivo (ONNX) |
| Idiomas soportados | indonesio (id), javanés (jv), sondanés (su), malayo (ms), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16) y ONNX (INT8), con script de inferencia en Python puro |
| Dimension de embedding | 384, con truncamiento Matryoshka a 256, 128 y 64 |
| Tamano del repositorio | 0,5 GB |
| Tamano del ONNX INT8 | 162,85 MB |

## Arquitectura y entrenamiento

El modelo parte de mmBERT-small, un encoder ModernBERT de 140 M de parámetros con 384 dimensiones ocultas y atención con RoPE que soporta 8.192 tokens de contexto. Sobre esa base se aplica un ajuste fino con Matryoshka Representation Learning, de modo que un único vector de 384 dimensiones puede truncarse a 256, 128 o 64 dimensiones conservando la mayor parte de la calidad de recuperación. El objetivo de entrenamiento es InfoNCE con negativos duros minados mediante BM25, y se definen prompts diferenciados para consulta y documento (asymmetric retrieval).

Los datos de entrenamiento cubren tres registros: consultas coloquiales de WhatsApp con abreviaturas extremas, mezcla de código indonesio-inglés y lenguas regionales (javanés, sondanés, minang, batak, makasar), y pasajes regulatorios y legales de más de 800 palabras donde la respuesta aparece más allá del token 512. La evaluación se realizó sobre NusaRAG-Bench y TyDiQA-ID con separación estricta de clústeres, consultas y pasajes (solapamiento cero); en TyDiQA-ID se eliminaron 49 solapamientos entre train y validación antes de minar negativos. El estudio de cuantización selectiva identificó que un QUInt8 ingenuo degradaba la similitud coseno a 0,8876 por recorte de valores atípicos en las proyecciones GeGLU; la receta final mantiene nodos en FP32 y alcanza una paridad coseno media de 0,99457 (mínima de 0,987048).

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación densa (pipeline sentence-similarity).
- Recuperación asimétrica consulta-documento con prompts específicos para cada rol.
- Contexto largo de hasta 8.192 tokens, apto para pasajes legales y regulatorios completos.
- Representaciones Matryoshka truncables a 256, 128 y 64 dimensiones para indexación escalonada.
- Cobertura multilingüe de indonesio, javanés, sondanés, malayo e inglés, incluyendo mezcla de código.
- Robustez ante jerga, abreviaturas extremas y registro informal de mensajería.
- Inferencia en CPU y edge mediante ONNX INT8, con paridad casi total respecto a FP16.
- No soporta tool calling, agentes, visión ni audio: es exclusivamente un encoder de recuperación.

## Casos de uso

- RAG sobre documentación regulatoria indonesia: el modelo indexa pasajes de más de 800 palabras sin truncar gracias a sus 8.192 tokens, de modo que la cláusula relevante que aparece tras el token 512 sigue siendo recuperable; los encoders de 128 tokens obtienen 0,0488 nDCG@10 en este escenario frente a 0,7378 del modelo.
- Atención al cliente en WhatsApp: las consultas reales llegan con abreviaturas y jerga ("bpjs pbi mati trs sesek napas"); el ajuste con negativos duros sobre ese registro permite recuperar la respuesta correcta en el Top-10 en aproximadamente el 95 % de los casos.
- Búsqueda multilingüe en lenguas regionales: permite consultar en javanés o sondanés y recuperar documentos en indonesio estándar o malayo, útil para administraciones y ONG que operan en varias islas.
- Despliegue en navegador o dispositivos de borde: el ONNX INT8 de 162,85 MB con 26,4 ms por consulta en CPU permite búsqueda semántica local sin servidor GPU, por ejemplo en aplicaciones móviles de campo con conectividad limitada.
- Indexación por capas con Matryoshka: se pueden generar vectores de 64 dimensiones para un primer filtrado masivo y refinar con 384 dimensiones solo los candidatos, reduciendo coste de almacenamiento y latencia en pipelines de recuperación a gran escala.
- Filtrado previo en sistemas híbridos: combinado con BM25 y con el reranker nusarag-qwen3-reranker-0.6b del mismo autor, cubre la etapa de recuperación densa para consultas parafraseadas donde la coincidencia léxica falla.
- Moderación y deduplicación de contenido en indonesio: los embeddings permiten agrupar pasajes casi duplicados o detectar similitud entre textos con registro informal y formal.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre NusaRAG-Bench y TyDiQA-ID. Métrica: nDCG@10, con Recall@10 entre paréntesis cuando está disponible.

| Modelo / precision | Asymmetric slang (n=500) | Regional code-mix (n=500) | Long-context traps (n=300) | TyDiQA-ID validation (n=565) |
|---|---|---|---|---|
| mmBERT-small sin ajustar | 0,2947 | 0,2334 | 0,0000 | 0,2066 |
| BM25Okapi (línea base léxica) | 0,8791 (0,9440 R@10) | 0,8734 (0,9460 R@10) | 0,8890 (0,9433 R@10) | 0,9166 (0,9646 R@10) |
| all-indo-e5-small-v4 (128 tok) | 0,8266 (0,9560 R@10) | 0,8100 (0,9540 R@10) | 0,0488 (0,0000 R@1) | 0,9747 (0,9965 R@10) |
| NusaRAG-mmBERT FP16 384d | 0,8368 (0,9560 R@10) | 0,8352 (0,9520 R@10) | 0,7078 (0,8200 R@10) | 0,9416 (0,9805 R@10) |
| NusaRAG-mmBERT FP16 256d | 0,8204 (0,9520 R@10) | 0,8208 (0,9640 R@10) | 0,7378 (0,8433 R@10) | 0,9401 (0,9788 R@10) |
| NusaRAG-mmBERT INT8 ONNX 384d | 0,8190 (0,9480 R@10) | 0,8240 (0,9500 R@10) | 0,6952 (0,8167 R@10) | 0,9396 (0,9770 R@10) |
| NusaRAG-mmBERT INT8 ONNX 256d | 0,8058 (0,9420 R@10) | 0,8144 (0,9520 R@10) | 0,7163 (0,8367 R@10) | 0,9381 (0,9805 R@10) |
| NusaRAG-mmBERT INT8 ONNX 128d | 0,7990 (0,9200 R@10) | 0,8108 (0,9320 R@10) | 0,6703 (0,8000 R@10) | 0,9298 (0,9752 R@10) |
| NusaRAG-mmBERT INT8 ONNX 64d | 0,7352 (0,8760 R@10) | 0,7461 (0,8840 R@10) | 0,5804 (0,7133 R@10) | 0,8949 (0,9611 R@10) |

Lectura de los datos: en los escenarios de slang y mezcla de código, BM25 supera ligeramente al modelo denso (0,8791 y 0,8734 frente a 0,8368 y 0,8352 en FP16), por lo que el autor recomienda una fusión híbrida. La ventaja del modelo aparece en pasajes largos (0,7378 frente a 0,0488 del modelo de 128 tokens) y en TyDiQA-ID se mantiene cerca del mejor resultado (0,9416 frente a 0,9747). La cuantización INT8 pierde entre 0,01 y 0,02 puntos de nDCG@10 respecto a FP16.

## Requisitos de hardware

- VRAM para FP16: aproximadamente 0,3 GB de pesos (140 M de parámetros), más memoria de activaciones; cabe en cualquier GPU consumer con 2 GB o más.
- VRAM para ONNX INT8: 162,85 MB de pesos; la inferencia puede ejecutarse íntegramente en CPU.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100 para lotes grandes; el modelo no requiere GPU de centro de datos.
- Consumer GPU: sí, en cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU sin problemas.
- Opciones de despliegue: sentence-transformers (PyTorch), ONNX Runtime (incluido el script inference_example.py en Python puro), Text Embeddings Inference (la model card incluye la etiqueta text-embeddings-inference), y cualquier servidor compatible con endpoints de embeddings.
- Latencia: 26,4 ms por consulta en CPU con el ONNX INT8 según el autor; el throughput no está publicado.
- Almacenamiento de índice: 64 dimensiones en float32 ocupan 256 bytes por documento, frente a 1.536 bytes con 384 dimensiones, lo que permite escalar el índice con Matryoshka.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 slang | nDCG@10 pasajes largos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NusaRAG-mmBERT-embed | 140 M | 8.192 tok | 0,8368 (FP16) | 0,7378 (FP16 256d) | MIT | Hugging Face, ONNX incluido |
| all-indo-e5-small-v4 | no disponible (small) | 128 tok | 0,8266 | 0,0488 | no disponible en la informacion | Hugging Face |
| BM25Okapi | no aplica | sin limite practico | 0,8791 | 0,8890 | algoritmo abierto | cualquier libreria |
| mmBERT-small sin ajustar | 140 M | 8.192 tok | 0,2947 | 0,0000 | no disponible en la informacion | Hugging Face |

BM25 gana en coincidencia léxica exacta pero no captura paráfrasis ni sinónimos; all-indo-e5-small-v4 es competitivo en TyDiQA-ID pero colapsa en documentos largos por su ventana de 128 tokens. El modelo de este análisis es el único de la comparativa con licencia MIT explícita y distribución ONNX lista para edge.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados en el model-index; no han pasado revisión independiente.
- BM25 supera al modelo en slang y mezcla de código en primera etapa; usarlo solo como retriever denso puede perder precisión frente a una fusión híbrida.
- El rendimiento en TyDiQA-ID es inferior al de all-indo-e5-small-v4 (0,9416 frente a 0,9747), por lo que la elección depende del dominio.
- La cuantización INT8 introduce una pérdida de 0,01 a 0,02 puntos de nDCG@10; para máxima precisión conviene FP16 o una verificación con el conjunto propio.
- Cobertura lingüística limitada a indonesio, javanés, sondanés, malayo e inglés; no hay evidencia de rendimiento en otras lenguas.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero la recuperación puede devolver pasajes semánticamente próximos y factualmente irrelevantes; se recomienda reranking.
- El modelo no genera texto ni razona: no debe usarse como LLM ni para tareas de generación.
- El repositorio tiene 34 descargas y 0 likes, lo que indica escasa validación por la comunidad; conviene evaluar con datos propios antes de producción.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el modelo base mmBERT-small debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusarag-mmbert-embed-onnx
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/nusarag-bench
- Dataset TyDiQA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Reranker complementario: https://huggingface.co/ridloabelian/nusarag-qwen3-reranker-0.6b

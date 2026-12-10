# tardellirs/DoZero-Embed-PT-1.5M

## Resumen

DoZero-Embed-PT-1.5M es un modelo de embeddings en portugues (con enfasis en portugues de Brasil) desarrollado por tardellirs, entrenado desde cero (sin pesos preentrenados) y destilado a partir de Qwen3-Embedding-8B. Con solo 1,5 millones de parametros, ofrece dos vistas de representacion desde un mismo codificador: una vista multi-vector tipo ColBERT (MaxSim, un vector de 128 dimensiones por token) orientada a busqueda y reranking, y una vista single-vector (mean pooling, un vector de 128 dimensiones por texto) para clasificacion, clustering, STS y deduplicacion.

El modelo emplea una arquitectura denominada modernbert_hash_moe_hybrid con mezcla de expertos (MoE), con 2 capas y dimension oculta de 128, y aproximadamente 0,9 millones de parametros activos por token. Su propuesta de valor es clara: alcanzar calidad de busqueda utilizable en un tamano extremadamente reducido, con un rendimiento en CPU muy superior al de alternativas mucho mayores. En concreto, obtiene 48,6 en MTEB-BR (46,0 en la vista single-vector) y un nDCG@10 de 50,2 en recuperacion multi-vector, a la par de multilingual-e5-small (118M, 50,7).

Es relevante ahora porque demuestra que un modelo de embeddings diminuto, entrenado integramente en portugues y con un tokenizador propio de 16k, puede desplegarse en dispositivos modestos o en CPU para indexacion masiva de texto, manteniendo una calidad competitiva frente a modelos dos ordenes de magnitud mayores. Publicado bajo licencia Apache-2.0, va acompanado de paper, demo, codigo y datasets de destilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernbert_hash_moe_hybrid (transformer con mezcla de expertos, 2 capas × 128 de dimension oculta) |
| Parametros totales | 1.502.144 (1,5M) |
| Parametros activos | ~0,9M por token (MoE) |
| Longitud de contexto | 512 tokens para documentos; consultas expandidas a 32 tokens (limite maximo del modelo no especificado) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX; el model card no detalla variantes cuantizadas) |
| Idiomas soportados | Portugues (pt), con enfasis en portugues de Brasil (pt-BR) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un transformer hibrido con mezcla de expertos (MoE) de solo 2 capas y 128 dimensiones ocultas, con aproximadamente 0,9M de parametros activos por token sobre un total de 1,5M. Se entrena desde cero con inicializacion aleatoria, sin pesos preentrenados, y utiliza un tokenizador portugues propio de 16k tokens. La representacion multi-vector sigue el esquema ColBERT (MaxSim, un vector de 128 dimensiones por token), mientras que la vista single-vector aplica mean pooling sobre el mismo codificador.

El entrenamiento se basa en destilacion a partir de Qwen3-Embedding-8B, usando los datasets DoZero-Distill-PT (datos de destilacion) y DoZero-Queries-PT (consultas sinteticas), ademas de FineWeb-2 y ExtraGLUE (PORTULAN). Las consultas reciben el prefijo `[Q] ` y los documentos `[D] `. El model card no detalla el numero total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto en portugues para busqueda semantica, recuperacion y reranking.
- Recuperacion multi-vector con late interaction (MaxSim / ColBERT), adecuada para busqueda y RAG.
- Representacion single-vector (mean pooling) para clasificacion, clustering, similitud semantica (STS) y deduplicacion.
- Soporte de similitud entre frases y busqueda top-k mediante el paquete `dozero`.
- Compatibilidad con sentence-transformers (MultiVectorEncoder, SentenceTransformer), PyLate y ONNX.
- Capacidades multilingues: limitadas al portugues.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modos de pensamiento: es un modelo de embeddings, no generativo.
- No soporta vision ni audio.

## Casos de uso

- Busqueda semantica en portugues de bajo coste: indexar grandes volumenes de documentos y servir consultas con MaxSim en CPU, aprovechando sus ~390 pasajes por segundo en 4 nucleos y ~2,4 ms por consulta.
- RAG ligero en produccion: usar la vista multi-vector como recuperador en pipelines de generacion aumentada, con latencia minima en servidores sin GPU.
- Deduplicacion de corpus: emplear la vista single-vector para detectar textos casi duplicados en bases de datos portuguesas mediante similitud de coseno.
- Clasificacion y clustering de textos: agrupar noticias, tickets o resenas en portugues con embeddings de 128 dimensiones que caben comodamente en memoria.
- Reranking de resultados: refinar candidatos recuperados por un buscador lexico aplicando MaxSim sobre un subconjunto pequeno, gracias a su bajo coste computacional.
- Despliegue en dispositivos edge o embebidos: al ocupar apenas 1,5M de parametros, puede ejecutarse en moviles, Raspberry Pi o navegador via ONNX sin GPU.
- Indexacion masiva offline: procesar colecciones de texto a gran escala en CPU, donde es aproximadamente 5 veces mas rapido que el DoZero de 7,5M y muy superior a multilingual-e5-small (22 pasajes/s frente a 390).

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| MTEB-BR (vista unica, MaxSim en tareas de busqueda) | 48,6 |
| MTEB-BR (solo single-vector) | 46,0 |
| nDCG@10 en recuperacion multi-vector (MTEB-BR) | 50,2 |
| Rendimiento CPU (4 nucleos, AMD EPYC 7B12, fp32) | ~390 pasajes/s; ~2,4 ms por consulta |

Comparativas citadas en el model card: multilingual-e5-small (118M) obtiene 50,7 en MTEB-BR y 22 pasajes/s en la misma maquina; el DoZero de 7,5M alcanza 50,0 (48,7 single-vector) a 80 pasajes/s; el de 37,5M logra 51,1 (49,2 single-vector) a 30 pasajes/s.

## Requisitos de hardware

- VRAM estimada: practicamente nula; con 1,5M de parametros el modelo ocupa unos pocos MB en fp32 y cabe en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier GPU moderna (RTX 4090, A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en todas, aunque su diseno esta orientado a CPU y dispositivos pequenos.
- Opciones de despliegue: sentence-transformers (MultiVectorEncoder / SentenceTransformer), PyLate (ColBERT), ONNX Runtime y el paquete `dozero` con CLI incluida.
- Latencia y throughput: ~390 pasajes/s y ~2,4 ms por consulta en 4 nucleos de CPU (AMD EPYC 7B12, fp32, pasajes de ~130 tokens, batch 32).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB-BR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DoZero-Embed-PT-1.5M | 1,5M (0,9M activos) | 512 (docs) | 48,6 / 46,0 single-vector | Apache-2.0 | Hugging Face |
| DoZero-Embed-PT-7.5M | 7,5M (4M activos) | no disponible | 50,0 / 48,7 single-vector | Apache-2.0 | Hugging Face |
| DoZero-Embed-PT-37.5M | 37,5M (~10,7M activos) | no disponible | 51,1 / 49,2 single-vector | Apache-2.0 | Hugging Face (research preview) |
| multilingual-e5-small | 118M | no disponible | 50,7 | MIT (no confirmado en la informacion) | Hugging Face |

## Limitaciones y advertencias

- Solo soporta portugues; su uso en otros idiomas no esta respaldado por el entrenamiento.
- Modelo de embeddings, no generativo: no produce texto, no razona ni ejecuta herramientas.
- Riesgo de sesgo derivado de los datos de destilacion (Qwen3-Embedding-8B, FineWeb-2 y ExtraGLUE), no evaluado en el model card.
- La calidad en dominios muy especializados puede degradarse frente a modelos mayores; el propio autor lo situa por debajo de sus hermanos de 7,5M y 37,5M.
- El limite de contexto documentado es de 512 tokens para documentos y 32 para consultas; textos mas largos requieren truncado o troceado.
- El modelo de 37,5M es una research preview; el de 1,5M se presenta como estable.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones de los datos de destilacion subyacentes.
- El repo figura con tamano 0.0 GB y pocas descargas (166) y likes (7), lo que sugiere adopcion temprana y menor validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/tardellirs/DoZero-Embed-PT-1.5M
- Paper (arXiv): https://arxiv.org/abs/2612.13444
- Demo en vivo: https://huggingface.co/spaces/tardellirs/DoZero
- Codigo: https://github.com/tardellirs/dozero-embed
- Dataset de destilacion: https://huggingface.co/datasets/tardellirs/DoZero-Distill-PT
- Consultas sinteticas: https://huggingface.co/datasets/tardellirs/DoZero-Queries-PT
- Leaderboard MTEB-BR: https://huggingface.co/spaces/MTEB-BR/leaderboard
- Modelo hermano 7.5M: https://huggingface.co/tardellirs/DoZero-Embed-PT-7.5M
- Modelo hermano 37.5M: https://huggingface.co/tardellirs/DoZero-Embed-PT-37.5M
- PyLate: https://github.com/lightonai/pylate

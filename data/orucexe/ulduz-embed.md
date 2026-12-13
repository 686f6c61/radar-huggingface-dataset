# orucexe/ulduz-embed

## Resumen

Ulduz-Embed es un modelo de embeddings multilingüe con enfoque prioritario en azerbaiyano, desarrollado por el usuario orucexe y publicado en Hugging Face. Se trata de un modelo de 214 millones de parámetros derivado de Alibaba-NLP/gte-multilingual-base (305M), al que se le ha sustituido el tokenizador original de 250K tokens por uno propio de 131.072 tokens (orucexe/ulduz-tokenizer-128k) diseñado teniendo en cuenta la morfología del azerbaiyano. El resultado es un encoder más compacto que mantiene una ventana de contexto de 8.192 tokens y que compite con modelos significativamente más grandes en tareas de recuperación de información.

El modelo resuelve un problema concreto: la escasez de embeddings de alta calidad para azerbaiyano en tareas de retrieval, especialmente en contextos largos. Su evaluación se centra en benchmarks como Belebele-AZ, AZ-MIRAGE (con documentos de hasta 8K tokens), MTEB LongEmbed, SciFact, BRIGHT y CoSQA, además de tareas de similitud semántica en azerbaiyano (AZ-STS). Con 214M de parámetros y salida en bfloat16 de 428 MB, es un modelo ligero y desplegable en hardware modesto.

Es relevante ahora porque combina varias técnicas demandadas en el ecosistema de retrieval: soporte Matryoshka (dimensiones truncables de 128, 256, 512 y 768), formato ONNX con paridad numérica respecto a PyTorch, contexto largo de 8K y una licencia Apache-2.0 permisiva para uso comercial. Todo ello con un rendimiento agregado que supera ligeramente a su modelo base según los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GteModel (transformer encoder, 12 capas, 12 cabezas, dimensión oculta 768, RoPE con 8.192 posiciones) |
| Parametros totales | 213.994.752 (214M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | bfloat16 (safetensors), fp16 (ONNX); el autor no documenta otras cuantizaciones |
| Idiomas soportados | azerbaiyano (az), inglés (en), turco (tr), ruso (ru); también STEM, matemáticas y código |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), ONNX (fp16, 428 MB) |

## Arquitectura y entrenamiento

Ulduz-Embed es un transformer encoder de tipo GteModel con 12 capas, 12 cabezas de atención, dimensión oculta de 768 y embeddings posicionales rotatorios (RoPE) escalados a 8.192 posiciones. Usa pooling CLS seguido de normalización L2, sin necesidad de prefijos de instrucción. Se inicializa desde Alibaba-NLP/gte-multilingual-base (305M, vocabulario de 250K) y se adapta al tokenizador orucexe/ulduz-tokenizer-128k (131.072 tokens), lo que reduce el total de parámetros a 214M. El modelo se carga con trust_remote_code=False, es decir, sin código remoto personalizado.

El entrenamiento se organiza en tres etapas: primero una alineación de embeddings de vocabulario con aproximadamente 800.000 pares para ajustar la nueva representación al espacio del modelo base; después una fase de retrieval y destilación con unos 1,18 millones de pares, currículo de 4K/8K tokens, pérdida contrastiva InfoNCE con enmascaramiento de falsos negativos, destilación desde cross-encoder (Listwise KL y Margin-MSE con GradCache) y pérdida Matryoshka para dimensiones de 128 a 768; y finalmente un refinamiento con negativos duros minados automáticamente en azerbaiyano y fusión de checkpoints mediante SLERP. Los datos cubren azerbaiyano, inglés, turco, ruso, STEM/LaTeX y código, con deduplicación a nivel de documento y filtrado de fugas contra los benchmarks de evaluación. Todo el entrenamiento se realizó en una única NVIDIA A100 de 80 GB en bfloat16 durante unas 15 horas.

## Capacidades

- Generación de embeddings de frases y documentos para búsqueda semántica y recuperación de información (retrieval).
- Soporte de contexto largo de hasta 8.192 tokens, adecuado para documentos extensos y pasajes múltiples.
- Capacidades multilingües nativas en azerbaiyano, inglés, turco y ruso, con cobertura adicional de contenido STEM, matemáticas y código.
- Embeddings Matryoshka: permite truncar la salida a 128, 256, 512 o 768 dimensiones reduciendo coste de almacenamiento y búsqueda.
- Pooling CLS con normalización L2 y sin prefijos obligatorios, lo que simplifica la integración en pipelines existentes.
- Exportación a ONNX Runtime con paridad numérica respecto a PyTorch (similitud coseno de 1.0000), apta para despliegue en CPU.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso; su función es exclusivamente feature-extraction.

## Casos de uso

- Búsqueda semántica en azerbaiyano: indexar un corpus de documentos en azerbaiyano y recuperar pasajes relevantes mediante similitud coseno, aprovechando el tokenizador adaptado a la morfología del idioma para mejorar la cobertura léxica.
- RAG (retrieval-augmented generation) multilingüe: usar el modelo como recuperador en pipelines que combinan documentos en azerbaiyano, turco, ruso e inglés, con contexto de 8K tokens para fragmentos largos.
- Búsqueda en documentación técnica y código: los benchmarks SciFact y CoSQA sugieren utilidad en recuperación de literatura científica y de pares pregunta-código, integrable en asistentes de desarrollo.
- Deduplicación y clustering de documentos: generar embeddings normalizados y agrupar por similitud para eliminar duplicados o clasificar grandes volúmenes de texto multilingüe.
- Sistemas de recomendación de contenido: representar artículos, noticias o publicaciones y calcular afinidad con el perfil del usuario mediante producto escalar de embeddings.
- Despliegue en CPU con ONNX: servir el modelo en entornos sin GPU usando onnx/model.onnx en fp16 (428 MB), con latencia adecuada para búsqueda en tiempo real a escala moderada.
- Filtrado semántico previo a re-ranking: usar las dimensiones Matryoshka de 128 o 256 para una primera fase de recuperación rápida y barata, y las 768 dimensiones para la fase final.

## Benchmarks y rendimiento

Resultados publicados por el autor en 7 benchmarks oficiales de retrieval (NDCG@10, corpus completos):

| Modelo | Params / Contexto | Belebele-AZ | AZ-MIRAGE (8K) | Belebele-EN | MTEB LongEmbed (4K) | SciFact | BRIGHT | CoSQA | Media |
|---|---|---|---|---|---|---|---|---|---|
| Ulduz-Embed | 214M / 8K | 0,8748 | 0,5687 | 0,9598 | 0,6093 | 0,6665 | 0,1797 | 0,5727 | 0,6331 |
| Alibaba-NLP/gte-multilingual-base | 305M / 8K | 0,8541 | 0,4857 | 0,9464 | 0,6410 | 0,7292 | 0,1838 | 0,5778 | 0,6311 |
| BAAI/bge-m3 | 568M / 8K | 0,9030 | 0,6211 | 0,9562 | 0,6078 | 0,6442 | 0,0894 | 0,4926 | 0,6163 |
| intfloat/multilingual-e5-large | 560M / 512 | 0,8701 | 0,5087 | 0,9654 | 0,4417 | 0,7037 | 0,2277 | 0,5698 | 0,6124 |
| LocalDoc/LocRet-small | 118M / 512 | 0,8685 | 0,4485 | 0,9303 | 0,3951 | 0,6167 | 0,1286 | 0,4654 | 0,5504 |
| LocalDoc/az-en-MiniLM-L6-v2 | 30M / 512 | 0,8184 | 0,3828 | 0,8844 | 0,2081 | 0,4186 | 0,0363 | 0,1489 | 0,4139 |
| LocalDoc/TEmA-small | 141M / 512 | 0,7248 | 0,3772 | 0,8138 | 0,2422 | 0,3725 | 0,0336 | 0,1901 | 0,3935 |
| vrashad/az-legal-retrieval-xlm | 278M / 512 | 0,6866 | 0,3443 | 0,7593 | 0,2412 | 0,3929 | 0,0363 | 0,1734 | 0,3763 |
| sayqin/azerbaijani-sentence-embedding-v1 | 135M / 512 | 0,7414 | 0,5087 | 0,5775 | 0,1981 | 0,1839 | 0,0110 | 0,0282 | 0,3213 |

Datos adicionales aportados por el autor: Belebele-TR = 0,8597; Belebele-RU = 0,8835; MTEB MLDR-RU (4K, 10.000 documentos) = 0,4605 (55,0% R@10); AZ-MIRAGE Deep (más de 512 tokens, 3.753 consultas) = 0,5201 NDCG@10 frente a 0,4264 de gte-multilingual-base, 0,4082 de multilingual-e5-large y 0,3149 de LocRet-small; AZ-STS (7 tareas oficiales de similitud semántica en azerbaiyano) = 0,7392 de correlación Pearson media.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en bfloat16 (428 MB de pesos más activaciones), y en torno a 0,9 GB en fp32. Con lotes grandes y contexto de 8K, la memoria de activaciones puede crecer hasta varios GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para uso básico; NVIDIA A100 o H100 para indexación masiva de alto throughput; RTX 4090, RTX 3090 o RTX 4060 Ti para desarrollo y producción a escala media.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más (GTX 1650, RTX 3050, RTX 4060 y superiores). También es viable en CPU mediante ONNX Runtime.
- Opciones de despliegue: sentence-transformers, transformers con PyTorch, ONNX Runtime (CPU o GPU), y servidores de embeddings compatibles con el formato de sentence-transformers (por ejemplo, Text Embeddings Inference). No se documenta soporte específico para vLLM o llama.cpp, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que el entrenamiento completo requirió unas 15 horas en una A100 de 80 GB, pero no publica cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Media benchmarks (autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ulduz-Embed | 214M | 8K | 0,6331 | Apache-2.0 | Hugging Face (safetensors y ONNX) |
| Alibaba-NLP/gte-multilingual-base | 305M | 8K | 0,6311 | Apache-2.0 | Hugging Face |
| BAAI/bge-m3 | 568M | 8K | 0,6163 | MIT | Hugging Face |
| intfloat/multilingual-e5-large | 560M | 512 | 0,6124 | MIT | Hugging Face |

Ulduz-Embed ofrece la media agregada más alta de la comparativa publicada, con la particularidad de ser el modelo más pequeño del grupo y el único con soporte Matryoshka documentado entre estos cuatro. Sin embargo, bge-m3 supera a Ulduz-Embed en Belebele-AZ (0,9030 frente a 0,8748) y en AZ-MIRAGE (0,6211 frente a 0,5687), mientras que multilingual-e5-large lidera en Belebele-EN y BRIGHT. La ventaja de Ulduz-Embed se concentra en AZ-MIRAGE Deep y en la eficiencia de parámetros. Los datos de la comparativa proceden exclusivamente de la model card del autor.

## Limitaciones y advertencias

- Modelo especializado en embeddings: no genera texto ni soporta razonamiento, tool calling o agentes. No debe evaluarse como un LLM.
- Cobertura lingüística limitada a azerbaiyano, inglés, turco y ruso; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Los benchmarks publicados son autoinformados por el autor y no han sido verificados de forma independiente; conviene tratarlos con cautela.
- El rendimiento en BRIGHT es bajo (0,1797), lo que sugiere limitaciones en recuperación de razonamiento intensivo o consultas complejas.
- El tokenizador es personalizado (orucexe/ulduz-tokenizer-128k) y sustituye al del modelo base; esto puede afectar a la compatibilidad con herramientas que asumen el tokenizador original de gte-multilingual-base.
- Riesgo de sesgos y alucinaciones en el espacio de embeddings: los vectores pueden reflejar sesgos presentes en los datos de entrenamiento, y la similitud coseno no garantiza relevancia factual.
- El modelo tiene pocas descargas (37) y un solo like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- Aunque la licencia Apache-2.0 permite uso comercial, el autor no documenta garantías ni soporte; para producción conviene validar el rendimiento en el dominio concreto antes de desplegarlo.
- No se documentan tasas de latencia ni throughput, por lo que la planificación de capacidad debe basarse en pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orucexe/ulduz-embed
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Tokenizador: https://huggingface.co/orucexe/ulduz-tokenizer-128k
- Benchmark Belebele: https://github.com/facebookresearch/belebele
- Benchmark MTEB: https://github.com/embeddings-benchmark/mteb
- Benchmark BRIGHT: https://brightbenchmark.github.io/
- Benchmark SciFact: https://github.com/allenai/scifact
- Benchmark CoSQA: https://github.com/Jun-jie-Huang/CoCLR

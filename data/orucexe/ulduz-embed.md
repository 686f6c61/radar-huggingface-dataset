# orucexe/ulduz-embed

## Resumen

Ulduz-Embed es un modelo de embeddings multilingue de 214 millones de parametros desarrollado por el usuario orucexe. Se inicializa a partir de Alibaba-NLP/gte-multilingual-base y se reentrena con un tokenizador propio orientado al azerbaiyano (orucexe/ulduz-tokenizer-128k, con 131.072 entradas de vocabulario) para tareas de recuperacion de informacion (retrieval) en azerbaiyano, ingles, turco, ruso, STEM, matematicas y codigo. Su ventana de contexto es de 8.192 tokens, lo que lo situa en la liga de los modelos de embeddings de contexto largo.

El modelo resuelve un problema concreto: la mayoria de los embeddings multilingues genericos (E5, BGE-M3) rinden de forma desigual en azerbaiyano, un idioma de bajos recursos con morfologia aglutinante y escasa cobertura en los corpus de entrenamiento. Ulduz-Embed adapta el vocabulario y afina con pares de recuperacion especificos para reducir esa brecha, manteniendo un tamano contenido (428 MB en bfloat16) que permite despliegue en CPU y GPU de consumo.

Es relevante ahora porque combina tres propiedades poco frecuentes en un mismo checkpoint: contexto de 8K tokens, embeddings Matryoshka (dimensiones truncables a 128, 256 y 512) y exportacion ONNX en fp16 con paridad numerica respecto a PyTorch. Todo ello bajo licencia Apache-2.0, lo que facilita su integracion en pipelines de RAG y busqueda semantica sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GteModel (transformer encoder, 12 capas, 12 cabezas, 768 dimensiones, RoPE hasta 8.192) |
| Parametros totales | 213.994.752 (214M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | bfloat16 (safetensors), fp16 (ONNX); no se documentan GGUF ni INT8 |
| Idiomas soportados | azerbaiyano (az), ingles (en), turco (tr), ruso (ru); cobertura adicional en STEM, matematicas y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), ONNX (fp16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo GteModel con 12 capas, 12 cabezas de atencion, dimension oculta de 768 y embeddings posicionales rotatorios (RoPE) configurados hasta 8.192 tokens. El pooling es CLS seguido de normalizacion L2, sin prefijos de tarea obligatorios. El tokenizador propio (orucexe/ulduz-tokenizer-128k) reduce el vocabulario de 250.000 a 131.072 entradas, lo que recorta el numero de parametros de 305M a 214M y mejora la eficiencia en azerbaiyano.

El entrenamiento se organizo en tres fases sobre una sola NVIDIA A100 de 80 GB en bfloat16, con unas 15 horas totales. La primera fase alineo los embeddings del nuevo vocabulario con el espacio de representacion del modelo base usando aproximadamente 800.000 pares. La segunda fase combino perdida contrastiva InfoNCE con enmascaramiento de falsos negativos, destilacion desde cross-encoder (Listwise KL y Margin-MSE con GradCache) y perdida Matryoshka entre 128 y 768 dimensiones, sobre unos 1,18 millones de pares con curriculum de 4K y 8K tokens. La tercera fase aplico refinamiento con negativos duros minados automaticamente en azerbaiyano y fusion de checkpoints mediante SLERP. Se aplico deduplicacion a nivel de documento y filtrado de fuga contra los benchmarks de evaluacion.

## Capacidades

- Generacion de embeddings de frases y documentos para recuperacion densa (dense retrieval) y similitud semantica.
- Contexto largo de 8.192 tokens, adecuado para documentos completos o pasajes extensos sin truncar.
- Embeddings Matryoshka truncables a 128, 256, 512 y 768 dimensiones, lo que permite ajustar el coste de almacenamiento e indexacion.
- Soporte nativo multilingue en azerbaiyano, ingles, turco y ruso, con rendimiento adicional en contenido STEM, LaTeX y codigo.
- Pooling CLS con normalizacion L2 y sin prefijos de tarea, lo que simplifica la integracion.
- Exportacion ONNX fp16 con paridad de salida respecto a PyTorch (similitud coseno de 1.0000).
- Compatibilidad con sentence-transformers y transformers sin trust_remote_code.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso; su funcion es exclusivamente feature-extraction.

## Casos de uso

- Busqueda semantica en azerbaiyano: indexar un corpus de documentos en azerbaiyano con embeddings de 768 dimensiones (o truncados a 256 para ahorrar memoria) y recuperar pasajes relevantes mediante similitud coseno, aprovechando el tokenizador especifico del idioma.
- RAG sobre documentacion tecnica multilingue: usar el modelo como retriever en un pipeline de generacion aumentada, con contexto de 8K tokens para indexar secciones completas de manuales en ingles, turco y ruso sin fragmentar en exceso.
- Busqueda de codigo y contenido cientifico: los benchmarks CoSQA y SciFact indican que el modelo maneja consultas sobre codigo y literatura cientifica, por lo que sirve para asistentes de documentacion de APIs o buscadores internos de papers.
- Deduplicacion y clustering de documentos: generar embeddings normalizados y agrupar por similitud para detectar near-duplicates en corpus multilingues, con dimensiones Matryoshka reducidas para acelerar el calculo.
- Clasificacion de textos por similitud: usar los embeddings como features de entrada para clasificadores ligeros en tareas de moderacion o etiquetado en azerbaiyano y turco.
- Despliegue en CPU con ONNX Runtime: el modelo ONNX fp16 de 428 MB permite servir inferencia en servidores sin GPU, util para entornos con presupuesto limitado o para procesamiento por lotes offline.
- Sistemas de recomendacion basados en contenido: calcular similitud entre descripciones de productos o articulos en varios idiomas para sugerir items relacionados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 7 benchmarks oficiales de retrieval (NDCG@10, corpus completos):

| Modelo | Parametros / Contexto | Belebele-AZ | AZ-MIRAGE (8K) | Belebele-EN | MTEB LongEmbed (4K) | SciFact | BRIGHT | CoSQA | Media |
|---|---|---|---|---|---|---|---|---|---|
| Ulduz-Embed | 214M / 8K | 0,8748 | 0,5687 | 0,9598 | 0,6093 | 0,6665 | 0,1797 | 0,5727 | 0,6331 |
| gte-multilingual-base | 305M / 8K | 0,8541 | 0,4857 | 0,9464 | 0,6410 | 0,7292 | 0,1838 | 0,5778 | 0,6311 |
| bge-m3 | 568M / 8K | 0,9030 | 0,6211 | 0,9562 | 0,6078 | 0,6442 | 0,0894 | 0,4926 | 0,6163 |
| multilingual-e5-large | 560M / 512 | 0,8701 | 0,5087 | 0,9654 | 0,4417 | 0,7037 | 0,2277 | 0,5698 | 0,6124 |
| LocRet-small | 118M / 512 | 0,8685 | 0,4485 | 0,9303 | 0,3951 | 0,6167 | 0,1286 | 0,4654 | 0,5504 |
| az-en-MiniLM-L6-v2 | 30M / 512 | 0,8184 | 0,3828 | 0,8844 | 0,2081 | 0,4186 | 0,0363 | 0,1489 | 0,4139 |
| TEmA-small | 141M / 512 | 0,7248 | 0,3772 | 0,8138 | 0,2422 | 0,3725 | 0,0336 | 0,1901 | 0,3935 |
| az-legal-retrieval-xlm | 278M / 512 | 0,6866 | 0,3443 | 0,7593 | 0,2412 | 0,3929 | 0,0363 | 0,1734 | 0,3763 |
| azerbaijani-sentence-embedding-v1 | 135M / 512 | 0,7414 | 0,5087 | 0,5775 | 0,1981 | 0,1839 | 0,0110 | 0,0282 | 0,3213 |

Datos adicionales reportados: Belebele-TR 0,8597; Belebele-RU 0,8835; MTEB MLDR-RU (4K, 10.000 documentos) 0,4605 (55,0% R@10); AZ-MIRAGE Deep (mas de 512 tokens, 3.753 consultas) 0,5201 frente a 0,4264 de gte-multilingual-base y 0,4082 de multilingual-e5-large; AZ-STS 0,7392 de correlacion Pearson media en 7 tareas.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 0,5 GB en bfloat16 para los pesos (428 MB); con overhead de activaciones para lotes de 8K tokens, entre 2 y 4 GB en GPU.
- GPU recomendadas: NVIDIA A100 o H100 para lotes grandes y contexto completo; RTX 4090, RTX 3090 o L4 para produccion con lotes moderados.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas de VRAM; tambien funciona en CPU mediante ONNX Runtime con el modelo fp16.
- Opciones de despliegue: sentence-transformers, transformers, ONNX Runtime (CPU o GPU), y servidores de embeddings compatibles con la API de Hugging Face (endpoints_compatible en los tags).
- Latencia y throughput: no se publican cifras oficiales. El modelo base de 214M en GPU moderna permite procesar miles de frases por segundo en lotes; en CPU la latencia depende del hardware y del uso de ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media benchmarks (7 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ulduz-Embed | 214M | 8.192 | 0,6331 | Apache-2.0 | Hugging Face (safetensors + ONNX) |
| Alibaba-NLP/gte-multilingual-base | 305M | 8.192 | 0,6311 | Apache-2.0 | Hugging Face |
| BAAI/bge-m3 | 568M | 8.192 | 0,6163 | MIT | Hugging Face |
| intfloat/multilingual-e5-large | 560M | 512 | 0,6124 | MIT | Hugging Face |

Ulduz-Embed obtiene la mejor media global con menos parametros que los tres alternativas principales, aunque bge-m3 y multilingual-e5-large superan en tareas aisladas (Belebele-AZ y BRIGHT respectivamente). El contexto de 8K iguala a gte-multilingual-base y bge-m3, y supera ampliamente el limite de 512 tokens de e5-large.

## Limitaciones y advertencias

- El modelo esta orientado principalmente al azerbaiyano; el rendimiento en otros idiomas distintos de az, en, tr y ru no esta documentado.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero los embeddings pueden producir similitudes espurias en dominios fuera de la distribucion de entrenamiento.
- El rendimiento en BRIGHT (0,1797) es bajo en terminos absolutos y queda por debajo de multilingual-e5-large (0,2277), lo que sugiere limitaciones en retrieval de razonamiento complejo.
- Los benchmarks publicados son del propio autor; no hay validacion independiente en MTEB oficial ni en el leaderboard publico.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base (gte-multilingual-base) por si hubiera condiciones adicionales.
- No se documentan versiones cuantizadas a INT8 ni GGUF; el despliegue en CPU depende del ONNX fp16.
- El contexto de 8K con RoPE puede degradar la calidad en los extremos de la ventana; los benchmarks de contexto largo se evaluan a 4K y 8K, no mas alla.

## Enlaces

- Hugging Face: https://huggingface.co/orucexe/ulduz-embed
- Tokenizador: https://huggingface.co/orucexe/ulduz-tokenizer-128k
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Modelo comparable bge-m3: https://huggingface.co/BAAI/bge-m3
- Modelo comparable multilingual-e5-large: https://huggingface.co/intfloat/multilingual-e5-large

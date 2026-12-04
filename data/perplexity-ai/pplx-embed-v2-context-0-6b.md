# perplexity-ai/pplx-embed-v2-context-0.6b

## Resumen

pplx-embed-v2-context-0.6b es un modelo de embeddings contextuales multimodales (texto e imagen) desarrollado por Perplexity AI. Forma parte de la familia pplx-embed-v2 y está afinado a partir de perplexity-ai/pplx-embed-v2-late-0.6b. Su propósito es la recuperación de información (retrieval) sobre documentos textuales, imágenes y documentos visuales, generando embeddings que comparten espacio vectorial con el modelo mayor pplx-embed-v2-context-9b a través de un prefijo MRL de 1024 dimensiones, lo que permite indexar documentos con un modelo y consultar con otro.

El modelo opera en dos modos: contextual, donde cada fragmento (chunk) se embebe teniendo en cuenta el contexto del documento completo, y no contextual, donde los textos se embeben de forma aislada. Además, soporta chunking contextual para imágenes, dividiendo cada página en bandas horizontales que se pueden recuperar mediante índices ANN densos estándar.

Con 595.370.176 parámetros y una arquitectura que combina atención lineal (flash-linear-attention) con mecanismos de atención estándar, el modelo está pensado para pipelines de RAG y búsqueda multimodal en producción. Su licencia MIT y su tamaño contenido lo hacen desplegable en hardware de consumo, lo que resulta relevante para equipos que necesitan recuperación multimodal sin depender de infraestructura de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal (flash-linear-attention) y atención estándar; codificador multimodal texto-imagen con MRoPE de tres ejes |
| Parámetros totales | 595.370.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Salida nativa en int8 sin normalizar; soporte de bfloat16 en carga (dtype=torch.bfloat16) |
| Idiomas soportados | Multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,4 GB) |
| Dimensión de embedding | 1024 |
| Pipeline | feature-extraction |
| Librería | transformers (>=5.4.0), requiere trust_remote_code=True |

## Arquitectura y entrenamiento

El modelo es un codificador multimodal que procesa texto e imágenes en un espacio de embedding compartido de 1024 dimensiones. Para texto, emplea atención lineal mediante flash-linear-attention y causal-conv1d (ruta rápida opcional), lo que reduce el coste computacional en secuencias largas. Para imágenes, utiliza un esquema de MRoPE de tres ejes que preserva la posición espacial de los tokens visuales, con wrappers de imagen y tokens separadores cuya posición espacial se calcula a partir del punto medio de las filas adyacentes y el centro horizontal de la imagen. Solo se agrupan (pool) los tokens visuales, excluyendo prefijos, wrappers y separadores.

El entrenamiento se detalla en el informe técnico arXiv:2610.38854. El modelo se afina desde pplx-embed-v2-late-0.6b y se entrena con prefijos separados para consultas y documentos, lo que obliga a usar `encode_queries` para consultas y `encode` para chunks de documento. Soporta modo contextual (chunks no solapados con contexto del documento) y no contextual. La salida es int8 sin normalizar de forma nativa, por lo que se recomienda similitud coseno o normalización L2 explícita. El número de tokens de entrenamiento y la composición del dataset no están disponibles en la información proporcionada.

## Capacidades

- Generación de embeddings de texto en modo contextual y no contextual.
- Embeddings de imágenes y documentos visuales con chunking en bandas horizontales (parámetro `chunks`, por defecto 8).
- Recuperación multimodal: consultas de texto contra documentos de texto, imágenes o páginas visuales.
- Chunking contextual para imágenes: cada página produce una matriz `(actual_chunks, 1024)` recuperable con índices ANN densos.
- Espacio de embedding compartido con pplx-embed-v2-context-9b mediante prefijo MRL de 1024 dimensiones (interoperabilidad de indexación y consulta entre modelos).
- Soporte multilingüe.
- Salida nativa en int8 cuantizado sin normalizar, con opción de normalización L2.
- No soporta tool calling ni generación de texto: es un modelo de extracción de features, no un LLM generativo.

## Casos de uso

- RAG sobre documentación técnica: indexar fragmentos de manuales con `encode` en modo contextual para que cada chunk capture el contexto del documento, y consultar con `encode_queries`, mejorando la precisión frente a embeddings aislados.
- Búsqueda en documentos escaneados: usar `encode_images` para embeber páginas como bandas horizontales y recuperar la página o sección relevante mediante la puntuación máxima por chunk.
- Atención al cliente con base de conocimiento multimodal: combinar texto e imágenes de producto en un mismo índice ANN de 1024 dimensiones para responder consultas con recuperación unificada.
- Indexación a gran escala con modelo pequeño y consulta con modelo grande: indexar con pplx-embed-v2-context-0.6b (menor coste) y consultar con pplx-embed-v2-context-9b gracias al espacio compartido MRL.
- Búsqueda semántica multilingüe: desplegar el modelo para recuperación cross-lingüe en catálogos o wikis internas gracias a su soporte multilingüe.
- Detección de duplicados y deduplicación de corpus: generar embeddings contextuales de fragmentos y comparar por similitud coseno para identificar contenido repetido en repositorios de documentos.
- Moderación y clasificación de contenido visual: embeber imágenes y comparar contra consultas textuales para filtrar o etiquetar contenido en pipelines de revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El informe técnico arXiv:2610.38854 contiene los resultados de evaluación, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 595 M de parámetros; en bfloat16 ocupa aproximadamente 1,2 GB de pesos, más overhead de activaciones. En la práctica, cabe en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con soporte bfloat16; RTX 4090, A100 o H100 para mayor throughput en lotes grandes. Para lotes pequeños, una RTX 3060 de 12 GB o similar es suficiente.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4-6 GB de VRAM en bfloat16.
- Opciones de despliegue: transformers (>=5.4.0) con `trust_remote_code=True`; se recomienda instalar flash-linear-attention y causal-conv1d para la ruta de atención lineal rápida. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Dimensión | Contexto | Licencia | Modalidad |
|---|---|---|---|---|---|
| pplx-embed-v2-context-0.6b | 595 M | 1024 | no disponible | MIT | Texto e imagen |
| pplx-embed-v2-context-9b | no disponible | 1024 (prefijo MRL) | no disponible | no disponible | Texto e imagen |
| pplx-embed-v2-late-0.6b | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparte espacio de embedding con pplx-embed-v2-context-9b, su variante de mayor tamaño, lo que permite combinarlos en un mismo índice. No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los chunks en modo contextual deben ser no solapados; el solapamiento puede degradar la calidad de recuperación.
- Es obligatorio usar `encode_queries` para consultas y `encode` para documentos: codificar consultas con `encode` degrada silenciosamente la calidad de recuperación.
- La salida es int8 sin normalizar de forma nativa; comparar con similitud coseno o normalizar explícitamente con `normalize_embeddings=True`.
- La API de texto no trunca entradas: los documentos que excedan la longitud de entrada configurada deben dividirse o truncarse manualmente.
- El número real de chunks de imagen está limitado por el número de filas de imagen fusionadas, que puede ser menor que el valor solicitado en `chunks`.
- Riesgo de sesgos y alucinaciones: no se documentan sesgos conocidos en la información disponible; al ser un modelo de embeddings, no genera texto, pero puede heredar sesgos de los datos de entrenamiento en la similitud semántica.
- Licencia MIT: permite uso comercial, pero conviene revisar las dependencias (flash-linear-attention, causal-conv1d) y sus licencias respectivas.
- Requiere `trust_remote_code=True` por el código personalizado, lo que implica ejecutar código del repositorio; auditar antes de desplegar en producción.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible y el soporte multilingüe no detalla qué idiomas cubre con qué calidad.

## Enlaces

- Hugging Face: https://huggingface.co/perplexity-ai/pplx-embed-v2-context-0.6b
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Modelo mayor con espacio compartido: https://huggingface.co/perplexity-ai/pplx-embed-v2-context-9b
- Informe técnico: https://arxiv.org/abs/2610.38854

# SimWalther/Yalda-Embedding-GGUF

## Resumen

Yalda-Embedding-GGUF es la conversión no oficial al formato GGUF del modelo Yalda-Embedding, un modelo de embeddings de texto en persa desarrollado por el equipo Yaldat para recuperación densa y búsqueda semántica. El modelo original parte de Qwen3-Embedding-0.6B y lo especializa mediante más de un millón de pares consulta-documento en persa, junto con destilación de conocimiento relacional desde F2LLM-v2-8B. Esta conversión, publicada por SimWalther, mantiene todos los pesos en F32 sin cuantización, por lo que no reduce el tamaño respecto al original.

Con 595.776.512 parámetros y embeddings de 1.024 dimensiones, Yalda alcanza un rendimiento de vanguardia entre los modelos de 0,6B evaluados en ocho tareas de recuperación en persa del benchmark FaMTEB, con una media de 0,5488 frente a 0,4713 de su inicialización Qwen3-0.6B y 0,5563 de Qwen3-Embedding-4B. Esto lo hace relevante para quien necesite recuperación semántica en persa con un coste de inferencia propio de un modelo de 0,6B.

La arquitectura es un transformer decoder-only de 28 bloques con atención causal y grouped-query attention, pooling sobre el último token no de relleno y similitud coseno. La longitud de entrada usada en entrenamiento y evaluación es de 512 tokens, y el modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 28 bloques, atención causal con grouped-query attention |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento y evaluación; el backbone hereda una configuración de contexto mayor pero no validada para recuperación |
| Tipos de cuantizacion | Esta conversión GGUF mantiene F32 sin cuantización; no se documentan otros tipos en la información disponible |
| Idiomas soportados | Persa (fa) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversión); el repositorio original usa safetensors FP32 |
| Dimension de embedding | 1.024 |
| Pooling | Último token no de relleno |
| Similitud | Coseno; producto escalar sobre embeddings normalizados L2 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 28 bloques con atención causal y grouped-query attention, heredado de Qwen3-Embedding-0.6B. El pooling se realiza sobre el último token no de relleno y la similitud recomendada es coseno, equivalente al producto escalar si los embeddings se normalizan L2. La entrada de entrenamiento y evaluación es de 512 tokens.

El entrenamiento especializa el backbone Qwen3-Embedding-0.6B con más de un millón de pares consulta-documento en persa (dataset Persian-Pairwise) y destilación de conocimiento relacional desde F2LLM-v2-8B, usando embeddings del profesor sobre el dataset Persian-Pairwise-Embedded. El modelo emplea prompts diferenciados: las consultas reciben el prompt de instrucción «Instruct: Given a web search query, retrieve relevant passages that answer the query / Query:», mientras que los documentos no reciben instrucción. Los pesos, datos de entrenamiento, embeddings del profesor y cuadernos de desarrollo son públicos.

## Capacidades

- Generación de embeddings de texto para recuperación densa y búsqueda semántica en persa.
- Extracción de características (feature-extraction) y cálculo de similitud entre frases.
- Recuperación consulta-documento con prompts separados para consulta y documento.
- Soporte multilingüe limitado a persa e inglés.
- Integración con Sentence Transformers mediante `prompt_name="query"` y `prompt_name="document"`.
- Embeddings normalizables para indexación en sistemas de búsqueda vectorial.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Búsqueda semántica en corpus persas: el modelo genera embeddings de documentos que se indexan en un motor vectorial y se consultan con el prompt de query, aprovechando su especialización en recuperación en persa.
- Sistemas de preguntas y respuestas sobre documentación: se precomputan embeddings de pasajes y se recuperan los más similares a la consulta del usuario para alimentar un generador de respuestas.
- Atención al cliente en persa: recuperación de artículos de ayuda o respuestas previas relevantes a partir de la consulta del usuario, con similitud coseno sobre embeddings normalizados.
- Deduplicación y agrupación de textos: cálculo de similitud entre frases para detectar contenido duplicado o agrupar documentos temáticamente en persa.
- Búsqueda en bases de conocimiento internas: indexación de documentación empresarial en persa para recuperación aumentada en pipelines RAG.
- Filtrado y ranking de candidatos: uso del modelo como re-ranker o primera etapa de recuperación en sistemas de búsqueda con corpus en persa e inglés.
- Investigación en PLN persa: evaluación y experimentación con recuperación densa usando los datos y cuadernos públicos del proyecto.

## Benchmarks y rendimiento

Resultados reportados en el artículo «Yalda Embedding: An Engineering Effort to Reach State of the Art», sobre las divisiones de test de ocho tareas de recuperación en persa de FaMTEB (media macro no ponderada):

| Modelo | Media de recuperación |
|---|---:|
| Qwen3-Embedding-4B | 0,5563 |
| Yalda Embedding | 0,5488 |
| F2LLM-v2-0.6B | 0,5063 |
| Dibachain/Diba-Embed | 0,4788 |
| Qwen3-Embedding-0.6B | 0,4713 |
| heydariAI/persian-embeddings | 0,4175 |
| Tooka-SBERT-V2-Large | 0,4150 |

Yalda supera a Qwen3-Embedding-0.6B en 0,0775 absolutos (16,4 % relativo) y a F2LLM-v2-0.6B en 0,0425 absolutos. Frente a Qwen3-Embedding-4B obtiene mejores resultados en NFCorpus-Fa, SynPerQARetrieval, PersianWebDocumentRetrieval y HotpotQA-FaHardNegatives, y empata en FiQA2018-Fa.

## Requisitos de hardware

- VRAM estimada para inferencia: al mantener pesos F32, el modelo ocupa aproximadamente 2,4 GB solo en pesos; con activaciones y overhead de runtime conviene prever del orden de 3-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; A100, H100 o RTX 4090 no son necesarias pero ofrecen mayor throughput en indexación por lotes.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (por ejemplo RTX 3060, RTX 4060 y superiores).
- Opciones de despliegue: Sentence Transformers con PyTorch, llama.cpp u otros runtimes compatibles con GGUF, y servicios de embeddings compatibles con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media FaMTEB | Licencia | Formato |
|---|---:|---|---:|---|---|
| Yalda Embedding | 595,8 M | 512 tokens | 0,5488 | Apache 2.0 | Safetensors FP32 / GGUF |
| Qwen3-Embedding-0.6B | 0,6 B | no disponible | 0,4713 | no disponible | Safetensors |
| F2LLM-v2-0.6B | 0,6 B | no disponible | 0,5063 | no disponible | no disponible |
| Qwen3-Embedding-4B | 4 B | no disponible | 0,5563 | no disponible | Safetensors |

## Limitaciones y advertencias

- Conversión no oficial: este repositorio GGUF no está respaldado por los autores de Yalda-Embedding.
- La conversión mantiene F32 sin cuantización, por lo que no reduce el tamaño respecto al original; no aporta ventajas de compresión.
- Longitud de entrada limitada a 512 tokens en entrenamiento y evaluación; entradas más largas se truncan y la calidad de recuperación más allá de esa longitud no está establecida.
- Especialización en persa: el rendimiento en otros idiomas, incluido el inglés, no está documentado en la información disponible.
- Riesgo de alucinación inherente a los sistemas de recuperación aumentada que usen sus resultados como contexto.
- Sesgos del corpus de entrenamiento (pares consulta-documento en persa) no cuantificados en la información disponible.
- Requiere seleccionar explícitamente el prompt de query; el modelo no tiene prompt por defecto.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del profesor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SimWalther/Yalda-Embedding-GGUF
- Modelo original: https://huggingface.co/Yaldat/Yalda-Embedding
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo profesor: https://huggingface.co/codefuse-ai/F2LLM-v2-8B
- Código de entrenamiento y benchmarks: https://github.com/yaldat/yalda-embedding
- Datos de entrenamiento: https://huggingface.co/datasets/Yaldat/Persian-Pairwise
- Datos con embeddings del profesor: https://huggingface.co/datasets/Yaldat/Persian-Pairwise-Embedded
- Benchmark FaMTEB: https://aclanthology.org/2025.findings-emnlp.614/

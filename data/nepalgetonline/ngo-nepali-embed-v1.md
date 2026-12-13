# nepalgetonline/ngo-nepali-embed-v1

## Resumen

ngo-nepali-embed-v1 es un modelo de embeddings de frases desarrollado por Nepal Get Online, un fine-tune contrastivo del modelo base google/embeddinggemma-2. Su propósito es resolver la recuperación de documentos multilingües en el contexto del sur de Asia, cubriendo consultas en nepalí romanizado, devanagari, inglés e hindi contra corpus en cualquiera de esos sistemas de escritura. La versión v1.1 incorpora una mezcla de entrenamiento reequilibrada que recupera parte del rendimiento multilingüe general perdido en la v1.0.

El modelo emplea una arquitectura transformer de tipo encoder con 744.371.512 parámetros totales, de los cuales 271.002.624 corresponden a la torre de lenguaje. Soporta embeddings Matryoshka con dimensiones de 768, 512 y 256, lo que permite truncar la representación para reducir coste de almacenamiento y latencia en recuperación. Está publicado bajo licencia Apache-2.0, lo que facilita su uso comercial.

Su relevancia actual radica en que cubre un hueco específico: la recuperación cross-script entre nepalí romanizado y devanagari, un escenario frecuente en aplicaciones de mensajería y RAG para población nepalí, donde los modelos multilingües genéricos rinden de forma notablemente inferior. En la suite Aksharantar 500 supera al modelo base en 0,1479 puntos de nDCG@10.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (embedding_gemma2), fine-tune contrastivo |
| Parámetros totales | 744.371.512 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (evaluado); no se detallan otras cuantizaciones en la información disponible |
| Idiomas soportados | nepalí (devanagari y romanizado), inglés, hindi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-2, un encoder transformer, y se afina mediante aprendizaje contrastivo con representaciones Matryoshka, de modo que un mismo embedding puede truncarse a 768, 512 o 256 dimensiones manteniendo calidad de recuperación decreciente pero utilizable. La torre de lenguaje contiene 271.002.624 parámetros, mientras que el total del modelo asciende a 744.371.512.

El entrenamiento de la v1.1 emplea una mezcla reequilibrada de 120.135 pares, incorporando google/smol y SMOLDoc junto con anclas EN/HI de FineWeb, con un schedule de 2 épocas y batch de 128. Los datasets declarados incluyen ai4bharat/Aksharantar, google/smol, CohereLabs/aya_dataset, HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb-edu. La evaluación se realizó en BF16 sobre CUDA, complementada con bootstraps pareados agrupados por grupo de traducción (149 clústeres) para el benchmark nishpish.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y recuperación (retrieval).
- Recuperación cross-script: consultas en nepalí romanizado contra documentos en devanagari, inglés o hindi, y viceversa.
- Soporte multilingüe para nepalí, inglés e hindi.
- Embeddings Matryoshka truncables a 768, 512 y 256 dimensiones.
- Uso en pipelines RAG (retrieval-augmented generation) como recuperador denso.
- Compatible con la librería sentence-transformers y con endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, visión ni audio; es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda en aplicaciones de mensajería para usuarios nepalíes: indexar conversaciones y documentos en devanagari o inglés y permitir consultas en nepalí romanizado, gracias a la alta puntuación en el benchmark WhatsApp Hard (0,9891 nDCG@10).
- RAG sobre corpus legales o administrativos en inglés con consultas en nepalí: el modelo mejora +0,0369 en nDCG@10 para consultas nepalíes sobre corpus legal en inglés dentro de nishpish, lo que lo hace adecuado para asistentes de acceso a normativa.
- Recuperación en el dominio agrícola multilingüe: con +0,0333 de mejora en consultas nepalíes sobre corpus agrícola en inglés, sirve para sistemas de consulta de guías y recomendaciones agrarias.
- Deduplicación y agrupación de documentos multilingües: usar los embeddings para clustering semántico de textos en nepalí, hindi e inglés en un mismo espacio vectorial.
- Motor de búsqueda interna para ONG y organizaciones que operan en Nepal: indexación de informes y bases de conocimiento con mezcla de escrituras y consultas en cualquiera de los idiomas soportados.
- Filtrado y reranking en pipelines de recuperación híbrida: combinar el recuperador denso con BM25 (cuyo rendimiento en Aksharantar es de 0,0016 frente a 0,9353 del modelo) para mejorar la precisión en dominios especializados.
- Sistemas de atención al cliente bilingües nepalí-inglés: emparejar preguntas de usuarios con respuestas de una base de conocimiento mediante similitud de embeddings.

## Benchmarks y rendimiento

Resultados de nDCG@10 en BF16 CUDA, según la model card:

| Benchmark | v1.1 (768d) | Base (Gemma-2) | E5-Large |
|---|---:|---:|---:|
| Media 4 suites | 0,9600 | 0,9245 | 0,8610 |
| Aksharantar 500 | 0,9353 | 0,7874 | 0,5210 |
| nishpish EN-HI-NE | 0,9192 | 0,9216 | 0,9229 |
| NGO Cross-Script | 0,9964 | 1,0000 | 1,0000 |
| WhatsApp Hard | 0,9891 | 0,9891 | 1,0000 |

Comparación con modelos multilingües de 560M–600M:

| Modelo | Media 4 suites | Aksharantar | nishpish |
|---|---:|---:|---:|
| v1.1 768d | 0,9600 | 0,9353 | 0,9192 |
| v1.1 512d | 0,9594 | 0,9368 | 0,9154 |
| BGE-M3 (568M) | 0,8693 | 0,5916 | 0,9169 |
| Arctic-L-v2 (568M) | 0,8679 | 0,5982 | 0,9083 |
| Qwen3-0.6B (600M) | 0,8606 | 0,7180 | 0,8169 |
| BM25 (CPU) | 0,2619 | 0,0016 | 0,4441 |

La comparación v1.0 frente a v1.1 muestra una mejora de +0,0084 en nishpish (0,9108 a 0,9192) a costa de -0,0058 en Aksharantar 500 (0,9412 a 0,9353) y -0,0054 en WhatsApp Hard (0,9946 a 0,9891).

## Requisitos de hardware

- VRAM estimada para inferencia: con 744M parámetros en BF16, aproximadamente 1,5 GB de pesos; en FP32, unos 3 GB. La VRAM real depende del tamaño de batch y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 con batches moderados; A100, H100 o L40S para cargas de producción de alto throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB) o superiores; también en GPUs con 8 GB ajustando batch.
- Opciones de despliegue: sentence-transformers, endpoints compatibles, y servidores de inferencia de embeddings habituales; no se detallan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 4 suites (nDCG@10) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| ngo-nepali-embed-v1.1 | 744M (271M torre) | no disponible | 0,9600 | Apache-2.0 | Hugging Face |
| BAAI/bge-m3 | 568M | no disponible | 0,8693 | MIT (según información pública habitual) | Hugging Face |
| Snowflake/snowflake-arctic-embed-l-v2.0 | 568M | no disponible | 0,8679 | Apache-2.0 (según información pública habitual) | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | 600M | no disponible | 0,8606 | Apache-2.0 (según información pública habitual) | Hugging Face |

Las licencias de los modelos comparados no se detallan en la información proporcionada y se indican como referencia general; conviene verificarlas en sus respectivas model cards.

## Limitaciones y advertencias

- El modelo está especializado en nepalí, inglés e hindi; su rendimiento en otros idiomas no está evaluado y probablemente sea inferior al de modelos multilingües genéricos.
- En la suite nishpish, las diferencias frente al modelo base y frente a intfloat/multilingual-e5-large-instruct no son estadísticamente significativas según los intervalos de confianza de 149 clústeres.
- La v1.1 retrocede ligeramente frente a la v1.0 en Aksharantar 500 (-0,0058) y en WhatsApp Hard (-0,0054), por lo que para casos centrados exclusivamente en recuperación romanizado-devanagari podría ser preferible la v1.0 (accesible mediante el commit 37d50843).
- Riesgo de alucinación: al ser un modelo de embeddings, no genera texto, pero puede producir recuperaciones erróneas si los documentos indexados son de dominio muy distinto al de entrenamiento.
- Los benchmarks propios (NGO Cross-Script, WhatsApp Hard) están construidos por el autor y contienen cero filas de FineWeb; su representatividad externa es limitada.
- La longitud máxima de contexto no está documentada, lo que dificulta planificar la indexación de documentos largos.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base google/embeddinggemma-2.
- El modelo tiene un número reducido de descargas (59) y ningún like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nepalgetonline/ngo-nepali-embed-v1
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Perfil del autor en Hugging Face: https://huggingface.co/nepalgetonline
- Leaderboard en vivo: https://nepalgetonline.com/nepali-ai/
- Sitio del autor: https://nepalgetonline.com
- Commit de la v1.0: https://huggingface.co/nepalgetonline/ngo-nepali-embed-v1/tree/37d508433550d0032bc2ea5954ece08c015d2734
- Dataset Aksharantar: https://huggingface.co/datasets/ai4bharat/Aksharantar
- Dataset google/smol: https://huggingface.co/datasets/google/smol
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu

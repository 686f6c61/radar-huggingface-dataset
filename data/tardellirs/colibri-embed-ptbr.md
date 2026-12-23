# tardellirs/colibri-embed-ptbr

## Resumen

Colibri-embed-ptbr es un modelo de embeddings de texto especializado en portugués de Brasil, desarrollado por el usuario tardellirs y derivado de google/embeddinggemma-300m. Con aproximadamente 150,7 millones de parámetros en sus pesos publicados (~157M según la model card), el modelo se ha disenado para ofrecer recuperación semántica de alta calidad en portugués brasileño con un coste computacional muy reducido, hasta el punto de ejecutarse en una VPS CPU sin GPU.

El modelo se apoya en una arquitectura Gemma3 text encoder, con recorte de vocabulario (vocabulary trimming), destilación de conocimiento (knowledge distillation) y model soup sobre el modelo base. Genera embeddings de 768 dimensiones con soporte de dimensiones Matryoshka (768/512/256/128), lo que permite reducir el coste de almacenamiento e indexación en producción.

Su relevancia actual radica en que, según los datos publicados por el autor en MTEB-BR (22 tareas nativas de portugués brasileño), un modelo de ~157M de parámetros alcanza una puntuación media de 0,6501, superando a embedders multilingües de 7B y 27B parámetros. Está orientado a RAG, búsqueda semántica, reranking, clustering, STS y clasificación en dominios jurídico, tributario, financiero, médico, académico y general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder Gemma3 text (gemma3_text), derivado de google/embeddinggemma-300m |
| Parametros totales | 150.688.512 (según metadatos del Hub); ~157M según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, fp16, ONNX (fp32 e int8 dinámico), GGUF (Q8_0, Q4_K_M) |
| Idiomas soportados | Portugués (pt, pt-BR / portugués brasileño) |
| Licencia | Gemma |
| Formato de pesos | safetensors, ONNX, GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un encoder de la familia Gemma3 orientado a extracción de características y similitud de frases, y aplica un proceso de reducción y especialización: recorte de vocabulario (vocabulary trimming) para adaptar el tokenizador al portugués brasileño, destilación de conocimiento para comprimir el modelo base y model soup para combinar pesos de distintos checkpoints. El resultado es un SentenceTransformer "plano", sin adaptadores ni LoRA en inferencia, lo que simplifica su despliegue.

El autor indica que el modelo se entrenó o ajustó con corpus en portugués brasileño de distintos dominios, entre ellos FineWeb-2, jurisprudencia del STJ, leyes ordinarias de 1988 a 2024, el Código Tributario (Lei 5172/1966), normativa bancaria del Banco do Brasil, datos del Banco Central (BACEN 2024) y el corpus Carolina. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición porcentual del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo soporta dimensiones Matryoshka (768/512/256/128) y dispone de una rama fp16, una ruta ONNX rápida y versiones GGUF para llama.cpp.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones para similitud semántica y recuperación de información.
- Dimensiones Matryoshka: permite truncar los embeddings a 512, 256 o 128 dimensiones reduciendo el coste de almacenamiento.
- Recuperación aumentada por generación (RAG) y búsqueda semántica en portugués brasileño.
- Reranking de resultados de búsqueda.
- Clustering de documentos y agrupación semántica.
- Similitud textual semántica (STS) y clasificación de textos.
- Soporte de prompts específicos de tarea: `prompt_name="query"` ("task: search result | query: ") y `prompt_name="document"` ("title: none | text: ").
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No dispone de capacidades de generación de texto, visión, audio ni tool calling: es exclusivamente un modelo de embeddings.
- Capacidades multilingües limitadas al portugués; no se declara soporte de otros idiomas.

## Casos de uso

- Búsqueda semántica en portugués brasileño: indexar un corpus de documentos con `prompt_name="document"` y consultar con `prompt_name="query"` para recuperar los fragmentos más relevantes, aprovechando la ventana de contexto del encoder y la calidad del modelo en MTEB-BR.
- RAG sobre normativa legal y tributaria: el modelo se ajustó con corpus del STJ, leyes ordinarias y el Código Tributario, por lo que es adecuado para construir un sistema de preguntas y respuestas sobre legislación brasileña con recuperación previa de pasajes.
- Atención al cliente automatizada en portugués: gestionar la recuperación de respuestas desde una base de conocimiento mediante similitud semántica, con latencias de 22-35 ms por frase en CPU según el runtime elegido.
- Clasificación y clustering de documentos financieros: agrupar contratos, normativas bancarias o comunicados del BACEN por similitud semántica usando embeddings de 768 o 256 dimensiones para reducir el coste de indexación.
- Reranking en pipelines de búsqueda: reordenar los resultados de un buscador léxico (BM25) combinando la puntuación léxica con la similitud coseno de los embeddings del modelo.
- Despliegue en VPS de bajo coste sin GPU: el autor reporta 229 MB de RAM pico con GGUF Q8_0 en llama.cpp y 31 sent/s de throughput en 4 vCPU, lo que permite ejecutar el modelo junto a un LLM local en hardware modesto.
- Deduplicación y detección de contenido duplicado: comparar embeddings de documentos para identificar duplicados o near-duplicates en corpus jurídicos o académicos.
- Sistemas de recomendación basados en contenido: calcular similitud entre descripciones de productos, artículos o publicaciones en portugués para sugerir elementos relacionados.

## Benchmarks y rendimiento

Resultados publicados por el autor en MTEB-BR (22 tareas nativas de portugués brasileño; puntuación media):

| Modelo | Parámetros | MTEB-BR |
|---|---:|---:|
| Colibri (este modelo) | ~157M | 0,6501 |
| google/embeddinggemma-300m | 300M | 0,6490 |
| Linq-AI-Research/Linq-Embed-Mistral | 7B | 0,6473 |
| openai/text-embedding-3-large | – | 0,6449 |
| intfloat/multilingual-e5-large-instruct | 560M | 0,6409 |
| Salesforce/SFR-Embedding-2_R | 7B | 0,6397 |
| Alibaba-NLP/gte-Qwen2-7B-instruct | 7B | 0,6392 |
| microsoft/harrier-oss-v1-27b | 27B | 0,6390 |
| BAAI/bge-m3 | 568M | 0,6157 |
| intfloat/multilingual-e5-large | 560M | 0,5909 |

Rendimiento medido en Verda CPU.4V.16G (4 vCPU, 16 GB RAM, sin GPU), 4 hilos, codificación de frases en portugués brasileño:

| Runtime | Tamano del modelo | RAM pico | Latencia (p50) | Throughput | Coseno vs fp32 |
|---|---:|---:|---:|---:|---:|
| PyTorch fp32 (SentenceTransformer) | 607 MB | 1.035 MB | 77 ms | 33 sent/s | 1 (referencia) |
| ONNX (`backend="onnx"`) | 604 MB | 1.438 MB | 32 ms | 44 sent/s | 1,0000 |
| ONNX int8 (cuantización dinámica) | 153 MB | 888 MB | 22 ms | 71 sent/s | 0,971 |
| GGUF Q8_0 (llama.cpp) | 169 MB | 229 MB | 35 ms | 31 sent/s | 0,9996 |
| GGUF Q4_K_M | 111 MB | 217 MB | 31 ms | 38 sent/s | 0,986 |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el modelo fp32 ocupa ~607 MB de disco y ~1.035 MB de RAM pico con PyTorch, ~229 MB con GGUF Q8_0 y ~217 MB con GGUF Q4_K_M.
- GPU recomendadas: no se especifican; el modelo está disenado para ejecutarse en CPU. Cualquier GPU consumer (por ejemplo RTX 4090) puede ejecutarlo con holgura, pero no es necesario.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM en fp32 o ~250 MB en GGUF Q8_0.
- Opciones de despliegue: sentence-transformers (PyTorch), ONNX Runtime (`backend="onnx"`), llama.cpp con GGUF, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput estimados: en 4 vCPU / 16 GB RAM, 22-35 ms por frase (p50) y 31-71 sent/s según runtime; el autor reporta estos datos como mediciones indicativas de un solo nodo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MTEB-BR | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Colibri (este modelo) | ~157M | No disponible | 0,6501 | Gemma | Hugging Face, GGUF, ONNX |
| google/embeddinggemma-300m | 300M | No disponible | 0,6490 | Gemma | Hugging Face |
| BAAI/bge-m3 | 568M | No disponible | 0,6157 | MIT (según información pública del modelo) | Hugging Face |
| intfloat/multilingual-e5-large | 560M | No disponible | 0,5909 | MIT (según información pública del modelo) | Hugging Face |
| Linq-AI-Research/Linq-Embed-Mistral | 7B | No disponible | 0,6473 | No disponible | Hugging Face |

La comparativa se limita a los datos de MTEB-BR publicados por el autor; no se dispone de resultados de otros benchmarks ni de la longitud de contexto de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al entrenarse con corpus jurídicos, tributarios y financieros brasileños, puede reflejar los sesgos de esas fuentes.
- Riesgo de alucinación: al ser un modelo de embeddings y no generativo, no produce texto; el riesgo de alucinación recae en el LLM que consuma los resultados de recuperación.
- Limitaciones de contexto o idioma: el modelo está especializado en portugués brasileño y no declara soporte de otros idiomas; la longitud máxima de contexto no está documentada.
- Restricciones de licencia: la licencia es Gemma, con las condiciones de uso asociadas a la familia Gemma de Google; es necesario revisar los términos antes de un uso comercial.
- Caveats para producción: la cuantización ONNX int8 provoca deriva en los embeddings (coseno 0,971 frente a fp32), por lo que el autor recomienda GGUF Q8_0 como alternativa pequeña; las mediciones de latencia y throughput son indicativas de un único nodo CPU y pueden variar según el hardware.
- El modelo no incluye adaptadores ni LoRA en inferencia, lo que simplifica el despliegue pero limita la personalización sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tardellirs/colibri-embed-ptbr
- Repositorio GGUF: https://huggingface.co/tardellirs/colibri-embed-ptbr-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Modelo intermedio: https://huggingface.co/tardellirs/embeddinggemma-pt-br
- Leaderboard MTEB-BR: https://huggingface.co/spaces/MTEB-BR/leaderboard
- DOI: 10.57967/hf/11507
- Proveedor de hardware de benchmark: https://verda.com/?utm_content=mteb-pt

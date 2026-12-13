# SamModelLab/bina-embed-fa-en-12m

## Resumen

Bina-Embed-Fa-En-12M es un modelo de embeddings estáticos bilingüe persa (farsi) e inglés, desarrollado por SamModelLab. Se trata de un modelo ultraligero de 12,29 millones de parámetros (12,38 MB en int8) destilado de Qwen/Qwen3-Embedding-4B, que emplea la técnica model2vec para eliminar por completo las capas Transformer y reducir la inferencia a operaciones de búsqueda en tabla sobre embeddings precalculados. Incorpora Matryoshka Representation Learning, lo que permite truncar los vectores a 256, 128 o 64 dimensiones sin reentrenar.

El modelo está diseñado específicamente para búsqueda rápida y offline de documentos enciclopédicos e informativos, como archivos locales Kiwix/ZIM o búsqueda en escritorio y móvil. Su propuesta de valor es ofrecer recuperación de calidad competitiva con un coste computacional mínimo: no requiere GPU, no requiere PyTorch en inferencia y alcanza decenas de miles de frases por segundo en CPU.

Es relevante ahora porque demuestra que los embeddings estáticos destilados pueden igualar o superar a modelos Transformer decenas de veces más grandes en tareas de recuperación de dominio acotado, a una fracción del coste de almacenamiento y cómputo. La ventana de contexto recomendada es de 512 tokens y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (model2vec, sin capas Transformer) con Matryoshka Representation Learning |
| Parametros totales | 12.288.000 (12,29M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens recomendados (sin embeddings posicionales, acepta texto más largo con pérdida de precisión) |
| Tipos de cuantizacion | fp32 (49,15 MB) e int8 (12,38 MB); truncado MRL a 128d (~6,2 MB) y 64d (~3,1 MB) |
| Idiomas soportados | persa (farsi) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (sentence-transformers y model2vec_int8 en NumPy) |

## Arquitectura y entrenamiento

El modelo es un embedding estático: cada token se mapea a un vector de 256 dimensiones mediante una tabla de 48.000 tokens bilingües, y el embedding de la frase se obtiene por agregación (pooling) de esos vectores, sin atención ni capas Transformer. Fue destilado de Qwen/Qwen3-Embedding-4B, un Transformer de 4.000 millones de parámetros, transfiriendo su comportamiento de representación a una tabla estática. La cuantización a int8 no introduce pérdida de precisión medible respecto a fp32 según el autor.

El entrenamiento incorpora Matryoshka Representation Learning, de modo que las primeras 128 y 64 dimensiones del vector de 256d son utilizables de forma autónoma. Al carecer de embeddings posicionales, el modelo puede procesar secuencias más largas de 512 tokens, aunque el autor recomienda trocear los documentos a 512 tokens o menos para maximizar la precisión de recuperación. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de embeddings de frase y documento para búsqueda semántica y recuperación de información (retrieval).
- Recuperación bilingüe persa-inglés, incluyendo minería de bitextos (Tatoeba pes-eng).
- Truncado Matryoshka a 256d, 128d y 64d para ajustar el equilibrio precisión/almacenamiento.
- Inferencia en CPU sin GPU ni PyTorch, con velocidad de decenas de miles de frases por segundo.
- Compatible con la librería sentence-transformers y con el formato model2vec_int8 en NumPy puro.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de representación, no generativo.
- No dispone de capacidades de visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Búsqueda offline en archivos Kiwix/ZIM: el modelo indexa artículos de Wikipedia y enciclopedias locales en un espacio de 256d, permitiendo búsqueda semántica en dispositivos sin conexión con un footprint de 12,38 MB.
- Búsqueda en escritorio y móvil: al no requerir GPU ni PyTorch y cargarse en ~80 ms en frío, puede integrarse en aplicaciones de escritorio o Android/iOS para búsqueda local de documentación.
- Recuperación en pipelines RAG de bajo coste: sirve como primera etapa de recuperación en sistemas de preguntas y respuestas sobre corpus persas o ingleses, filtrando candidatos antes de un reranker más pesado.
- Deduplicación y clustering de documentos: los embeddings truncados a 64d permiten agrupar documentos similares con muy poco almacenamiento en bases vectoriales.
- Minería de bitextos persa-inglés: con un F1 de 82,22 en Tatoeba pes-eng, es adecuado para alinear pares de frases en corpus paralelos.
- Búsqueda en dispositivos con recursos limitados (edge computing): al ocupar 3,1 MB en 64d, cabe en entornos embebidos o navegador para búsqueda semántica en cliente.
- Filtrado previo en motores de búsqueda híbridos: combinado con BM25, aporta señal semántica a coste casi nulo en infraestructuras de búsqueda existentes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en MTEB 2.28:

| Tarea / dataset | Métrica | Valor |
|---|---|---|
| MTEB WikipediaRetrievalMultilingual (fa) | nDCG@10 | 77,28 |
| FaMTEB SciFact-Fa | nDCG@10 | 49,62 |
| MTEB NanoNQRetrieval (en) | nDCG@10 | 49,61 |
| MTEB Tatoeba (pes-eng) | F1 | 82,22 |

Comparativa declarada por el autor frente a modelos mayores:

| Modelo | Arquitectura | Params | Tamaño disco | FaMTEB | NanoBEIR (13 en) | Tatoeba (fa↔en) |
|---|---|---:|---:|---:|---:|---:|
| BAAI/bge-m3 | Transformer | 568M | ~2,27 GB | 65,29 | 60,54 | no disponible |
| intfloat/multilingual-e5-small | Transformer (12L) | 118M | ~470 MB | 63,10 | 58,20 | 86,26 |
| minishlab/blink-multilingual-64M | Estático | 64M | ~256 MB | 58,70 | 48,02 | 84,81 |
| bina-embed-fa-en-12m (int8, 256d) | Estático int8 | 12,3M | 12,4 MB | 58,06 | 45,07 | 82,22 |
| bina-embed-fa-en-12m (int8, 128d) | Estático int8 MRL | 6,1M | 6,2 MB | 56,40 | 41,78 | 77,70 |
| sentence-transformers/LaBSE | Transformer | 471M | ~1,88 GB | 48,47 | no disponible | no disponible |
| paraphrase-multilingual-MiniLM-L12 | Transformer | 118M | ~470 MB | 46,62 | no disponible | no disponible |

El autor declara además 33.556 frases/segundo en un Intel Xeon a 2,20 GHz (12 vCPU, Colab) y ~10.379 documentos/segundo en un Intel Core i7-11800H a 2,30 GHz.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es en CPU con operaciones de búsqueda en tabla.
- GPU recomendadas: no aplica; opcionalmente cualquier GPU para acelerar el pooling, pero no es necesaria.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (móvil, embebido, navegador).
- Opciones de despliegue: sentence-transformers, model2vec (NumPy puro), y cualquier runtime que cargue safetensors; no requiere vLLM, llama.cpp ni TGI por no ser un modelo generativo.
- Latencia y throughput: ~80 ms de carga en frío; 33.556 frases/segundo en Xeon 2,20 GHz y ~10.379 documentos/segundo en Core i7-11800H según el autor.

## Comparativa con modelos similares

| Criterio | bina-embed-fa-en-12m | minishlab/blink-multilingual-64M | intfloat/multilingual-e5-small |
|---|---|---|---|
| Parámetros | 12,3M | 64M | 118M |
| Tamaño en disco | 12,4 MB (int8) | ~256 MB | ~470 MB |
| Contexto | 512 tokens | no disponible | 512 tokens |
| FaMTEB | 58,06 | 58,70 | 63,10 |
| NanoBEIR (en) | 45,07 | 48,02 | 58,20 |
| Licencia | Apache-2.0 | no disponible en la información | MIT (no confirmado en la información) |
| Disponibilidad | Hugging Face, sentence-transformers y NumPy | Hugging Face | Hugging Face, sentence-transformers |

Frente a blink-multilingual-64M, el modelo es 21 veces más pequeño y rinde mejor en recuperación persa e inglesa de Wikipedia y ciencia, aunque queda por detrás en las medias globales de FaMTEB y NanoBEIR. Frente a e5-small, es 38 veces más pequeño y retiene el 92,0% del rendimiento en FaMTEB según el autor.

## Limitaciones y advertencias

- Entrenado principalmente para búsqueda de Wikipedia, enciclopedias y documentos informativos; no ha sido probado extensamente en chat multi-turno, código ni texto legal.
- Ventana de contexto recomendada de 512 tokens; textos más largos deben trocearse para mantener la precisión.
- Los embeddings estáticos no capturan dependencias contextuales complejas como un Transformer; el rendimiento cae en tareas de razonamiento semántico fino.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- Solo soporta persa e inglés; no cubre otros idiomas.
- Riesgo de sesgos heredados del modelo profesor (Qwen3-Embedding-4B) y de los corpus de entrenamiento, no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo profesor del que se destila.
- Al ser un modelo de representación, no genera texto ni admite tool calling; no debe confundirse con un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/SamModelLab/bina-embed-fa-en-12m
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Model2vec: https://github.com/MinishLab/model2vec
- MTEB: https://github.com/embeddings-benchmark/mteb
- FaMTEB: https://github.com/PartAI/FaMTEB
- NanoBEIR: https://github.com/Embeddit/nanobeir

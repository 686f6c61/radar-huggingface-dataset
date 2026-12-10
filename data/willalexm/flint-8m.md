# willalexm/flint-8m

## Resumen

FLINT-8M es un modelo de embeddings estaticos de texto desarrollado por willalexm, disenado para generar representaciones vectoriales de frases y documentos con una latencia inferior al milisegundo en CPU. A diferencia de los modelos de embeddings basados en transformers, FLINT no ejecuta autoatencion en inferencia: destila la geometria semantica y de retrieval de un transformer denso de 149M parametros (`gte-modernbert-base`) junto con un reranker cross-encoder en una tabla de busqueda INT8 compacta de 7,81M de parametros.

El modelo resuelve el problema del coste computacional en pipelines de retrieval a gran escala y en entornos edge. Con un tamano de 7,9 MB en INT8 y una latencia de aproximadamente 19 microsegundos por consulta en un solo hilo de CPU (unos 274.000 documentos por segundo en ONNX Runtime), permite desplegar busqueda semantica en dispositivos con recursos muy limitados sin renunciar a una calidad competitiva en benchmarks de similitud y retrieval.

Es relevante ahora porque combina entrenamiento con cuantizacion consciente (QAT-INT8) sin perdida medible respecto a la version sin cuantizar, soporte Matryoshka para truncar dimensiones (64/128/256) y compatibilidad con busqueda binaria de 1 bit (32 bytes por documento). Su licencia Apache-2.0 y su integracion nativa con SentenceTransformer lo hacen directamente utilizable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (tabla de busqueda unigrama destilada de transformer denso) |
| Parametros totales | 7,81M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (max_length del harness de evaluacion) |
| Tipos de cuantizacion | INT8 (QAT por fila), 1-bit binario, Matryoshka 64/128/256 dimensiones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

FLINT es una familia de modelos de embeddings estaticos entrenados desde cero, sin usar `model2vec` ni `potion`. En lugar de ejecutar autoatencion en inferencia, el modelo destila la geometria semantica y de retrieval de un transformer denso de 149M parametros (`gte-modernbert-base`) combinado con un reranker cross-encoder, comprimiendo esa informacion en una tabla de busqueda unigrama compacta. El resultado es un modelo que asigna un vector precomputado a cada token y agrega las representaciones de forma estatica, eliminando por completo el coste de atencion.

El entrenamiento utiliza cuantizacion consciente (QAT) por fila en INT8, lo que comprime el modelo a 7,9 MB con una preservacion de coseno por fila de 1,0000 y sin degradacion medible en NanoBEIR (51,84 frente a 51,84 NDCG@10). Los datos de entrenamiento provienen de los datasets `lightonai/embeddings-pre-training-curated` y `lightonai/embeddings-fine-tuning-filtered-en`, junto con conjuntos de pares y tripletas como `all-nli`, `paq`, `gooaq`, `natural-questions`, `squad`, `trivia-qa` y `hotpotqa`. El modelo soporta truncamiento Matryoshka (las primeras 128 dimensiones rinden 48,81 NDCG@10 y las primeras 64 rinden 42,49) y empaquetado binario de 1 bit (32 bytes por documento, 43,21 NDCG@10 con busqueda Hamming). Existe una variante complementaria, `flint-bigram-9m`, que anade una tabla de bigramas hasheados de baja dimension (32.768 x 32) para mejorar el retrieval de frases y entidades multi-palabra.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion (retrieval).
- Extraccion de caracteristicas (feature-extraction) y sentence-similarity.
- Embeddings estaticos con latencia de aproximadamente 19 microsegundos por consulta en CPU de un solo hilo.
- Soporte Matryoshka: truncamiento de dimensiones a 128 o 64 con renormalizacion L2.
- Cuantizacion INT8 sin perdida medible y empaquetado binario de 1 bit para busqueda Hamming.
- Compatibilidad nativa con SentenceTransformer (drop-in) y exportacion a ONNX.
- Soporte multilingue: unicamente ingles.
- No dispone de tool calling, capacidades de agente, vision ni audio (es un modelo de embeddings, no generativo).

## Casos de uso

- Busqueda semantica en produccion a gran escala: el modelo permite indexar y consultar millones de documentos en CPU, con un throughput de aproximadamente 274.000 documentos por segundo en ONNX Runtime, adecuado para motores de busqueda que necesitan baja latencia sin GPU.
- Retrieval aumentado (RAG) en entornos edge: al ocupar 7,9 MB en INT8, puede desplegarse en dispositivos con memoria limitada (moviles, routers, sistemas embebidos) para recuperar pasajes relevantes antes de invocar a un LLM remoto.
- Deduplicacion y clustering de documentos: sus embeddings permiten agrupar textos semanticamente similares en pipelines de limpieza de datos, con la ventaja de que el coste por documento es minimo y el modelo cabe en cache.
- Filtrado de candidatos en sistemas de recomendacion: se puede usar como primera etapa de recuperacion (retrieval) para reducir un corpus amplio a un conjunto manejable antes de aplicar un reranker mas costoso.
- Moderacion y clasificacion de contenido por similitud: comparar mensajes entrantes contra embeddings de referencia de categorias conocidas para detectar contenido similar, con latencia despreciable en CPU.
- Busqueda binaria de bajo consumo: con el empaquetado de 1 bit (32 bytes por documento), es viable ejecutar busqueda Hamming en dispositivos con restricciones extremas de memoria y ancho de banda.
- Indexacion de FAQ y soporte al cliente: emparejar preguntas de usuarios con respuestas predefinidas mediante similitud coseno, con la ventaja de que el modelo se ejecuta en el propio servidor de aplicaciones sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), evaluados en el mismo harness con `max_length=8192` y similitud coseno unitaria:

| Modelo | Parametros | Tamano INT8 | STS-B (test) | NanoBEIR NDCG@10 | NanoBEIR MRR@10 | MRL d128 | MRL d64 | 1-bit Bin | CPU ORT p50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `minishlab/potion-base-8M` (baseline) | 7,56M | — | 75,40 | 44,23 | 49,90 | — | — | — | ~22 µs |
| `minishlab/blink-8M` (baseline) | 7,68M | — | 76,41 | 51,82 | 56,29 | — | — | — | ~24 µs |
| `willalexm/flint-8m` | 7,81M | 7,9 MB | 75,62 | 51,84 | 57,63 | 48,81 | 42,49 | 43,21 | ~19 µs |
| `willalexm/flint-bigram-9m` | 8,87M | 9,0 MB | 75,41 | 51,94 | 57,50 | 48,91 | 42,64 | 41,99 | ~34 µs |

Desglose por tarea de retrieval (NanoBEIR, NDCG@10) para `flint-8m`:

| Tarea | NDCG@10 |
|---|---:|
| NanoMSMARCO | 46,81 |
| NanoNFCorpus | 31,83 |
| NanoFiQA2018 | 38,00 |
| NanoSCIDOCS | 32,74 |
| NanoSciFact | 60,31 |
| NanoArguAna | 38,44 |
| NanoClimateFEVER | 35,76 |
| NanoDBPedia | 56,50 |
| NanoFEVER | 71,26 |
| NanoHotpotQA | 70,42 |
| NanoNQ | 43,48 |
| NanoQuoraRetrieval | 91,91 |
| NanoTouche2020 | 56,40 |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo corre en CPU. En INT8 ocupa 7,9 MB de memoria.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Cualquier GPU puede ejecutarlo, pero no aporta ventaja significativa frente a la latencia ya minima en CPU.
- Cabe en cualquier GPU consumer y en practicamente cualquier dispositivo con unos pocos MB de memoria libre.
- Opciones de despliegue: ONNX Runtime (formato nativo con el que se miden los ~19 microsegundos), SentenceTransformer (drop-in), y cualquier runtime que cargue safetensors u ONNX.
- Latencia y throughput estimados: aproximadamente 19 microsegundos por consulta en un solo hilo de CPU (p50 en ONNX Runtime) y unos 274.000 documentos por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NanoBEIR NDCG@10 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `willalexm/flint-8m` | 7,81M | 8192 | 51,84 | Apache-2.0 | Hugging Face |
| `minishlab/blink-8M` | 7,68M | no disponible | 51,82 | no disponible | Hugging Face |
| `minishlab/potion-base-8M` | 7,56M | no disponible | 44,23 | no disponible | Hugging Face |
| `willalexm/flint-bigram-9m` | 8,87M | 8192 | 51,94 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para retrieval o similitud en otros idiomas.
- Al ser un modelo de embeddings estaticos, no genera texto ni razona; no sirve para tareas generativas, tool calling ni agentes.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- La destilacion desde un transformer puede perder matices semanticos finos en dominios muy especializados; conviene validar en el corpus concreto antes de produccion.
- El truncamiento Matryoshka a 64 dimensiones reduce el rendimiento de 51,84 a 42,49 NDCG@10, por lo que hay que sopesar ahorro de memoria frente a calidad.
- El empaquetado de 1 bit (43,21 NDCG@10) implica una perdida notable de calidad frente a INT8; solo recomendable cuando la memoria sea el factor limitante.
- Aunque la licencia es Apache-2.0, se recomienda revisar las condiciones de los datasets de entrenamiento para usos comerciales especificos.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/willalexm/flint-8m
- Variante bigram: https://huggingface.co/willalexm/flint-bigram-9m
- Dataset de pre-entrenamiento: https://huggingface.co/datasets/lightonai/embeddings-pre-training-curated
- Dataset de fine-tuning: https://huggingface.co/datasets/lightonai/embeddings-fine-tuning-filtered-en
- Dataset all-nli: https://huggingface.co/datasets/sentence-transformers/all-nli
- Dataset paq: https://huggingface.co/datasets/sentence-transformers/paq
- Dataset gooaq: https://huggingface.co/datasets/sentence-transformers/gooaq
- Dataset natural-questions: https://huggingface.co/datasets/sentence-transformers/natural-questions
- Dataset squad: https://huggingface.co/datasets/sentence-transformers/squad
- Dataset trivia-qa: https://huggingface.co/datasets/sentence-transformers/trivia-qa
- Dataset hotpotqa: https://huggingface.co/datasets/sentence-transformers/hotpotqa
- Baseline potion-base-8M: https://huggingface.co/minishlab/potion-base-8M
- Baseline blink-8M: https://huggingface.co/minishlab/blink-8M

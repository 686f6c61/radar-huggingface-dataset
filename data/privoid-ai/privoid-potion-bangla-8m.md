# Privoid-ai/Privoid-Potion-Bangla-8M

## Resumen

Privoid-Potion-Bangla-8M es un modelo de embeddings estáticos ultraligero desarrollado por Privoid-ai, especializado en búsqueda semántica, RAG y clasificación de texto para bengalí (Bangla Unicode), banglish (bengalí romanizado) e inglés. Se deriva de intfloat/multilingual-e5-small mediante destilación con la técnica POTION (TokenLearn) y entrenamiento contrastivo InfoNCE de tres vías entre escrituras. Con 8,19 millones de parámetros, 256 dimensiones de embedding y un vocabulario dedicado de 32.000 tokens, ocupa tan solo 7,81 MB en INT8 o 15,63 MB en FP16.

El problema que resuelve es concreto: los modelos multilingües generales como multilingual-e5-small (449 MB) o potion-multilingual-128M (489 MB) dedican más del 95 % de sus parámetros a escrituras no bengalíes y carecen de vocabulario para banglish. Este modelo mapea las tres variantes (bengalí, banglish e inglés) a un mismo espacio vectorial de 256 dimensiones, permitiendo consultar bases de conocimiento en bengalí o inglés con consultas en banglish informal sin traducción intermedia.

Su relevancia actual radica en la combinación de tamaño mínimo, velocidad en CPU (476.679 frases por segundo según el autor) y soporte nativo para sentence-transformers, model2vec y ONNX, lo que lo hace apto para despliegue en dispositivos periféricos y entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (model2vec, sin capas transformer en inferencia) |
| Parametros totales | 8.192.000 (8,19 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estático por token; sin ventana de atención) |
| Tipos de cuantizacion | FP16 (15,63 MB), INT8 (7,81 MB), ONNX FP32 (31,3 MB) y ONNX cuantizado INT8 (7,82 MB) |
| Idiomas soportados | Bengalí (bn), banglish (bengalí romanizado) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (raíz e int8/), ONNX (onnx/model.onnx y onnx/model_quantized.onnx) |
| Dimension de embedding | 256 |
| Vocabulario | 32.000 tokens (preservación de matras) |
| Modelo base | intfloat/multilingual-e5-small |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de embeddings estáticos de model2vec: cada token tiene un vector precomputado y el embedding de una frase se obtiene mediante pooling de los vectores de sus tokens, sin ejecutar capas de atención en inferencia. Esto elimina el coste computacional de un transformer y explica la velocidad declarada de 476.679 frases por segundo en CPU (0,034 ms por consulta).

El entrenamiento parte del profesor intfloat/multilingual-e5-small y aplica destilación TokenLearn al estilo POTION, combinada con un objetivo contrastivo InfoNCE de tres vías entre escrituras (bengalí Unicode, banglish romanizado e inglés). Los datos provienen de los conjuntos istiaqfuad/bangla-english-banglish-pairs, Ayon128/Banglish-English, AyonRoy29/informal_bn-en_machine_translation_dataset, Helsinki-NLP/opus-100 y Davlan/sib200. El autor no detalla el número total de tokens de entrenamiento ni si hubo fases adicionales de ajuste.

## Capacidades

- Generación de embeddings de frase y de token con dimensión fija de 256.
- Búsqueda semántica y recuperación cross-script: consultas en banglish contra documentos en bengalí o inglés.
- Similitud de frases (pipeline sentence-similarity) y extracción de características (feature-extraction).
- Clasificación de texto por proximidad vectorial (evaluada en SIB-200 bengalí con 14 temas).
- Agrupamiento (clustering) y enrutamiento de intenciones en sistemas de diálogo.
- Soporte de RAG y búsqueda semántica en bases de conocimiento bengalíes.
- Inferencia sin GPU mediante ONNX Runtime, incluido WebAssembly en navegador.
- No dispone de generación de texto, razonamiento, tool calling ni capacidades de visión o audio: es exclusivamente un codificador de embeddings.

## Casos de uso

- RAG sobre bases de conocimiento en bengalí con consultas en banglish: el usuario escribe "train er online ticket cancel korle refund pabo kokhon?" y el modelo recupera pasajes en bengalí Unicode o inglés del mismo espacio vectorial, sin paso de traducción. El autor reporta MRR@10 de 0,847 en su prueba interna BD 3-Way.
- Atención al cliente en Bangladesh: enrutamiento de intenciones y recuperación de respuestas frecuentes en un asistente que recibe mezclas de bengalí, banglish e inglés, con 0,034 ms por consulta en CPU para mantener latencia baja en conversaciones multi-turno.
- Búsqueda semántica en catálogos de comercio electrónico: indexar descripciones de producto en bengalí e inglés y permitir consultas informales en banglish, aprovechando Recall@5 de 0,98 declarado en el conjunto Ayon128/Banglish-English.
- Clasificación de temas y moderación de contenido: usar los embeddings con un clasificador ligero para etiquetar noticias o publicaciones en bengalí (Accuracy 78,4 % y Macro F1 0,767 en SIB-200 ben_Beng).
- Despliegue en dispositivos periféricos y navegador: el ONNX INT8 de 7,82 MB cabe en memoria de móviles y se ejecuta con onnxruntime o WebAssembly, útil para búsqueda offline en aplicaciones locales.
- Deduplicación y agrupamiento de corpus bilingües: agrupar pares bengalí-inglés o detectar duplicados en datasets de traducción antes de entrenar otros modelos.
- Enrutamiento de consultas en pipelines híbridos: decidir si una consulta debe ir a un índice en bengalí, a uno en inglés o a un traductor, comparando la similitud del embedding con centroides por idioma.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Muestras | Privoid-Potion-8M INT8 (7,8 MB) | Privoid-Potion-8M FP16 (15,6 MB) | potion-multilingual-128M (489 MB) | multilingual-e5-small (449 MB, profesor) |
|---|---|---|---|---|---|
| Banglish → English Retrieval (Ayon128 Test) | 600 | MRR@10 0,949 (R@1 92,2 %, R@5 98,0 %) | MRR@10 0,948 (R@1 92,0 %, R@5 98,0 %) | MRR@10 0,511 (R@1 46,5 %, R@5 56,5 %) | MRR@10 0,579 (R@1 53,3 %, R@5 63,2 %) |
| Banglish Query → Bangla KB RAG (BD 3-Way) | 24 | MRR@10 0,847 (R@1 75,0 %, R@5 95,8 %) | MRR@10 0,872 (R@1 79,2 %, R@5 95,8 %) | MRR@10 0,819 (R@1 75,0 %, R@5 87,5 %) | MRR@10 0,967 (R@1 95,8 %, R@5 100,0 %) |
| Informal Bangla → English (Held-Out Test) | 800 | MRR@10 0,961 (R@1 94,5 %, R@5 98,2 %) | MRR@10 0,961 (R@1 94,6 %, R@5 98,2 %) | MRR@10 0,675 (R@1 61,4 %, R@5 74,6 %) | MRR@10 0,953 (R@1 93,2 %, R@5 98,1 %) |
| OPUS-100 Formal Bangla → EN (Test oficial) | 800 | MRR@10 0,884 (R@1 85,8 %, R@5 92,0 %) | MRR@10 0,885 (R@1 85,8 %, R@5 92,0 %) | MRR@10 0,502 (R@1 40,1 %, R@5 65,5 %) | MRR@10 0,910 (R@1 88,9 %, R@5 94,1 %) |
| SIB-200 Bengali 14-Topic Probe (Test oficial) | 204 | Acc 78,4 % (Macro F1 0,767) | Acc 78,4 % (Macro F1 0,767) | Acc 76,5 % (Macro F1 0,764) | Acc 83,8 % (Macro F1 0,799) |

Rendimiento declarado: 476.679 frases por segundo en CPU y 0,034 ms por consulta individual, con el modelo INT8. No se han publicado resultados de MTEB generales en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en cualquier formato; en la práctica puede ejecutarse íntegramente en RAM de CPU.
- GPU recomendadas: no requiere GPU. Funciona en CPU de forma nativa; cualquier GPU consumer (RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU y también en dispositivos móviles y navegador mediante ONNX/WebAssembly.
- Opciones de despliegue: sentence-transformers (SentenceTransformer y StaticModel), model2vec, onnxruntime (CPU y WebAssembly), y cualquier pipeline que cargue safetensors. No se mencionan vLLM, llama.cpp ni TGI, que no aplican a modelos de embeddings estáticos.
- Latencia y throughput: 0,034 ms por consulta y 476.679 frases por segundo en CPU según el autor; el modelo INT8 ocupa 7,81 MB en disco y el FP16 15,63 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño en disco | Dimensión | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|---|
| Privoid-Potion-Bangla-8M | 8,19 M | 7,81 MB (INT8) / 15,63 MB (FP16) | 256 | No disponible (estático) | Apache-2.0 | Bengalí, banglish e inglés |
| potion-multilingual-128M | No disponible en la información | 489 MB | No disponible | No disponible | No disponible | Multilingüe general (100 idiomas) |
| multilingual-e5-small | No disponible en la información | 449 MB | No disponible | No disponible | No disponible | Multilingüe general (profesor) |

Frente a potion-multilingual-128M y multilingual-e5-small, el modelo de Privoid es entre 28 y 62 veces más pequeño y obtiene mejores resultados en recuperación banglish-inglés (MRR@10 0,949 frente a 0,511 y 0,579), aunque queda por detrás del profesor en la prueba RAG BD 3-Way (0,847 frente a 0,967) y en clasificación SIB-200 (78,4 % frente a 83,8 %). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados; conviene reproducirlos en el dominio propio antes de adoptar el modelo.
- Al ser un modelo de embeddings estáticos, no genera texto ni razona: no sirve para tareas generativas, tool calling ni agentes.
- El alcance lingüístico se limita a bengalí, banglish e inglés; el rendimiento en otros idiomas no está documentado y previsiblemente será pobre.
- La ventana de contexto no está definida en la información disponible; el pooling de vectores por token puede degradar la representación en documentos muy largos.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí riesgo de recuperación errónea en RAG si los umbrales de similitud no se calibran.
- No se documentan sesgos específicos ni evaluaciones de robustez ante texto ruidoso o adversarial.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base (intfloat/multilingual-e5-small) y los datasets empleados pueden tener condiciones propias que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Potion-Bangla-8M
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset istiaqfuad/bangla-english-banglish-pairs: https://huggingface.co/datasets/istiaqfuad/bangla-english-banglish-pairs
- Dataset Ayon128/Banglish-English: https://huggingface.co/datasets/Ayon128/Banglish-English
- Dataset AyonRoy29/informal_bn-en_machine_translation_dataset: https://huggingface.co/datasets/AyonRoy29/informal_bn-en_machine_translation_dataset
- Dataset Helsinki-NLP/opus-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Dataset Davlan/sib200: https://huggingface.co/datasets/Davlan/sib200
- Perfil del autor: https://huggingface.co/Privoid-ai

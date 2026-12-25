# ShayanEp/fa-en-minilm-l6-t3-v2

## Resumen

`fa-en-minilm-l6-t3-v2` es un modelo de embeddings de frases bilingüe persa-inglés (`fa ↔ en`) desarrollado por ShayanEp. Está construido sobre una arquitectura BERT de 6 capas con 26.204.928 parámetros totales (aproximadamente 103 MB en fp32), lo que lo sitúa en la misma clase de eficiencia que `all-MiniLM-L6-v2`, pero orientado específicamente a similitud semántica bilingüe, recuperación de textos paralelos (bitext) y transferencia entre idiomas.

El modelo incorpora Matryoshka Representation Learning con dimensiones nativas de 384, 256 y 128, lo que permite truncar el vector de embedding a 128 dimensiones (512 bytes por vector en fp32) sin perder capacidades competitivas. Según la model card, supera a modelos de hasta 596 millones de parámetros en varias tareas de STS bilingüe, bitext corto y robustez, y reporta una mejora de 5,1 puntos en F1 de alineación de subtítulos persa-inglés frente a `mMiniLM-L12-v2` con una velocidad 2,18 veces mayor en CPU.

La relevancia inmediata radica en su eficiencia: 26,2 millones de parámetros con 20,8 ms de latencia p95 en CPU y licencia Apache 2.0, lo que facilita su despliegue en entornos con recursos limitados para búsqueda semántica, clasificación de intenciones y alineación de corpus bilingües. La metodología completa de entrenamiento y los análisis de ablación se publicarán en un paper futuro según indica el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (MiniLM, 6 capas transformer) |
| Parametros totales | 26.204.928 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; truncado Matryoshka a 384/256/128 dimensiones) |
| Idiomas soportados | persa (`fa`), ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura BERT compacta de 6 capas transformer con 26.204.928 parámetros, heredera de la familia MiniLM. Se distribuye en formato `sentence-transformers` con pesos en `safetensors` y un tamaño de repositorio de aproximadamente 0,1 GB. Incorpora Matryoshka Representation Learning, técnica que permite truncar el embedding final a 384, 256 o 128 dimensiones manteniendo el rendimiento semántico.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que la metodología completa de entrenamiento, la curación del corpus y las ablaciones lingüísticas y de tokenización del persa se publicarán en un paper próximo. Sí se documenta una batería de evaluación de 16 modelos sobre 11 tareas, con prompts y pooling nativos de cada modelo, similitud coseno con normalización L2 en fp32 y desempate determinista.

## Capacidades

- Generación de embeddings de frases para similitud semántica bilingüe (EN ↔ FA, FA ↔ FA, EN ↔ EN).
- Recuperación semántica entre idiomas (cross-lingual semantic search) con búsqueda vectorial.
- Recuperación de textos paralelos (bitext retrieval) en corpus persa-inglés.
- Clasificación de intenciones (evaluado en MASSIVE Persian 20-shot).
- Transferencia cross-lingual y alineación de oraciones entre idiomas.
- Embeddings Matryoshka truncables a 128 dimensiones para índices vectoriales más pequeños.
- Compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso: es un modelo de extracción de características, no un modelo generativo.

## Casos de uso

- Búsqueda semántica cross-lingual: un usuario consulta en inglés y recupera documentos en persa (o viceversa) mediante similitud coseno sobre un índice de embeddings de 128 o 384 dimensiones.
- Alineación de corpus paralelos: extracción de pares de oraciones persa-inglés en corpus de traducción o subtítulos. La model card reporta mejoras de 5,1 puntos de F1 en la alineación de subtítulos frente a `mMiniLM-L12-v2` con 2,18 veces más velocidad en CPU.
- Clasificación de intenciones multilingüe: embeddings de 26,2 millones de parámetros que caben en entornos con restricciones de memoria para clasificación de consultas en sistemas de atención al cliente persa-inglés.
- Deduplicación y detección de paráfrasis: comparación de oraciones entre idiomas o dentro del mismo idioma para eliminar contenido redundante en bases de conocimiento.
- Sistemas de recomendación de contenido bilingüe: indexar artículos o productos en ambos idiomas y recomendar elementos por similitud semántica con vectores de 512 bytes.
- Despliegue en producción de bajo coste: 20,8 ms de latencia p95 en CPU y 0,66 veces el pico de RAM de `mMiniLM-L12-v2`, adecuado para servicios con presupuesto de GPU nulo.
- RAG multilingüe persistente: índice de 128 dimensiones (3 veces más pequeño que 384) para reducir el coste de almacenamiento en bases vectoriales (pgvector, FAISS).

## Benchmarks y rendimiento

La model card proporciona una comparativa de 16 modelos sobre 11 tareas. Se muestran a continuación las filas disponibles en la información proporcionada (algunas columnas de los modelos de referencia están truncadas en la fuente).

| Modelo | Parametros | STS-B (EN) | FarSick (FA) | PESTS dedup (FA–EN) | FLORES R@1 (FA→EN / EN→FA) | Tatoeba R@1 (FA→EN / EN→FA) | ArguAna nDCG@10 | SCIDOCS nDCG@10 | MIRACL-fa 56K nDCG@10 | FarsTail AP | MASSIVE 20-shot FA / EN | Challenge AUROC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Qwen3-Embedding-0.6B` | 595,8M | 0,8462 | 0,6326 | 0,8076 | 0,989 / 0,970 | 0,755 / 0,700 | 0,6774 | 0,2277 | 0,7039 | 0,7100 | 0,692 / 0,783 | 0,6895 |
| `Yalda-Embedding` | 595,8M | 0,8119 | 0,6517 | 0,7953 | 0,993 / 0,982 | 0,772 / 0,741 | 0,5551 | 0,2068 | 0,7167 | 0,7203 | 0,711 / 0,768 | 0,7699 |
| `BGE-M3-dense` | 567,8M | 0,8485 | 0,7175 | 0,8395 | 1,000 / 0,999 | 0,947 / 0,947 | 0,5438 | 0,1636 | 0,7702 | 0,7313 | 0,759 / 0,786 | 0,8647 |
| `multilingual-e5-large` | 559,9M | 0,8729 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos adicionales reportados por el autor para `fa-en-minilm-l6-t3-v2`:

- Supera a `paraphrase-multilingual-MiniLM-L12-v2` (117,7M) en 9 de 12 benchmarks, con +15,9 puntos en `MIRACL-fa` (56K) y +2,5 puntos en PESTS cross-lingual STS (IC del 95 % emparejado: [+0,0003, +0,0509]).
- +3,9 puntos en MASSIVE Persian 20-shot y +7,5 puntos en la suite "Challenge Robustness" de 380 pares persa-inglés.
- AUROC de 0,9327 en Challenge Robustness, el más alto de los 16 modelos evaluados (12M a 596M).
- Con truncado a 128D: 99,4 % en FLORES FA→EN, 94,5 % en Tatoeba y 0,930 en Robustness.
- En sincronización de subtítulos persa-inglés (14 pistas retenidas, 4 vCPU en fp32): F1 de alineación de 0,883 frente a 0,832 de `mMiniLM-L12-v2`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 103 MB en fp32 según la model card; la cuantización a fp16 o int8 reduciría esa huella, pero no se documentan formatos cuantizados.
- GPU recomendadas: no se especifican en la información disponible. Por su tamaño (26,2M parámetros), cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU.
- Cabe en GPU consumer: sí, con amplio margen. La model card reporta 20,8 ms de latencia p95 en CPU y 1,78 veces más throughput que `mMiniLM-L12-v2` en batch 32 en CPU.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), endpoints de Hugging Face. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de embeddings).
- Latencia y throughput: 20,8 ms p95 en CPU, 1,78 veces el throughput de `mMiniLM-L12-v2` en batch 32 y 0,57 veces su latencia p95 en batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento relativo |
|---|---|---|---|---|---|
| `fa-en-minilm-l6-t3-v2` | 26,2M | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Referencia de eficiencia; 384/256/128 dimensiones Matryoshka |
| `paraphrase-multilingual-MiniLM-L12-v2` | 117,7M | no disponible | Apache 2.0 | Hugging Face | 4,5 veces más grande; superado en 9 de 12 benchmarks |
| `Qwen3-Embedding-0.6B` | 595,8M | no disponible | no disponible | Hugging Face | Mejor en ArguAna (0,6774) y SCIDOCS (0,2277); inferior en robustez |
| `Yalda-Embedding` | 595,8M | no disponible | no disponible | Hugging Face | Mejor en FarSick (0,6517) y centers; inferior en robustez |
| `BGE-M3-dense` | 567,8M | no disponible | no disponible | Hugging Face | Mejor en FLORES (1,000) y MIRACL-fa (0,7702); superior en robustez (0,8647) |

## Limitaciones y advertencias

- Cobertura lingüística limitada a persa e inglés; no está entrenado para otras lenguas.
- No se han documentado sesgos específicos ni análisis de sesgo demográfico o cultural.
- Riesgo de alucinación bajo: el modelo solo genera vectores, no texto, pero su calidad en dominios fuera de la distribución de entrenamiento no está documentada.
- La metodología de entrenamiento y la composición del corpus no son públicas en la model card (pendientes de paper); el autor advierte de que se publicarán en el futuro.
- La longitud máxima de secuencia y el límite de contexto no se indican en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft.
- El modelo tiene 0 descargas y 0 likes en el momento del registro, por lo que no existe validación comunitaria independiente.
- Los resultados de benchmarks provienen del propio autor; no se ha publicado validación de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/ShayanEp/fa-en-minilm-l6-t3-v2
- Paper de metodología: anunciado por el autor, no disponible todavía.
- Resto de enlaces relevantes: no disponibles en la información proporcionada.

# risorc/risorc-Bilge-embedding-1B-GGUF

## Resumen

risorc-Bilge-embedding-1B-GGUF es una cuantización no oficial del modelo de embeddings de texto BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM. El modelo convierte textos en vectores densos de 2048 dimensiones para tareas de similitud semántica, recuperación de información (RAG), clasificación y clustering. No es un modelo generativo: no produce texto, solo representaciones vectoriales.

La arquitectura es un transformer tipo Llama de 16 capas y 1.268.058.144 parámetros, ejecutado con atención bidireccional (cada token ve el texto completo), mean pooling sobre todos los tokens y normalización L2 posterior. Soporta entradas de hasta 8192 tokens y está orientado a los idiomas turco e inglés.

La relevancia de esta ficha radica en que el repositorio ofrece los pesos en formato GGUF para llama.cpp, desde F16 hasta 2 bits, con el tokenizer exacto del modelo original. Sin embargo, el tokenizer `bilge` requiere un build parcheado de llama.cpp (PR pendiente de merge), por lo que en instalaciones estándar de llama.cpp, Ollama o LM Studio solo funciona la variante `-stock`, que introduce diferencias de tokenización en textos con apóstrofos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama de 16 capas con atención bidireccional, mean pooling y normalización L2 |
| Parametros totales | 1.268.058.144 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens de entrada máxima |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, Q3_K_M, IQ3_M, Q2_K, IQ2_M |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (licencia "other", enlazada en LICENSE) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 16 capas con disposición tipo Llama, pero ejecutado en modo bidireccional: la atención no está enmascarada de forma causal, de modo que cada token atiende a todo el texto de entrada. Sobre la salida se aplica mean pooling sobre todos los tokens, incluido el token inicial `<|begin_of_text|>`, y después una normalización L2. El resultado es un vector de 2048 dimensiones que se compara mediante similitud coseno. La entrada máxima es de 8192 tokens.

Esta ficha corresponde exclusivamente a una conversión de formato y cuantización: no se realizó entrenamiento ni fine-tuning adicional. El repositorio incluye el tokenizer exacto del modelo original (regla `bilge`), con una verificación sobre 2694 líneas y 197 329 tokens en la que 0 líneas se tokenizan de forma distinta al tokenizer de Hugging Face. Los detalles sobre el dataset de entrenamiento original, el número de tokens y si hubo RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de embeddings de texto de 2048 dimensiones con similitud coseno.
- Búsqueda semántica y recuperación de información (RAG) sobre corpus en turco e inglés.
- Similitud entre frases (sentence-similarity) y detección de duplicados o paráfrasis.
- Clasificación de texto mediante embeddings como features de entrada.
- Clustering y agrupamiento semántico de documentos.
- Soporte de entradas largas de hasta 8192 tokens.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de extracción de features.
- Capacidades multilingües limitadas a turco e inglés.

## Casos de uso

- Búsqueda semántica en corpus turcos: indexar documentos con embeddings de 2048 dimensiones y recuperar por similitud coseno, aprovechando el soporte nativo del idioma turco y su tokenizer específico.
- RAG sobre documentación técnica en turco e inglés: generar embeddings de fragmentos de hasta 8192 tokens para alimentar un sistema de recuperación aumentada en un pipeline de preguntas y respuestas.
- Deduplicación de contenidos: comparar vectores normalizados para detectar artículos o registros casi idénticos en bases de datos bilingües.
- Clasificación de tickets o correos: usar los embeddings como entrada de un clasificador ligero (regresión logística, SVM) para enrutar consultas por temática.
- Clustering de grandes volúmenes de texto: agrupar noticias, reseñas o documentos por similitud semántica sin necesidad de etiquetas.
- Despliegue en CPU o hardware modesto: con la cuantización Q4_0 (0,80 GB) o Q6_K (1,05 GB), el modelo cabe en equipos sin GPU dedicada, adecuado para servicios de embeddings de bajo coste.
- Indexación local en aplicaciones de escritorio: al ejecutarse con llama.cpp y ocupar menos de 2 GB en cuantizaciones intermedias, permite búsqueda semántica offline sin depender de APIs externas.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la evaluación de la cuantización frente al modelo original, no a benchmarks estándar tipo MMLU o HumanEval (no aplicables a un modelo de embeddings).

| Variante | Tamano (GB) | cos mean | cos p1 | cos min | top-1 | top-10 | Retrieval | STS | PairClf | Clf | Clust | Media (11 tareas) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Referencia float32 (transformers) | 2,54 | 1 | 1 | 1 | 100 | 100 | 79,47 | 74,54 | 81,93 | 75,42 | 54,57 | 75,06 |
| Original BF16 (transformers) | 2,54 | 0,99997 | 0,99995 | 0,9997 | 99,0 | 99,0 | 79,49 | 74,52 | 81,91 | 75,43 | 55,73 | 75,17 (+0,11) |
| F16 GGUF con tokenizer original | no disponible | 1,00000 | no disponible | 1,0000 | 99,7 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 75,17 |

Rendimiento medido (1.000 pasajes de Wikipedia turca, media de 170 tokens, llama-server con 16 slots y lotes de 16 textos): las columnas de velocidad por GPU y CPU aparecen como no medidas ("—") en la tabla del repositorio, salvo la indicación de que la GPU estaba compartida y las cifras serían una cota inferior. No se han publicado resultados de benchmarks estándar adicionales en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: F16 3,2 GB; Q8_0 2,1 GB; Q6_K 1,7 GB; Q4_0 1,5 GB (estimación = tamaño del fichero + unos 0,7 GB de buffers de cómputo con 16 slots de 1024 tokens).
- GPU recomendadas: RTX 5090 (mediciones realizadas, cifras no publicadas), cualquier GPU con al menos 3-4 GB de VRAM para F16 y 2 GB para cuantizaciones bajas.
- Cabe en GPU de consumo: sí, desde GTX 1650 o similar en cuantizaciones Q4_0/Q6_K; también en Mac mini M4 (mediciones realizadas, cifras no publicadas).
- CPU: probado en EPYC 7C13 con 32 hilos (200 pasajes); funciona en CPU sin GPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-embedding`), con build parcheado para el tokenizer `bilge` o la variante `-stock` para builds estándar. Compatible con endpoints tipo OpenAI (`/v1/embeddings`). Ollama y LM Studio solo con la variante `-stock`.
- Latencia y throughput: no disponibles en cifras concretas; el repositorio indica que las mediciones de GPU son una cota inferior por compartir el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Idiomas | Licencia | Formato |
|---|---:|---:|---:|---|---|---|
| risorc-Bilge-embedding-1B-GGUF | 1,27 B | 8192 | 2048 | tr, en | bilge-community-1.0 | GGUF |
| BILGEM-AI/Bilge-embedding-1B (original) | 1,27 B | 8192 | 2048 | tr, en | bilge-community-1.0 | safetensors |
| Alternativas multilingües de embeddings de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de embeddings en la información proporcionada.

## Limitaciones y advertencias

- Cuantización no oficial: no está creada, probada ni respaldada por TÜBİTAK ni TÜBİTAK BİLGEM; los pesos fueron convertidos y cuantizados sin entrenamiento adicional.
- El tokenizer `bilge` no está soportado por llama.cpp estándar hasta que se mergee el PR ggml-org/llama.cpp#34397; requiere un build parcheado. La variante `-stock` funciona en builds estándar pero tokeniza distinto los textos con apóstrofos (18,337 % de las líneas de prueba), lo que altera ligeramente los vectores.
- No mezclar vectores de distintos ficheros de cuantización en un mismo índice: las consultas y los documentos deben embeddearse con el mismo fichero.
- Por debajo de 4 bits los vectores se desvían de forma medible del original.
- Es un modelo exclusivamente de embeddings: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en otros idiomas no está documentado.
- Posible sesgo derivado de los datos de entrenamiento originales, no documentado en la información disponible.
- Licencia bilge-community-1.0 de tipo "other": es necesario revisar el texto de LICENSE antes de un uso comercial.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de recuperaciones irrelevantes si se usa con textos fuera de dominio o en idiomas no soportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-embedding-1B-GGUF
- Variante compatible con llama.cpp estándar: https://huggingface.co/risorc/risorc-Bilge-embedding-1B-GGUF-stock
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
- Pull request del tokenizer en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34397
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp

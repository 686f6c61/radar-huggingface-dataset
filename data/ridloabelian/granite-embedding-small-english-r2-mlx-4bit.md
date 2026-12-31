# ridloabelian/granite-embedding-small-english-r2-mlx-4bit

## Resumen

Granite-embedding-small-english-r2-mlx-4bit es un port cuantizado a 4 bits en formato MLX del modelo de embeddings ibm-granite/granite-embedding-small-english-r2, publicado por el usuario ridloabelian. Se trata de un encoder ModernBERT de 47,66 millones de parametros con ventana de contexto de 8.192 tokens que genera embeddings de 384 dimensiones (CLS). El modelo base lo desarrolla IBM dentro de la familia Granite y esta pensado para recuperacion de informacion (retrieval) y extraccion de caracteristicas en ingles.

El objetivo de esta variante es ejecutar el encoder en Apple Silicon con MLX, reduciendo el peso en disco a 28,44 MB (un 3,20x menos que el fichero BF16 upstream de 90,92 MB) con una cuantizacion de grupo 32 (`group_size=32`) que conserva una similitud coseno media de 0,994384 frente a la referencia FP32. El repositorio incluye una implementacion autocontenida (`granite_modernbert_mlx.py`) que soporta atencion local con ventana deslizante de 128 tokens, RoPE dual con frecuencias globales y locales, bloques GeGLU y mascaras de atencion seguras en FP16.

Es relevante para desarrolladores que necesitan busqueda semantica y recuperacion densa en portatiles Mac sin GPU dedicada, manteniendo una latencia 2,29x mejor que PyTorch FP32 en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con GeGLU) |
| Parametros totales | 47,66 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | 4-bit MLX (`group_size=32`, `group_size=64`); el repo ofrece tambien variantes 8-bit y FP16 en las mediciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Dimension de embedding | 384 (CLS, normalizado L2) |
| Libreria | MLX |
| Plataforma objetivo | Apple Silicon |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 47,66 millones de parametros con capas de feed-forward GeGLU y atencion alterna que combina atencion local con ventana deslizante de 128 tokens (`local_attention=128`) y capas globales con RoPE. Emplea frecuencias RoPE duales: 80.000 para capas globales y 10.000 para locales. El contexto maximo alcanza 8.192 tokens.

La model card no detalles el corpus de entrenamiento, el numero de tokens, ni si hubo tecnicas de alineacion (RLHF/DPO) o preentrenamiento contrastivo especifico; esos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable de esta variante es la implementacion MLX autocontenida con cuantizacion 4-bit de grupo 32 y mascaras de atencion seguras en FP16, verificada mediante recarga limpia desde disco contra la referencia PyTorch FP32.

## Capacidades

- Extraccion de caracteristicas y generacion de embeddings de frases y documentos en ingles.
- Recuperacion densa (dense retrieval) y busqueda semantica sobre documentos de hasta 8.192 tokens.
- Embeddings CLS de 384 dimensiones ya normalizados en L2, listos para similitud coseno o producto interno.
- Soporte nativo en Apple Silicon mediante MLX, con implementacion GPU-bound de bajo overheaad.
- Ejecucion en CPU/GPU sin dependencias de CUDA ni de PyTorch en inferencia (aunque el benchmark usa PyTorch como referencia).
- Capacidad multilingue: no, solo ingles.
- No dispone de tool calling, generacion autoregresiva ni modo de razonamiento; es un encoder, no un modelo generativo.

## Casos de uso

- Busqueda semantica local en Mac: indexar una base documental en ingles y calcular embeddings 4-bit para consultas con la ventana de contexto de 8.192 tokens, operando sin conexion en un equipo con Apple Silicon.
- Recuperacion aumentada (RAG) en portatiles: usar los embeddings de 384 dimensiones como retriever de un pipeline RAG con un modelo generador local, reduciendo memoria y latencia respecto a variantes FP16.
- Clustering de documentos: agrupar grandes colecciones de textos tecnicos o codigo por similitud coseno aprovechando la normalizacion L2 de los embeddings.
- Deduplicacion semantica en pipelines de datos: detectar articulos o registros casi identicos mediante pares de embeddings de bajo coste (28,44 MB).
- Motores de busqueda sobre bases de codigo: indexar documentacion tecnica y fragmentos de codigo en ingles para su recuperacion por lenguaje natural.
- Sistemas de recomendacion de contenido: calcular embeddings de articulos y perfiles de usuario para puntuar afinidad en tiempo real en dispositivos de 24 GB o menos.
- Filtrado previo (re-ranking) en pipelines de analitica: usar el modelo como primera etapa de retrieval antes de un cross-encoder, gracias a la velocidad 2,29x respecto a la referencia FP32.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M4 Pro 24 GB con un lote de 12 frases tecnicas, de codigo y documentos largos (secuencias que superan la ventana local de 128 tokens), usando MLX 0.33.0 frente a la referencia PyTorch 2.16.0 FP32 en CPU:

| Variante | Tamano de pesos | Latencia (12 textos) | Speedup vs PT CPU | Coseno medio vs PT FP32 | Coseno minimo vs PT FP32 |
|---|---|---|---|---|---|
| PyTorch FP32 (CPU) | 90,92 MB (fichero BF16) | 63,61 ms | 1,00x | 1,000000 | 1,000000 |
| MLX FP16 | 90,92 MB | 26,53 ms | 2,40x | 1,000000 | 0,999999 |
| MLX 8-bit (`gs=64`) | 48,32 MB | 27,43 ms | 2,32x | 0,999971 | 0,999967 |
| MLX 4-bit (`gs=64`) | 25,60 MB | 27,57 ms | 2,31x | 0,993345 | 0,991723 |
| MLX 4-bit (`gs=32`, incluida) | 28,44 MB | 27,74 ms | 2,29x | 0,994384 | 0,992778 |

Resumen aportado: la variante 4-bit `gs=32` es 3,20x mas pequena que el safetensors BF16 upstream (6,40x mas pequena que FP32) y 2,29x mas rapida que PyTorch FP32 CPU, con coseno medio de 0,994384. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/A memoria unificada estimada: aproximadamente 28,44 MB de pesos 4-bit mas el overhead de activaciones para secuencias de hasta 8.192 tokens; el repositorio ocupa 0,0 GB y la ejecucion completa es viable en un Mac con 8 GB de memoria unificada.
- GPU recomendadas: Apple M4 Pro 24 GB (donde se midio), Apple Silicon en general (M1/M2/M3/M4). No esta pensado para CUDA; en GPU NVIDIA exigiria reconversion a otro runtime.
- Compatibilidad con GPU consumer: si, en cualquier Mac con Apple Silicon; no es ejecutable directamente en RTX 4090/3090 sin adaptar el formato MLX.
- Opciones de despliegue: libreria MLX (`mlx`, `mlx` con `transformers`, `huggingface_hub`); no hay soporte oficial publicado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 27,74 ms para un lote de 12 textos en M4 Pro 24 GB (variante 4-bit `gs=32`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ibm-granite/granite-embedding-small-english-r2 (base) | 47,66 M | 8.192 | 384 | Apache-2.0 | Hugging Face (safetensors FP16/BF16) |
| ridloabelian/granite-embedding-small-english-r2-mlx-4bit | 47,66 M | 8.192 | 384 | Apache-2.0 | Hugging Face (MLX 4-bit) |
| Alternativas de embeddings en ingles del mismo rango | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el modelo base es la unica disponible en la informacion proporcionada: mismo tamano y contexto, licencia Apache-2.0 heredada, pero el port MLX reduce el peso a 28,44 MB frente a 90,92 MB del fichero BF16 upstream. No se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias

- Solo soporta ingles; no es apto para consultas o documentos en castellano u otros idiomas sin expectativa de degradacion.
- Es un encoder de extraccion de caracteristicas: no genera texto, no responde preguntas de forma generativa ni soporta tool calling.
- Los embeddings 4-bit tienen una perdida de fidelidad frente a FP32 (coseno minimo medido 0,992778); en busquedas de altisima precision conviene validar la variante 8-bit o FP16.
- Los benchmarks presentados se miden en un unico hardware (M4 Pro 24 GB) con un lote de 12 frases; no hay garantia de que el rendimiento se mantenga en otros equipos o cargas.
- Dependencia de MLX limita el despliegue a entornos Apple Silicon; en produccion con servidores CUDA no es una opcion directa.
- Licencia Apache-2.0 sin restriccion de uso comercial, heredada del modelo base; no se detectan clausulas adicionales en la informacion disponible.
- No hay datos sobre sesgos, tokens de entrenamiento ni evaluaciones de robustez o alucinacion (al ser un encoder, el riesgo de alucinacion es menor, pero la calidad del retrieval depende de los datos de entrenamiento del base, no disponibles aqui).

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/granite-embedding-small-english-r2-mlx-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-small-english-r2
- Fichero de implementacion incluido en el repo: `granite_modernbert_mlx.py` (disponible en el repositorio de Hugging Face)

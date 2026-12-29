# ridloabelian/Mistral-Multimodal-Embed-1B-mlx-4bit

## Resumen

Mistral-Multimodal-Embed-1B-mlx-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo de embeddings multimodales Mistral-Multimodal-Embed-1B (también conocido como Clipstral), desarrollado originalmente por Mistral AI y portado por el usuario ridloabelian. Se trata de un codificador dual (dual-encoder) que genera representaciones vectoriales de 1024 dimensiones, normalizadas L2, tanto para texto como para imágenes, y está pensado para ejecutarse localmente en Macs con Apple Silicon.

El modelo base cuenta con 1.24B parámetros y licencia Apache-2.0. Esta versión MLX 4-bit reduce el peso combinado de ambos torres a un único archivo `model.safetensors` de 640,10 MB, lo que permite ejecutarlo en equipos con 8 GB o más de memoria unificada. Es relevante porque demuestra que es posible llevar un modelo de embeddings multimodales de calidad a hardware de consumo Apple sin depender de la nube.

La ficha se centra en la versión cuantizada; los datos de arquitectura y entrenamiento del modelo base no están detallados en la información disponible y se indican como no disponibles cuando corresponde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador dual (text tower + vision tower), familia Mistral, con código personalizado (`clipstral_mlx.py`) |
| Parámetros totales | 1.24B (según model card del modelo base); recuento del repo sin verificar |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (MLX); se menciona paridad con FP16 en la model card |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), archivo único de 640,10 MB |
| Dimensión del embedding | 1024 (normalizado L2) |
| Librería | mlx |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es un codificador dual multimodal: dispone de un text tower y un vision tower que producen embeddings en un espacio compartido de 1024 dimensiones. La model card del port menciona la etiqueta `mistral_contrastive`, lo que sugiere un entrenamiento con objetivos contrastivos típicos de modelos de embeddings, aunque no se detallan el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación destacable de esta versión es el port a MLX con cuantización 4-bit, que incluye código Python propio (`clipstral_mlx.py`) para cargar ambos torres desde un único safetensors. La model card reporta paridad empírica frente a PyTorch FP32: coseno medio de 1.000000 en FP16 para ambos torres, y 0.989081 (texto) y 0.982435 (visión) en 4-bit, con mínimos de 0.985488 y 0.981695 respectivamente. No se dispone de detalles sobre innovaciones de entrenamiento del modelo base.

## Capacidades

- Generación de embeddings de texto con dimensión 1024 y normalización L2.
- Generación de embeddings de imagen (vision tower) en el mismo espacio vectorial, lo que permite búsqueda multimodal texto-imagen.
- Búsqueda semántica y recuperación de información (retrieval) mediante similitud coseno.
- Procesamiento por lotes (la model card reporta pruebas con batch=5 en texto y 2x224 px en visión).
- Ejecución local en Apple Silicon mediante MLX, sin GPU dedicada.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni modo thinking: es un modelo de extracción de características, no un LLM generativo.
- Idiomas soportados: no disponibles.

## Casos de uso

- Búsqueda semántica local en Mac: indexar documentos o notas y recuperar los más relevantes por similitud coseno usando el text tower, aprovechando que el modelo cabe en 640 MB y corre en cualquier Mac con 8 GB o más.
- Búsqueda multimodal texto-imagen: indexar una fototeca local con el vision tower y consultar con descripciones en lenguaje natural, útil para aplicaciones de gestión de imágenes en el escritorio.
- Clasificación y clustering de contenidos: agrupar artículos, correos o imágenes por temática calculando embeddings y aplicando k-means o clasificadores simples sobre los vectores de 1024 dimensiones.
- Sistemas de recomendación basados en contenido: representar ítems (texto e imagen) y calcular similitudes para sugerir elementos relacionados sin infraestructura en la nube.
- Detección de duplicados y near-duplicates: comparar embeddings de documentos o imágenes para identificar contenido repetido o casi idéntico en pipelines de curación de datos.
- Prototipado de RAG en local: usar el modelo como codificador de recuperación en un pipeline RAG ejecutado íntegramente en un portátil Apple, con latencias de decenas de milisegundos según la model card.
- Filtrado de moderación o deduplicación en edge AI: desplegar en dispositivos Apple para preprocesar y filtrar contenido antes de enviarlo a servicios remotos.

## Benchmarks y rendimiento

La model card proporciona métricas de paridad y latencia, no benchmarks académicos (MMLU, HumanEval, etc.):

| Torre y precisión | Coseno medio vs PyTorch FP32 | Coseno mínimo | Latencia Apple M4 Pro | Tamaño combinado |
|---|---|---|---|---|
| Text tower (MLX FP16) | 1.000000 | 0.999999 | no disponible | ~2.480 MB |
| Vision tower (MLX FP16) | 1.000000 | 1.000000 | no disponible | ~2.480 MB |
| Text tower (MLX 4-bit, batch=5) | 0.989081 | 0.985488 | 29,94 ms (3,64x vs PyTorch CPU) | 640,10 MB |
| Vision tower (MLX 4-bit, 2x224 px) | 0.982435 | 0.981695 | 88,17 ms (3,15x vs PyTorch CPU) | 640,10 MB |

No se han publicado resultados de benchmarks estándar (MTEB, ImageNet, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el archivo de pesos ocupa 640,10 MB en 4-bit; la model card indica que funciona en cualquier Mac Apple Silicon con 8 GB o más.
- GPU recomendadas: Apple Silicon (la model card reporta mediciones en Apple M4 Pro con mlx 0.33.0). No está pensado para GPUs NVIDIA/AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama base con 8 GB de memoria unificada.
- Opciones de despliegue: MLX (librería `mlx` y código `clipstral_mlx.py` incluido en el repo). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta versión.
- Latencia y throughput: 29,94 ms para texto (batch=5) y 88,17 ms para visión (2x224 px) en Apple M4 Pro según la model card; no hay datos de throughput sostenido.
- La versión FP16 requiere aproximadamente 2.480 MB combinados, según la tabla de la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-mlx-4bit (esta versión) | 1.24B (base) | no disponible | Texto + imagen | Apache-2.0 | Hugging Face, formato MLX 4-bit |
| mistralai/Mistral-Multimodal-Embed-1B (base) | 1.24B | no disponible | Texto + imagen | Apache-2.0 | Hugging Face, PyTorch |
| Otros modelos de embeddings multimodales (p. ej. CLIP, SigLIP) | no disponible en la información proporcionada | no disponible | Texto + imagen | variable | Hugging Face |

La información disponible no permite una comparativa cuantitativa con alternativas concretas; los datos de rendimiento de otros modelos no están incluidos en la búsqueda.

## Limitaciones y advertencias

- Es un modelo de extracción de características, no un modelo generativo: no produce texto ni responde preguntas directamente.
- La cuantización 4-bit introduce una pérdida de paridad frente a FP32 (coseno medio ~0.989 en texto y ~0.982 en visión), aceptable para recuperación pero a considerar en aplicaciones sensibles a la precisión.
- Solo está portado a MLX para Apple Silicon; no hay pesos GGUF ni soporte documentado para GPUs NVIDIA u otras plataformas en esta versión.
- El recuento de parámetros del repo no está verificado y no debe inferirse el tamaño de pesos o VRAM a partir de él.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación (no aplica al no ser generativo, pero sí posibles sesgos en los embeddings).
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base original.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.
- Requiere código personalizado (`clipstral_mlx.py`) y `trust_remote_code` implícito al cargar desde el directorio local; auditar el código antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/Mistral-Multimodal-Embed-1B-mlx-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Librería MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs o demos adicionales en la información proporcionada.

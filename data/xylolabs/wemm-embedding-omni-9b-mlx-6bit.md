# Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit

## Resumen

WeMM-Embedding-Omni-9B-MLX-6bit es una cuantización en 6 bits para MLX del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-9B, publicada por Xylolabs. El modelo original es un encoder de 9.000 millones de parámetros basado en la arquitectura Qwen3.5 (etiqueta `qwen3_5` en el repositorio) orientado a la extracción de características (`feature-extraction`) y al cálculo de embeddings de texto. Esta variante de Xylolabs conserva únicamente las torres de texto y elimina las torres de visión y audio del modelo original.

La relevancia de esta build radica en su soporte de MRL (Matryoshka Representation Learning), que permite truncar los embeddings a dimensiones de 64, 256 o 4096 sin reentrenar, y en su cuantización affine de 6 bits con `group_size=64`, que reduce el repositorio a 6,5 GB. Según las mediciones del autor con MLX CUDA sobre una NVIDIA H200, la similitud coseno frente a BF16 se mantiene por encima de 0,998 en las tres dimensiones MRL evaluadas.

Al ser una cuantización derivada, su utilidad principal es desplegar búsqueda semántica y recuperación de información en entornos Apple Silicon (MLX) o CUDA con menor huella de memoria que el modelo BF16 original, a cambio de renunciar a las capacidades multimodales de imagen y audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (según etiqueta `qwen3_5`); solo torre de texto |
| Parametros totales | 9B (según el nombre del modelo base; recuento no verificado en esta build) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits affine, `group_size=64` (formato MLX); existe build hermana en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`); tamaño del repo 6,5 GB |

## Arquitectura y entrenamiento

El modelo base tencent/WeMM-Embedding-Omni-9B es un encoder multimodal de 9B parámetros construido sobre Qwen3.5, diseñado para producir embeddings unificados de texto, imagen y audio. Esta build de Xylolabs es una cuantización post-entrenamiento a 6 bits con cuantización affine (`group_size=64`) mediante el pipeline `tensix-bfp-gptq` del propio autor, y omite las torres de visión y audio, por lo que solo procesa texto.

El modelo emplea MRL (Matryoshka Representation Learning), una técnica de entrenamiento que permite truncar el vector de embedding a dimensiones menores (64, 256, 4096) manteniendo la calidad de recuperación. La codificación se realiza con `wemm_mlx.encode`, que aplica pooling sobre el token final `` (ID 248077), recorta a la dimensión solicitada, convierte a BF16 y normaliza L2 en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de embeddings de texto para recuperación semántica y búsqueda vectorial.
- Soporte de MRL: truncado configurable del embedding entre 64 y 4096 dimensiones.
- Normalización L2 integrada en BF16 para similitud coseno directa.
- Inferencia en MLX (Apple Silicon) y, según el autor, también con MLX CUDA sobre NVIDIA.
- No incluye capacidades de visión ni audio en esta build (torres omitidas).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.

## Casos de uso

- Búsqueda semántica en corpus documentales: indexar pasajes con embeddings de 256 o 4096 dimensiones y recuperar los más relevantes por similitud coseno, aprovechando el truncado MRL para equilibrar calidad y coste de almacenamiento.
- Recuperación aumentada (RAG) en local: integrar el modelo como encoder de consultas y documentos en pipelines RAG sobre Apple Silicon, reduciendo el consumo de memoria frente al modelo BF16.
- Clasificación y deduplicación de textos: calcular embeddings y agrupar documentos similares mediante clustering o umbrales de coseno.
- Filtrado de contenido en bases de conocimiento: comparar consultas de usuario contra un catálogo de artículos (como el ejemplo SciFact de la model card) para enrutar peticiones.
- Sistemas de recomendación basados en contenido: representar ítems textuales (descripciones, reseñas) como vectores y calcular similitud para sugerencias.
- Búsqueda de preguntas frecuentes: mapear preguntas de usuarios a respuestas predefinidas mediante vecinos más cercanos, con latencia baja al usar dimensiones MRL reducidas.
- Evaluación de recuperación de literatura científica: el autor reporta nDCG@10 de 0,8025 y Recall@10 de 0,9277 en SciFact, adecuado para prototipos de búsqueda académica.

## Benchmarks y rendimiento

Mediciones del autor con MLX CUDA en NVIDIA H200 frente a BF16, sobre 2.170 textos (similitud coseno en dimensiones MRL de 4096, 256 y 64) y SciFact (300 consultas):

| Build | Tamaño (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 6-bit | 6.469.143.691 | 0,99831 | 0,99886 | 0,99930 | 0,8025 | 0,9277 |

No se han publicado resultados de benchmarks del modelo base frente a modelos competidores en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 6,5 GB; la inferencia requiere aproximadamente esa cifra más el overhead de activaciones y el contexto, no cuantificado en la información disponible.
- GPU recomendadas: el autor validó con MLX CUDA sobre NVIDIA H200; para Apple Silicon se usa MLX de forma nativa (no se especifican modelos concretos).
- GPU de consumo: el tamaño de 6,5 GB permite, en principio, ejecución en GPUs con 8-12 GB de VRAM, aunque no se confirma en la información disponible.
- Opciones de despliegue: librería `mlx` con el módulo `wemm_mlx` incluido en el repositorio, más `mlx-lm` y `tokenizers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B-MLX-6bit (esta build) | 9B (no verificado) | No disponible | Solo texto | Apache-2.0 | Hugging Face, MLX |
| WeMM-Embedding-Omni-9B-MLX-8bit | 9B (no verificado) | No disponible | Solo texto | Apache-2.0 | Hugging Face, MLX |
| tencent/WeMM-Embedding-Omni-9B (base) | 9B | No disponible | Texto, imagen y audio | Apache-2.0 | Hugging Face |
| Xylolabs/WeMM-Embedding-Omni-9B-GGUF | 9B (no verificado) | No disponible | Texto e imagen | Apache-2.0 | Hugging Face, GGUF |

No se dispone de datos comparativos de rendimiento frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Esta build omite las torres de visión y audio: no puede procesar imágenes ni audio; para imágenes hay que usar la build GGUF del mismo autor.
- El recuento de parámetros de 9B procede del nombre del modelo base y no está verificado en esta build.
- No se especifica la longitud de contexto soportada ni los idiomas cubiertos.
- Riesgo de alucinación no aplica como modelo generativo, pero la calidad de recuperación depende del dominio; los benchmarks solo cubren SciFact y similitud coseno frente a BF16.
- La cuantización a 6 bits introduce una pérdida mínima medida (coseno ≥ 0,998), pero no se han publicado evaluaciones en otros dominios.
- Licencia Apache-2.0 permite uso comercial, con las obligaciones habituales de atribución y aviso.
- Dependencia de la librería `mlx` y del módulo `wemm_mlx` incluido en el repositorio; no hay soporte documentado para otros runtimes.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Build hermana 8 bits: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit
- Build GGUF (con imagen): https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit/blob/main/BENCHMARKS.md

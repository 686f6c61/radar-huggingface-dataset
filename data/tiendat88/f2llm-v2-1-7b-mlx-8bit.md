# Tiendat88/F2LLM-v2-1.7B-mlx-8bit

## Resumen
F2LLM-v2-1.7B-mlx-8bit es una cuantización de 8 bits en formato MLX del modelo de embeddings codefuse-ai/F2LLM-v2-1.7B, publicada por el usuario Tiendat88. Su propósito es la búsqueda semántica y la similitud de frases en equipos con chip Apple (Apple Silicon), ejecutándose mediante la librería mlx-embeddings. No es una conversión oficial de los autores originales, sino comunitaria.

El modelo base emplea una arquitectura tipo Qwen3 orientada a la generación de representaciones vectoriales (embeddings) y se distribuye bajo licencia Apache 2.0. La cuantización a 8 bits reduce el tamaño del repositorio a 1,8 GB frente a los 3,44 GB de la versión original, manteniendo una correlación de coseno de 0,9939 con dicha versión según los datos aportados por el autor de la conversión.

Su relevancia actual radica en que permite ejecutar un modelo de embeddings de 1,7B parámetros en hardware de consumo Apple sin depender de GPUs dedicadas, con una degradación mínima en las métricas de recuperación medidas en vietnamita.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer), orientada a embeddings |
| Parametros totales | 1,7B (según el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card trunca las entradas a 512 tokens en los ejemplos y evaluaciones) |
| Tipos de cuantizacion | 8-bit (MLX); el autor menciona también una variante de 6-bit no publicada |
| Idiomas soportados | 87 idiomas declarados en metadatos, incluidos en, zh, ru, es, fr, de, ar, nl, vi, hi, ko, ja, it, id, pt, pl, tr, da, th, sv, fa, uk, cs, no, el, ca, ro, fi, bg, tl, gl, my, hy, km, ne, hu, eu, he, lo, sw, az, lv, si, sk, tg, et, lt, ms, hr, is, sl, sr, ur, bn, af, ta, ka, te, ml, mn, nn, kk, cy, mr, sq, nb, mk, jv, kn, eo, la, gu, uz, am, oc, be, mg, vo, pa, lb, ht, br, ga, xh, tt, bs, yo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
La arquitectura subyacente corresponde a Qwen3, un transformer, adaptado por los autores originales para la tarea de generación de embeddings (pipeline sentence-similarity). Esta conversión concreta aplica cuantización de 8 bits en formato MLX para su ejecución en Apple Silicon a través de mlx-embeddings. El modelo utiliza last-token pooling, es decir, el vector de embeddiung se extrae de la última posición del estado oculto, y las representaciones se normalizan con norma L2.

No se dispone de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO, ya que la model card remite a la documentación del modelo original (codefuse-ai/F2LLM-v2-1.7B) para esa información y esta no está incluida en la información disponible.

## Capacidades
- Generación de embeddings de texto para similitud semántica y búsqueda de pasajes.
- Recuperación de información mediante consultas en formato instructivo (prefijo "Instruct: ...\nQuery:").
- Soporte multilingüe declarado en 87 idiomas, aunque las evaluaciones publicadas se limitan al vietnamita.
- Normalización de embeddings para calcular similitud mediante producto escalar o coseno.
- Ejecución en Apple Silicon mediante MLX y mlx-embeddings.
- No se documentan capacidades de generación de texto, tool calling, razonamiento multi-paso ni visión; el modelo está especializado en embeddings.

## Casos de uso
- Búsqueda semántica local en Mac: ejecución de un recuperador denso sin GPU dedicada, útil para aplicaciones de escritorio o prototipos que necesiten búsqueda por significado sobre una base documental en Apple Silicon.
- Sistemas de preguntas y respuestas sobre documentación legal o empresarial: la model card prueba el modelo en un corpus legal vietnamita (Zalo Legal) con 400 consultas sobre 2.000 artículos, lo que lo hace adecuado para recuperación de pasajes normativos.
- RAG (retrieval-augmented generation): generación de embeddings de chunks documentales para alimentar un generador en un pipeline de RAG, aprovechando el prefijo instructivo para consultas.
- Deduplicación y agrupación de textos: cálculo de similitud coseno por pares para detectar documentos duplicados o casi duplicados en corpus multilingües.
- Clasificación por similitud con prototipos: uso de los embeddings como características para clasificadores k-NN o zero-shot en tareas de etiquetado de textos.
- Búsqueda bilingüe o multilingüe: al declarar 87 idiomas, permite consultas y documentos en idiomas distintos, aunque la calidad fuera del vietnamita no está medida en los datos disponibles.
- Filtrado de contenidos en pipelines de datos: embedding de grandes lotes de textos cortos (truncados a 512 tokens) para su indexación y posterior análisis.

## Benchmarks y rendimiento
| Modelo | Tamaño | XQuAD vi nDCG@10 | Zalo Legal nDCG@10 | Coseno con original |
|---|---|---|---|---|
| Original (codefuse-ai/F2LLM-v2-1.7B) | 3,44 GB | 95,2 | 94,0 | – |
| 8-bit (este modelo) | 1,83 GB | 95,2 | 93,8 | 0,9939 |
| 6-bit (no publicado) | 1,40 GB | 95,0 | 94,1 | 0,9205 |

Notas: XQuAD vi comprende 600 consultas sobre 240 pasajes; Zalo Legal, 400 consultas sobre una muestra de 2.000 artículos de un corpus de 61.425, por lo que los resultados no son comparables con rankings públicos. Los textos se truncaron a 512 tokens y solo se midió el vietnamita. No hay resultados de benchmarks en otros idiomas ni de tareas distintas de recuperación. No se dispone de comparativas con modelos de terceros en la información proporcionada.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 1,8 GB (1,83 GB según la model card); el peso en memoria durante la inferencia sería ligeramente superior al incluir activaciones y estructuras del runtime. No se especifica el pico real de memoria.
- GPU recomendadas: Apple Silicon (chips M-series) mediante MLX, que es el objetivo declarado de la conversión. No se documenta compatibilidad ni rendimiento en GPUs NVIDIA o AMD en esta versión.
- GPU de consumo: el modelo está orientado a chips Apple; no se indica si puede ejecutarse en otras GPUs de consumo ni cuáles.
- Opciones de despliegue: mlx-embeddings (librería oficial del formato), con instalación mediante `pip install mlx-embeddings`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; la model card no publica mediciones de velocidad.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/F2LLM-v2-1.7B-mlx-8bit | 1,7B | no disponible (evaluado a 512 tokens) | XQuAD vi 95,2; Zalo Legal 93,8 | Apache 2.0 | Hugging Face (MLX) |
| codefuse-ai/F2LLM-v2-1.7B (original) | 1,7B | no disponible | XQuAD vi 95,2; Zalo Legal 94,0 | Apache 2.0 | Hugging Face |
| Variante 6-bit (no publicada) | 1,7B | no disponible | XQuAD vi 95,0; Zalo Legal 94,1 | Apache 2.0 | No publicada |

No se dispone en la información proporcionada de comparaciones frente a otros modelos de embeddings de tamaño similar (por ejemplo, modelos de la familia sentence-transformers o E5), por lo que no se incluyen.

## Limitaciones y advertencias
- Es una conversión comunitaria no afiliada a los autores originales; la calidad y el mantenimiento dependen del usuario Tiendat88.
- Las evaluaciones publicadas solo cubren el vietnamita; el rendimiento en el resto de los 87 idiomas declarados, incluido el español, no está medido ni documentado.
- Las métricas de Zalo Legal se calcularon sobre una muestra de 2.000 artículos en lugar del corpus completo de 61.425, por lo que no son comparables con rankings públicos.
- La cuantización de 8 bits introduce una pérdida de fidelidad respecto al original (coseno 0,9939), con una caída de 0,2 puntos en Zalo Legal nDCG@10.
- El formato MLX limita el despliegue a entornos Apple; no es directamente utilizable en pipelines con PyTorch, vLLM o servidores Linux con GPUs NVIDIA.
- Los textos se truncan a 512 tokens en los ejemplos y evaluaciones; textos más largos pueden perder información relevante.
- La longitud máxima de contexto del modelo no se especifica en la información disponible.
- Riesgo de sesgo y de alucinación en tareas de recuperación no evaluado en la documentación disponible.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero debe verificarse en la documentación del modelo original.

## Enlaces
- Hugging Face: https://huggingface.co/Tiendat88/F2LLM-v2-1.7B-mlx-8bit
- Modelo base: https://huggingface.co/codefuse-ai/F2LLM-v2-1.7B
- Repositorio mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

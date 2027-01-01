# Tiendat88/granite-embedding-311m-multilingual-r2-mlx-8bit

## Resumen

`Tiendat88/granite-embedding-311m-multilingual-r2-mlx-8bit` es una conversión comunitaria a cuantización de 8 bits en formato MLX del modelo de embeddings multilingüe `ibm-granite/granite-embedding-311m-multilingual-r2` de IBM. Está pensado para ejecutar búsqueda semántica y recuperación de información (pipeline `sentence-similarity`) sobre chips de Apple (Mac con Apple silicon) mediante la librería `mlx-embeddings`.

El modelo original se basa en una arquitectura ModernBERT con 311 millones de parámetros (según el nombre del repositorio) y cubre 52 idiomas. Esta versión reduce el tamaño del repositorio a 0,4 GB (frente a los 623 MB del original), lo que facilita el despliegue en memoria unificada de equipos Apple sin depender de GPU NVIDIA. No es un modelo de chat sino un encoder de embeddings: produce vectores normalizados (pooling CLS) usables como índice vectorial.

Es relevante para desarrolladores interesados en IA local en macOS: permite mantener un sistema RAG o un buscador semántico multilingüe completamente en el dispositivo, con una licencia permeable (Apache 2.0) y una degradación mínima de calidad respecto al modelo original, según los datos declarados por el autor de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 311 millones (según nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en los promedios de evaluación reportados; ventana máxima del modelo base no disponible |
| Tipos de cuantizacion | 8-bit (MLX); variante 6-bit disponible en otro repo |
| Idiomas soportados | 52: ar, az, bg, bn, ca, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr, hu, id, is, it, ja, ka, kk, km, ko, lt, lv, mr, ms, nl, no, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, te, th, tl, tr, uk, ur, uz, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado en MLX) |

## Arquitectura y entrenamiento

El modelo base `ibm-granite/granite-embedding-311m-multilingual-r2` usa una arquitectura ModernBERT, un encoder transformer con mejoras propias de los modelos de enlazadores (atención de longitud variable, rotatoria, cargas posicionales más compactas, etc.). En la información disponible de esta conversión no se detallan datos de entrenamiento como número de tokens, composición del dataset o fases de RLHF/DPO.

La contribución de la conversión es una cuantización 8-bit del modelo base para el framework MLX de Apple. La model card indica que el pooling es CLS (se toma el vector del token inicial) y que la librería `mlx-embeddings` lo aplica de forma automática. El autor declara una similitud coseno de 1,0000 entre los embeddings de la versión 8-bit y el modelo original, y apenas 0,1 puntos de caída en nDCG@10 en XQuAD vi (91,4 frente a 91,5).

## Capacidades

- Generación de embeddings de texto para similitud semántica y búsqueda por significado.
- Pooling CLS aplicado por `mlx-embeddings`; salida normalizada con norma 1 por vector si el usuario aplica normalización.
- Soporte multilingüe a 52 idiomas (cobertura de lenguas europeas, asiáticas, semíticas, caucásicas y del sudeste asiático).
- Uso en pipelines de `sentence-similarity` (puntuación de pares de frases y recuperación sobre candidate passages).
- Ejecución nativa en Apple silicon mediante MLX, sin necesidad de CUDA.
- No dispone de capacidad de generación de texto, tool calling, razonamiento multi-paso ni visión: es exclusivamente un modelo de embeddings.
- No dispone de modo de pensamiento ni de audio.

## Casos de uso

- Búsqueda semántica local en macOS: indexar un corpus de documentos y consultar por significado usando el pipeline `sentence-similarity`; adecuado porque el modelo cabe en memoria unificada de un Mac y ofrece embeddings multilingües sin salida a la nube.
- RAG (retrieval-augmented generation) en el dispositivo: servir la capa de recuperación de un asistente local, combinando este encoder con un LLM pequeño en Apple silicon; la cuantización 8-bit reduce el consumo de memoria sin degradar el nDCG.
- Atención al cliente multilingüe: emparejar peticiones de usuario con respuestas de base de conocimiento en 52 idiomas, reutilizando el mismo índice vectorial.
- Búsqueda jurídica o normativa: la model card reporta experimentos sobre Zalo Legal (400 preguntas sobre 2.000 artículos), lo que muestra su uso en dominios especializados con vocabulario técnico.
- Deduplicación y agrupación de documentos: calcular similitud coseno entre pares de textos para eliminar duplicados o agrupar noticias en un pipeline ETL.
- Filtrado de spam o moderación de contenido: usar la distancia entre un texto y un conjunto de referencias etiquetadas para puntuar proximidad a contenido no deseado, con ejecución local y sin coste por lobby de API.
- Recomendación de artículos relacionados: en notas personales o wikis, ordenar candidatos por similitud semántica frente al documento base, sobre colecciones de hasta decenas de miles de fragmentos de 512 tokens.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al autor de la conversión y están medidos sobre tareas en vietnamita, con textos truncados a 512 tokens:

| Modelo | Tamaño | XQuAD vi nDCG@10 ↑ | Zalo Legal nDCG@10 ↑ | Coseno con original ↑ |
|---|---|---|---|---|
| Original (no cuantizado) | 623 MB | 91.5 | 90.7 | — |
| MLX 8-bit (esta versión) | 351 MB | 91.4 | 90.7 | 1.0000 |
| MLX 6-bit | 273 MB | 91.6 | 90.9 | 0.9997 |

Notas del autor: XQuAD vi usa 600 consultas sobre 240 pasajes; Zalo Legal usa 400 consultas sobre una muestra de 2.000 artículos extraída de un corpus de 61.425, por lo que las puntuaciones no son comparables con rankings públicos. Solo se midió el rendimiento en vietnamita. No se han publicado resultados de benchmarks en la información disponible para el resto de los 52 idiomas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 0,4 GB en disco; la inferencia 8-bit está pensada para caber holgadamente en la memoria unificada de Apple silicon (un Mac con 8 GB de RAM puede gestionarlo sin inconveniente).
- GPU recomendadas: chips Apple M1, M2, M3 y M4 (cualquier variante); no está pensado para CUDA (por la librería MLX).
- Cabe en GPU de consumidor: sí, en cualquier Mac con Apple silicon y, en términos de memoria, en GPU NVIDIA de al menos 4 GB (requeriría re-cuantizar o convertir los pesos a otro formato, no disponible en este repo).
- Opciones de despliegue: `mlx-embeddings` (librería oficial del formato), MLX en Python; para otros entornos sería necesario usar el modelo base y cuantizarlo con herramientas distintas (no publicadas en este repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card solo indica el tamaño y los resultados de calidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tiendat88/granite-embedding-311m-multilingual-r2-mlx-8bit` | 311 M (según nombre) | 512 t en las eval. reportadas | 52 | Apache 2.0 | Hugging Face (comunidad, MLX 8-bit) |
| `ibm-granite/granite-embedding-311m-multilingual-r2` (original) | 311 M (según nombre) | 512 t en las eval. reportadas | 52 | Apache 2.0 | Hugging Face, entorno IBM Granite |
| `Tiendat88/granite-embedding-311m-multilingual-r2-mlx-6bit` | 311 M (según nombre) | 512 t en las eval. reportadas | 52 | Apache 2.0 | Hugging Face (comunidad, MLX 6-bit) |
| Alternativas de embeddings multilingües (p. ej. familia BGE-M3, e5-multilingual) | No disponibles en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una conversión comunitaria: el autor declara explícitamente que no está afiliada a IBM ni a los autores originales.
- Solo se han publicado evaluaciones en vietnamita (XQuAD vi y Zalo Legal); no hay evidencia pública del rendimiento en el resto de los 52 idiomas con esta cuantización.
- Los textos se truncan a 512 tokens en las mediciones reportadas; fragmentos más largos requieren troceado previo.
- La cuantización 8-bit introduce una pérdida pequeña pero no nula (nDCG@10 91,4 frente a 91,5 en XQuAD vi). La versión 6-bit, aunque de menor tamaño, obtiene 91,6 en esa métrica, lo que sugiere variabilidad de medición en torno a 0,1-0,2 puntos.
- El formato MLX y la librería `mlx-embeddings` condicionan la portabilidad: no se puede cargar con `transformers` estándar sin conversión.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones de propósito, pero conviene revisar las obligaciones de notificación del modelo original.
- Riesgo de alucinación: no aplica en sentido generativo (el modelo produce vectores, no texto), pero sí puede haber recuperaciones erróneas cuando el corpus contiene pasajes muy similares entre sí o cuando la longitud supera la ventana de 512 tokens.
- El ID no indica el tamaño exacto en bytes de los pesos ni la ventana máxima de contexto del modelo base; no se ha podido verificar en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/granite-embedding-311m-multilingual-r2-mlx-8bit
- Modelo base (IBM Granite): https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- Variante 6-bit del mismo autor: https://huggingface.co/Tiendat88/granite-embedding-311m-multilingual-r2-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

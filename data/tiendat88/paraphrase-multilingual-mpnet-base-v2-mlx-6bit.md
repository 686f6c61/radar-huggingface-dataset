# Tiendat88/paraphrase-multilingual-mpnet-base-v2-mlx-6bit

## Resumen

`Tiendat88/paraphrase-multilingual-mpnet-base-v2-mlx-6bit` es una conversion comunitaria a 6 bits en formato MLX del modelo de embeddings `sentence-transformers/paraphrase-multilingual-mpnet-base-v2`. Su proposito es ejecutar busqueda semantica y similitud de frases en Apple Silicon (chips de la serie M) mediante la libreria `mlx-embeddings`, reduciendo el peso del modelo original de 1,11 GB a 226 MB (tamano del repositorio: 0,2 GB). No esta afiliado a los autores originales.

El modelo base es un transformer codificador derivado de XLM-RoBERTa orientado a generar representaciones vectoriales de frases en mas de 50 idiomas, con una ventana de contexto recomendada de 128 tokens por los autores originales. La cuantizacion a 6 bits apenas degrada la calidad: segun la tabla del autor, la puntuacion nDCG@10 en XQuAD vi se mantiene en 88,0 frente a 88,1 del original, con una similitud coseno media de 0,9985 respecto a los embeddings originales.

Es relevante porque permite desplegar busqueda semantica multilingue completamente en local en un Mac, sin GPU dedicada ni servicios en la nube, con un modelo de 226 MB y licencia Apache 2.0. La contrapartida es que esta pensado para comparar frases o parrafos cortos, no documentos largos: el propio autor advierte de un rendimiento debil en recuperacion sobre textos extensos (por ejemplo, articulos legales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador (XLM-RoBERTa, base del modelo original) |
| Parametros totales | No disponible (cuantizado a 6 bits; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens recomendados por el autor original; el ejemplo de uso trunca a 512 tokens |
| Tipos de cuantizacion | 6 bits (formato MLX); existe variante 8 bits del mismo autor |
| Idiomas soportados | Multilingue: ar, bg, ca, cs, da, de, el, en, es, et, fa, fi, fr, gl, gu, he, hi, hr, hu, hy, id, it, ja, ka, ko, ku, lt, lv, mk, mn, mr, ms, my, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, th, tr, uk, ur, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato nativo de MLX) |

## Arquitectura y entrenamiento

Se trata de un modelo de embeddings basado en la arquitectura XLM-RoBERTa del modelo original `paraphrase-multilingual-mpnet-base-v2`. Produce un vector por texto mediante *mean pooling* de los estados ocultos, seguido de normalizacion L2, tal como se muestra en el ejemplo de codigo de la model card. La tarea declarada en el pipeline es `sentence-similarity`.

Esta ficha corresponde a una cuantizacion post-entrenamiento a 6 bits en formato MLX realizada por un tercero (Tiendat88) sobre el modelo de Sentence Transformers. No se han publicado detalles propios de entrenamiento en la informacion disponible: ni tokens de entrenamiento, ni composicion del dataset, ni si el modelo original empleo RLHF/DPO. Para esos datos, la model card remite a la documentacion del modelo original. La innovacion relevante de esta version es exclusivamente la cuantizacion MLX optimizada para Apple Silicon, con una perdida de fidelidad muy baja (coseno 0,9985 frente al original).

## Capacidades

- Generacion de embeddings de frases y parrafos para similitud semantica y busqueda vectorial.
- Busqueda semantica multilingue en mas de 50 idiomas, con enfasis declarado en vietnamita en las evaluaciones del autor.
- Comparacion de pares de frases para deteccion de parafrasis y duplicados.
- Recuperacion de documentos cortos (pasajes) mediante similitud coseno.
- Agrupamiento (clustering) y deduplicacion de textos por similitud.
- Inferencia local en Apple Silicon con MLX (requiere `mlx-embeddings`).
- No soporta tool calling, agentes, generacion de texto, vision ni audio: es un modelo exclusivamente de representaciones.

## Casos de uso

- Busqueda semantica en aplicaciones de escritorio para macOS: el modelo puede indexar pasajes cortos y responder consultas por similitud coseno completamente en local, sin conexion a la nube, gracias a sus 226 MB y a la ejecucion sobre MLX.
- Deteccion de parafrasis y duplicados en foros o bases de conocimiento: comparando embeddings de titulos y frases con umbral de coseno se identifican preguntas repetidas en cualquiera de los idiomas soportados.
- Clasificacion y enrutado de tickets de soporte: embedding de la consulta del usuario contra embeddings de categorias predefinidas, adecuado porque las consultas suelen ser frases cortas dentro del limite de 128 tokens.
- Motor de FAQ multilingue: cada pregunta frecuente se vectoriza una vez y se recupera la mas similar ante consultas en distintos idiomas, aprovechando la cobertura de mas de 50 lenguas.
- Deduplicacion de datasets en pipelines de investigacion: agrupando frases por similitud para eliminar registros redundantes antes del entrenamiento, ejecutable en un portatil con chip Apple.
- Recomendacion de contenido por similitud tematica: embeddings de titulares o descripciones cortas para sugerir articulos relacionados en una aplicacion movil o de escritorio.
- Filtrado previo de un RAG ligero: primera fase de recuperacion sobre fragmentos cortos antes de recurrir a un modelo de embeddings de mayor contexto; no es adecuado para documentos largos completos.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversion, medidos solo en vietnamita. XQuAD vi: 600 consultas sobre 240 pasajes. Zalo Legal: 400 consultas sobre una muestra de 2.000 articulos de un corpus de 61.425, por lo que las puntuaciones no son comparables con los leaderboards. Textos truncados a 512 tokens.

| Modelo | Tamano | XQuAD vi nDCG@10 | Zalo Legal nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 1,11 GB | 88,1 | 46,0 | – |
| MLX 8 bits | 296 MB | 88,0 | 45,6 | 0,9999 |
| MLX 6 bits (este) | 226 MB | 88,0 | 47,3 | 0,9985 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni evaluaciones en idiomas distintos del vietnamita.

## Requisitos de hardware

- VRAM/unificada estimada: el repositorio ocupa 0,2 GB (226 MB de pesos); la inferencia cabe holgadamente en memoria unificada de Apple Silicon.
- GPU recomendadas: cualquier chip Apple de la serie M (M1 o superior) con soporte de MLX. No esta pensado para GPUs NVIDIA ni AMD.
- Cabe en hardware de consumo: si, en macOS con chip Apple; en un Mac con 8 GB de memoria unificada sobra espacio.
- Opciones de despliegue: libreria `mlx-embeddings` con `mlx.core` (unico runtime documentado). No se ha publicado soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto recomendado | Calidad (nDCG@10, XQuAD vi) | Licencia | Plataforma |
|---|---|---|---|---|---|
| Original `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` | 1,11 GB | 128 tokens | 88,1 | Apache 2.0 | PyTorch, multiplataforma |
| `Tiendat88/...-mlx-8bit` | 296 MB | 128 tokens | 88,0 | Apache 2.0 | MLX (Apple Silicon) |
| Este modelo (MLX 6 bits) | 226 MB | 128 tokens | 88,0 | Apache 2.0 | MLX (Apple Silicon) |
| `Tiendat88/Vietnamese_Embedding_v2-mlx-8bit` | No disponible | No disponible | No disponible | No disponible | MLX (Apple Silicon) |

Las tres primeras filas ofrecen calidad practicamente identica en la evaluacion del autor; la eleccion depende del tamano en disco y de la plataforma. No se dispone de datos de benchmarks para comparar con modelos de embeddings de terceros no citados por el autor.

## Limitaciones y advertencias

- Ventana efectiva corta: los autores originales fijan un limite de 128 tokens; el rendimiento cae en recuperacion sobre documentos largos, segun advierte el propio autor (columna Zalo Legal, 46-47 puntos frente a 88 en XQuAD vi).
- Evaluaciones limitadas: solo se ha medido en vietnamita; el comportamiento en español u otros idiomas declarados no esta verificado en los datos del autor.
- Cuantizacion comunitaria: la conversion no esta afiliada a los autores originales; aunque la fidelidad medida es alta (coseno 0,9985), la perdida real en otros dominios no esta evaluada.
- Riesgo de falsos positivos por similitud coseno: los embeddings capturan similitud superficial; conviene calibrar umbrales por dominio.
- Exclusivo de Apple Silicon: requiere MLX; no es directamente desplegable en GPUs NVIDIA ni en entornos Linux con CUDA.
- Uso comercial permitido por la licencia Apache 2.0, pero se deben revisar las condiciones y limitaciones del modelo original, a las que remite la model card.
- Sesgos: no se han documentado sesgos especificos en la informacion disponible; hereda los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/paraphrase-multilingual-mpnet-base-v2-mlx-6bit
- Modelo original: https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- Variante 8 bits: https://huggingface.co/Tiendat88/paraphrase-multilingual-mpnet-base-v2-mlx-8bit
- Modelo alternativo del autor para documentos vietnamitas: https://huggingface.co/Tiendat88/Vietnamese_Embedding_v2-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

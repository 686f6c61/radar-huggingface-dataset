# Tiendat88/KURE-v1-mlx-8bit

## Resumen

KURE-v1-mlx-8bit es una cuantizacion en 8 bits del modelo de embeddings nlpai-lab/KURE-v1, realizada por el usuario Tiendat88 para su ejecucion en chips Apple mediante la libreria MLX. Se trata de una conversion comunitaria, no afiliada a los autores originales, que reduce el tamano del repositorio de 2,27 GB a 604 MB manteniendo practicamente intacta la calidad de recuperacion semantica en coreano (coseno de 0,9997 con el modelo original). El modelo resuelve tareas de sentence-similarity y busqueda semantica sobre textos en coreano, y su relevancia actual radica en que permite desplegar un encoder de calidad en hardware de consumo Apple sin renunciar apenas a precision.

La arquitectura subyacente es XLM-RoBERTa, un transformer encoder, y el modelo se distribuye en formato safetensors cuantizado a 8 bits para MLX. Los vectores se obtienen tomando el token CLS (el primero), no mediante pooling de la media, un detalle critico que la model card advierte explicitamente para no usar `text_embeds` de la libreria. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) |
| Parametros totales | no disponible (recuento sin verificar; no se infiere del tamano de pesos) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la ficha; la model card trunca los textos a 512 tokens en sus evaluaciones |
| Tipos de cuantizacion | 8 bits (MLX); existe tambien una variante comunitaria de 6 bits |
| Idiomas soportados | coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa cuantizado a 8 bits para la libreria MLX, pensado para ejecutarse en Apple silicon. La cuantizacion reduce el tamano de 2,27 GB (modelo original) a 604 MB, con una similitud coseno de 0,9997 frente a los embeddings del original. La variante de 6 bits ocupa 462 MB con coseno 0,9962.

No se dispone de detalles del entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada; la model card remite a la ficha de nlpai-lab/KURE-v1 para esos datos. Una peculiaridad tecnica relevante es que el modelo genera embeddings a partir del token CLS (el primero), por lo que no debe usarse el pooler de media (`text_embeds`) de la libreria.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica (pipeline sentence-similarity).
- Busqueda semantica y recuperacion de informacion en coreano (document retrieval, QA retrieval).
- Calculo de similitud coseno entre consultas y documentos mediante normalizacion L2 de los vectores.
- Ejecucion nativa en Apple silicon via MLX y mlx-embeddings.
- Soporte multilingue limitado: solo coreano segun los metadatos.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Busqueda semantica local en Mac: indexar documentos coreanos y recuperar fragmentos relevantes mediante similitud coseno, aprovechando la ejecucion en Apple silicon con MLX sin GPU dedicada.
- Sistemas de preguntas y respuestas sobre corpus coreano: el modelo obtiene buenos resultados de recuperacion (nDCG@10 de 86,5 en Ko-StrategyQA y 38,7 en XPQA ko en las evaluaciones del autor) para localizar pasajes candidatos antes de un lector.
- Deduplicacion y agrupacion de textos: generar embeddings de registros y agrupar por clusters segun similitud para eliminar contenido repetido.
- Recomendacion de contenido: calcular similitud entre articulos o publicaciones coreanas para sugerir contenidos relacionados.
- Clasificacion por vecino mas cercano: usar los embeddings como caracteristicas para clasificadores ligeros en tareas de etiquetado de textos coreanos.
- Prototipado en portatiles Apple: un equipo de ciencia de datos puede integrar el modelo en Jupyter/Notebook en un Mac sin infraestructura de servidor, gracias a su tamano de 604 MB.

## Benchmarks y rendimiento

| Modelo | Tamano | Ko-StrategyQA nDCG@10 | XPQA ko nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (nlpai-lab/KURE-v1) | 2,27 GB | 86,4 | 38,6 | – |
| KURE-v1-mlx-8bit | 604 MB | 86,5 | 38,7 | 0,9997 |
| KURE-v1-mlx-6bit | 462 MB | 86,6 | 38,2 | 0,9962 |

Nota del autor: Ko-StrategyQA usa 400 consultas sobre 2.000 documentos muestreados de 9.251; XPQA ko usa 400 consultas sobre 889 documentos. Al estar muestreados, los puntos no son comparables con leaderboards. Los textos se cortan a 512 tokens y solo se midio en coreano.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; el modelo en 8 bits ocupa 604 MB en disco (462 MB en 6 bits).
- GPU recomendadas: chips Apple (Apple silicon) con soporte MLX; el uso en GPU NVIDIA/AMD no esta cubierto por MLX.
- Tamano de modelo apto para ordenadores de consumo: si, cabe facilmente en cualquier Mac con Apple silicon por su tamano inferior a 1 GB.
- Opciones de despliegue: MLX y mlx-embeddings (libreria principal indicada); no se documenta uso con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KURE-v1-mlx-8bit | 604 MB | ko | MIT | safetensors (MLX, 8-bit) | Conversion comunitaria para Apple silicon |
| nlpai-lab/KURE-v1 (original) | 2,27 GB | ko | MIT | safetensors | Modelo base, mismo rendimiento (nDCG@10 86,4 / 38,6) |
| KURE-v1-mlx-6bit | 462 MB | ko | MIT | safetensors (MLX, 6-bit) | Variante mas comprimida con ligera perdida (coseno 0,9962) |
| Otros encoders multilingues (p. ej. XLM-R) | no disponible | varios | no disponible | no disponible | No incluidos por falta de datos en la busqueda |

## Limitaciones y advertencias

- Conversion comunitaria no oficial: no esta respaldada por nlpai-lab; los resultados deben reproducirse antes de usar en produccion.
- Solo coreano: los metadatos indican language "ko"; no se garantiza rendimiento en castellano u otros idiomas.
- Longitud efectiva limitada: la model card trunca los textos a 512 tokens, por lo que documentos mas largos deben dividirse.
- Uso del token CLS obligatorio: si se usa `text_embeds` de mlx-embeddings (que aplica mean-pooling) el resultado sera incorrecto.
- Los resultados de benchmarks se obtuvieron con corpus muestreados, por lo que no son comparables con leaderboards.
- No documenta sesgos ni riesgo de alucinacion (es un modelo de embeddings, no generativo); aun asi, la calidad de recuperacion depende de la tokenizacion y del dominio.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base (nlpai-lab/KURE-v1).
- Ejecucion atada al ecosistema MLX/Apple silicon; requiere alternativas para otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/KURE-v1-mlx-8bit
- Modelo base: https://huggingface.co/nlpai-lab/KURE-v1
- Variante 6 bits: https://huggingface.co/Tiendat88/KURE-v1-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

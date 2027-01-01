# Tiendat88/GIST-Embedding-v0-mlx-8bit

## Resumen

GIST-Embedding-v0-mlx-8bit es una cuantizacion a 8 bits en formato MLX del modelo de embeddings avsolatorio/GIST-Embedding-v0, preparada por el usuario Tiendat88 para ejecutar busqueda semantica sobre chips de Apple (silicon). El modelo original es un encoder de tipo BERT orientado a similitud entre frases y recuperacion de informacion; esta variante reduce el peso del repositorio a 116 MB (frente a 438 MB del original) manteniendo una similitud coseno de 0,9999 respecto a los embeddings del modelo sin cuantizar.

La relevancia practica de esta conversion es que permite desplegar un modelo de recuperacion densa de calidad en equipos Mac sin GPU dedicada, mediante la libreria mlx-embeddings. La model card documenta una evaluacion propia en ingles (XQuAD en y SciFact con nDCG@10 de 96,9 y 83,7, identicos al original), aunque advierte de que los corpus estan muestreados y los resultados no son comparables con las tablas de ranking publicas. Se trata de una conversion de la comunidad, no afiliada a los autores originales, bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (truncado en la evaluacion de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe tambien una variante de 6 bits del mismo autor |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (la misma que el modelo original) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un encoder BERT de la familia de modelos de embeddings de avsolatorio, disenado para producir representaciones vectoriales de texto destinadas a similitud entre frases y busqueda semantica. La model card de esta conversion no proporciona detalles sobre el preentrenamiento del modelo original (numero de tokens, composicion del dataset ni si se empleo RLHF/DPO); remite a la model card de avsolatorio/GIST-Embedding-v0 para esos datos.

La innovacion de esta variante concreta es la cuantizacion a 8 bits en MLX: el repositorio ocupa 0,1 GB (116 MB segun la model card), frente a los 438 MB del modelo sin cuantizar. La model card especifica un detalle importante de uso: el pooling debe hacerse tomando el vector del token CLS (indice 0), no mediante `text_embeds` de la libreria, que aplica mean-pooling y no es correcto para esta arquitectura.

## Capacidades

- Generacion de embeddings de texto para similitud entre frases (pipeline: sentence-similarity).
- Recuperacion semantica de documentos y busqueda por significado (semantic search).
- Calculo de similitud coseno entre consultas y corpus, con normalizacion L2 segun el ejemplo de uso de la model card.
- Funcionamiento exclusivo en ingles (idioma declarado: en).
- Ejecucion en Apple silicon mediante MLX y la libreria mlx-embeddings.
- No dispone de tool calling, modo de razonamiento, vision, audio ni otras capacidades generativas: es un encoder, no un modelo generativo.

## Casos de uso

- Busqueda semantica local en Mac: integrar el modelo en una aplicacion de escritorio que indexe notas, correos o documentacion y recupere pasajes por significado, aprovechando la ejecucion nativa en Apple silicon con MLX y el reducido tamano de 116 MB.
- RAG en equipos de desarrollo sin GPU dedicada: usar el modelo como recuperador en pipelines de generacion aumentada, generando embeddings de fragmentos cortados a 512 tokens y almacenandolos en un indice vectorial local.
- Deduplicacion y agrupacion de textos: calcular embeddings de articulos, incidencias o registros de soporte y agruparlos por similitud coseno para detectar duplicados o clústeres tematicos.
- Clasificacion de tickets con ejemplares prototipo: comparar cada ticket entrante con un conjunto pequeno de ejemplos etiquetados mediante similitud coseno, sin necesidad de entrenar un clasificador.
- Recomendacion de contenido relacionado: indexar un corpus en ingles y sugerir documentos similares a partir de un articulo o consulta, con los datos de nDCG@10 reportados en XQuAD en (96,9) como referencia de calidad en busqueda de respuestas.
- Modulo de evaluacion en investigacion sobre Apple silicon: servir como referencia cuantizada del modelo original (similitud coseno 0,9999) para experimentos de recuperacion en entornos sin CUDA.

## Benchmarks y rendimiento

La model card proporciona resultados propios de la conversion, comparados con el modelo original y con la variante de 6 bits. La medicion es solo en ingles y con corpus muestreados (XQuAD en: 600 consultas sobre 240 documentos; SciFact: 300 consultas sobre 2.000 documentos de un corpus de 5.183); la propia model card advierte de que los resultados no son comparables con las tablas de ranking publicas.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| GIST-Embedding-v0 (original) | 438 MB | 96,9 | 83,7 | - |
| GIST-Embedding-v0-mlx-8bit | 116 MB | 96,9 | 83,7 | 0,9999 |
| GIST-Embedding-v0-mlx-6bit | 89 MB | 96,7 | 83,4 | 0,9992 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio cuantizado ocupa 0,1 GB (116 MB), por lo que el modelo y su estado de ejecucion caben con holgura en la memoria unificada de cualquier Mac actual.
- GPU recomendadas: chips de Apple silicon (el repositorio usa la libreria MLX, orientada a macOS y Apple silicon); no esta documentado el uso en GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple silicon, al ser un modelo de 116 MB en 8 bits.
- Opciones de despliegue: MLX mediante mlx-embeddings (unica via documentada en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GIST-Embedding-v0-mlx-8bit (este) | 116 MB en 8 bits MLX | 512 tokens (truncado en la evaluacion) | XQuAD en 96,9; SciFact 83,7 nDCG@10 | MIT | Hugging Face, ejecucion solo con MLX |
| GIST-Embedding-v0 (original) | 438 MB | no disponible | XQuAD en 96,9; SciFact 83,7 nDCG@10 | MIT | Hugging Face, avsolatorio |
| GIST-Embedding-v0-mlx-6bit | 89 MB en 6 bits MLX | 512 tokens (truncado en la evaluacion) | XQuAD en 96,7; SciFact 83,4 nDCG@10 | MIT | Hugging Face, Tiendat88 |

## Limitaciones y advertencias

- Solo soporta ingles: no hay evaluacion ni declaracion de soporte para otros idiomas.
- La evaluacion se hizo con textos truncados a 512 tokens, por lo que documentos mas largos requieren dividirlos en fragmentos.
- Los resultados de benchmarks provienen de corpus muestreados y la propia model card indica que no son comparables con las tablas de ranking publicas.
- Es una conversion de la comunidad y no esta afiliada a los autores originales; para datos de entrenamiento, limitaciones y citacion remite a la model card de avsolatorio/GIST-Embedding-v0.
- Obligacion de pooling con el token CLS: usar `text_embeds` de la libreria (mean-pooling) produce embeddings incorrectos para esta arquitectura.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Licencia MIT, compatible con uso comercial, con las obligaciones habituales de atribucion que establezca la licencia del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/GIST-Embedding-v0-mlx-8bit
- Modelo base original: https://huggingface.co/avsolatorio/GIST-Embedding-v0
- Variante de 6 bits del mismo autor: https://huggingface.co/Tiendat88/GIST-Embedding-v0-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

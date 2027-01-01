# Tiendat88/Vietnamese_Embedding-mlx-8bit

## Resumen

Vietnamese_Embedding-mlx-8bit es una cuantización a 8 bits en formato MLX del modelo de embeddings de frases AITeamVN/Vietnamese_Embedding, orientado a búsqueda semántica en vietnamita. La conversión la ha realizado el usuario de la comunidad Tiendat88 y no está afiliada a los autores originales. El modelo base emplea una arquitectura XLM-RoBERTa y produce representaciones vectoriales de frases para tareas de similitud semántica.

El paquete ocupa 604 MB, frente a los 2,27 GB del original, lo que permite ejecutar búsqueda semántica en equipos con chips Apple (Apple silicon) mediante la librería mlx-embeddings. Su relevancia radica en que reduce el coste de memoria en más de tres veces manteniendo prácticamente idéntico el rendimiento en recuperación: la similitud coseno con los embeddings originales es de 0,9997.

Al tratarse de una conversión comunitaria de un modelo especializado en vietnamita, su uso está acotado a tareas de recuperación y similitud de texto en ese idioma, no a generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder, modelo de embeddings) |
| Parametros totales | no disponible (el recuento no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (los textos se truncan a 512 tokens en la evaluación) |
| Tipos de cuantizacion | 8 bits (MLX); existe también una versión de 6 bits del mismo autor |
| Idiomas soportados | vietnamita (vi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia XLM-RoBERTa derivado de AITeamVN/Vietnamese_Embedding, especializado en generar embeddings de frases. En esta conversión, los pesos se han cuantizado a 8 bits para su ejecución con MLX en Apple silicon. Un detalle técnico relevante para la inferencia: el modelo utiliza el vector del token CLS (primera posición) como embedding de la frase, en lugar de hacer pooling por media; el README advierte explícitamente de no usar `text_embeds` de la librería mlx-embeddings, que aplica mean-pooling.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste (RLHF/DPO) en esta conversión. Los detalles de entrenamiento del modelo original se remiten a la model card de AITeamVN/Vietnamese_Embedding.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información en vietnamita.
- Búsqueda semántica de documentos mediante similitud coseno entre vectores normalizados.
- Truncado a 512 tokens, adecuado para párrafos y fragmentos cortos.
- Ejecución local en Apple silicon con MLX mediante la librería mlx-embeddings.
- No genera texto: es un modelo de embeddings, no un modelo generativo.
- No dispone de tool calling, razonamiento multi-paso ni modo de razonamiento.
- No soporta visión ni audio.
- Capacidad multilingüe limitada al vietnamita (no se han medido otros idiomas).

## Casos de uso

- Búsqueda semántica local en aplicaciones de escritorio para macOS: el modelo puede indexar corpus en vietnamita y resolver consultas por similitud coseno, ejecutándose en memoria unificada de un chip Apple sin necesitar GPU dedicada.
- Recuperación de documentos legales vietnamitas: el modelo se ha evaluado en Zalo Legal (nDCG@10 de 94,4 sobre una muestra de 2.000 artículos), por lo que es adecuado para buscadores jurídicos en vietnamita.
- Sistemas RAG (retrieval-augmented generation) en vietnamita: el modelo actúa como recuperador de pasajes de hasta 512 tokens que se inyectan como contexto en un modelo generativo.
- Deduplicación y agrupación de textos: comparar embeddings de frases para detectar duplicados o agrupar documentos similares en pipelines de limpieza de datos.
- Clasificación por proximidad en tiendas electrónicas: emparejar consultas de usuarios con fichas de producto mediante similitud vectorial en vietnamita.
- Búsqueda dentro de aplicaciones de correo o notas: indexar mensajes breves y ofrecer resultados semánticos sin salir del dispositivo.
- Filtrado y recomendación de contenido: ordenar artículos o publicaciones por relevancia semántica respecto a una consulta.

## Benchmarks y rendimiento

La model card incluye resultados de recuperación medidos en vietnamita, con textos truncados a 512 tokens:

| Modelo | Tamano | XQuAD vi nDCG@10 | Zalo Legal nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (AITeamVN) | 2,27 GB | 96,4 | 94,5 | – |
| MLX 8-bit | 604 MB | 96,5 | 94,4 | 0,9997 |
| MLX 6-bit | 462 MB | 96,6 | 94,4 | 0,9950 |

Notas de medición recogidas en la model card: XQuAD vi consta de 600 consultas sobre 240 pasajes; Zalo Legal consta de 400 consultas sobre una muestra de 2.000 artículos de un corpus de 61.425, por lo que las puntuaciones son superiores a las del corpus completo y no son comparables con tablas de líderes. Solo se ha evaluado el vietnamita.

## Requisitos de hardware

- El paquete de pesos ocupa 604 MB en 8 bits; la memoria de inferencia real (pesos más activaciones y buffers) no se cuantifica en la información disponible.
- Ejecución pensada para Apple silicon (Mac con chip Apple) mediante MLX; no se ha verificado funcionamiento en GPU NVIDIA.
- No requiere GPU dedicada: al ejecutarse en memoria unificada de Apple silicon, cabe en equipos de escritorio y portátiles con chip M-series.
- Despliegue mediante la librería mlx-embeddings, con tokenizador de transformers (AutoTokenizer).
- Alternativas de despliegue en GPU convencional no están documentadas para esta cuantización específica; el modelo original podría desplegarse con frameworks compatibles con XLM-RoBERTa, aunque no se proporcionan instrucciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Evaluación destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AITeamVN/Vietnamese_Embedding (original) | 2,27 GB | 512 tokens | XQuAD vi nDCG@10 96,4; Zalo Legal 94,5 | apache-2.0 | Hugging Face |
| Tiendat88/Vietnamese_Embedding-mlx-8bit | 604 MB | 512 tokens | XQuAD vi nDCG@10 96,5; Zalo Legal 94,4 | apache-2.0 | Hugging Face |
| Tiendat88/Vietnamese_Embedding-mlx-6bit | 462 MB | 512 tokens | XQuAD vi nDCG@10 96,6; Zalo Legal 94,4 | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Conversión comunitaria no afiliada a los autores originales; la responsabilidad de la cuantización recae en el creador de la conversión.
- Solo se ha validado el vietnamita; no hay datos de rendimiento en otros idiomas.
- La evaluación se ha realizado sobre muestras reducidas (XQuAD vi y una muestra de 2.000 artículos de Zalo Legal) y con textos truncados a 512 tokens, por lo que los resultados pueden diferir en producción.
- Riesgo de alucinación: no aplica directamente porque el modelo no genera texto, pero la recuperación puede devolver pasajes irrelevantes si los documentos superan los 512 tokens o si el dominio difiere del evaluado.
- El uso incorrecto del pooling (mean-pooling de la librería en lugar del token CLS) degrada la calidad de los embeddings; hay que seguir la implementación indicada en la model card.
- Los sesgos del modelo original no están documentados en la información disponible; conviene revisarlos en la model card de AITeamVN/Vietnamese_Embedding.
- Licencia apache-2.0, heredada del modelo original: permite uso comercial con las obligaciones de atribución de dicha licencia.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/Vietnamese_Embedding-mlx-8bit
- Modelo base: https://huggingface.co/AITeamVN/Vietnamese_Embedding
- Versión 6-bit: https://huggingface.co/Tiendat88/Vietnamese_Embedding-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

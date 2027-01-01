# Tiendat88/paraphrase-MiniLM-L6-v2-mlx-8bit

## Resumen
`Tiendat88/paraphrase-MiniLM-L6-v2-mlx-8bit` es una conversion comunitaria a cuantizacion de 8 bits en formato MLX del modelo de embeddings de frases `sentence-transformers/paraphrase-MiniLM-L6-v2`. Su proposito es ejecutar busqueda semantica y similitud de frases sobre Apple silicon (chips de Apple) mediante la libreria `mlx-embeddings`, reduciendo el tamano del repositorio a unos 24 MB frente a los 91 MB del modelo original.

El modelo base es un transformer tipo BERT (familia MiniLM) entrenado para producir embeddings de frases que comparten espacio vectorial, de modo que frases con significado parecido quedan proximas en distancia coseno. La conversion preserva el comportamiento del original con una similitud coseno media de 0,9997 respecto a el y resultados equivalentes en las metricas publicadas por el autor de la conversion.

Es relevante para desarrolladores que quieran vectorizar texto en local en ordenadores Mac sin depender de la nube ni de GPU dedicadas, con un coste de almacenamiento minimo. La conversion es obra de un autor independiente y no esta afiliada a los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT tipo MiniLM (transformer encoder) para embeddings de frases |
| Parametros totales | no disponible (el recuento de parametros figura como no verificado en Hugging Face) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | limite original de 128 tokens; las mediciones de la conversion se hicieron con textos truncados a 512 tokens |
| Tipos de cuantizacion | 8 bits (formato MLX); existe tambien una variante de 6 bits del mismo autor |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento
La arquitectura corresponde al encoder BERT de MiniLM sobre el que se construyo `paraphrase-MiniLM-L6-v2`, orientado a generar representaciones de frases mediante mean pooling. La conversion mantiene esa arquitectura y aplica cuantizacion de 8 bits en pesos MLX; en el ejemplo de uso del autor se carga con `mlx_embeddings.load` y se extrae el `last_hidden_state`, aplicando pooling medio ponderado por la mascara de atencion y normalizacion L2 antes de calcular la similitud coseno.

Los datos de entrenamiento detallados (numero de tokens, composicion del corpus, uso de RLHF/DPO u otras tecnicas) no estan disponibles en la informacion proporcionada; el autor remite a la model card del modelo original para esos detalles, limitaciones y citacion. Como innovacion de esta conversion cabe destacar la compresion a 8 bits con una perdida minima de fidelidad respecto al modelo original (coseno medio de 0,9997 entre embeddings).

## Capacidades
- Generacion de embeddings de texto para similitud semantica y busqueda por significado.
- Calculo de similitud coseno entre frases, consultas y documentos, con pooling medio.
- Ejecucion local en Apple silicon mediante `mlx-embeddings`.
- Soporte de procesamiento por lotes (padding y truncation configurables; el ejemplo usa `max_length=512`).
- Capacidad multilingue: no; unicamente ingles medido y declarado.
- Tool calling, agentes y generacion de texto: no aplica, es un modelo de embeddings, no generativo.

## Casos de uso
- Busqueda semantica local en Mac: indexar articulos, notas o correos y recuperar los documentos mas cercanos a una consulta realizada en lenguaje natural, gracias a la vectorizacion local sin GPU dedicada.
- Deduplicacion de registros: comparar descripciones cortas (nombres de productos, titulos) para detectar duplicados por significado en lugar de coincidencia exacta de cadenas.
- Clasificacion ligera de textos por vecino mas cercano: usar los embeddings como caracteristicas para un clasificador k-NN en tareas de etiquetado de tickets o comentarios cortos.
- Recomendacion de contenido por similitud: generar embeddings de titulares o resumenes y ordenar por proximidad al perfil o lectura del usuario.
- Filtrado de FAQs y asistentes de ayuda: emparejar preguntas de usuarios con respuestas de una base de conocimiento, trabajando con frases y parrafos breves dentro de la ventana recomendada.
- Clustering tematico exploratorio: agrupar miles de frases cortas (encuestas, feedback) mediante embeddings y algoritmos de clustering para descubrir temas recurrentes.
- Prototipos de RAG en local para Mac: usar el modelo como retriever en aplicaciones de recuperacion aumentada sobre documentos elaborados con textos de menos de 128 tokens por fragmento.

## Benchmarks y rendimiento

Resultados publicados por el autor de la conversion (solo ingles, textos truncados a 512 tokens):

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 91 MB | 90,1 | 61,3 | – |
| 8-bit (este modelo) | 24 MB | 90,2 | 61,8 | 0,9997 |
| 6-bit (mismo autor) | 19 MB | 90,2 | 61,4 | 0,9953 |

Notas: XQuAD en se midio con 600 consultas sobre 240 documentos; SciFact con 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183. Los corpora muestreados inflan las puntuaciones, por lo que estos resultados no son comparables con clasificaciones de leaderboards. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM equivalente: no aplica de forma directa, ya que MLX se ejecuta sobre memoria unificada de Apple silicon; el paquete ocupa unos 24 MB, de modo que el consumo de memoria es minimo.
- GPU recomendadas: cualquier chip Apple (M1 en adelante) con soporte de MLX; no se proporcionan requisitos especificos para GPU NVIDIA o AMD en la informacion disponible.
- Cabe en equipos de consumo: si, en ordenadores Mac con Apple silicon.
- Opciones de despliegue: `mlx-embeddings` (libreria indicada por el autor); no se documentan otras opciones de despliegue en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX 8-bit) | 24 MB | limite original 128 tokens; ejemplo a 512 | XQuAD en 90,2; SciFact 61,8 (corpora muestreados) | Apache 2.0 | Hugging Face, MLX |
| Original paraphrase-MiniLM-L6-v2 | 91 MB | 128 tokens | XQuAD en 90,1; SciFact 61,3 (corpora muestreados) | Apache 2.0 | Hugging Face, Sentence Transformers |
| MLX 6-bit (mismo autor) | 19 MB | limite original 128 tokens; ejemplo a 512 | XQuAD en 90,2; SciFact 61,4 (corpora muestreados) | Apache 2.0 | Hugging Face, MLX |

## Limitaciones y advertencias
- El modelo original fija un limite de 128 tokens: es adecuado para frases cortas y no para documentos largos, aunque los ejemplos lo ejecuten con truncado a 512 tokens.
- Solo se ha medido en ingles; no hay datos de comportamiento en otros idiomas.
- Las metricas de XQuAD y SciFact se calcularon sobre corpora muestreados y no son comparables con leaderboards.
- Las puntuaciones publicadas corresponden al autor de la conversion y no se han verificado de forma independiente.
- Es un modelo no generativo: no debe usarse para generar texto, razonar en varios pasos ni ejecutar llamadas a herramientas.
- Riesgo de alucinacion: no aplica directamente, pero la similitud semantica puede devolver vecinos no pertinentes si la consulta o el documento superan el contexto recomendado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no esta afiliado a los autores originales y conviene revisar la model card del modelo base para condiciones y citacion.
- El recuento de parametros figura como no verificado en Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La ejecucion requiere Apple silicon y `mlx-embeddings`; no hay garantia de funcionamiento fuera de ese ecosistema.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tiendat88/paraphrase-MiniLM-L6-v2-mlx-8bit
- Modelo original: https://huggingface.co/sentence-transformers/paraphrase-MiniLM-L6-v2
- Variante 6-bit del mismo autor: https://huggingface.co/Tiendat88/paraphrase-MiniLM-L6-v2-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

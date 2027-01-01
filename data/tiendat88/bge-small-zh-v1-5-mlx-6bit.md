# Tiendat88/bge-small-zh-v1.5-mlx-6bit

## Resumen

`Tiendat88/bge-small-zh-v1.5-mlx-6bit` es una conversion comunitaria a cuantizacion de 6 bits en formato MLX del modelo de embeddings `BAAI/bge-small-zh-v1.5` de BAAI. Su proposito es ejecutar busqueda semantica y generacion de embeddings en chino sobre Apple silicon (chips M de Apple) mediante la libreria `mlx-embeddings`, reduciendo el peso del repositorio de 96 MB (version original) a 20 MB.

El modelo resuelve el problema de desplegar recuperacion semantica de baja latencia y bajo consumo de memoria en equipos Mac locales, sin necesidad de GPU dedicada ni de servicios en la nube. Al estar basado en BERT y mantener la licencia MIT del original, es apto para integracion en aplicaciones privadas de busqueda documental, RAG o deduplicacion de textos en chino.

Es relevante ahora porque la cuantizacion a 6 bits apenas degrada la calidad respecto al modelo original (coseno medio de 0,9940 frente a los embeddings de referencia) mientras reduce el tamano a menos de una cuarta parte, lo que facilita el despliegue en portatiles y entornos con memoria unificada limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la evaluacion del autor) |
| Tipos de cuantizacion | 6 bits (MLX); existe variante comunitaria de 8 bits |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Se trata de un encoder BERT de la familia `bge-small-zh-v1.5`, orientado a generar representaciones vectoriales de frases y documentos. La conversion aplica cuantizacion de 6 bits sobre los pesos del modelo original mediante MLX, la libreria de computacion de Apple para Apple silicon. No se ha vuelto a entrenar: es una cuantizacion post-entrenamiento (relacion `quantized` respecto a `BAAI/bge-small-zh-v1.5`).

El autor indica un detalle tecnico importante de uso: este modelo extrae el vector del primer token (CLS) y no debe usarse `text_embeds` de la libreria `mlx-embeddings`, que aplica mean-pooling y no es adecuado para esta arquitectura. Los detalles de entrenamiento original (datos, regimen de entrenamiento, posible fine-tuning contrastivo) deben consultarse en la model card de `BAAI/bge-small-zh-v1.5`; no se proporcionan en esta ficha.

## Capacidades

- Generacion de embeddings de frases y documentos en chino para similitud semantica y recuperacion.
- Busqueda semantica por coseno entre consultas y pasajes (pipeline `sentence-similarity`).
- Uso como retriever en pipelines RAG sobre corpus en chino.
- Ejecucion local en Apple silicon mediante MLX, sin GPU dedicada.
- Normalizacion L2 de embeddings en el ejemplo de uso del autor.
- No soporta generacion de texto, tool calling, agentes ni vision.

## Casos de uso

- Busqueda semantica local en Mac: indexar documentos en chino y recuperar pasajes relevantes por similitud coseno, aprovechando el bajo peso (20 MB) y la ejecucion nativa en Apple silicon.
- RAG en aplicaciones privadas: generar embeddings de fragmentos de documentos para alimentar un LLM generador sin enviar datos a servicios externos.
- Deduplicacion de contenidos: comparar embeddings de articulos o registros para detectar duplicados o casi duplicados en chino.
- Clasificacion zero-shot por similitud: asignar etiquetas comparando el embedding de un texto con embeddings de descripciones de categoria.
- Sistemas de preguntas frecuentes: emparejar preguntas de usuarios con respuestas predefinidas mediante similitud semantica.
- Recomendacion de articulos relacionados: calcular vecinos mas cercanos en un indice de embeddings de noticias o entradas de blog en chino.
- Filtrado previo en pipelines de moderacion o enrutamiento: decidir a que cola o categoria pertenece un texto antes de procesarlo con un modelo mayor.

## Benchmarks y rendimiento

| Modelo | Tamano | XQuAD zh nDCG@10 | Ecom nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (BAAI/bge-small-zh-v1.5) | 96 MB | 90,4 | 87,4 | – |
| 8-bit (Tiendat88) | 25 MB | 90,5 | 87,3 | 0,9995 |
| 6-bit (este modelo) | 20 MB | 90,5 | 87,1 | 0,9940 |

Notas del autor sobre la evaluacion: XQuAD zh emplea 600 consultas sobre 240 documentos; Ecom emplea 400 consultas sobre 2.000 documentos muestreados de un corpus de 100.902. Los corpus marcados como muestreados arrojan puntuaciones superiores a las del corpus completo y no son comparables con rankings publicos. Los textos se truncan a 512 tokens. Solo se midio chino.

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo ocupa 20 MB en pesos de 6 bits, por lo que la inferencia cabe holgadamente en memoria unificada de cualquier Mac con Apple silicon.
- GPU recomendadas: chips Apple M1, M2, M3 y superiores (MLX esta optimizado para Apple silicon); no aplica a GPU NVIDIA/AMD sin conversiones adicionales.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple silicon; no esta pensado para GPUs de consumo NVIDIA en este formato.
- Opciones de despliegue: `mlx-embeddings` (libreria indicada por el autor); para el modelo original en otros entornos, `sentence-transformers` o `transformers` con el repositorio `BAAI/bge-small-zh-v1.5`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/bge-small-zh-v1.5-mlx-6bit | no disponible | 512 tokens | MLX safetensors, 20 MB | MIT | Hugging Face |
| Tiendat88/bge-small-zh-v1.5-mlx-8bit | no disponible | 512 tokens | MLX safetensors, 25 MB | MIT | Hugging Face |
| BAAI/bge-small-zh-v1.5 (original) | no disponible | 512 tokens | safetensors/PyTorch, 96 MB | MIT | Hugging Face |

Comparativa de rendimiento segun el autor: el modelo de 6 bits obtiene 90,5 en XQuAD zh y 87,1 en Ecom, frente a 90,4 y 87,4 del original; la similitud coseno media con los embeddings del original es 0,9940. El modelo de 8 bits mantiene 0,9995 de coseno con el original.

## Limitaciones y advertencias

- Solo soporta chino; el rendimiento en otros idiomas no esta medido ni garantizado.
- Conversion comunitaria no afiliada a los autores originales; no hay garantia de soporte ni mantenimiento.
- El autor advierte de no usar `text_embeds` de `mlx-embeddings` porque aplica mean-pooling; hay que extraer el token CLS manualmente.
- Las puntuaciones de Ecom se calcularon sobre un corpus muestreado y no son comparables con rankings publicos.
- Los textos se truncan a 512 tokens, lo que limita el uso con documentos largos sin fragmentacion previa.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperacion depende de la similitud semantica y puede fallar en consultas ambiguas o dominios especializados.
- Licencia MIT heredada del modelo original; no se indican restricciones adicionales, pero conviene revisar la model card de `BAAI/bge-small-zh-v1.5` para detalles de entrenamiento y citacion.
- No hay datos oficiales de latencia ni throughput en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/bge-small-zh-v1.5-mlx-6bit
- Modelo original: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Variante 8-bit: https://huggingface.co/Tiendat88/bge-small-zh-v1.5-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

# Tiendat88/USER-bge-m3-mlx-8bit

## Resumen

USER-bge-m3-mlx-8bit es una cuantización de 8 bits en formato MLX del modelo de embeddings deepvk/USER-bge-m3, publicada por el usuario Tiendat88. Se trata de una conversión comunitaria, no afiliada a los autores originales, pensada para ejecutar búsqueda semántica sobre chips de Apple (Apple silicon) mediante la librería mlx-embeddings. El repositorio ocupa 382 MB, frente a los 1,44 GB de la versión original, lo que facilita su despliegue en equipos con memoria unificada limitada.

El modelo es un encoder XLM-RoBERTa especializado en generar representaciones vectoriales para similitud de frases y recuperación de información en ruso (idioma declarado: ru). Hereda la arquitectura y el entrenamiento del modelo base: no se ha reentrenado, solo cuantizado. Su relevancia radica en que permite ejecutar un modelo de recuperación de calidad cercana al original en hardware de consumo de Apple, con una pérdida mínima de rendimiento según las mediciones del autor.

La ficha se basa exclusivamente en la información de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, cuantizado a 8 bits) |
| Parametros totales | no disponible (el recuento de parámetros del hub está sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; el ejemplo de uso trunca a 512 tokens |
| Tipos de cuantizacion | MLX 8 bits (existe también una variante comunitaria de 6 bits) |
| Idiomas soportados | ruso (ru) declarado; el encoder base es multilingüe, pero solo se ha medido ruso |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base deepvk/USER-bge-m3 emplea una arquitectura XLM-RoBERTa orientada a embeddings de frases y recuperación. La versión aquí descrita es una cuantización de 8 bits realizada con MLX, librería de Apple para cómputo en silicio de Apple, y se carga con mlx-embeddings. No se han publicado en esta ficha los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas); esos datos remiten a la model card de deepvk/USER-bge-m3.

Un detalle técnico importante señalado por el autor: el modelo utiliza el vector del token CLS (primera posición oculta) normalizado con L2 como embedding, en lugar de la media de tokens. Por tanto, no debe usarse la propiedad `text_embeds` de mlx-embeddings, que aplica mean-pooling en esta arquitectura, ya que degradaría la calidad de la representación.

## Capacidades

- Generación de embeddings de texto para similitud semántica (pipeline sentence-similarity).
- Búsqueda semántica y recuperación de información en ruso.
- Similitud entre consultas y documentos mediante producto escalar de embeddings normalizados.
- Ejecución en local sobre Apple silicon con MLX, sin GPU NVIDIA ni servicios en la nube.
- Procesamiento por lotes de textos, con padding y truncado configurables (ejemplo con máximo de 512 tokens).
- No se documentan capacidades de generación de texto, razonamiento, código, visión ni tool calling: es exclusivamente un modelo de representaciones.

## Casos de uso

- Búsqueda semántica local en Mac: el modelo permite indexar y consultar un corpus en ruso desde una aplicación de escritorio que corra en Apple silicon, manteniendo los datos en el dispositivo gracias a sus 382 MB de pesos.
- Asistente de documentación interna: generar embeddings de manuales y FAQs en ruso y recuperar los fragmentos más relevantes ante una pregunta del usuario mediante similitud coseno.
- Deduplicación de contenidos: comparar pares de textos para detectar duplicados o casi duplicados en un repositorio editorial en ruso con coste mínimo de inferencia.
- Búsqueda en bases de conocimiento de soporte: desplegar un índice vectorial junto a un clasificador o motor de recuperación en una app de atención al cliente que trabaje con consultas en ruso.
- Prototipado en investigación: probar pipelines de RAG o evaluación de embeddings en un portátil con Apple silicon antes de escalar a infraestructura dedicada.
- Agrupamiento de textos: calcular embeddings de un conjunto de documentos y aplicar clustering para organizar tickets, noticias o reseñas en ruso.
- Sistemas de recomendación basados en contenido: representar artículos y preferencias del usuario en el mismo espacio vectorial para sugerir contenidos similares.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (solo medición en ruso, textos truncados a 512 tokens):

| Modelo | Tamano | XQuAD ru nDCG@10 | RuBQ nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (deepvk/USER-bge-m3) | 1,44 GB | 95,5 | 91,8 | – |
| 8 bits (este modelo) | 382 MB | 95,5 | 91,7 | 0,9997 |
| 6 bits (comunitario) | 292 MB | 95,5 | 91,7 | 0,9961 |

Advertencias metodológicas del autor: XQuAD ru usa 600 preguntas sobre 240 documentos; RuBQ usa 400 preguntas sobre 2.000 documentos muestreados de un corpus de 56.826. Al tratarse de corpus muestreados (más pequeños), las puntuaciones son más altas que sobre el corpus completo y no son comparables con tablas de clasificación públicas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas de generación, al no ser un modelo generativo.

## Requisitos de hardware

- VRAM/RAM: el repositorio pesa 382 MB en pesos; la ejecución en MLX requiere memoria unificada suficiente para los pesos más activaciones y lotes. No se publica una cifra exacta de memoria pico.
- Hardware objetivo: Apple silicon (chips Apple M) mediante MLX; no se documenta soporte en GPU NVIDIA o CPU x86 a través de esta librería.
- Contenedor de consumo: cabe sin problemas en Mac con 8 GB o más de memoria unificada, dado el reducido tamaño del checkpoint.
- Opciones de despliegue: mlx-embeddings (método documentado). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para esta versión MLX.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | XQuAD ru / RuBQ nDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepvk/USER-bge-m3 (original) | 1,44 GB | no disponible | 95,5 / 91,8 | apache-2.0 | Hugging Face |
| Tiendat88/USER-bge-m3-mlx-8bit | 382 MB | 512 tokens en el ejemplo | 95,5 / 91,7 | apache-2.0 | Hugging Face |
| Tiendat88/USER-bge-m3-mlx-6bit | 292 MB | 512 tokens en el ejemplo | 95,5 / 91,7 | apache-2.0 | Hugging Face |

Otras alternativas de embeddings multilingües (por ejemplo, BGE-M3 general) no se han documentado ni comparado en la información disponible para esta ficha.

## Limitaciones y advertencias

- Es una conversión comunitaria no oficial: el autor no está afiliado a deepvk y no hay garantía de mantenimiento ni soporte.
- Usar `text_embeds` de mlx-embeddings (mean-pooling) en lugar del token CLS produce embeddings incorrectos; hay que seguir el ejemplo de la model card.
- Los benchmarks solo cubren ruso y corpus muestreados; no hay evidencia de rendimiento en otros idiomas ni sobre corpus completos.
- Las puntuaciones de RuBQ y XQuAD no son comparables con tablas de clasificación públicas, según advierte el propio autor.
- Truncado a 512 tokens: documentos o consultas más largos pierden información; el contexto real máximo del modelo base no se especifica en esta ficha.
- Riesgo de alucinación no aplica de forma directa al ser un modelo de embeddings, pero la calidad de la recuperación depende del corpus y del truncado.
- Licencia apache-2.0 heredada del modelo base; conviene revisar las condiciones y la documentación de deepvk/USER-bge-m3 para uso comercial y citación.
- Al ser un proyecto con 0 descargas y 0 likes en Hugging Face, carece de validación externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/USER-bge-m3-mlx-8bit
- Modelo base: https://huggingface.co/deepvk/USER-bge-m3
- Variante 6 bits: https://huggingface.co/Tiendat88/USER-bge-m3-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.

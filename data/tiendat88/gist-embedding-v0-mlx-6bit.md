# Tiendat88/GIST-Embedding-v0-mlx-6bit

## Resumen

GIST-Embedding-v0-mlx-6bit es una cuantización de 6 bits en formato MLX del modelo de embeddings de frases avsolatorio/GIST-Embedding-v0, una arquitectura BERT orientada a similitud semántica. La conversión la ha realizado el usuario Tiendat88 mediante la librería mlx-embeddings y está pensada para ejecutar búsqueda semántica localmente en Mac con chips de Apple (Apple Silicon). El repositorio ocupa 89 MB, frente a los 438 MB del modelo original.

El modelo resuelve la necesidad de obtener representaciones vectoriales de texto con calidad casi idéntica a la del original pero con una huella de memoria mucho menor, lo que permite indexar y consultar corpus en equipos de consumo sin GPU dedicada. La cuantización a 6 bits reduce el tamaño en aproximadamente un 80 % manteniendo una correlación coseno de 0,9992 con los embeddings del modelo de referencia.

Es relevante ahora porque permite desplegar pipelines de recuperación semántica (RAG, búsqueda documental, deduplicación) en portátiles Mac sin depender de servicios en la nube. Se trata de una conversión comunitaria, no oficial, y solo se ha evaluado en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | 512 tokens (truncado en la evaluacion) |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es avsolatorio/GIST-Embedding-v0, un encoder BERT entrenado para similitud de frases. El autor de la conversión no documenta detalles de entrenamiento; la model card remite al repositorio original para información sobre datos de entrenamiento, RLHF/DPO o cualquier innovación técnica. La peculiaridad operativa documentada es que este modelo utiliza el vector del token CLS (primer token) como embedding, por lo que no debe emplearse el método `text_embeds` de la librería, que aplica mean-pooling y produciría representaciones distintas.

La cuantización se ha realizado con MLX a 6 bits mediante mlx-embeddings, un formato específico para Apple Silicon. No se especifica el método exacto de cuantización (por ejemplo, affine, min-max o por canales) ni el número de tokens de entrenamiento del modelo original.

## Capacidades

- Generación de embeddings de frases para similitud semántica y búsqueda vectorial.
- Similitud entre consultas y documentos en inglés, con recuperación mediante producto escalar de vectores normalizados.
- Extracción de representaciones a partir del token CLS, con normalización L2 recomendada.
- Ejecución local en hardware Apple Silicon mediante MLX.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades de visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Búsqueda semántica local en Mac: indexar un corpus de documentos en formato vectorial y consultar por significado usando la similitud coseno entre el embedding de la consulta y los documentos, con 512 tokens de contexto por fragmento.
- Pipeline RAG en portátil: generar embeddings de fragmentos de documentación y preguntas de usuario para alimentar un LLM local, sin depender de APIs externas.
- Deduplicación de textos: comparar pares de documentos mediante similitud coseno y detectar duplicados o casi duplicados con un umbral configurable.
- Clasificación zero-shot por similitud: representar etiquetas y textos y asignar la clase con mayor similitud, útil para enrutamiento de tickets o categorización de correos.
- Búsqueda de preguntas frecuentes: almacenar embeddings de preguntas conocidas y recuperar la más cercana a la consulta del usuario para responder con la respuesta asociada.
- Agrupación y clustering de documentos: generar embeddings de un conjunto de textos y aplicar clustering (por ejemplo, k-means) para descubrir temas o segmentar contenido.

## Benchmarks y rendimiento

Datos publicados en la model card del autor de la conversión; hay que tener en cuenta que los corpus de SciFact están muestreados (300 consultas sobre 2.000 documentos de 5.183), por lo que los resultados no son comparables con rankings oficiales.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| GIST-Embedding-v0 (original) | 438 MB | 96,9 | 83,7 | – |
| MLX 8-bit | 116 MB | 96,9 | 83,7 | 0,9999 |
| MLX 6-bit (este modelo) | 89 MB | 96,7 | 83,4 | 0,9992 |

Solo se ha medido en inglés y con textos truncados a 512 tokens.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 89 MB; en inferencia el consumo será del mismo orden más los buffers de activación, no publicado por el autor.
- Hardware objetivo: chips Apple Silicon (M1, M2, M3, M4 y variantes M Pro/Max/Ultra), ya que MLX solo funciona en Mac.
- Cabe sin problema en cualquier Mac con Apple Silicon; no está pensado para GPU NVIDIA ni bloques de consumo convencionales.
- Despliegue: mlx-embeddings sobre MLX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Plataforma |
|---|---|---|---|---|---|
| GIST-Embedding-v0-mlx-6bit | no disponible | 512 tokens | XQuAD 96,7 / SciFact 83,4 (nDCG@10) | MIT | Apple Silicon (MLX) |
| GIST-Embedding-v0 (original) | no disponible | 512 tokens | XQuAD 96,9 / SciFact 83,7 | MIT | Multiplataforma |
| GIST-Embedding-v0-mlx-8bit | no disponible | 512 tokens | XQuAD 96,9 / SciFact 83,7 | MIT | Apple Silicon (MLX) |

Alternativas fuera del ecosistema GIST no están documentadas en la información disponible.

## Limitaciones y advertencias

- Solo se ha evaluado en inglés; el rendimiento en otros idiomas no está documentado.
- La cuantización a 6 bits introduce una pérdida ligeramente mayor que la de 8 bits (coseno 0,9992 frente a 0,9999 con el original).
- Los benchmarks de SciFact usan un corpus muestreado y no son comparables con los resultados de rankings oficiales.
- Conversión comunitaria, no oficial, sin soporte de los autores originales.
- Uso obligatorio del token CLS; emplear `text_embeds` de la librería (mean-pooling) degrada la calidad de los embeddings.
- Longitud de contexto limitada a 512 tokens: los textos largos se truncarán.
- Riesgo de sesgos y alucinaciones inherente al modelo base; no se documentan análisis específicos en esta conversión.
- Licencia MIT heredada del modelo original: permite uso comercial, pero conviene revisar el repositorio original para condiciones adicionales.
- Dependencia de hardware Apple Silicon; no ejecutable directamente en GPUs NVIDIA ni en entornos x86.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/GIST-Embedding-v0-mlx-6bit
- Modelo base: https://huggingface.co/avsolatorio/GIST-Embedding-v0
- Versión 8 bits: https://huggingface.co/Tiendat88/GIST-Embedding-v0-mlx-8bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

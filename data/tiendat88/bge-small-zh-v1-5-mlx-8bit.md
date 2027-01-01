# Tiendat88/bge-small-zh-v1.5-mlx-8bit

## Resumen

`Tiendat88/bge-small-zh-v1.5-mlx-8bit` es una cuantización de 8 bits en formato MLX del modelo de embeddings de frases `BAAI/bge-small-zh-v1.5`, desarrollada por el usuario Tiendat88 como conversión comunitaria y no afiliada a los autores originales. Está orientada a búsqueda semántica y recuperación de texto en chino sobre Apple Silicon (Mac con chip Apple), ejecutándose con la librería `mlx-embeddings`.

El modelo resuelve el problema de generar representaciones vectoriales densas para similitud de frases y recuperación, reduciendo el tamaño del modelo original de 96 MB a 25 MB mediante cuantización de 8 bits, con una pérdida mínima de calidad: la similitud coseno media con la versión original es de 0.9995. Emplea una arquitectura BERT base y vectores de 512 dimensiones extraídos del token CLS.

Su relevancia ahora radica en que permite desplegar un modelo de embeddings en chino completamente en local y en hardware Apple con muy poca huella de memoria, manteniendo prácticamente idéntico el rendimiento del modelo original en tareas de recuperación (XQuAD zh nDCG@10 de 90.5 frente a 90.4 de la versión original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, basado en BAAI/bge-small-zh-v1.5) |
| Parametros totales | no disponible (no verificado; el recuento del repo no es fiable) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la evaluación) |
| Tipos de cuantizacion | 8-bit (MLX); existe también una variante de 6 bits del mismo autor |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantización a 8 bits en formato MLX del modelo original `BAAI/bge-small-zh-v1.5`, que emplea una arquitectura BERT con encoders transformer. La conversión fue realizada por la comunidad con la librería `mlx-embeddings`, orientada a la ejecución en chips Apple. No se dispone en la información proporcionada de detalles sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF/DPO). Se indica que los detalles de entrenamiento, limitaciones y citación deben consultarse en la model card de `BAAI/bge-small-zh-v1.5`.

Una innovación técnica destacable de esta conversión es el tamaño reducido: 25 MB frente a los 96 MB del modelo original. Además, el autor advierte de un detalle de implementación relevante: el modelo utiliza el vector del primer token (CLS) para generar el embedding, por lo que no debe usarse la salida `text_embeds` de la librería, que aplica mean-pooling y daría resultados diferentes. La similitud coseno media con la versión original es de 0.9995.

## Capacidades

- Generación de embeddings de frases para similitud semántica y búsqueda de texto por significado.
- Recuperación de documentos en chino mediante similitud coseno entre vectores normalizados.
- Extracción de representaciones vectoriales de 512 dimensiones (CLS) para frases y documentos.
- Procesamiento multilingüe limitado: únicamente chino (zh).
- Ejecución local optimizada para Apple Silicon mediante MLX.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso; es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en aplicaciones locales para usuarios de Mac con chip Apple: el modelo genera embeddings en 25 MB de disco y permite indexar y consultar un corpus en chino sin conexión a servicios en la nube.
- Recuperación de documentos en un corpus chino: con una ventana de 512 tokens y nDCG@10 de 90.5 en XQuAD zh, puede usarse como primer filtro de recuperación en un sistema RAG para textos en chino.
- Sistemas RAG (generación aumentada por recuperación) en chino: actúa como recuperador dentro de un pipeline donde un LLM genera la respuesta final, aprovechando su bajo consumo de memoria y la ejecución en hardware Apple.
- Deduplicación y agrupación de textos: comparando los embeddings normalizados se pueden detectar documentos o frases casi duplicados en corpus chinos.
- Clasificación y clustering de textos semánticos: la similitud coseno entre embeddings permite agrupar documentos por tema o clasificarlos con etiquetas predefinidas.
- Búsqueda por similitud en una base de datos vectorial: integrarlo en un sistema de vecinos más cercanos (ANN) para recomendaciones o búsquedas dentro de la aplicación, con la limitación de que solo mide calidad en chino.

## Benchmarks y rendimiento

| Modelo | Tamaño | XQuAD zh nDCG@10 ↑ | Ecom nDCG@10 ↑ | Coseno con el original ↑ |
|---|---|---|---|---|
| Original (BAAI/bge-small-zh-v1.5) | 96 MB | 90.4 | 87.4 | – |
| 8-bit (este modelo) | 25 MB | 90.5 | 87.3 | 0.9995 |
| 6-bit (del mismo autor) | 20 MB | 90.5 | 87.1 | 0.9940 |

Notas de la evaluación: XQuAD zh contiene 600 consultas sobre 240 documentos; Ecom contiene 400 consultas sobre 2.000 documentos muestreados de un corpus de 100.902. Los corpus marcados como muestreados dan puntuaciones más altas que sobre el corpus completo, por lo que estos resultados no son comparables con tablas de clasificación públicas. Los textos se truncaron a 512 tokens y solo se midió en chino.

## Requisitos de hardware

- El modelo ocupa 25 MB en disco (cuantización a 8 bits), un tamaño apto para Mac con chip Apple y para ejecución en MLX.
- No se dispone de datos específicos de VRAM estimada ni de throughput en la información proporcionada.
- Puede ejecutarse en chips Apple (Apple Silicon) mediante `mlx-embeddings`; no se indican porque no se especifican opciones fuera de MLX.
- Opciones de despliegue: `mlx-embeddings` (única librería indicada); no se dispone de información sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento (XQuAD zh nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/bge-small-zh-v1.5-mlx-8bit | 25 MB (8-bit) | 512 tokens | 90.5 | MIT | Hugging Face (MLX) |
| BAAI/bge-small-zh-v1.5 (original) | 96 MB | 512 tokens | 90.4 | MIT | Hugging Face |
| Tiendat88/bge-small-zh-v1.5-mlx-6bit | 20 MB (6-bit) | 512 tokens | 90.5 | MIT | Hugging Face (MLX) |

No se dispone de información sobre otros modelos comparables externos a la información proporcionada.

## Limitaciones y advertencias

- Solo mide calidad en chino; no hay datos de rendimiento en otros idiomas, a pesar de que la arquitectura BERT subyacente es multilingüe.
- Los resultados de benchmark proceden de corpus muestreados (Ecom), por lo que no son comparables con tablas de clasificación públicas.
- El autor advierte de que debe usarse el vector del token CLS; usar `text_embeds` de la librería (que aplica mean-pooling) produce resultados distintos.
- Es una conversión comunitaria no afiliada a los autores originales, con 0 descargas y 0 likes en el momento de la información.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La ventana de contexto está limitada a 512 tokens, lo que limita documentos largos a menos que se trunquen.
- Riesgo de sesgos y alucinaciones no documentado en la información proporcionada; debe consultarse la model card del modelo base.
- Licencia MIT, según el modelo original, permisible para uso comercial, aunque no se detallan restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/bge-small-zh-v1.5-mlx-8bit
- Modelo base original: https://huggingface.co/BAAI/bge-small-zh-v1.5
- Variante 6-bit: https://huggingface.co/Tiendat88/bge-small-zh-v1.5-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

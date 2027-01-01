# Tiendat88/BERTA-mlx-6bit

## Resumen

BERTA-mlx-6bit es una cuantización a 6 bits en formato MLX del modelo de embeddings BERTA (sergeyzh/BERTA), realizada por el usuario Tiendat88 como conversión comunitaria no afiliada a los autores originales. Su propósito es ejecutar búsqueda semántica y similitud de frases en chips Apple Silicon mediante la librería mlx-embeddings, reduciendo el peso del repositorio a aproximadamente 104 MB y 0,1 GB de tamaño total.

El modelo base BERTA es un encoder de tipo BERT orientado a la generación de embeddings de frases con soporte de instrucciones de prefijo (`search_query:` y `search_document:`), entrenado para ruso e inglés. La conversión a 6 bits mantiene una similitud coseno de 0,9991 con el modelo original y unos resultados prácticamente idénticos en las pruebas de recuperación en ruso incluidas en la model card (XQuAD ru y RuBQ).

Es relevante porque permite desplegar un recuperador semántico multilingüe en Mac sin GPU dedicada, con una huella de memoria mínima y una API de inferencia sencilla basada en MLX. No obstante, se trata de un artefacto recién publicado, sin descargas ni validación externa, y la información disponible sobre su arquitectura y entrenamiento proviene únicamente del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (heredada de sergeyzh/BERTA); detalles internos no disponibles |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado aplicado en los ejemplos de uso) |
| Tipos de cuantizacion | 6 bits en formato MLX |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de BERTA más allá de la etiqueta `bert` y de la referencia al modelo base sergeyzh/BERTA. El artefacto aquí publicado es una cuantización a 6 bits de esos pesos, pensada para MLX, la librería de cómputo tensorial de Apple, y consumida mediante mlx-embeddings. El pool utilizdo en los ejemplos es mean pooling sobre los estados ocultos, normalizado posteriormente con norma L2, lo que produce vectores de frase comparables por producto escalar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO ni innovaciones técnicas específicas del modelo original. La model card remite a la página de sergeyzh/BERTA para los detalles de entrenamiento, limitaciones y citación. La única información técnica aportada por la conversión es el proceso de cuantización a 6 bits y la medición de similitud coseno frente al original (0,9991).

## Capacidades

- Generación de embeddings de frases para similitud semántica y búsqueda de texto por significado.
- Soporte de prefijos instructivos `search_query:` y `search_document:` en los textos de entrada.
- Recuperación documental y ranking de documentos por relevancia semántica.
- Multilingüe limitado a ruso e inglés.
- Pooling de tipo mean sobre tokens con normalización L2 (según el ejemplo de uso).
- Ejecución en Apple Silicon mediante MLX, sin dependencia de CUDA.
- No dispone de tool calling, agentes, generación de texto libre, visión ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica local en macOS: indexar documentos en ruso o inglés con prefijo `search_document:` y consultar con `search_query:`, comparando embeddings por producto escalar; el peso de 104 MB permite tener el índice y el modelo residentes en memoria en portátiles Apple.
- Recuperación aumentada (RAG) en aplicaciones de escritorio: usar el modelo como retriever en un pipeline local sobre Apple Silicon, generando embeddings de los fragmentos de una base de conocimiento y recuperando los más relevantes antes de pasarlos a un LM.
- Deduplicación de contenido y agrupamiento de textos: calcular embeddings de publicaciones, tickets o noticias y agrupar por similitud coseno para eliminar duplicados o clasificar por temas.
- Motor de recomendación de artículos similares: almacenar embeddings de todos los documentos y recomendar los vecinos más cercanos a la consulta o al documento leído.
- Filtrado de spam o contenido repetido en foros bilingües ruso/inglés: comparar mensajes entrantes contra embeddings de referencia de mensajes legítimos o ya vistos.
- Prototipado rápido de asistentes de búsqueda en Mac: validar la calidad de un buscador semántico en local antes de desplegarlo en servidor, gracias a la API sencilla de mlx-embeddings y al tamaño reducido del modelo.

## Benchmarks y rendimiento

La model card reporta resultados de recuperación solo en ruso, con los textos truncados a 512 tokens. Los valores de RuBQ corresponden a un corpus muestreado (2.000 documentos de 56.826), por lo que no son comparables con los de la búsqueda sobre el corpus completo.

| Modelo | Tamano | XQuAD ru nDCG@10 | RuBQ nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (sergeyzh/BERTA) | 513 MB | 94,7 | 92,3 | – |
| BERTA-mlx-8bit | 137 MB | 94,7 | 92,3 | 0,9999 |
| BERTA-mlx-6bit | 104 MB | 94,9 | 92,2 | 0,9991 |

Detalles de la evaluación: XQuAD ru con 600 preguntas sobre 240 documentos; RuBQ con 400 preguntas sobre 2.000 documentos muestreados de 56.826. No se han publicado resultados en inglés ni en benchmarks generales (MMLU, HumanEval, GSM8K, etc.), ya que el modelo no realiza tareas generativas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: entorno a 104 MB de pesos, más los tensores de activación de la ventana de 512 tokens; el consumo total dependerá del tamaño del lote y no se ha publicado una medición concreta.
- GPU recomendadas: chips Apple Silicon (serie M) con soporte MLX; es el único entorno previsto por la librería mlx.
- Cabe con holgura en cualquier Mac con Apple Silicon y también en GPUs consumer muy modestas si se portase el formato, aunque el repo no ofrece ese soporte.
- Opciones de despliegue: mlx-embeddings con `mlx.core`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | XQuAD ru nDCG@10 | RuBQ nDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BERTA-mlx-6bit | 104 MB | 512 tokens | 94,9 | 92,2 | MIT | MLX (Apple Silicon) |
| BERTA-mlx-8bit | 137 MB | 512 tokens | 94,7 | 92,3 | MIT | MLX (Apple Silicon) |
| sergeyzh/BERTA (original) | 513 MB | 512 tokens | 94,7 | 92,3 | MIT | Safetensors, librerías estándar |
| Otros encoders bilingües ruso/inglés | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La pérdida de precisión del 6-bit frente al original es de 0,1 puntos en RuBQ y ligeramente positiva en XQuAD ru (94,9 frente a 94,7), con similitud coseno de 0,9991, por lo que la compresión apenas degrada la recuperación en las pruebas disponibles.

## Limitaciones y advertencias

- Artículo recién publicado (0 descargas y 0 likes), sin validación externa; se trata de una conversión comunitaria no avalada por los autores de BERTA.
- Solo se ha evaluado la recuperación en ruso; no hay medidas en inglés ni datos de sesgo.
- La ventana de contexto efectiva se limita a 512 tokens por truncado, lo que invalida documentos largos sin fragmentación previa.
- Los resultados de RuBQ proceden de un corpus muestreado y no son comparables con los rankings publicados sobre el corpus completo.
- La cuantización introduce una deriva mínima (coseno 0,9991) que puede afectar a umbrales de similitud muy ajustados.
- Depende exclusivamente de MLX; no es desplegable con las pilas habituales de servidor (vLLM, TGI, llama.cpp) sin conversión adicional.
- La licencia MIT permite uso comercial, pero se remite a sergeyzh/BERTA para las limitaciones y términos de citación del modelo original.
- El recuento de parámetros del repositorio no está verificado, por lo que no deben inferirse tamaños de modelo ni requisitos de memoria a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/BERTA-mlx-6bit
- Modelo original: https://huggingface.co/sergeyzh/BERTA
- Versión 8-bit del mismo autor: https://huggingface.co/Tiendat88/BERTA-mlx-8bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

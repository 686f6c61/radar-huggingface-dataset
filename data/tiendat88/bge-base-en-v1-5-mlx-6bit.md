# Tiendat88/bge-base-en-v1.5-mlx-6bit

## Resumen

`Tiendat88/bge-base-en-v1.5-mlx-6bit` es una cuantización de 6 bits del modelo de embeddings `BAAI/bge-base-en-v1.5`, creada por el usuario comunitario Tiendat88 y empaquetada en el formato MLX para su ejecución sobre chips de Apple Silicon. El modelo base es un transformer tipo BERT entrenado con el objetivo de similitud de frases, pensado para recuperación semántica de pasajes en inglés mediante búsqueda por vectores densos.

La conversión reduce el tamaño del artefacto de aproximadamente 438 MB (pesos originales en fp32) a 89 MB, manteniendo una correlación de coseno de 0,9986 con el modelo original. Es una pieza relevante para desarrolladores que despliegan pipelines de búsqueda semántica en local sobre portátiles Mac sin GPU dedicada, utilizable a través de la librería `mlx-embeddings`.

El repositorio no tiene descargas ni likes y no está afiliado a los autores originales de BGE (Beijing Academy of Artificial Intelligence / BAAI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (modelo de embeddings) |
| Parametros totales | 109 millones (modelo base BGE-base-en-v1.5; no verificado en este repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo base `BAAI/bge-base-en-v1.5` es un transformer encoder tipo BERT de tamaño base, entrenado con objetivos de aprendijaze contrastivo y de similitud de frases sobre datasets de pares (pregunta, pasaje) y datos de recuperación en inglés. No se dispone en la información proporcionada de la composición exacta del dataset de entrenamiento original ni del número de pasos o tokens; deben consultarse en la model card de BAAI.

La cuantización a 6 bits ha sido realizada por la comunidad con la librería MLX, que aprovecha los kernels específicos de Apple Silicon (unified memory). El README advierte de un detalle de arquitectura importante: este modelo produce embeddings tomando el token CLS (`input_ids[:, 0]`), no mediante el campo `text_embeds` de `mlx-embeddings`, que aplica mean pooling y produce resultados distintos. Los vectores deben normalizarse con norma L2 antes de calcular similitudes.

## Capacidades

- Generación de embeddings densos de texto en inglés para similitud semántica.
- Búsqueda y recuperación de pasajes por pertinencia semántica.
- Clasificación por similitud (textual entailment ligero, duplicados, recomendación).
- Agrupación y deduplicación de documentos largos troceados.
- Soporte de queries con prefijo recomendado (`Represent this sentence for searching relevant passages: `), tal como muestra el ejemplo del autor.
- Longitud máxima de 512 tokens por fragmento.
- No implementa tool calling, agentes ni razonamiento multi-paso (es un encoder, no un decoder generativo).

## Casos de uso

- Búsqueda semántica local en aplicaciones de escritorio para macOS: la versión de 6 bits (89 MB) permite indexar y consultar un corpus privado sin salir del portátil, aprovechando la memoria unificada de los chips M-series.
- Chatbot RAG sobre documentación interna en inglés: los embeddings sirven como mecanismo de recuperación de pasajes con 512 tokens de ventana; el modelo es adecuado por su baja huella y su fidelidad frente al original (0,9986 de coseno).
- Deduplicación y clustering de tickets de soporte: agrupar mensajes en inglés por similitud de CLS permite consolidar incidencias repetidas.
- Recomendación de artículos o noticias: generar un índice vectorial con los embeddings y recuperar los 10 vecinos más cercanos.
- Filtros de moderación y detección de duplicados en pipelines de ingesta: la cuantización permite mantener el modelo precargado en memoria en modelos pequeños.
- Evaluación rápida de pipelines RAG en entornos de desarrollo sin GPU dedicada: integrar el modelo en un script de Python con `mlx-embeddings` y medir nDCG sobre un conjunto propio.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card corresponden a la propia conversión, medidos en un inglés y con un subconjunto de datos (XQuAD en: 600 queries sobre 240 pasajes; SciFact: 300 queries sobre una muestra de 2.000 abstracts de un corpus de 5.183). No son comparables con leaderboards oficiales.

| Modelo | Tamaño | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (BGE-base-en-v1.5) | 438 MB | 96,1 | 82,5 | – |
| MLX 8-bit | 116 MB | 96,1 | 82,6 | 0,9999 |
| MLX 6-bit | 89 MB | 96,2 | 82,0 | 0,9986 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otras tareas generativas porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa 89 MB; en Apple Silicon la memoria se comparte con el sistema (unified memory). En una GPU tradicional el requisito sería mínimo, pero MLX está optimizado para Apple Silicon.
- GPU recomendadas: cualquier chip Apple M1/M2/M3/M4 o superior; no está orientado a NVIDIA/AMD.
- Cabe en cualquier Mac con al menos 8 GB de RAM.
- Opciones de despliegue: librería `mlx-embeddings` (script Python de ejemplo en la model card). No hay integración directa documentada con Ollama, llama.cpp, vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles. Dado el tamaño (89 MB), se espera inferencia de milisegundos a decenas de milisegundos por lote en Apple Silicon, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Tipo |
|---|---|---|---|---|---|
| BGE-base-en-v1.5 (original) | 109 M | 512 | MIT | Hugging Face | Embeddings |
| BGE-base-en-v1.5 MLX 8-bit | 109 M | 512 | MIT | Hugging Face (Tiendat88) | Embeddings |
| BGE-large-en-v1.5 | 335 M | 512 | MIT | Hugging Face | Embeddings |
| EmbeddingGemma-300M (referencia) | 300 M | 2.048 | Gemma | Hugging Face | Embeddings |

El modelo 6-bit es la variante más pequeña del mismo backbone y la única pensada exclusivamente para Apple Silicon; su ventaja frente al original es el tamaño (89 MB frente a 438 MB) a cambio de una pérdida mínima en la similitud de pares.

## Limitaciones y advertencias

- Solo inglés: no está entrenado ni medido en castellano ni en otros idiomas; su uso directo en español puede dar resultados pobres.
- Longitud máxima de 512 tokens por fragmento: documentos largos requieren troceado y agregación posterior.
- No debe usarse `text_embeds` de `mlx-embeddings`, que aplica mean pooling; el índice debe construirse con CLS y normalización L2.
- Riesgo de alucinación nulo (no genera texto), pero sí de sesgo en los embeddings heredado del corpus de entrenamiento de BAAI.
- Licencia MIT: uso comercial permitido según la model card, pero conviene revisar la model card original de BGE por condiciones adicionales esporádicas.
- Repositorio comunitario sin afiliación con BAAI: no hay garantía de mantenimiento ni de reproducibilidad de los pesos cuantizados.
- No hay benchmark en inglés más allá de los dos subconjuntos indicados, y ninguno en idiomas distintos del inglés.
- El modelo no soporta generación de código, tool calling ni agentes; es exclusivamente un encoder de embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/bge-base-en-v1.5-mlx-6bit
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Variante 8-bit del mismo autor: https://huggingface.co/Tiendat88/bge-base-en-v1.5-mlx-8bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
- Repositorio MLX de Apple: https://github.com/ml-explore/mlx

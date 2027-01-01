# Tiendat88/GIST-small-Embedding-v0-mlx-8bit

## Resumen

GIST-small-Embedding-v0-mlx-8bit es una cuantización de 8 bits en formato MLX del modelo de embeddings de frases avsolatorio/GIST-small-Embedding-v0, publicada por el usuario Tiendat88 como conversión comunitaria no afiliada a los autores originales. Se distribuye como un repositorio de aproximadamente 36 MB (frente a los 133 MB del modelo original) y está pensada para ejecutar búsqueda semántica y cálculo de similitud de frases sobre chips de Apple con la librería mlx-embeddings.

El modelo resuelve la tarea de sentence-similarity: transforma textos en vectores normalizados de 512 tokens de longitud máxima, usando el token CLS (primero) como representación de la frase, en lugar del pooling por media que aplica por defecto la librería. Está entrenado y evaluado únicamente en inglés. Su relevancia práctica radica en que permite desplegar un encoder BERT pequeño para recuperación semántica en portátiles Apple Silicon sin GPU dedicada, con una pérdida mínima de calidad respecto al original (0,9999 de similitud coseno).

La información disponible es escasa: el repositorio tiene 0 descargas y 0 likes, el tamaño del repo aparece como 0.0 GB en los metadatos de Hugging Face (el autor indica 36 MB en la model card) y no se publican detalles del proceso de entrenamiento del modelo base más allá de la referencia a su model card original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), según el tag del repositorio |
| Parametros totales | No disponible (el autor no indica recuento; el tag base_model apunta a GIST-small-Embedding-v0) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncation_enabled, max_length=512 en el ejemplo de uso) |
| Tipos de cuantizacion | 8-bit (existe también una versión 6-bit publicada por el mismo autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo BERT cuantizado a 8 bits en el formato de pesos MLX, derivado de avsolatorio/GIST-small-Embedding-v0. La model card especifica que la representación de frase se obtiene del token CLS (índice 0 del last_hidden_state), y advierte explícitamente de que no debe usarse el campo text_embeds de mlx-embeddings, porque esa librería aplica mean-pooling sobre esta arquitectura y eso alteraría el comportamiento esperado. Los vectores se normalizan con norma L2 para calcular similitud coseno.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO ni innovaciones técnicas del modelo base. La model card remite a la página de avsolatorio/GIST-small-Embedding-v0 para los detalles de entrenamiento, limitaciones y citación. La única innovación documentada en esta conversión es el propio proceso de cuantización a 8 bits en MLX, que preserva una similitud coseno de 0,9999 frente a los pesos originales.

## Capacidades

- Generación de embeddings de frases para similitud semántica y búsqueda de texto por significado (pipeline sentence-similarity).
- Recuperación de documentos y ranking por similitud coseno entre consulta y pasajes.
- Codificación de hasta 512 tokens por texto, con truncado.
- Salida de vectores normalizados L2 (float32 en el ejemplo de la model card).
- Ejecución en Apple Silicon mediante mlx-embeddings.
- Capacidad multilingüe: limitada al inglés; no se ha medido ni documentado soporte para otros idiomas.
- Tool calling, agentes o modos de razonamiento: no disponibles (es un encoder de embeddings, no un modelo generativo).

## Casos de uso

- Búsqueda semántica local en un Mac: indexar documentos con embed() y consultar por similitud coseno; el modelo de 36 MB corre en CPU/GPU de Apple Silicon sin dependencias pesadas y con latencia baja.
- Recuperación aumentada (RAG) en aplicaciones de escritorio: generar embeddings de chunks de 512 tokens para un índice vectorial local y recuperar contextos relevantes antes de pasarlos a un LLM, aprovechando que el modelo cabalga en Apple Silicon junto al generador.
- Deduplicación y agrupación de textos: comparar embeddings de titulares, tickets o entradas de base de datos para detectar duplicados o clústeres temáticos por similitud coseno.
- Clasificación zero-shot por prototipos: calcular embeddings de etiquetas y de documentos y asignar la clase más cercana, útil en triaje de correos o categorización de reseñas en inglés.
- Filtrado de contenido en pipelines de datos: puntuar pares (consulta, documento) para descartar resultados irrelevantes antes de un reranking más costoso.
- Evaluación de calidad de recuperación en experimentos: usar el modelo como referencia ligera para medir nDCG@10 en conjuntos como XQuAD o SciFact en inglés, con las advertencias de muestreo de la model card.

## Benchmarks y rendimiento

La model card del autor publica resultados del proceso de cuantización (medidos en inglés, textos truncados a 512 tokens; XQuAD en: 600 consultas sobre 240 documentos; SciFact: 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183). El autor advierte de que los corpus muestreados dan puntuaciones más altas que el corpus completo y no son comparables con tablas de ranking públicas.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| GIST-small-Embedding-v0 (original) | 133 MB | 96,2 | 79,6 | – |
| GIST-small-Embedding-v0-mlx-8bit | 36 MB | 96,2 | 79,5 | 0,9999 |
| GIST-small-Embedding-v0-mlx-6bit | 27 MB | 96,2 | 79,2 | 0,9992 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica de forma explícita; el autor señala un tamaño de repositorio de 36 MB para los pesos en 8 bits, por lo que la memoria necesaria en inferencia es pequeña (los pesos más las activaciones de un encoder pequeño con secuencias de hasta 512 tokens).
- GPU recomendadas: chips de Apple Silicon (serie M), único entorno soportado por la librería MLX.
- GPU de consumo: no aplica a CUDA; no se documenta ejecución en GPU NVIDIA, AMD ni en CPU genérica mediante esta conversión.
- Opciones de despliegue: mlx-embeddings (load() y AutoTokenizer de transformers); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GIST-small-Embedding-v0 (original) | 133 MB | 512 tokens | XQuAD en 96,2 / SciFact 79,6 | MIT | Hugging Face (avsolatorio) |
| GIST-small-Embedding-v0-mlx-8bit | 36 MB | 512 tokens | XQuAD en 96,2 / SciFact 79,5 | MIT | Hugging Face (Tiendat88) |
| GIST-small-Embedding-v0-mlx-6bit | 27 MB | 512 tokens | XQuAD en 96,2 / SciFact 79,2 | MIT | Hugging Face (Tiendat88) |

No se dispone en la información proporcionada de comparativas con otros modelos de embeddings de tamaño similar.

## Limitaciones y advertencias

- Conversión comunitaria no oficial: no está afiliada a los autores originales; no hay garantía de mantenimiento (0 descargas y 0 likes en el momento de la ficha).
- Solo inglés: no se ha medido ni documentado el rendimiento en otros idiomas.
- Truncado a 512 tokens: textos más largos pierden información; no hay mecanismo de ventana deslizante documentado.
- Pooling CLS obligatorio: usar el text_embeds de mlx-embeddings (mean-pooling) produce embeddings incorrectos para este modelo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de falsos positivos en similitud semántica; los umbrales de coseno deben calibrarse por tarea.
- Sesgos: no disponibles en la información proporcionada; se remite a la model card del modelo base.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar las condiciones documentadas en el modelo original.
- Resultados de benchmarks sobre corpus muestreados: no son comparables con tablas de ranking públicas, según advierte el propio autor.
- Tamaño del repo en metadatos (0.0 GB) incoherente con el tamaño declarado en la model card (36 MB); el autor indica 36 MB.
- Dependencia exclusiva de mlx-embeddings y hardware Apple Silicon; no hay alternativas de despliegue documentadas.

## Enlaces

- https://huggingface.co/Tiendat88/GIST-small-Embedding-v0-mlx-8bit
- https://huggingface.co/avsolatorio/GIST-small-Embedding-v0
- https://huggingface.co/Tiendat88/GIST-small-Embedding-v0-mlx-6bit
- https://github.com/Blaizzy/mlx-embeddings

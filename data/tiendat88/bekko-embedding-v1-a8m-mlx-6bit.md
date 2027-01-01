# Tiendat88/bekko-embedding-v1-a8m-mlx-6bit

## Resumen

`Tiendat88/bekko-embedding-v1-a8m-mlx-6bit` es una cuantizacion de 6 bits en formato MLX del modelo de embeddings `hotchpotch/bekko-embedding-v1-a8m`, orientada a busqueda semantica sobre chips Apple Silicon mediante la libreria `mlx-embeddings`. Se trata de una conversion comunitaria, no publicada por los autores originales del modelo base, con un tamano de repositorio de 0,1 GB (93 MB segun la model card).

El modelo resuelve casos de similitud de frases y recuperacion semantica: transforma textos en vectores normalizados que pueden compararse por producto escalar o distancia coseno. La arquitectura declarada en los metadatos del repositorio es ModernBERT, con pipeline `sentence-similarity` y licencia MIT heredada del modelo base.

Su relevancia ahora es practica: permite ejecutar un modelo de embeddings de 212 MB en Mac con chip Apple con apenas 93 MB de pesos, con una perdida minima de calidad respecto al original segun las mediciones del autor de la conversion (nDCG@10 de 97,8 en XQuAD en frente a 97,7 del original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en los ejemplos de uso de la model card; no se declara una longitud nativa distinta |
| Tipos de cuantizacion | 6 bits en formato MLX (existe tambien una variante 8 bits del mismo autor) |
| Idiomas soportados | multilingue (etiqueta `multilingual`); las evaluaciones publicadas solo cubren ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizacion MLX) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos es ModernBERT, un encoder de tipo transformer moderno optimizado para eficiencia en secuencias de hasta varios miles de tokens, aunque en esta conversion los ejemplos de uso truncan a 512 tokens. El modelo produce representaciones por token y aplica mean pooling, que segun la model card ya viene integrado en la libreria `mlx-embeddings`. La salida se normaliza L2 para permitir comparacion cosena.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del modelo base en la informacion proporcionada. Los detalles de entrenamiento, limites y citacion remiten al repositorio original `hotchpotch/bekko-embedding-v1-a8m`. Esta version concreta es una conversion comunitaria a 6 bits mediante cuantizacion MLX, sin reentrenamiento; el autor documenta una correlacion cosena de 0,9861 con el modelo original.

## Capacidades

- Generacion de embeddings de frases y documentos para busqueda semantica y similitud textual.
- Mean pooling integrado en la libreria y normalizacion L2 de los vectores resultantes.
- Recuperacion semantica multilingue (etiqueta declarada `multilingual`), aunque la evaluacion publicada solo cubre ingles.
- Ejecucion nativa en Apple Silicon mediante `mlx-embeddings` y `mlx.core`.
- Integracion con tokenizadores de Hugging Face (`AutoTokenizer`) y tensores NumPy (`return_tensors="np"`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en aplicaciones de escritorio para macOS: indexar documentos locales y recuperar los mas relevantes por similitud cosena, aprovechando la ejecucion en chip Apple sin dependencias de GPU NVIDIA.
- RAG ligero en portatiles Apple: generar embeddings de chunks de hasta 512 tokens para alimentar un indice vectorial local antes de pasar los resultados a un modelo generativo.
- Deduplicacion de contenido: comparar pares de textos y filtrar duplicados o casi duplicados mediante umbral de similitud cosena sobre vectores normalizados.
- Recomendacion de articulos o preguntas frecuentes: dado un texto de consulta, recuperar los elementos mas proximos de un catalogo de 240 a 2.000 documentos, rango en el que el autor reporta sus evaluaciones.
- Clasificacion zero-shot por prototipos: construir embeddings de etiquetas descriptivas y asignar cada documento a la etiqueta mas cercana sin entrenamiento adicional.
- Filtrado previo en pipelines de atencion al cliente: clusterizar consultas entrantes por similitud semantica para enrutarlas a colas especializadas antes de invocar un LLM.
- Prototipado en investigacion: experimentar con recuperacion densa en entornos de desarrollo sobre Mac sin infraestructura GPU, con un modelo de 93 MB que cabe holgadamente en memoria unificada.

## Benchmarks y rendimiento

La model card del autor de la conversion publica las siguientes mediciones (solo ingles, textos truncados a 512 tokens, corpus muestreados):

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Similitud cosena con el original |
|---|---|---|---|---|
| Original | 212 MB | 97,7 | 78,4 | – |
| MLX 8-bit | 119 MB | 97,7 | 78,5 | 0,9983 |
| MLX 6-bit (este) | 93 MB | 97,8 | 79,0 | 0,9861 |

Notas del autor: XQuAD en se midio con 600 consultas sobre 240 documentos; SciFact, con 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183. Al ser corpus reducidos, las puntuaciones son superiores a las del corpus completo y no son comparables con tablas de leaderboards. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: pesos de 93 MB; con tokenizador, overhead de MLX y lotes de inferencia, el consumo tipico de memoria unificada es de unos pocos cientos de MB, por lo que cabe en cualquier Mac con Apple Silicon.
- GPUs recomendadas: hardware Apple Silicon (serie M). No es ejecutable directamente en GPU NVIDIA o AMD mediante MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con chip M y en GPUs integradas con memoria unificada suficiente; no aplica a consumer GPUs NVIDIA con MLX.
- Despliegue: `mlx-embeddings` (libreria indicada por el autor). No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Latencia y throughput: no disponible. Las evaluaciones publicadas no reportan tiempos de inferencia; los corpus de prueba (600 y 300 consultas) sugieren ejecucion en CPU/GPU integrada sin metricas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tiendat88/bekko-embedding-v1-a8m-mlx-6bit` | no disponible (93 MB en 6 bits) | 512 tokens en uso | XQuAD en 97,8 nDCG@10; cosena 0,9861 con el original | MIT | Hugging Face, via `mlx-embeddings` |
| `hotchpotch/bekko-embedding-v1-a8m` (original) | no disponible (212 MB) | 512 tokens en uso | XQuAD en 97,7 nDCG@10 | MIT | Hugging Face |
| `Tiendat88/bekko-embedding-v1-a8m-mlx-8bit` | no disponible (119 MB en 8 bits) | 512 tokens en uso | XQuAD en 97,7 nDCG@10; cosena 0,9983 con el original | MIT | Hugging Face |

La comparativa con modelos de otros autores y arquitecturas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion comunitaria no afiliada a los autores originales; para informacion de entrenamiento, limites y citacion se remite al repositorio base.
- El recuento de parametros no esta verificado; no se debe inferir el tamano del modelo a partir de ese campo ni estimar VRAM en base a el.
- Las evaluaciones publicadas son solo en ingles y sobre corpus muestreados (240 y 2.000 documentos), por lo que las puntuaciones no son comparables con leaderboards ni garantizan calidad en otros idiomas, pese a la etiqueta `multilingual`.
- El truncado a 512 tokens limita la recuperacion de documentos largos; textos mas extensos deben fragmentarse.
- La cuantizacion a 6 bits introduce una deriva respecto al original (cosena 0,9861), menor que en 8 bits; para aplicaciones sensibles a la precision conviene validar con datos propios o usar la version 8 bits.
- Riesgo de alucinacion no aplica como modelo generativo, pero si el riesgo de recuperaciones espurias cuando las distancias cosena estan cerca de umbrales ambiguos.
- La licencia MIT permite uso comercial con atribucion, pero se recomienda revisar los terminos del modelo base por si contiene condiciones adicionales.
- Dependencia de MLX: no es portable a entornos Linux con GPU NVIDIA sin reconvertir los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/bekko-embedding-v1-a8m-mlx-6bit
- Modelo base: https://huggingface.co/hotchpotch/bekko-embedding-v1-a8m
- Variante MLX 8-bit del mismo autor: https://huggingface.co/Tiendat88/bekko-embedding-v1-a8m-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

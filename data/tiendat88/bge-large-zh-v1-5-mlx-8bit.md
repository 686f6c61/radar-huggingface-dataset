# Tiendat88/bge-large-zh-v1.5-mlx-8bit

## Resumen

Tiendat88/bge-large-zh-v1.5-mlx-8bit es una cuantizacion de 8 bits en formato MLX del modelo de embeddings BAAI/bge-large-zh-v1.5, publicado por el usuario Tiendat88. No es un modelo nuevo: es una conversion comunitaria, no afiliada a los autores originales (BAAI), pensada para ejecutar busqueda semantica en chino sobre Apple Silicon (Mac con chip Apple) mediante la libreria mlx-embeddings.

El modelo resuelve el problema de generar representaciones vectoriales densas de frases y documentos en chino para tareas de recuperacion de informacion, similitud semantica y RAG. Su relevancia radica en el reducido tamano del repositorio (0,3 GB, 346 MB segun la model card) frente a los 1,30 GB del modelo original, y en que, segun la tabla comparativa de la model card, la cuantizacion a 8 bits mantiene practicamente intactas las metricas de recuperacion (nDCG@10 identico en XQuAD zh, 94,1, y 91,5 frente a 91,4 en Ecom) con una similitud coseno de 0,9998 respecto al original.

Se trata de un modelo de embeddings (BERT base, no generativo) con una ventana de trabajo de 512 tokens, orientado exclusivamente al idioma chino y distribuido con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder estilo BERT (tag `bert`), modelo de embeddings |
| Parametros totales | no disponible en la informacion proporcionada (el recuento no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (segun el ejemplo de tokenizacion con `max_length=512`) |
| Tipos de cuantizacion | 8 bits (existe tambien una variante de 6 bits del mismo autor) |
| Idiomas soportados | chino (`zh`) |
| Licencia | MIT |
| Formato de pesos | MLX con safetensors; tamano del repo 0,3 GB (346 MB) |

## Arquitectura y entrenamiento

Es una conversion cuantizada a 8 bits del encoder BERT de BAAI/bge-large-zh-v1.5 para la libreria MLX de Apple. No incorpora entrenamiento adicional: la model card indica que es una conversion comunitaria del modelo original y remite a la ficha de BAAI/bge-large-zh-v1.5 para los detalles de entrenamiento del modelo base.

Detalle de uso relevante: el modelo emplea el vector del primer token (CLS) como embedding, normalizado con norma L2. La model card advierte explicitamente de no utilizar `text_embeds` de la libreria mlx-embeddings, porque aplica mean-pooling sobre esta arquitectura. Los textos se truncan a 512 tokens.

## Capacidades

- Generacion de embeddings de frases y documentos en chino para similitud semantica y recuperacion.
- Busqueda semantica y recuperacion densa (pipeline `sentence-similarity`), con query prefix recomendado en el ejemplo de la model card: "为这个句子生成表示以用于检索相关文章：".
- Calculo de similitud coseno entre consultas y documentos.
- Uso en pipelines RAG y sistemas de recuperacion de informacion.
- No es un modelo generativo: no produce texto, no hace razonamiento, no soporta tool calling ni agentes.
- No soporta vision ni audio.
- Capacidades multilingues limitadas al chino: la model card indica que solo se midio en chino y el idioma declarado es unicamente `zh`.

## Casos de uso

- Busqueda semantica en Mac con Apple Silicon: el modelo se ejecuta con mlx-embeddings y pesa 346 MB, lo que permite indexar y consultar corpus en chino en un Mac sin GPU dedicada, usando el codigo de ejemplo de la model card.
- RAG local sobre documentacion en chino: generar embeddings de fragmentos de hasta 512 tokens para recuperar contextos relevantes antes de pasarlos a un LLM generativo, aprovechando que la cuantizacion a 8 bits conserva la calidad del original (nDCG@10 de 94,1 en XQuAD zh).
- Clasificacion y deduplicacion de textos: comparar coseno entre frases para agrupar articulos, tickets o productos similares en chino, con la ventaja del bajo consumo de memoria.
- Recomendacion de contenidos en e-commerce: la model card evalua el modelo en un escenario Ecom (400 consultas sobre 2.000 documentos de un catalogo de 100.902), un caso realista de recuperacion de productos por consulta en chino.
- Motor de busqueda FAQ dentro de aplicaciones de escritorio en macOS: sustituir la busqueda por palabras clave por similitud vectorial embebiendo la base de preguntas frecuentes.
- Prototipado rapido de evaluaciones de similitud semantica en investigacion: la similitud coseno de 0,9998 frente al original permite usar esta version como sustituto ligero para tests y validaciones en local.
- Despliegue en entornos con poca RAM: el repo ocupa 0,3 GB frente a 1,30 GB del original, adecuado para portatiles y contenedores con memoria limitada.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la tabla comparativa de la model card del autor:

| Modelo | Tamano | XQuAD zh nDCG@10 | Ecom nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| BAAI/bge-large-zh-v1.5 (original) | 1,30 GB | 94,1 | 91,4 | - |
| Tiendat88/bge-large-zh-v1.5-mlx-8bit (este modelo) | 346 MB | 94,1 | 91,5 | 0,9998 |
| Tiendat88/bge-large-zh-v1.5-mlx-6bit | 265 MB | 94,0 | 91,3 | 0,9965 |

Notas del autor: XQuAD zh comprende 600 consultas sobre 240 documentos; Ecom, 400 consultas sobre 2.000 documentos muestreados de un corpus de 100.902. El propio autor advierte de que los corpus muestreados dan puntuaciones artificialmente altas, por lo que estos resultados no son comparables con leaderboards. Los textos se truncan a 512 tokens y solo se midio en chino.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- Tamano en disco: 0,3 GB (346 MB) para los pesos cuantizados a 8 bits.
- VRAM/unified memory estimada para inferencia: no disponible en la informacion proporcionada; es previsiblemente baja dado el tamano de los pesos, pero no se aporta cifra medida.
- Plataforma: orientado a Apple Silicon (Mac con chip Apple), segun la model card; la libreria MLX no esta pensada para GPUs NVIDIA.
- Cabe en hardware de consumo: si, en cualquier Mac con Apple Silicon, al ser el objetivo declarado del formato MLX. No hay datos sobre otros tipos de GPU de consumo.
- Opciones de despliegue: mlx-embeddings (libreria de referencia en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (XQuAD zh nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/bge-large-zh-v1.5-mlx-8bit | 346 MB | 512 tokens | 94,1 | MIT | MLX, solo Apple Silicon |
| BAAI/bge-large-zh-v1.5 (original) | 1,30 GB | 512 tokens | 94,1 | MIT | Universal (transformers, etc.) |
| Tiendat88/bge-large-zh-v1.5-mlx-6bit | 265 MB | 512 tokens | 94,0 | MIT | MLX, solo Apple Silicon |
| Otros modelos de embeddings comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa fiable se limita a las tres variantes documentadas en la model card del propio autor.

## Limitaciones y advertencias

- Conversion comunitaria no afiliada a BAAI; la calidad del modelo subyacente y sus limitaciones se heredan del original (https://huggingface.co/BAAI/bge-large-zh-v1.5).
- Solo chino: no hay evaluacion ni declaracion de soporte multilingue; no usar para otros idiomas sin verificar.
- Ventana limitada a 512 tokens: los documentos y consultas se truncan, lo que afecta a la recuperacion sobre textos largos.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero la recuperacion puede devolver documentos irrelevantes si se consulta en idioma o dominio no medido.
- Las metricas publicadas por el autor (XQuAD zh, Ecom) provienen de corpus muestreados y no son comparables con leaderboards, segun el propio autor.
- Uso incorrecto del pooling: la model card advierte que no debe usarse `text_embeds` de mlx-embeddings (mean-pooling); hay que extraer el token CLS y normalizar L2.
- Dependencia de Apple Silicon: el formato MLX no es directamente utilizable en entornos NVIDIA/CPU con las herramientas habituales; seria necesaria una conversion distinta.
- Licencia MIT igual que el original, sin restricciones comerciales adicionales declaradas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo muy reciente (creado el 2027-01-01) y con poca validacion por la comunidad.
- No hay datos de latencia, throughput ni memoria medida en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/bge-large-zh-v1.5-mlx-8bit
- Variante 6 bits del mismo autor: https://huggingface.co/Tiendat88/bge-large-zh-v1.5-mlx-6bit
- Modelo base original: https://huggingface.co/BAAI/bge-large-zh-v1.5
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

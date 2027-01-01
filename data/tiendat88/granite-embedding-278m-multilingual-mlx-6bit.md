# Tiendat88/granite-embedding-278m-multilingual-mlx-6bit

## Resumen
Tiendat88/granite-embedding-278m-multilingual-mlx-6bit es una conversión comunitaria de 6 bits en formato MLX del modelo de embeddings ibm-granite/granite-embedding-278m-multilingual. Se trata de un modelo de representación de frases (sentence-similarity) orientado a búsqueda semántica y recuperación de información, ejecutable sobre Apple Silicon mediante la librería mlx-embeddings, con un tamaño de repositorio de 226 MB (0,2 GB).

El modelo base es un XLM-RoBERTa de 278 millones de parámetros desarrollado por IBM y adaptado para la tarea de embeddings multilingües. Esta versión cuantiza sus pesos a 6 bits usando MLX, reduciendo el tamaño desde los 556 MB de la versión original hasta los 226 MB, con una correlación coseno de 0,9991 respecto a la versión sin cuantizar.

Es relevante para desarrolladores que quieran desplegar búsqueda semántica en Mac con chips Apple de forma local y privada, sin depender de APIs externas, manteniendo un rendimiento muy cercano al modelo original. La conversión es comunitaria y no está afiliada a los autores originales; la licencia es Apache 2.0, igual que el modelo base.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, basado en RoBERTa) |
| Parámetros totales | 278 millones (según nombre del modelo base; recuento no verificado) |
| Parámetros activos | No aplicable (no es MoE) |
| Longitud de contexto | 512 tokens (según los textos de evaluación; la propia model card recomienda truncado a 512) |
| Tipos de cuantización | 6 bits (MLX); existe versión 8 bits y versión original sin cuantizar |
| Idiomas soportados | en, ar, cs, de, es, fr, it, ja, ko, nl, pt, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo base es un XLM-RoBERTa multilingüe de 278 millones de parámetros, utilizado para generar embeddings de texto a nivel de frase y段落. La versión publicada aquí es una cuantización de 6 bits en formato MLX, pensada para ejecutarse en Apple Silicon a través de la librería mlx-embeddings.

Detalle importante de uso: esta arquitectura utiliza el vector del token CLS (primer token) como embedding de la secuencia, no la media de tokens. La model card advierte explícitamente de no usar el `text_embeds` de la librería, que aplica mean-pooling, porque ese comportamiento no corresponde al modelo. La normalización L2 se aplica tras extraer el CLS. Los detalles completos de entrenamiento (datos, tokens, técnicas de contraste o destilación) no están disponibles en la información proporcionada y se remiten a la model card de ibm-granite/granite-embedding-278m-multilingual.

## Capacidades
- Generación de embeddings de texto para similitud semántica (pipeline sentence-similarity).
- Búsqueda semántica y recuperación de información multilingüe en 12 idiomas (inglés, árabe, checo, alemán, español, francés, italiano, japonés, coreano, neerlandés, portugués y chino).
- Cálculo de similitud coseno entre consultas y documentos para ranking de relevancia.
- Truncado de textos a 512 tokens para encajar en la ventana del modelo.
- Extracción de vectores CLS normalizados con L2, según la implementación de referencia.
- No incluye tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo estrictamente de embeddings.
- No dispone de modo de pensamiento ni capacidad de visión o audio.
- Ejecución local en Apple Silicon mediante mlx-embeddings.

## Casos de uso
- Búsqueda semántica local en Mac: indexar artículos o normativa y responder consultas por similitud coseno sin enviar datos a la nube, aprovechando el tamaño reducido de 226 MB para llevarlo en portátiles Apple Silicon.
- Recuperación aumentada (RAG) en pipelines propios: usar los embeddings como primer escalón de un sistema RAG multilingüe, con truncado a 512 tokens y filtrado por relevancia antes de pasar los fragmentos a un modelo generativo.
- Búsqueda legal en español y otros idiomas: la evaluación del autor en árabe no aplica aquí, pero el modelo cubre español y portugués; sirve para consultas sobre legislación o contratos con normalización L2 y similitud coseno.
- Atención al cliente con base de conocimiento: agrupar preguntas frecuentes en vectores y ofrecer respuestas candidatas por similitud semántica en 12 idiomas con un único índice.
- Deduplicación y clustering de documentos: calcular embeddings de artículos o incidencias y agrupar por similitud coseno, reduciendo costes de almacenamiento y análisis manual.
- Recomendación de contenido editorial: medir similitud entre textos de noticias o fichas de producto para sugerir lecturas relacionadas en entornos con chips Apple.
- Moderación y filtrado por temática: detectar duplicados o mensajes próximos a colecciones de referencia mediante vecinos más cercanos sobre los embeddings CLS.

## Benchmarks y rendimiento
Los únicos resultados disponibles corresponden a evaluaciones del propio autor en vietnamita, midiendo la recuperación con nDCG@10, y a la correlación coseno con el modelo original:

| Modelo | Tamaño | XQuAD vi nDCG@10 | Zalo Legal nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 556 MB | 88,6 | 80,4 | – |
| 8 bits (Tiendat88) | 296 MB | 88,6 | 80,6 | 0,9999 |
| 6 bits (Tiendat88) | 226 MB | 88,7 | 80,2 | 0,9991 |

Notas del autor: XQuAD vi usa 600 preguntas sobre 240 pasajes; Zalo Legal usa 400 preguntas sobre una muestra de 2000 artículos extraídos de un corpus de 61425 artículos, por lo que sus puntuaciones no son comparables con leaderboards. Los textos se truncan a 512 tokens y solo se midió vietnamita. No se han publicado resultados de benchmarks en otros idiomas ni de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- El repositorio ocupa 0,2 GB (226 MB según la model card), lo que indica que cabe en memoria de cualquier Mac moderno con Apple Silicon.
- Orientado a ejecución en chips Apple (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante mlx-embeddings; no requiere GPU dedicada NVIDIA.
- La instrucción original del autor no incluye estimaciones de VRAM; un cálculo aproximado por debajo de 1 GB de RAM es plausible dado el tamaño de pesos, pero no se proporciona una cifra verificada.
- Opciones de despliegue: mlx-embeddings (Apple Silicon) con tokenizer de transformers; las herramientas estándar para el modelo base (por ejemplo, librerías de transformers, Sentence Transformers o motores de embeddings sobre safetensors) podrían no cargar directamente esta variante MLX cuantizada a 6 bits.
- No se proporcionan datos de latencia ni de throughput.
- Para servidores con GPU NVIDIA no es la opción adecuada: conviene usar la versión original o una cuantización compatible con el stack de destino (por ejemplo, GGUF u ONNX, según disponibilidad).

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/granite-embedding-278m-multilingual-mlx-6bit | 278 M | 512 tokens | XQuAD vi 88,7; Zalo Legal 80,2; coseno 0,9991 con el original | Apache 2.0 | Hugging Face (MLX, 6 bits, 226 MB) |
| granite-embedding-278m-multilingual-mlx-8bit | 278 M | 512 tokens | XQuAD vi 88,6; Zalo Legal 80,6; coseno 0,9999 | Apache 2.0 | Hugging Face (MLX, 8 bits, 296 MB) |
| ibm-granite/granite-embedding-278m-multilingual (original) | 278 M | 512 tokens | XQuAD vi 88,6; Zalo Legal 80,4 | Apache 2.0 | Hugging Face (556 MB, formato original) |

No se dispone de comparaciones con otros modelos de embeddings multilingües (por ejemplo, de otros proveedores) en la información proporcionada.

## Limitaciones y advertencias
- Conversión comunitaria no oficial: cualquier error de cuantización o integración proviene del autor de la conversión, no de IBM.
- Solo se han publicado métricas en vietnamita; el rendimiento en español, inglés, árabe u otros idiomas listados no está verificado en esta ficha.
- La evaluación Zalo Legal se hizo sobre una muestra de 2000 artículos de un corpus de 61425, por lo que sus valores no son comparables con clasificaciones estándar.
- Riesgo de alucinación no aplicable a nivel de generación (no genera texto), pero sí de falsos positivos/negativos en similitud semántica y recuperación.
- Ventana máxima de 512 tokens: documentos más largos deben trocearse; la truncación puede perder información relevante.
- Uso obligatorio del vector CLS: emplear el `text_embeds` de la librería aplica mean-pooling y produce embeddings incorrectos para este modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos de la model card del modelo base para atribución y citación.
- No apta para tareas generativas, de razonamiento, tool calling ni agentes; su función se limita a embeddings.
- Sin cuantizaciones alternativas (GGUF, ONNX, AWQ) verificadas en esta ficha, lo que limita su uso fuera de Apple Silicon.
- Sesgos conocidos no documentados en la información disponible; el modelo base multilingüe puede heredar sesgos de sus datos de entrenamiento.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/granite-embedding-278m-multilingual-mlx-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-278m-multilingual
- Versión 8 bits del mismo autor: https://huggingface.co/Tiendat88/granite-embedding-278m-multilingual-mlx-8bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

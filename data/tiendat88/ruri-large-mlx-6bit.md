# Tiendat88/ruri-large-mlx-6bit

## Resumen

`Tiendat88/ruri-large-mlx-6bit` es una cuantización de 6 bits en formato MLX del modelo de embeddings `cl-nagoya/ruri-large`, orientada a búsqueda semántica en japonés sobre chips de Apple (Apple Silicon). La conversión la ha realizado un tercero de la comunidad y no está afiliada a los autores originales del modelo base. El repositorio ocupa 0,3 GB y el autor indica un peso de 275 MB para la versión cuantizada.

El modelo original es un encoder tipo BERT de `cl-nagoya` para similitud de frases (`sentence-similarity`) en japonés, y esta versión mantiene el *pipeline* de embeddings con *mean pooling* sobre las representaciones del último estado oculto. La relevancia práctica es que permite ejecutar un encoder grande de recuperación densa en Mac sin GPU dedicada, con una pérdida mínima frente al original según las métricas publicadas por el autor de la conversión (caída de 0,2 puntos de nDCG@10 en JaQuAD y de 0,3 en JaGovFaqs, con coseno medio de 0,9995 respecto al modelo sin cuantizar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer); el tamaño exacto del modelo base no se detalla en la informacion disponible |
| Parametros totales | no disponible (el recuento de parametros de la model card figura sin verificar) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (truncado usado en la evaluacion y en el ejemplo de uso) |
| Tipos de cuantizacion | 6 bits (formato MLX); el autor publica tambien una variante de 8 bits |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato nativo de MLX) |

## Arquitectura y entrenamiento

La arquitectura es la de un encoder BERT orientado a generar embeddings de frase, con *pooling* por media de tokens (el modelo card indica explicitamente "mean pooling") y vector resultante normalizado L2. La conversión de Tiendat88 no modifica la arquitectura: aplica cuantización de 6 bits para el formato MLX y conserva el tokenizador del modelo base.

Los detalles de entrenamiento, número de tokens, composición del corpus y métodos de ajuste (RLHF, DPO u otros) no se aportan en la información disponible; el model card remite a la página de `cl-nagoya/ruri-large` para consultarlos. La cuantización de 6 bits reduce el tamaño a 275 MB frente a los 675 MB del original, y se acompaña de una variante de 8 bits (359 MB).

## Capacidades

- Generación de embeddings de texto en japonés para similitud semántica y recuperación densa.
- Búsqueda semántica de documentos mediante similitud coseno entre consultas y pasajes.
- Soporte de consultas y documentos con prefijos definidos por el autor (`クエリ:` para consultas y `文章:` para pasajes).
- Procesamiento de hasta 512 tokens por texto, con truncado.
- Ejecución en Apple Silicon mediante la librería `mlx-embeddings` (requiere `mlx`, y `fugashi` y `unidic-lite` para el tokenizador japonés).
- No ofrece generación de texto libre, razonamiento, código, *tool calling* ni capacidades de agente; es un modelo exclusivamente de representación de frases.

## Casos de uso

- **Búsqueda semántica local en Mac**: indexar un corpus de documentos en japonés y recuperar los pasajes más relevantes para una consulta usando similitud coseno, sin conexión a servicios externos ni GPU dedicada; los 275 MB del modelo son ligeros para portátiles con Apple Silicon.
- **Recuperación aumentada (RAG) privada**: usar los embeddings como primera etapa de recuperación en aplicaciones de preguntas y respuestas en japonés, ejecutando todo el pipeline en local para cumplir requisitos de soberanía de datos.
- **Clasificación y deduplicación de textos**: calcular embeddings de encabezados o artículos y agruparlos por similitud para detectar duplicados o construir clústeres temáticos sin etiquetas.
- **Sistemas de recomendación de contenido en japonés**: representar ítems (noticias, productos, preguntas de foros) y recomendar por proximidad semántica a documentos consultados por el usuario.
- **Búsqueda interna en documentación corporativa japonesa**: indexar manuales y actas hasta 512 tokens por fragmento y consultar mediante lenguaje natural, con las etiquetas de prefijo `クエリ:` y `文章:`.
- **Evaluación de calidad de recuperación en prototipos**: el autor proporciona métricas sobre JaQuAD y JaGovFaqs con subconjuntos muestreados, de modo que el modelo sirve como línea base rápida para experimentar con embeddings cuantizados frente al modelo original.

## Benchmarks y rendimiento

El autor de la conversión publica las siguientes métricas. Las propias notas de la model card advierten que los corpus están muestreados, que los textos se truncaron a 512 tokens y que los resultados no son comparables con tablas de ranking públicas.

| Modelo | Tamano | JaQuAD nDCG@10 | JaGovFaqs nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| `cl-nagoya/ruri-large` (original) | 675 MB | 73,8 | 90,8 | – |
| `Tiendat88/ruri-large-mlx-8bit` | 359 MB | 73,7 | 90,5 | 1,0000 |
| `Tiendat88/ruri-large-mlx-6bit` | 275 MB | 73,6 | 90,5 | 0,9995 |

Contexto de la evaluación: JaQuAD con 400 consultas sobre 2.000 documentos muestreados de un acervo de 3.014; JaGovFaqs con 400 consultas sobre 2.000 documentos muestreados de 22.794. Solo se midió japonés.

## Requisitos de hardware

- **VRAM/memoria**: el modelo pesa 275 MB en 6 bits; con el tokenizador y las estructuras de MLX el consumo total cabe holgadamente en cualquier Mac con Apple Silicon (memoria unificada), incluso en sistemas con 8 GB de RAM.
- **GPU recomendadas**: chips Apple (M1, M2, M3, M4 y sus variantes Pro/Max/Ultra). No está pensado para GPUs NVIDIA ni AMD, porque el formato es específico de MLX.
- **Consumer GPU**: se ejecuta en Mac de gama de entrada; en equipos con GPU no Apple no es directamente ejecutable sin reconvertir los pesos.
- **Opciones de despliegue**: `mlx-embeddings` (según el ejemplo del autor), con dependencias `mlx`, `fugashi` y `unidic-lite`. No hay formatos GGUF, vLLM, TGI ni Ollama publicados para esta conversión.
- **Latencia y throughput**: no disponibles; no se publican mediciones de latencia ni de documentos por segundo en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Tiendat88/ruri-large-mlx-6bit` | Encoder embebido cuantizado 6-bit | 275 MB | 512 | 73,6 / 90,5 nDCG@10 (subconjuntos) | Apache 2.0 | Hugging Face, librería MLX |
| `Tiendat88/ruri-large-mlx-8bit` | Encoder embebido cuantizado 8-bit | 359 MB | 512 | 73,7 / 90,5 | Apache 2.0 | Hugging Face, librería MLX |
| `cl-nagoya/ruri-large` | Encoder embebido en precisión original | 675 MB | 512 | 73,8 / 90,8 | Apache 2.0 | Hugging Face, transformers |
| Otros modelos de embeddings en japonés | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Solo japonés**: la model card solo evalúa y declara soporte para japonés; el rendimiento en otros idiomas no está medido y no debería asumirse.
- **Contexto corto**: los textos se truncan a 512 tokens, lo que limita el uso con documentos largos sin fragmentarlos previamente.
- **Sesgos**: no se documentan sesgos específicos en la información disponible; al estar entrenado sobre corpus japoneses, pueden reproducirse los sesgos de dichos datos.
- **Alucinación**: al ser un modelo de embeddings no genera texto, por lo que no hay riesgo de alucinación, pero sí de recuperar fragmentos irrelevantes si el corpus o los prefijos no se usan como indica el autor.
- **Resultados no comparables**: las métricas de nDCG@10 se obtuvieron sobre subconjuntos reducidos (2.000 documentos de 3.014 y 22.794), de modo que no son directamente comparables con rankings públicos y cabe esperar resultados distintos en corpus completos.
- **Conversión de la comunidad**: no está afiliada a los autores originales; conviene validar la calidad en el dominio propio antes de producción.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial siempre que se mantengan los avisos de atribución; se recomienda consultar asimismo la licencia del modelo base.
- **Dependencia de MLX**: el formato de pesos no es portable a entornos CUDA sin reconvertir, por lo que ata el despliegue al ecosistema Apple y a `mlx-embeddings`.

## Enlaces

- https://huggingface.co/Tiendat88/ruri-large-mlx-6bit
- https://huggingface.co/Tiendat88/ruri-large-mlx-8bit
- https://huggingface.co/cl-nagoya/ruri-large
- https://github.com/Blaizzy/mlx-embeddings

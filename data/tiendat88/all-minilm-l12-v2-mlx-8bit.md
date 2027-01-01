# Tiendat88/all-MiniLM-L12-v2-mlx-8bit

## Resumen

`Tiendat88/all-MiniLM-L12-v2-mlx-8bit` es una conversion comunitaria a cuantizacion de 8 bits en formato MLX del modelo de embeddings `sentence-transformers/all-MiniLM-L12-v2`. Su proposito es ejecutar busqueda semantica y generacion de embeddings de frases en Apple Silicon (Mac con chip Apple) mediante la libreria `mlx-embeddings`, reduciendo el peso del repositorio de 133 MB a 36 MB.

El modelo base es un transformer BERT de 12 capas orientado a `sentence-similarity`, con pooling por media de tokens y textos truncados a 512 tokens. La conversion 8-bit conserva practicamente intacta la calidad del original segun las mediciones del autor: nDCG@10 de 94,5 frente a 94,6 en XQuAD en y de 75,4 frente a 75,2 en SciFact, con una similitud coseno media de 0,9998 respecto a los embeddings del modelo original.

Es relevante porque permite desplegar un encoder de frases ligero y sin dependencia de GPU dedicada en equipos Apple, con un coste de almacenamiento muy bajo. No obstante, el repositorio es una conversion de la comunidad, sin afiliacion con los autores originales, y no publica datos de entrenamiento propios ni resultados de benchmarks exhaustivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), 12 capas, con mean pooling |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en el ejemplo de uso) |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien una variante 6-bit del mismo autor |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura corresponde al encoder BERT del modelo base `sentence-transformers/all-MiniLM-L12-v2`: 12 capas de transformer, con pooling por media de tokens sobre la `last_hidden_state` y normalizacion L2 posterior, tal como se describe en el ejemplo de uso de la model card. El texto se trunca a 512 tokens.

El repositorio no aporta informacion sobre el proceso de entrenamiento original ni sobre el dataset utilizado; remite a la model card de `sentence-transformers/all-MiniLM-L12-v2` para los detalles de entrenamiento, limitaciones y citacion. La unica transformacion realizada por el autor de esta conversion es la cuantizacion a 8 bits en MLX, que segun las mediciones recogidas mantiene una similitud coseno de 0,9998 con los embeddings del modelo original.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica (`pipeline_tag: sentence-similarity`).
- Busqueda semantica y recuperacion de pasajes mediante producto de embeddings normalizados.
- Pooling por media de tokens y normalizacion L2 en el flujo de inferencia mostrado.
- Ejecucion en Apple Silicon a traves de `mlx-embeddings`.
- No es un modelo generativo: no soporta generacion de texto, razonamiento conversacional, tool calling ni agentes.
- Soporte multilingue limitado al ingles segun la etiqueta `language: en`.

## Casos de uso

- Busqueda semantica local en Mac: indexar documentos y consultar por similitud coseno entre embeddings normalizados, aprovechando que el modelo ocupa 36 MB y se ejecuta con MLX en chip Apple.
- Clasificacion de correos o tickets por similitud con etiquetas predefinidas: generar embeddings de las categorias y asignar cada entrada a la mas cercana.
- Deduplicacion de contenido: comparar embeddings de articulos o registros para detectar textos casi identicos en pipelines de datos.
- Recomendacion de contenidos relacionados: calcular la matriz de similitudes entre un catalogo de titulos o resumenes y ordenar por afinidad.
- RAG ligero en aplicaciones de escritorio: recuperar fragmentos relevantes de una base documental antes de pasarlos a un modelo generativo, con truncado a 512 tokens por fragmento.
- Filtrado previo en pipelines de anotacion: agrupar muestras por cercania semantica para reducir el volumen de revision manual.

## Benchmarks y rendimiento

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (`all-MiniLM-L12-v2`) | 133 MB | 94,6 | 75,2 | – |
| 8-bit (este modelo) | 36 MB | 94,5 | 75,4 | 0,9998 |
| 6-bit (variante del mismo autor) | 27 MB | 94,5 | 75,5 | 0,9970 |

Notas del autor: XQuAD en se evalua con 600 consultas sobre 240 pasajes; SciFact con 300 consultas sobre una muestra de 2.000 resumenes de un corpus de 5.183, por lo que las puntuaciones no son comparables con los leaderboards del corpus completo. Los textos se truncan a 512 tokens y solo se midio en ingles.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra publicada; el repositorio ocupa 36 MB en pesos de 8 bits, por lo que el modelo es muy ligero en memoria.
- GPU recomendadas: el autor indica ejecucion en Mac con chip Apple (Apple Silicon) mediante MLX; no se publican requisitos para GPU NVIDIA o AMD.
- Cabe en hardware de consumo: si, en equipos Apple Silicon; no hay datos de ejecucion en GPU de consumo convencionales.
- Opciones de despliegue: `mlx-embeddings` sobre MLX (unica via documentada en la model card); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tiendat88/all-MiniLM-L12-v2-mlx-8bit` | no disponible | 512 tokens | XQuAD en 94,5 / SciFact 75,4 (nDCG@10) | Apache 2.0 | Hugging Face, formato MLX |
| `sentence-transformers/all-MiniLM-L12-v2` (original) | no disponible | 512 tokens | XQuAD en 94,6 / SciFact 75,2 (nDCG@10) | Apache 2.0 | Hugging Face, 133 MB |
| `Tiendat88/all-MiniLM-L12-v2-mlx-6bit` | no disponible | 512 tokens | XQuAD en 94,5 / SciFact 75,5 (nDCG@10), coseno 0,9970 | Apache 2.0 | Hugging Face, 27 MB |

## Limitaciones y advertencias

- Conversion comunitaria: el autor declara explicitamente que no esta afiliado a los autores originales del modelo base.
- Solo ingles: la model card y la etiqueta de idioma limitan el uso a `en`; no hay mediciones en otros idiomas.
- Truncado a 512 tokens: los textos mas largos pierden informacion en la generacion del embedding.
- Sin datos de sesgo ni de riesgo de alucinacion publicados en esta model card; deben consultarse las limitaciones del modelo base.
- La cuantizacion 8-bit introduce una diferencia minima pero no nula respecto al original (coseno 0,9998).
- Dependencia de la libreria `mlx-embeddings` y de MLX, lo que restringe el despliegue a entornos compatibles con Apple Silicon.
- Los resultados de SciFact no son comparables con los leaderboards por usar una muestra reducida del corpus.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa conocida.
- Licencia Apache 2.0 heredada del modelo original, que permite uso comercial con las obligaciones de atribucion correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/all-MiniLM-L12-v2-mlx-8bit
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- Libreria de inferencia: https://github.com/Blaizzy/mlx-embeddings
- Variante 6-bit: https://huggingface.co/Tiendat88/all-MiniLM-L12-v2-mlx-6bit

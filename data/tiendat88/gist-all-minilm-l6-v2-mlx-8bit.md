# Tiendat88/GIST-all-MiniLM-L6-v2-mlx-8bit

## Resumen

GIST-all-MiniLM-L6-v2-mlx-8bit es una cuantizacion de 8 bits en formato MLX del modelo de embeddings avsolatorio/GIST-all-MiniLM-L6-v2, orientada a busqueda semantica en Apple silicon. La conversion la ha publicado el usuario Tiendat88 y no tiene relacion con los autores originales. El resultado pesa 24 MB frente a los 91 MB del modelo original.

El modelo resuelve la tarea de similitud de frases y recuperacion semantica: genera vectores de embeddings a partir de texto en ingles para calcular similitud por producto escalar o coseno. Su relevancia practica radica en que permite ejecutar recuperacion semantica de baja latencia en un Mac con chip Apple sin depender de infraestructura en la nube, con una perdida de calidad practicamente nula respecto al modelo base (coseno de 0,9999).

La arquitectura subyacente es BERT (familia all-MiniLM-L6-v2, 6 capas) y el modelo utiliza mean pooling sobre los tokens para construir el vector de frase, con truncado a 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (familia all-MiniLM-L6-v2, 6 capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la tokenizacion) |
| Tipos de cuantizacion | 8 bits en MLX; existe tambien una variante de 6 bits del mismo autor |
| Idiomas soportados | ingles (solo se ha medido en ingles) |
| Licencia | MIT (la misma que el modelo original) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 8 bits del checkpoint avsolatorio/GIST-all-MiniLM-L6-v2, que a su vez deriva de la arquitectura BERT de MiniLM-L6. La conversora no ha publicado detalles sobre el proceso de entrenamiento del modelo original ni sobre el procedimiento exacto de cuantizacion; la model card remite al repositorio del modelo base para informacion de entrenamiento, limitaciones y citacion.

El pipeline es de sentence-similarity: los textos se tokenizan con `AutoTokenizer` (padding, truncado a 512, `padding_side="right"`) y se obtiene el vector de frase mediante mean pooling sobre los `last_hidden_state` ponderados por la mascara de atencion, seguido de normalizacion L2. El resultado son vectores comparables por producto escalar. La variante de 8 bits conserva una similitud coseno de 0,9999 respecto al original, frente a 0,9986 en la variante de 6 bits.

## Capacidades

- Generacion de embeddings de frase en ingles para similitud semantica y recuperacion.
- Busqueda semantica y ranking de documentos mediante similitud coseno o producto escalar.
- Ejecucion nativa en Apple silicon a traves de la libreria `mlx-embeddings`.
- Cuantizacion de 8 bits que reduce el tamano a 24 MB con perdida de calidad despreciable.
- Idiomas: solo ingles; no se ha evaluado en otros idiomas.
- No dispone de tool calling, reasoning multi-paso ni capacidades multimodales (es un modelo de embeddings).

## Casos de uso

- Busqueda semantica local en aplicaciones de escritorio para macOS: indexar documentos del usuario y recuperar fragmentos relevantes por similitud coseno, ejecutando la inferencia en el chip Apple sin conexion a la nube.
- Motores RAG en prototipos y herramientas personales: usar el modelo como retriever local con 24 MB de huella en disco y baja latencia en Apple silicon.
- Deduplicacion y clustering de textos en ingles: calcular embeddings de una coleccion y agrupar por umbral de similitud coseno.
- Clasificacion de texto por similitud con etiquetas predefinidas: incrustar etiquetas y documentos y asignar por vecino mas cercano.
- Sistemas de recomendacion basados en contenido en ingles: representar articulos o productos como vectores y ordenar por similitud semantica.
- Evaluacion y comparacion de pipelines de recuperacion en entornos de desarrollo con Mac: reproducir experimentos de nDCG@10 sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| GIST-all-MiniLM-L6-v2 original | 91 MB | 94,6 | 72,9 | – |
| GIST-all-MiniLM-L6-v2-mlx-8bit | 24 MB | 94,5 | 73,0 | 0,9999 |
| GIST-all-MiniLM-L6-v2-mlx-6bit | 19 MB | 94,4 | 73,0 | 0,9986 |

Notas del autor: XQuAD en usa 600 preguntas sobre 240 documentos; SciFact, 300 preguntas sobre 2.000 documentos muestreados de un corpus de 5.183. Los corpus muestreados producen puntuaciones mas altas que el corpus completo, por lo que los resultados no son comparables con rankings publicos. Los textos se truncan a 512 tokens y solo se midio en ingles.

## Requisitos de hardware

- VRAM: el modelo ocupa 24 MB en disco en 8 bits; la memoria necesaria en ejecucion depende de la longitud de la secuencia y del lote, y no se ha publicado una cifra oficial.
- GPU: disenado para Apple silicon (chips M-series con soporte MLX); no es necesario hardware NVIDIA.
- Cabe en cualquier Mac con chip Apple; tambien en GPUs de consumo via MLX en Apple o mediante otras herramientas, aunque la conversion esta pensada para MLX.
- Despliegue: `mlx-embeddings` (libreria principal); no se documenta soporte directo de vLLM, llama.cpp u Ollama en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Plataforma | Disponibilidad |
|---|---|---|---|---|---|
| GIST-all-MiniLM-L6-v2 (original) | 91 MB | 512 tokens | MIT | Transformers / cualquier backend | Hugging Face |
| GIST-all-MiniLM-L6-v2-mlx-8bit | 24 MB | 512 tokens | MIT | Apple silicon (MLX) | Hugging Face |
| GIST-all-MiniLM-L6-v2-mlx-6bit | 19 MB | 512 tokens | MIT | Apple silicon (MLX) | Hugging Face |

La comparativa con otras familias de embeddings (por ejemplo, all-MiniLM-L6-v2 o bge-small) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no hay evaluaciones ni garantias en otros idiomas.
- Entrada truncada a 512 tokens; documentos largos pierden informacion si no se trocean previamente en fragmentos.
- Las puntuaciones de los benchmarks provienen de corpus muestreados y no son comparables con rankings publicos.
- El modelo es solo para embeddings; no genera texto ni soporta razonamiento o tool calling.
- Es una conversion comunitaria no afiliada a los autores originales; el proyecto tiene 0 descargas y 0 likes en el momento de la ficha.
- Licencia MIT con los mismas obligaciones y atribuciones que el modelo base; para detalles de entrenamiento y limitaciones se debe consultar el repositorio original.
- No se publican requisitos de hardware, latencia ni throughput oficiales.
- Riesgo de alucinacion no aplica en el mismo sentido que en modelos generativos; el riesgo principal es la recuperacion de fragmentos poco relevantes por la cuantizacion o el truncado.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Tiendat88/GIST-all-MiniLM-L6-v2-mlx-8bit)
- [Modelo base avsolatorio/GIST-all-MiniLM-L6-v2](https://huggingface.co/avsolatorio/GIST-all-MiniLM-L6-v2)
- [Variante de 6 bits](https://huggingface.co/Tiendat88/GIST-all-MiniLM-L6-v2-mlx-6bit)
- [Libreria mlx-embeddings](https://github.com/Blaizzy/mlx-embeddings)

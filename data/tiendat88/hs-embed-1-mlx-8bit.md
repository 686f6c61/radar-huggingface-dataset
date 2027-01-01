# Tiendat88/hs-embed-1-mlx-8bit

## Resumen

hs-embed-1-mlx-8bit es una cuantizacion de 8 bits en formato MLX del modelo de embeddings hindsight-ai/hs-embed-1, una conversion comunitaria publicada por el usuario Tiendat88 y no afiliada a los autores originales del modelo base. Su proposito es ejecutar busqueda semantica y calculo de similitud de frases sobre chips de Apple (Apple silicon) mediante la libreria mlx-embeddings, reduciendo el peso del modelo de 223 MB (original) a 126 MB.

El modelo pertenece a la familia ModernBERT, segun las etiquetas de Hugging Face, y se distribuye en safetensors con cuantizacion de 8 bits. Soporta ocho idiomas declarados (ingles, espanol, frances, aleman, portugues, japones, coreano y chino) y emplea pooling por media de tokens, ya aplicado por la libreria mlx-embeddings en la salida `last_hidden_state`.

Su relevancia en el momento actual es practica: permite desplegar un modelo de embeddings de calidad casi identica al original (coseno de 0.9992 frente al modelo sin cuantizar, segun la model card) en equipos Mac con memoria unificada, sin necesidad de GPU dedicada, lo que facilita prototipos de RAG y busqueda semantica en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer para embeddings, segun etiquetas) |
| Parametros totales | no disponible (recuento de parametros no verificados; la model card solo indica 126 MB de pesos cuantizados a 8 bits) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible de forma explicita; los ejemplos de uso truncan a 512 tokens (`max_length=512`) |
| Tipos de cuantizacion | 8 bits (formato MLX); existe tambien una variante comunitaria de 6 bits |
| Idiomas soportados | en, es, fr, de, pt, ja, ko, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (cuantizacion MLX de 8 bits) |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo base como hindsight-ai/hs-embed-1, etiquetado con la arquitectura ModernBERT, un encoder transformer orientado a tareas de representacion de texto y similitud de frases (`pipeline_tag: sentence-similarity`). Esta version es una conversion cuantizada a 8 bits realizada con la libreria MLX, pensada para inferencia en Apple silicon, y no un reentrenamiento.

No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo original en la informacion proporcionada. La model card remite a la pagina de hindsight-ai/hs-embed-1 para los detalles de entrenamiento, limitaciones y citacion. Si se documenta el mecanismo de pooling: el modelo aplica mean pooling sobre los tokens y la libreria mlx-embeddings ya lo entrega aplicado en `last_hidden_state`.

## Capacidades

- Generacion de embeddings de texto para similitud de frases y busqueda semantica.
- Recuperacion de documentos por significado (semantic search) mediante producto escalar o similitud coseno de vectores normalizados.
- Soporte multilingue declarado en ocho idiomas: ingles, espanol, frances, aleman, portugues, japones, coreano y chino.
- Uso en pipelines de sentence-similarity, por ejemplo comparacion de consultas con documentos.
- Ejecucion en Apple silicon mediante MLX y la libreria mlx-embeddings.
- No es un modelo generativo: no soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No se declaran capacidades de vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Busqueda semantica local en Mac: indexar documentos y recuperar los mas relevantes por similitud coseno entre la consulta y los embeddings, aprovechando la ejecucion en Apple silicon con MLX y el reducido tamano de 126 MB.
- Sistema RAG en prototipos: generar embeddings de fragmentos de documentacion y de las preguntas del usuario para alimentar un contexto a un modelo generativo local, sin depender de servidores externos.
- Deduplicacion de contenido: calcular embeddings de articulos, tickets o registros y agrupar elementos con alta similitud coseno para eliminar duplicados.
- Clasificacion zero-shot de textos: comparar cada texto con descripciones de categoria y asignar la mas cercana en el espacio de embeddings.
- Motor de busqueda en aplicaciones de escritorio para macOS: integrar la libreria mlx-embeddings en una app nativa y ofrecer busqueda por significado sin conexion.
- Filtrado de candidatos en motores de recomendacion: representar items y preferencias del usuario como vectores y ordenar por cercania, dado el bajo coste de inferencia de un encoder pequeno.
- Analisis de similitud entre idiomas: gracias a los ocho idiomas declarados, comparar textos en distintos idiomas en un espacio comun (los benchmarks publicados solo miden ingles).

## Benchmarks y rendimiento

La model card incluye resultados de recuperacion medidos por el autor de la conversion. Se indica que los corpus estan muestreados y recortados a 512 tokens, que solo se midio ingles y que los resultados no son comparables con tablas de ranking.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (hindsight-ai/hs-embed-1) | 223 MB | 97.9 | 78.5 | – |
| 8-bit (este modelo) | 126 MB | 97.9 | 78.2 | 0.9992 |
| 6-bit | 98 MB | 97.7 | 78.3 | 0.9888 |

Condiciones declaradas: XQuAD en con 600 consultas sobre 240 documentos; SciFact con 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183. Textos truncados a 512 tokens.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de generacion, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM o memoria unificada estimada: alrededor de 126 MB de pesos en 8 bits, mas memoria de activaciones y tokenizacion; no se publican cifras de consumo de activaciones.
- Plataforma objetivo: chips de Apple (Apple silicon) mediante MLX; no esta pensado para CUDA.
- GPU recomendadas: no aplica GPU dedicada; en Apple silicon, cualquier chip con soporte MLX (no se especifican modelos concretos en la informacion disponible).
- Cabe en hardware de consumo con amplia holgura, dado el tamano de 126 MB; en equipos Apple con memoria unificada de 8 GB o superior no supone una carga relevante.
- Opciones de despliegue: libreria mlx-embeddings sobre MLX (unico metodo documentado); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/hs-embed-1-mlx-8bit (este) | 126 MB (8-bit) | truncado a 512 en ejemplos | XQuAD en 97.9 nDCG@10; SciFact 78.2 | MIT | Hugging Face, MLX |
| hindsight-ai/hs-embed-1 (original) | 223 MB | no disponible | XQuAD en 97.9 nDCG@10; SciFact 78.5 | MIT | Hugging Face |
| Tiendat88/hs-embed-1-mlx-6bit | 98 MB (6-bit) | no disponible | XQuAD en 97.7 nDCG@10; SciFact 78.3 | MIT | Hugging Face, MLX |

No se dispone en la informacion proporcionada de comparaciones con otras familias de modelos de embeddings.

## Limitaciones y advertencias

- Es una conversion comunitaria: no esta afiliada ni revisada por los autores originales (hindsight-ai), segun la propia model card.
- Los benchmarks publicados son limitados: solo miden ingles, con corpus muestreados y truncados a 512 tokens, y no son comparables con tablas de ranking.
- Aunque se declaran ocho idiomas, no hay evaluacion publicada de calidad multilingue.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la recuperacion semantica puede devolver documentos irrelevantes si el texto supera los 512 tokens de truncado.
- La cuantizacion a 8 bits introduce una pequena perdida de fidelidad frente al original (coseno 0.9992; nDCG@10 de SciFact baja de 78.5 a 78.2).
- La licencia MIT permite uso comercial, pero el aviso de licencia y la atribucion al modelo original deben conservarse; conviene revisar la ficha de hindsight-ai/hs-embed-1 para condiciones adicionales de uso.
- Despliegue restringido a MLX y Apple silicon; no hay soporte documentado para CUDA ni para servidores de inferencia estandar.
- El modelo solo genera embeddings: no puede usarse para generacion de texto, tool calling ni agentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los parametros no estan verificados; conviene validar el comportamiento en el propio caso de uso antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/hs-embed-1-mlx-8bit
- Modelo base: https://huggingface.co/hindsight-ai/hs-embed-1
- Variante de 6 bits: https://huggingface.co/Tiendat88/hs-embed-1-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

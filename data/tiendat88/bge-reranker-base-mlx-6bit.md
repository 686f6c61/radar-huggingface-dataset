# Tiendat88/bge-reranker-base-mlx-6bit

## Resumen

`Tiendat88/bge-reranker-base-mlx-6bit` es una conversion comunitaria a 6 bits en formato MLX de BAAI/bge-reranker-base, un modelo de reranking de pasajes orientado a motores de busqueda y sistemas RAG. Lo publica el usuario Tiendat88, no esta afiliado a los autores originales y se distribuye con licencia MIT, la misma que el modelo base. No es un modelo generativo: recibe pares consulta-documento y devuelve una puntuacion de relevancia para reordenar candidatos recuperados por un retriever.

La relevancia practica de esta version es su tamano: 227 MB en el repositorio, frente a 1.11 GB del original, con una correlacion de puntuaciones de 0.9981 respecto al modelo sin cuantizar, segun la model card. Esta pensada para ejecutarse en Apple Silicon mediante la libreria `mlx-embeddings`, lo que permite montar una etapa de reranking en un Mac sin GPU dedicada.

Se basa en la arquitectura xlm-roberta del checkpoint original y trabaja con textos truncados a 512 tokens. Los idiomas declarados en los metadatos son ingles y chino. La model card solo reporta evaluaciones en ingles, y el autor advierte de que los datos de entrenamiento y las limitaciones deben consultarse en la ficha del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xlm-roberta (transformer encoder) con cabeza de clasificacion para ranking |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | no aplica |
| Longitud de contexto | 512 tokens (truncado en los ejemplos de la model card) |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica tambien una variante de 8 bits |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); la cabeza de scoring va en `classifier.safetensors` |
| Tamano del repositorio | 0,2 GB (227 MB segun la model card) |
| Libreria | mlx, mlx-embeddings |
| Pipeline | text-ranking |
| Modelo base | BAAI/bge-reranker-base |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de 6 bits del reranker BAAI/bge-reranker-base. La arquitectura subyacente es un encoder xlm-roberta al que se anade una cabeza de clasificacion compuesta por una capa densa con activacion tanh y una proyeccion de salida a un unico logit. En la implementacion MLX, el autor separa esa cabeza en el fichero `classifier.safetensors`, porque `mlx-embeddings` no incluye una clase de scoring para esta arquitectura. El codigo de ejemplo toma el token `[CLS]` (`last_hidden_state[:, 0]`), aplica la capa densa y la proyeccion, y devuelve la puntuacion por par consulta-documento: cuanto mayor es el valor, mayor relevancia.

No se dispone de informacion sobre el proceso de entrenamiento de esta version cuantizada mas alla de la conversion a 6 bits. Los detalles de datos de entrenamiento, numero de tokens, composicion del dataset y posibles fases de ajuste (RLHF, DPO u otras) no aparecen en la informacion disponible; la model card remite a la ficha de BAAI/bge-reranker-base para esos datos. Tampoco se documenta en la informacion disponible ninguna innovacion tecnica adicional aparte de la cuantizacion MLX a 6 bits y el procedimiento de scoring descrito.

## Capacidades

- Reranking de pasajes: puntua pares consulta-documento y permite reordenar los candidatos devueltos por un retriever.
- Puntuacion escalar por par: la cabeza de clasificacion devuelve un logit unico, directamente comparable entre documentos de una misma consulta.
- Procesamiento por lotes: el ejemplo de la model card usa `padding=True`, `padding_side="right"` y truncado a 512 tokens, lo que permite puntuar varios pares en una sola pasada.
- Soporte de dos idiomas declarados: ingles y chino.
- Ejecucion nativa en Apple Silicon a traves de MLX y `mlx-embeddings`.
- No es un modelo generativo: no produce texto, no hace razonamiento libre ni tool calling.
- No dispone de modo de pensamiento, vision, audio ni capacidades de agente.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar entre 20 y 50 fragmentos con un buscador vectorial o hibrido, el modelo reordena esos candidatos y se pasan solo los mejores al modelo generador. Con 227 MB y 512 tokens por par encaja en la etapa de recuperacion sin competir por memoria con el LLM.
- Busqueda documental en ingles sobre corpus internos: el modelo puntua consultas y fragmentos con texto truncado a 512 tokens, por lo que es adecuado para documentacion tecnica dividida en chunks pequenos.
- Busqueda en chino: los metadatos declaran soporte de chino, de modo que puede emplearse para reordenar resultados de un retriever multilingue en escenarios con consultas y documentos en chino.
- Aplicaciones locales en Mac: al ejecutarse con MLX en Apple Silicon, permite prototipar o desplegar un reranker en un portatil o Mac Studio sin GPU NVIDIA y sin servidor adicional.
- Filtrado de FAQ y preguntas frecuentes: se indexan las respuestas como fragmentos cortos y se reordenan con el reranker antes de responder, lo que reduce respuestas fuera de tema en conjuntos de preguntas cerradas.
- Comparacion de relevancia en evaluacion offline: sirve para puntuar pares consulta-documento con una metrica escalar reproducible en tareas propias, siempre teniendo en cuenta que la model card solo valida en ingles y con textos de hasta 512 tokens.
- Etapa intermedia de pipelines de busqueda hibrida: combina las puntuaciones BM25 o vectoriales con la puntuacion del reranker para ajustar el orden final de resultados.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card del autor, medidos sobre 200 consultas por conjunto y reordenando 20 candidatos recuperados con Vietnamese_Embedding_v2, con el pasaje correcto siempre incluido. El autor advierte de que estas condiciones no son comparables con leaderboards y que solo se midio en ingles, con textos cortados a 512 tokens.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Correlacion con el original |
|---|---|---|---|---|
| Original (BAAI/bge-reranker-base) | 1.11 GB | 87.9 | 85.8 | - |
| bge-reranker-base-mlx-8bit | 296 MB | 88.1 | 85.7 | 0.9999 |
| bge-reranker-base-mlx-6bit | 227 MB | 88.1 | 85.8 | 0.9981 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generativos, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM o memoria unificada: el checkpoint ocupa 227 MB; con los activaciones de un encoder de este tamano, el consumo es del orden de centenares de megabytes, no de gigabytes. No hay cifras oficiales publicadas.
- GPU recomendadas: al estar en formato MLX, el entorno natural es Apple silicon (series M1, M2, M3 y M4, con memoria unificada). No se documenta soporte en GPU NVIDIA.
- GPU de consumo: cabe sin problema en cualquier Mac con chip de Apple silicon; en el ecosistema consumer NVIDIA no hay informacion disponible al tratarse de pesos MLX.
- Opciones de despliegue: `mlx-embeddings` con `mlx` para Apple silicon. No se documenta un camino directo con vLLM, llama.cpp, Ollama o TGI, dado que el modelo no es autorregresivo y los pesos publicados son MLX de 6 bits.
- Latencia y throughput: no disponible. La informacion proporcionada no incluye mediciones de tiempo de inferencia ni de pares por segundo.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/bge-reranker-base-mlx-6bit | 227 MB | 512 tokens | MIT | XQuAD en nDCG@10 88.1; SciFact 85.8 (entorno propio del autor) | MLX en Hugging Face |
| Tiendat88/bge-reranker-base-mlx-8bit | 296 MB | 512 tokens | MIT | XQuAD en nDCG@10 88.1; SciFact 85.7 | MLX en Hugging Face |
| BAAI/bge-reranker-base | 1.11 GB | 512 tokens | MIT | XQuAD en nDCG@10 87.9; SciFact 85.8 | Pesos originales en Hugging Face |

No se dispone en la informacion proporcionada de datos de otras familias de rerankers para ampliar la comparativa.

## Limitaciones y advertencias

- Es una conversion comunitaria no oficial: el autor declara explicitamente que no esta afiliado a los autores originales, por lo que no hay garantia de mantenimiento ni soporte.
- Solo se ha medido rendimiento en ingles; aunque los metadatos declaran soporte de chino, no hay evaluacion publicada en chino.
- Los benchmarks del autor usan 200 consultas y 20 candidatos con el pasaje correcto siempre presente; no son comparables con resultados de leaderboards.
- Contexto limitado a 512 tokens por par consulta-documento: los fragmentos mas largos se truncan, con la perdida de informacion asociada.
- La cabeza de scoring se distribuye en un fichero separado (`classifier.safetensors`) y requiere implementar el scoring a mano, porque `mlx-embeddings` no incluye una clase para esta arquitectura.
- Riesgo de alucinacion no aplica en el sentido generativo, pero puede ordenar mal en dominios alejados de sus datos de entrenamiento; los detalles de datos y sesgos deben consultarse en la ficha de BAAI/bge-reranker-base.
- Uso comercial permitido bajo licencia MIT, siempre que se respeten las condiciones del modelo base.
- Dependencia de la libreria `mlx` y de hardware Apple silicon para la ejecucion directa; en otros entornos habria que convertir los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/bge-reranker-base-mlx-6bit
- Variante de 8 bits: https://huggingface.co/Tiendat88/bge-reranker-base-mlx-8bit
- Modelo base: https://huggingface.co/BAAI/bge-reranker-base
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

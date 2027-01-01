# Tiendat88/Solon-embeddings-large-0.1-mlx-6bit

## Resumen

Solon-embeddings-large-0.1-mlx-6bit es una conversion comunitaria a 6 bits en formato MLX del modelo de embeddings OrdalieTech/Solon-embeddings-large-0.1, orientado a similitud semantica de frases y busqueda semantica en frances. La publica el usuario Tiendat88 y esta pensada para ejecutarse en Mac con chip Apple (Apple Silicon) mediante la libreria mlx-embeddings.

El modelo resuelve el problema de generar representaciones vectoriales densas de textos en frances para recuperacion de informacion, sin necesidad de GPU dedicada: al estar cuantizado a 6 bits, el repositorio ocupa 455 MB (0,5 GB), frente a los 2,24 GB de la version original en precision completa. La cuantizacion apenas degrada la calidad: segun la model card, la similitud coseno media con el modelo original es de 0,9937 y las metricas nDCG@10 en dos conjuntos de evaluacion franceses se mantienen practicamente identicas.

Es relevante ahora porque permite desplegar un modelo de embeddings de calidad en portatiles Apple sin conexion a la nube, con una perdida de rendimiento marginal. Se trata de una conversion de la comunidad y no esta afiliada a los autores originales (OrdalieTech).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xlm-roberta (transformer encoder, segun el tag del repositorio) |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; los ejemplos de la model card truncan a 512 tokens |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | frances (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

La model card indica que el modelo base es OrdalieTech/Solon-embeddings-large-0.1, un modelo de embeddings con arquitectura xlm-roberta (tag `xlm-roberta`). Esta publicacion es una conversion cuantizada a 6 bits realizada con MLX, la libreria de aprendizaje automatico de Apple para Apple Silicon, y se distribuye con la libreria mlx-embeddings. No se dispone en la informacion proporcionada de detalles sobre el entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), que deben consultarse en la model card del modelo original de OrdalieTech.

El uso previsto es la generacion de embeddings de frases y parrafos: la model card aplica mean pooling sobre las representaciones de los tokens (media de los ultimos estados ocultos ponderada por la attention mask), seguido de normalizacion L2. Para queries se antepone el prefijo `"query : "` en el ejemplo de uso.

## Capacidades

- Generacion de embeddings densos de frases para similitud semantica (`pipeline: sentence-similarity`).
- Busqueda semantica y recuperacion de informacion en textos en frances: el ejemplo de la model card recupera documentos a partir de una query en frances.
- Pooling por media de tokens, con normalizacion L2 opcional.
- Truncado de entradas a 512 tokens en los ejemplos de evaluacion.
- No se ha documentado en la informacion disponible soporte de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues: solo frances segun el campo `language`.
- No dispone de modo thinking ni de generacion autoregresiva: es un modelo de encoder para embeddings, no un modelo generativo.

## Casos de uso

- Busqueda semantica local en Mac: usar mlx-embeddings para indexar documentos en frances y recuperar los mas relevantes con similitud coseno, ejecutando todo en Apple Silicon sin GPU dedicada ni nube.
- RAG (generacion aumentada por recuperacion) sobre corpus en frances: generar embeddings de chunks documentales y de las preguntas del usuario para alimentar el contexto de un modelo generativo local.
- Duplicados y deduplicacion de contenido: calcular la similitud coseno entre pares de documentos y clusterizar textos practicamente duplicados por umbral.
- Clasificacion y agrupacion de tickets o comentarios en frances: embeder los textos de entrada y usar un clasificador ligero (regresion logistica, k-NN) sobre los vectores.
- Motor de recomendacion de articulos relacionados: precalcular embeddings de un catalogo y devolver los vecinos mas cercanos a un articulo dado.
- Evaluacion y desarrollo de prototipos sin infraestructura: por el tamano reducido (455 MB) y el formato MLX, es adecuado para experimentar en un portatil antes de mover el sistema a produccion.

## Benchmarks y rendimiento

La model card incluye resultados de evaluacion en dos conjuntos de datos en frances (Alloprof: 400 queries sobre 2.000 documentos muestreados de 2.556; Syntec: 100 queries sobre 90 documentos). Los textos se truncan a 512 tokens. Segun la autora, los corpus estan muestreados, por lo que las puntuaciones son superiores a las del corpus completo y no son comparables con leaderboards.

| Modelo | Tamano | Alloprof nDCG@10 (mayor es mejor) | Syntec nDCG@10 (mayor es mejor) | Coseno con el original (mayor es mejor) |
|---|---|---|---|---|
| Original (OrdalieTech) | 2,24 GB | 52,5 | 87,5 | — |
| 8-bit (Tiendat88) | 595 MB | 52,5 | 87,7 | 0,9996 |
| 6-bit (Tiendat88, este modelo) | 455 MB | 52,4 | 88,5 | 0,9937 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estos datos de la model card.

## Requisitos de hardware

- VRAM: no disponible en la informacion proporcionada. El repositorio ocupa 0,5 GB (455 MB segun la model card), lo que da una idea del peso en memoria, pero no se ofrece una estimacion de pico de inferencia.
- Hardware objetivo: Mac con chip Apple (Apple Silicon), al usar la libreria MLX.
- GPU recomendadas: Apple Silicon; no se especifican modelos concretos de GPU dedicadas. El ejemplo usa la libreria mlx-embeddings.
- Cabe en hardware de consumo: si, en Mac con chip Apple, al ser un modelo de 455 MB.
- Opciones de despliegue: mlx-embeddings (flujo mostrado en la model card, con carga mediante `mlx_embeddings.load` y tokenizador de transformers). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa con las variantes del mismo modelo y su version original, tal como recoge la model card:

| Modelo | Tamano | Formato / cuantizacion | Contexto | Alloprof nDCG@10 | Syntec nDCG@10 | Licencia |
|---|---|---|---|---|---|---|
| OrdalieTech/Solon-embeddings-large-0.1 | 2,24 GB | safetensors (original) | no disponible; evaluacion a 512 tokens | 52,5 | 87,5 | MIT |
| Tiendat88/Solon-embeddings-large-0.1-mlx-8bit | 595 MB | MLX 8 bits | no disponible; evaluacion a 512 tokens | 52,5 | 87,7 | MIT |
| Tiendat88/Solon-embeddings-large-0.1-mlx-6bit | 455 MB | MLX 6 bits | no disponible; evaluacion a 512 tokens | 52,4 | 88,5 | MIT |

No se proporcionan datos de otros modelos de embeddings comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo se ha evaluado en frances: la model card indica explicitamente que la medicion es unicamente en frances, y el campo `language` solo incluye `fr`.
- Los resultados de Alloprof y Syntec proceden de corpus muestreados, por lo que no son comparables con leaderboards.
- Los textos de evaluacion se truncan a 512 tokens; no se documenta comportamiento con entradas mas largas.
- Es una conversion comunitaria: no esta afiliada ni respaldada por los autores originales de OrdalieTech, y el modelo es una cuantizacion de 6 bits, con la perdida de fidelidad que esto implica (coseno de 0,9937 frente al original).
- El recuento de parametros del repositorio no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.
- Licencia MIT: permite uso comercial segun la licencia, pero conviene revisar tambien las condiciones del modelo base original.
- Riesgo de alucinacion y sesgos: no hay datos especificos en la informacion disponible; al tratarse de un modelo de embeddings, el riesgo se traslada a errores de recuperacion o similitud y debe consultarse la model card del modelo original.
- Restriccion de plataforma: estaConversion esta pensada para MLX y Apple Silicon; fuera de ese entorno habria que usar el modelo original o las variantes de otro formato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/Solon-embeddings-large-0.1-mlx-6bit
- Modelo base original: https://huggingface.co/OrdalieTech/Solon-embeddings-large-0.1
- Variante 8 bits: https://huggingface.co/Tiendat88/Solon-embeddings-large-0.1-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

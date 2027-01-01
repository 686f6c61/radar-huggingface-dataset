# Tiendat88/all-MiniLM-L12-v2-mlx-6bit

## Resumen

`Tiendat88/all-MiniLM-L12-v2-mlx-6bit` es una cuantizacion a 6 bits en formato MLX del modelo de embeddings `sentence-transformers/all-MiniLM-L12-v2`. Lo publica el usuario Tiendat88 como conversion comunitaria, sin vinculacion con los autores originales, y esta pensado para ejecutar busqueda semantica y generacion de embeddings en Mac con chip Apple mediante la libreria `mlx-embeddings`. El repositorio ocupa 27 MB, frente a los 133 MB de la version original en punto flotante.

El modelo hereda la arquitectura BERT de 12 capas del original (MiniLM-L12), con pooling por media de tokens y vectores normalizados L2. La cuantizacion a 6 bits reduce el peso del modelo aproximadamente a una quinta parte manteniendo una similitud coseno de 0.9970 con la version original y resultados practicamente identicos en las dos tareas de recuperacion medidas por el autor (XQuAD en y SciFact).

Su relevancia actual es acotada pero concreta: permite desplegar un encoder de frases ligero en hardware Apple sin GPU dedicada, con un coste de almacenamiento minimo, aunque no hay verificacion independiente de la calidad de la cuantizacion y el repositorio no registra descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base MiniLM-L12 |
| Parametros totales | no disponible en la ficha (el modelo base all-MiniLM-L12-v2 tiene del orden de 33 millones; dato no verificado en esta fuente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la tokenizacion de ejemplo) |
| Tipos de cuantizacion | 6 bits (MLX); existe tambien una variante de 8 bits del mismo autor |
| Idiomas soportados | ingles (unico idioma declarado en la model card y en las etiquetas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

Es una conversion cuantizada del encoder BERT de 12 capas `all-MiniLM-L12-v2`, orientada a generar embeddings de frases mediante pooling por media de tokens y normalizacion L2. El repositorio no documenta el proceso de destilacion ni los datos de entrenamiento del modelo original; unicamente indica que se debe consultar la model card de `sentence-transformers/all-MiniLM-L12-v2` para los detalles de entrenamiento, limitaciones y citacion. No se menciona RLHF, DPO ni ajuste por instrucciones, lo cual es coherente con un modelo de embeddings y no generativo.

La innovacion tecnica destacable es la cuantizacion a 6 bits en MLX: el autor reporta que el tamano baja de 133 MB (original) a 27 MB, con una similitud coseno de 0.9970 respecto al modelo original y una variante de 8 bits de 36 MB con 0.9998. El comando de uso emplea `mlx_embeddings.load` junto con `AutoTokenizer` de Transformers y truncado a 512 tokens.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica.
- Busqueda semantica por similitud coseno entre consulta y pasajes.
- Pooling por media de tokens con normalizacion L2, segun el codigo de ejemplo del autor.
- Truncado de entradas a 512 tokens.
- Uso en Apple silicon mediante `mlx-embeddings`.
- No es un modelo generativo: no produce texto, no razona de forma autonoma, no hace tool calling ni function calling, y no tiene soporte de agentes ni modo de razonamiento.
- Sin capacidades de vision, audio ni multimodalidad.
- Soporte multilingue: no; solo ingles declarado.

## Casos de uso

- Busqueda semantica local en Mac: indexar un corpus en ingles y recuperar pasajes por similitud coseno con un consumo de disco de 27 MB para los pesos, adecuado para prototipos y herramientas de escritorio en Apple silicon.
- Deduplicacion de documentos o preguntas frecuentes: calcular embeddings de un conjunto de textos y agrupar por umbral de similitud, aprovechando que la cuantizacion conserva la geometria del espacio segun el autor.
- Sistemas de recomendacion de contenido textual: comparar titulares o descripciones en ingles contra un catalogo de articulos usando el mismo encoder para consulta y documentos.
- Filtrado previo en pipelines de RAG: hacer una primera fase de recuperacion kNN barata en local antes de reordenar con un modelo mayor, reduciendo peticiones a servicios externos.
- Clasificacion por vecino mas cercano: usar los embeddings como caracteristicas para clasificadores simples en tareas de etiquetado de texto en ingles.
- Busqueda en notas personales o correo en local: el modelo cabe en memoria con holgura y puede ejecutarse dentro de una aplicacion de escritorio sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: servir de referencia de 6 bits frente a la variante de 8 bits y al original para medir el compromiso entre tamano y calidad.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card. XQuAD en usa 600 consultas sobre 240 pasajes; SciFact usa 300 consultas sobre una muestra de 2.000 resumenes de un corpus de 5.183, por lo que los valores no son comparables con los rankings publicos. Solo se midio ingles y textos truncados a 512 tokens.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 133 MB | 94.6 | 75.2 | – |
| MLX 8-bit | 36 MB | 94.5 | 75.4 | 0.9998 |
| MLX 6-bit | 27 MB | 94.5 | 75.5 | 0.9970 |

No se han publicado resultados de benchmarks independientes ni de otras tareas (MTEB completo, recuperacion multilingue, etc.) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 27 MB; los pesos cuantizados a 6 bits caben con holgura en cualquier Mac con chip Apple, incluidos modelos con 8 GB de memoria unificada.
- No hay datos de VRAM para CUDA, porque el formato MLX esta orientado a Apple silicon y no se menciona soporte para GPUs NVIDIA.
- GPU recomendadas: no aplica; el despliegue documentado es en Apple silicon mediante la libreria `mlx-embeddings`.
- Cabe en GPU de consumo solo si se usa hardware Apple; no se documenta una ruta para RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: `mlx-embeddings` con `mlx.core`; no se documentan vLLM, llama.cpp ni Ollama para esta conversion concreta.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/all-MiniLM-L12-v2-mlx-6bit | 27 MB | 512 tokens | XQuAD en 94.5 nDCG@10; SciFact 75.5 | apache-2.0 | Hugging Face, MLX |
| Tiendat88/all-MiniLM-L12-v2-mlx-8bit | 36 MB | 512 tokens | XQuAD en 94.5 nDCG@10; SciFact 75.4 | apache-2.0 (hereda) | Hugging Face, MLX |
| sentence-transformers/all-MiniLM-L12-v2 | 133 MB | 512 tokens | XQuAD en 94.6 nDCG@10; SciFact 75.2 | apache-2.0 | Hugging Face, formato original |

La comparativa se limita a las tres variantes del mismo modelo base documentadas por el autor. No se dispone de datos de otros encoders de frases comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo documenta y mide ingles; no hay garantia de calidad en otros idiomas y el repositorio declara `language: en`.
- Entrada truncada a 512 tokens, por lo que documentos largos pierden informacion si no se fragmentan previamente.
- La cuantizacion a 6 bits puede introducir degradaciones no medidas en tareas distintas de XQuAD y SciFact, y la evaluacion proviene del propio autor, sin verificacion independiente.
- Repositorio con 0 descargas y 0 likes; el datos de parametros aparece sin verificar en el recuento y no se debe inferir tamano de pesos o VRAM a partir de el.
- Es una conversion comunitaria, no oficial; no hay soporte de los autores originales.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la recuperacion puede devolver pasajes irrelevantes si la geometria de los embeddings se degrada en dominios fuera de los medidos.
- La licencia apache-2.0 heredada del base permite uso comercial, pero no se documentan garantias ni clausulas adicionales en la conversion.
- No se documenta soporte para CUDA, vLLM ni llama.cpp, lo que limita el despliegue fuera de Apple silicon.
- El formato de la model card combina vietnamita e ingles; conviene verificar el comando de uso y las versiones de `mlx-embeddings` antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/all-MiniLM-L12-v2-mlx-6bit
- Modelo base original: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- Variante 8-bit del mismo autor: https://huggingface.co/Tiendat88/all-MiniLM-L12-v2-mlx-8bit
- Repositorio mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

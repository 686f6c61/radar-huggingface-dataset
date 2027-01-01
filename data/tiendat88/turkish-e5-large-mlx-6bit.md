# Tiendat88/turkish-e5-large-mlx-6bit

## Resumen

`Tiendat88/turkish-e5-large-mlx-6bit` es una cuantizacion de 6 bits en formato MLX del modelo de embeddings `ytu-ce-cosmos/turkish-e5-large`, orientada a busqueda semantica en turco sobre chips de Apple (Apple silicon). La conversion es de caracter comunitario, realizada por el usuario Tiendat88, y no esta afiliada a los autores originales del modelo base. Mantiene la arquitectura del original (xlm-roberta, familia E5 multilingue adaptada al turco) y expone la tarea `sentence-similarity` con pooling por media de tokens.

El modelo resuelve la necesidad de ejecutar embeddings de alta calidad en turco en equipos locales con memoria limitada: reduce el repositorio a unos 455 MB (0,5 GB en Hugging Face) frente a los 2,24 GB del original, manteniendo metricas de recuperacion practicamente identicas segun la model card (nDCG@10 de 96,6 en XQuAD tr y 54,3 en TurHistQuad). Es relevante ahora porque permite montar pipelines de recuperacion semantica y RAG en turco sin depender de GPU ni de servicios en la nube, usando el runtime `mlx-embeddings` sobre Apple silicon.

La ficha describe la cuantizacion y su uso; los detalles de entrenamiento, parametros exactos y limitaciones heredadas deben consultarse en la model card del modelo base. La informacion disponible no incluye el numero de parametros del modelo base ni la longitud de contexto declarada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xlm-roberta (transformer encoder, familia E5); cuantizacion MLX de 6 bits |
| Parametros totales | no disponible (el autor indica que el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de uso trunca a 512 tokens (`max_length=512`) |
| Tipos de cuantizacion | 6 bits (MLX); existe una variante de 8 bits del mismo autor |
| Idiomas soportados | turco (`tr`) |
| Licencia | MIT (la misma que el modelo original) |
| Formato de pesos | safetensors (formato MLX), repositorio de 0,5 GB; el autor indica 455 MB |

## Arquitectura y entrenamiento

Se trata de una cuantizacion de 6 bits, realizada con MLX, de `ytu-ce-cosmos/turkish-e5-large`. El modelo base pertenece a la familia E5 (embeddings de texto) y esta construido sobre una arquitectura xlm-roberta; la model card de esta conversion no detalla la arquitectura interna mas alla del campo `xlm-roberta` de los metadatos. El pipeline declarado es `sentence-similarity` y el autor especifica que el modelo utiliza pooling por media de tokens (mean pooling) sobre la ultima capa oculta, con normalizacion L2 de los vectores resultantes.

Esta ficha no contiene informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas del entrenamiento original; esos datos deben consultarse en la model card de `ytu-ce-cosmos/turkish-e5-large`. La unica innovacion propia de esta version es la cuantizacion: segun la model card, la version de 6 bits conserva una similitud de coseno de 0,9944 con los embeddings del modelo original, y la de 8 bits alcanza 0,9996. La cuantizacion se evaluo truncando los textos a 512 tokens y midiendo solo en turco.

## Capacidades

- Generacion de embeddings de texto en turco para tareas de similitud semantica y recuperacion de informacion.
- Busqueda semantica de documentos mediante similitud de coseno entre vectores normalizados.
- Recuperacion con formato de instruccion de E5: la model card muestra el prefijo `Instruct: Given a Turkish search query, retrieve relevant passages written in Turkish that best answer the query\nQuery: ` para las consultas.
- Pooling por media de tokens con mascara de atencion, tal como se implementa en el ejemplo de uso.
- Ejecucion local en Apple silicon mediante `mlx-embeddings`.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni uso de agentes; el modelo es exclusivamente un encoder de embeddings.
- No se declara soporte multilingue: el unico idioma listado es el turco.

## Casos de uso

- Busqueda semantica en turco sobre un corpus local: indexar fragmentos de documentos con el modelo y recuperar los mas relevantes ante una consulta en turco, usando el prefijo de instruccion de E5 y similitud de coseno. Es adecuado porque la model card reporta nDCG@10 de 96,6 en XQuAD tr y 54,3 en TurHistQuad.
- RAG (generacion aumentada por recuperacion) en turco: usar los embeddings como recuperador en un pipeline que alimente un LLM con los pasajes relevantes; el tamano de 455 MB permite ejecutarlo en el mismo equipo que otras piezas del pipeline en Apple silicon.
- Duplicados y near-duplicates documentales: calcular embeddings de articulos, tickets o noticias en turco y detectar pares con alta similitud de coseno para deduplicacion.
- Clustering y organizacion de contenidos: agrupar documentos o consultas turcas por similitud semantica sin entrenamiento adicional.
- Busqueda en aplicaciones de escritorio para macOS: integrar `mlx-embeddings` en una app nativa de Apple silicon para busqueda por significado en notas, correos o archivos locales.
- Evaluacion y prototipado de sistemas de recuperacion: comparar configuraciones de chunking o prefijos de consulta (por ejemplo, con y sin instruccion de E5) midiendo nDCG sobre conjuntos como XQuAD tr o TurHistQuad.
- Clasificacion por similitud con ejemplos: asignar etiquetas a textos turcos comparando su embedding con el de descripciones de cada clase.

## Benchmarks y rendimiento

La model card publica resultados de recuperacion en dos conjuntos en turco. Las metricas se calcularon truncando los textos a 512 tokens y midiendo unicamente en turco.

| Modelo | Tamano | XQuAD tr nDCG@10 ↑ | TurHistQuad nDCG@10 ↑ | Coseno con el original ↑ |
|---|---|---|---|---|
| ytu-ce-cosmos/turkish-e5-large (original) | 2,24 GB | 96,4 | 54,3 | – |
| Tiendat88/turkish-e5-large-mlx-8bit | 595 MB | 96,4 | 54,1 | 0,9996 |
| Tiendat88/turkish-e5-large-mlx-6bit | 455 MB | 96,6 | 54,3 | 0,9944 |

Detalles de los conjuntos segun la model card: XQuAD tr contiene 600 consultas sobre 240 documentos; TurHistQuad contiene 400 consultas sobre 1.213 documentos.

No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas de la recuperacion en turco (por ejemplo, MMLU, HumanEval o GSM8K), que ademas quedan fuera del alcance de un modelo de embeddings. Tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- Memoria: el repositorio ocupa 0,5 GB y el autor cifra la cuantizacion en 455 MB; los pesos de 6 bits caben holgadamente en la memoria unificada de cualquier Mac con Apple silicon, incluso en configuraciones base.
- GPU recomendadas: el formato MLX esta pensado para chips de Apple (series M). No se declara soporte para GPU NVIDIA ni AMD en esta version; para CUDA habria que recurrir al modelo original en otro formato.
- Cabe en hardware de consumo: si, en cualquier Mac con Apple silicon. No se ha documentado su uso en GPU de consumo x86.
- Opciones de despliegue: `mlx-embeddings` (libreria declarada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un encoder de embeddings, tampoco los formatos GGUF o cuantizaciones de llama.cpp estan disponibles en este repositorio.
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | Idiomas | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Tiendat88/turkish-e5-large-mlx-6bit | 455 MB (6 bits MLX) | Encoder de embeddings | tr | no disponible (ejemplo a 512 tokens) | XQuAD tr nDCG@10 96,6; TurHistQuad 54,3 | MIT | Hugging Face, formato MLX |
| Tiendat88/turkish-e5-large-mlx-8bit | 595 MB (8 bits MLX) | Encoder de embeddings | tr | no disponible | XQuAD tr 96,4; TurHistQuad 54,1 | MIT | Hugging Face, formato MLX |
| ytu-ce-cosmos/turkish-e5-large | 2,24 GB | Encoder de embeddings | tr | no disponible | XQuAD tr 96,4; TurHistQuad 54,3 | MIT | Hugging Face, modelo original |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se dispone de datos de otros modelos de embeddings en turco en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion comunitaria (Tiendat88) no afiliada a los autores de `ytu-ce-cosmos/turkish-e5-large`; no hay garantia de soporte ni de mantenimiento.
- Las metricas publicadas solo cubren turco y solo la tarea de recuperacion, con textos truncados a 512 tokens. No hay evaluacion en otros idiomas ni en tareas como clustering o clasificacion.
- El contexto maximo no esta declarado; el ejemplo de uso trunca a 512 tokens, por lo que textos mas largos deben trocearse.
- La cuantizacion introduce una deriva de 0,0056 de similitud de coseno respecto al original (0,9944); en aplicaciones sensibles a umbrales de similitud conviene recalibrar.
- La model card remite a la del modelo base para las limitaciones, sesgos y riesgos de alucinacion del modelo original; esta ficha no dispone de esa informacion detallada.
- No es un modelo generativo: no debe usarse para responder preguntas ni para generar texto; solo produce vectores de embedding.
- La licencia MIT proviene del modelo original y se mantiene en esta conversion; conviene revisar la model card del base para condiciones de citacion.
- El recuento de parametros del repositorio no esta verificado por el autor y no debe inferirse a partir del tamano de los pesos.
- Depende de la libreria `mlx-embeddings` y del stack MLX; fuera de Apple silicon no es directamente desplegable.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/turkish-e5-large-mlx-6bit
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-e5-large
- Variante de 8 bits: https://huggingface.co/Tiendat88/turkish-e5-large-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

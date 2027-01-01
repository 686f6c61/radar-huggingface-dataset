# Tiendat88/japanese-reranker-cross-encoder-xsmall-v1-mlx-8bit

## Resumen

`Tiendat88/japanese-reranker-cross-encoder-xsmall-v1-mlx-8bit` es una cuantizacion de 8 bits en formato MLX del reranker japones `hotchpotch/japanese-reranker-cross-encoder-xsmall-v1`. Se trata de un cross-encoder basado en XLM-RoBERTa que puntua pares consulta-documento para reordenar los resultados de un sistema de recuperacion (fase de reranking dentro de un pipeline RAG o de busqueda). El modelo reduce el peso del original de 428 MB a unos 114 MB, lo que permite ejecutarlo en Mac con chip Apple.

La relevancia practica esta en que mantiene la calidad del original con un cuarto del espacio en disco: segun la model card, obtiene 71,2 de nDCG@10 en JaQuAD y 83,9 en JaGovFaqs, practicamente identicos a los 71,0 y 83,9 del modelo sin cuantizar, con una correlacion de puntuaciones de 1,0000 respecto al original. Es una conversion comunitaria (autor Tiendat88), no afiliada a los autores originales, publicada el 1 de enero de 2027 y sin descargas ni likes en el momento de la consulta.

Al ser un cross-encoder de la familia "xsmall" y operar solo en japones, no es un modelo generativo: su salida es una puntuacion de relevancia por par (consulta, pasaje), con un maximo de 512 tokens por par.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder XLM-RoBERTa con cabeza de clasificacion (dense + tanh + out_proj) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado en el ejemplo de uso y en la evaluacion de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien una version de 6 bits |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); cabeza de clasificacion en `classifier.safetensors` |
| Libreria | mlx (mlx-embeddings) |
| Tamano del repo | 0,1 GB (pesos de 114 MB segun la model card) |
| Pipeline | text-ranking |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: codifica conjuntamente la consulta y el documento en una misma secuencia mediante un backbone XLM-RoBERTa de tamano "xsmall" y aplica una cabeza de puntuacion que produce un logit escalar. En la implementacion MLX, la cabeza se compone de una capa `dense` seguida de `tanh` y una capa `out_proj`, almacenadas aparte en `classifier.safetensors` porque `mlx-embeddings` no incluye una clase de scoring para esta arquitectura y el codigo de la model card la aplica manualmente.

Esta ficha corresponde a una cuantizacion a 8 bits del modelo original `hotchpotch/japanese-reranker-cross-encoder-xsmall-v1`, realizada por un tercero. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni sobre si se empleo RLHF o DPO; la model card remite al modelo original para esos detalles. La cuantizacion se valida comparando nDCG@10 y correlacion de puntuaciones frente al original, lo que sugiere que el proceso de compresion preserva la funcion de ranking sin reentrenamiento.

## Capacidades

- Puntuacion de relevancia de pares consulta-documento (reranking de resultados de busqueda).
- Reordenacion de candidatos recuperados por un retriever denso o disperso antes de pasarlos a un LLM en un pipeline RAG.
- Procesamiento de textos en japones exclusivamente.
- Entrada de hasta 512 tokens por par (truncado).
- Salida de logits sin normalizar; la model card indica que las puntuaciones son logits en bruto que no se mapean a 0-1.
- No es un modelo generativo: no produce texto, codigo ni razonamiento.
- No dispone de tool calling, capacidad de agentes, vision, audio ni modo de pensamiento.
- Uso en Apple silicon mediante `mlx-embeddings` y `mlx.core`.

## Casos de uso

- Reranking en pipelines RAG en japones: tras recuperar, por ejemplo, 20 pasajes candidatos con un modelo de embeddings, el cross-encoder puntua cada par (consulta, pasaje) y reordena para pasar al LLM solo los mas relevantes; su tamano de 114 MB lo hace trivial de alojar junto al retriever.
- Busqueda interna en corpus japoneses: reordenar los top-k de un indice BM25 o de un retriever vectorial para mejorar la precision en la primera pagina de resultados, con coste por query muy bajo al ser un modelo "xsmall".
- Preguntas frecuentes en administracion publica o documentacion corporativa japonesa: la model card reporta 83,9 de nDCG@10 en JaGovFaqs, por lo que es adecuado para FAQ oficiales y bases de conocimiento estructuradas.
- Recuperacion de evidencia para QA extractivo: seleccionar los pasajes que alimentan a un modelo de respuesta o a un sistema de citas, usando la puntuacion del cross-encoder como filtro de umbral.
- Ejecucion local en Mac sin GPU dedicada: al ser una conversion MLX de 8 bits, permite reranking en portatiles Apple silicon sin depender de servicios en la nube, util para prototipos y entornos con requisitos de privacidad.
- Evaluacion y experimentacion con recuperadores: usar el reranker como referencia para medir la calidad de distintos retrievers (precisamente el protocolo de la model card: 200 queries con 20 candidatos y el pasaje correcto siempre incluido).

## Benchmarks y rendimiento

La model card publica una comparativa del autor del modelo cuantizado frente al original. Las cifras proceden de 200 consultas por conjunto, con 20 candidatos recuperados por `Vietnamese_Embedding_v2` y el pasaje correcto siempre presente; textos truncados a 512 tokens; solo japones; logits en bruto sin normalizar. La propia model card advierte de que estos resultados no son comparables con rankings publicos.

| Modelo | Tamano | JaQuAD nDCG@10 | JaGovFaqs nDCG@10 | Correlacion de puntuaciones con el original |
|---|---|---|---|---|
| Original (hotchpotch) | 428 MB | 71,0 | 83,9 | - |
| Este modelo (8 bits) | 114 MB | 71,2 | 83,9 | 1,0000 |
| Version 6 bits del mismo autor | 87 MB | 71,2 | 84,2 | 0,9995 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos ocupan unos 114 MB en 8 bits; con activaciones y tokenizer el uso real es del orden de unos cientos de MB, aunque no se publican cifras exactas.
- GPU recomendadas: no requiere GPU dedicada; el formato MLX esta pensado para chips Apple (series M). No se documenta soporte en CUDA con estos pesos.
- Cabe en consumer GPU: si, en cualquier Mac con Apple silicon; para GPU NVIDIA seria necesario usar el modelo original o reconvertir los pesos a otro formato.
- Opciones de despliegue: `mlx-embeddings` con `mlx.core` (unico flujo documentado). No se ha publicado integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | JaQuAD nDCG@10 | JaGovFaqs nDCG@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (MLX 8 bits) | 114 MB | 512 | 71,2 | 83,9 | MIT | Hugging Face, libreria mlx |
| Original `hotchpotch/japanese-reranker-cross-encoder-xsmall-v1` | 428 MB | 512 | 71,0 | 83,9 | MIT | Hugging Face, transformers |
| Version 6 bits del mismo autor | 87 MB | 512 | 71,2 | 84,2 | MIT | Hugging Face, libreria mlx |
| Otros rerankers japoneses | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es entre el original y las dos cuantizaciones MLX del mismo autor; no se han encontrado en la informacion disponible modelos de referencia externos con los que compararlo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; la model card remite al modelo original para limites detallados.
- Riesgo de alucinacion: no aplica a generacion (no produce texto), pero las puntuaciones pueden ordenar mal pasajes con relevancia parcial o ambigua; las salidas son logits sin normalizar, por lo que cualquier umbral debe calibrarse por conjunto.
- Idioma: solo japones; su uso con consultas o documentos en otros idiomas no esta soportado ni medido.
- Longitud: truncado a 512 tokens por par; pasajes mas largos pierden informacion final.
- Licencia MIT, permisiva para uso comercial con atribucion; el modelo cuantizado hereda la licencia del original, pero su conversion es comunitaria y no esta afiliada a los autores originales, lo que conviene verificar antes de uso critico.
- La cabeza de puntuacion no esta integrada en `mlx-embeddings` y requiere cargarla manualmente desde `classifier.safetensors` y aplicar el codigo proporcionado; un cambio de version de la libreria puede romper el procedimiento.
- El repo registra 0 descargas y 0 likes, sin recuento de parametros verificado, lo que indica validacion externa baja.
- Las metricas publicadas proceden de 200 consultas con el pasaje correcto siempre presente y recuperados por un modelo concreto (`Vietnamese_Embedding_v2`), por lo que sobreestiman el rendimiento en produccion y no son comparables con rankings publicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/japanese-reranker-cross-encoder-xsmall-v1-mlx-8bit
- Modelo base original: https://huggingface.co/hotchpotch/japanese-reranker-cross-encoder-xsmall-v1
- Version de 6 bits del mismo autor: https://huggingface.co/Tiendat88/japanese-reranker-cross-encoder-xsmall-v1-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

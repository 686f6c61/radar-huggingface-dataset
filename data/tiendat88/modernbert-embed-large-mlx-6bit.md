# Tiendat88/modernbert-embed-large-mlx-6bit

## Resumen

`Tiendat88/modernbert-embed-large-mlx-6bit` es una conversion comunitaria cuantizada a 6 bits en formato MLX del modelo de embeddings `lightonai/modernbert-embed-large`, pensada para ejecutar busqueda semantica en chips de Apple (Apple silicon) mediante la libreria `mlx-embeddings`. El modelo original esta basado en la arquitectura ModernBERT, un transformer encoder con atencion de contexto largo y optimizaciones para inferencia eficiente; esta version reduce el peso del repositorio a 346 MB (frente a 1,58 GB del original) manteniendo una similitud coseno de 0,9941 respecto al modelo sin cuantizar.

El modelo resuelve tareas de sentence-similarity y recuperacion semantica en ingles: genera embeddings normalizados de textos y consultas que pueden compararse por producto escalar para rankear documentos. Su relevancia practica radica en que permite desplegar un encoder de embeddings de buena calidad en portatiles y equipos con Apple silicon sin depender de GPU dedicadas ni de servicios en la nube.

Se trata de una conversion no oficial, no afiliada a los autores originales, con licencia Apache 2.0 heredada del modelo base. Solo se ha validado en ingles y con textos truncados a 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en la evaluacion reportada (truncado); la longitud maxima nativa del modelo base no se indica en la informacion disponible |
| Tipos de cuantizacion | 6 bits (MLX); existe tambien una variante comunitaria de 8 bits |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx / mlx-embeddings |
| Tamano del repo | 0,3 GB (346 MB) |
| Pipeline | sentence-similarity |
| Pooling | mean pooling (aplicado por la libreria) |
| Salida | embeddings normalizados L2 |

## Arquitectura y entrenamiento

La arquitectura subyacente es ModernBERT, un transformer encoder disenado para tareas de representacion y clasificacion con eficiencia mejorada frente a los encoders clasicos. El modelo produce representaciones por token y la libreria `mlx-embeddings` aplica mean pooling para obtener un unico vector por texto, que se normaliza con norma L2 antes de calcular similitudes.

Sobre el entrenamiento del modelo base (`lightonai/modernbert-embed-large`) no se proporcionan detalles en la informacion disponible: no se indican numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO. Esta version concreta es una cuantizacion post-entrenamiento a 6 bits realizada por la comunidad; no se especifica el metodo exacto de cuantizacion ni si se aplico calibracion. La model card indica que los detalles de entrenamiento, limitaciones y citacion deben consultarse en la ficha del modelo original.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion (pipeline sentence-similarity).
- Busqueda semantica documento-consulta mediante productos escalares entre embeddings normalizados.
- Soporte de prefijos de tarea (`search_query:` y `search_document:`) en el uso mostrado, orientados a recuperacion.
- Mean pooling integrado en la libreria `mlx-embeddings`.
- Ejecucion en Apple silicon mediante MLX.
- Capacidades multilingues: no disponibles; solo se declara y evalua ingles.
- Tool calling, agentes, vision, audio o modo de razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica local en macOS: indexar documentos y consultas con prefijos `search_document:` y `search_query:`, calcular embeddings con `mlx-embeddings` y rankear por producto escalar; adecuado porque el modelo ocupa 346 MB y se ejecuta en Apple silicon sin GPU dedicada.
- Asistente de busqueda interna para equipos con portatiles Mac: desplegar un indice vectorial local sobre documentacion tecnica en ingles y consultar sin enviar datos a la nube, gracias al formato MLX optimizado para memoria unificada.
- Deduplicacion y agrupacion de textos: comparar embeddings de articulos, tickets o registros en ingles para detectar duplicados por similitud coseno; el modelo mantiene 0,9941 de similitud coseno con el original, suficiente para tareas de clustering.
- Recomendacion de contenido por similitud: generar embeddings de resumenes o descripciones y recuperar los elementos mas cercanos a una consulta del usuario en aplicaciones de lectura o catalogo.
- RAG ligero en aplicaciones de escritorio: usar los embeddings como primera etapa de recuperacion antes de pasar los documentos seleccionados a un modelo generativo, con truncado a 512 tokens por fragmento.
- Filtrado de candidatos en pipelines de anotacion o revision: ordenar manualmente grandes lotes de pares texto-texto por afinidad semantica antes de la revision humana.

## Benchmarks y rendimiento

La model card reporta evaluaciones en ingles con textos truncados a 512 tokens. Los valores de SciFact se calcularon sobre un corpus muestreado (2.000 de 5.183 documentos), por lo que la propia ficha advierte que no son comparables con tablas de ranking oficiales.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (lightonai/modernbert-embed-large) | 1,58 GB | 97,1 | 80,5 | – |
| MLX 8-bit (Tiendat88) | 444 MB | 97,2 | 80,5 | 0,9996 |
| MLX 6-bit (este modelo) | 346 MB | 97,0 | 80,3 | 0,9941 |

Detalles de evaluacion: XQuAD en con 600 consultas sobre 240 documentos; SciFact con 300 consultas sobre 2.000 documentos muestreados de 5.183. Solo se midio ingles.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 346 MB en disco; el modelo cabe holgadamente en la memoria unificada de cualquier Mac con Apple silicon, aunque no se proporciona una estimacion oficial de memoria en ejecucion.
- GPU: orientado a Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); no se indican requisitos para GPU NVIDIA o AMD.
- GPU de consumo: el modelo esta pensado para ejecutarse en Mac de consumo; el despliegue en RTX 4090 u otras GPU de consumo no esta documentado en la informacion disponible.
- Opciones de despliegue: `mlx-embeddings` (libreria indicada en la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto/evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tiendat88/modernbert-embed-large-mlx-6bit | 346 MB | 512 tokens en evaluacion | Apache 2.0 | Hugging Face, MLX |
| Tiendat88/modernbert-embed-large-mlx-8bit | 444 MB | 512 tokens en evaluacion | Apache 2.0 | Hugging Face, MLX |
| lightonai/modernbert-embed-large | 1,58 GB | no disponible en la informacion dada | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo declara el idioma `en` y la evaluacion se limito a ingles; el rendimiento en castellano u otros idiomas no esta medido.
- Contexto truncado: los ejemplos y evaluaciones cortan a 512 tokens; textos mas largos deben fragmentarse.
- Evaluacion sobre corpus muestreados: los resultados de SciFact no son comparables con rankings oficiales.
- Conversion comunitaria: no esta afiliada a los autores originales; el metodo de cuantizacion a 6 bits no se detalla.
- Perdida de fidelidad por cuantizacion: la similitud coseno con el original es 0,9941, no identica; puede afectar a tareas muy sensibles a pequenas diferencias de ranking.
- Sesgos y alucinacion: no se documentan sesgos conocidos en la informacion disponible; al tratarse de un encoder de embeddings, no genera texto, pero los resultados de recuperacion pueden reflejar sesgos del corpus de entrenamiento del modelo base.
- Licencia: Apache 2.0 permite uso comercial con las obligaciones de atribucion y aviso correspondientes; conviene revisar la ficha del modelo base para condiciones adicionales.
- Advertencia de parametros: el recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/modernbert-embed-large-mlx-6bit
- Modelo base: https://huggingface.co/lightonai/modernbert-embed-large
- Variante 8-bit: https://huggingface.co/Tiendat88/modernbert-embed-large-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

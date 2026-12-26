# Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit

## Resumen

WeMM-Embedding-Omni-9B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo de embeddings multimodal tencent/WeMM-Embedding-Omni-9B, publicada por Xylolabs. Su proposito es ofrecer un modelo de extraccion de caracteristicas (feature-extraction) ejecutable en el stack MLX de Apple, reduciendo el peso del repositorio a 8,5 GB manteniendo una fidelidad casi identica al original en BF16.

El modelo base emplea una arquitectura de tipo Qwen3.5 (segun los tags del repositorio) y produce embeddings de hasta 4096 dimensiones con soporte de Matryoshka Representation Learning (MRL), lo que permite truncar el vector a 256 o 64 dimensiones sin reentrenar. La cuantizacion es afin de 8 bits con un tamano de grupo de 64, generada a partir del checkpoint `b9a50bdfe95e`.

Es relevante para desarrolladores que necesitan busqueda semantica, recuperacion de informacion o sistemas RAG en hardware Apple Silicon, donde el ecosistema MLX permite cargar pesos cuantizados de forma nativa. La build esta pensada para entradas de texto; para imagenes el autor remite a una build GGUF independiente. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (segun tag `qwen3_5`) |
| Parametros totales | 9B (segun el nombre del modelo; no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afin con `group_size=64` (MLX); existe build hermana de 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato nativo MLX) |

## Arquitectura y entrenamiento

La ficha del autor no documenta en detalle el entrenamiento del modelo original; los datos disponibles indican que se trata de un modelo de embeddings derivado de tencent/WeMM-Embedding-Omni-9B con arquitectura Qwen3.5. El pooling se realiza sobre el token final `` (ID 248077), seguido de un truncado a la dimension solicitada (de 64 a 4096), casteo a BF16 y normalizacion L2 en BF16. El soporte de MRL (Matryoshka Representation Learning) permite construir embeddings de longitud variable para reducir costes de almacenamiento y similitud vectorial.

La cuantizacion aplicada por Xylolabs es afin de 8 bits con agrupacion por bloques de 64 elementos, generada con el pipeline `tensix-bfp-gptq` de Xylolabs a partir del checkpoint `b9a50bdfe95e` del modelo base. El autor reporta una evaluacion frente a BF16 sobre 2.170 textos y sobre el benchmark SciFact (300 queries), obteniendo cosenos superiores a 0,9997 en todas las dimensiones MRL evaluadas.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion de informacion.
- Embeddings de dimension reducible mediante MRL: 4096, 256 y 64 dimensiones (rango configurable de 64 a 4096).
- Normalizacion L2 integrada en la salida (`wemm_mlx.encode`).
- Pipeline de `feature-extraction` compatible con la libreria MLX.
- Capa de imagen: la model card indica que, para entradas de imagen, debe usarse la build GGUF hermana y no esta version MLX.
- Integracion con `mlx-lm` y `tokenizers` mediante `snapshot_download`.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no un modelo generativo.

## Casos de uso

- Busqueda semantica en aplicaciones de escritorio para macOS: el modelo se carga con MLX en Apple Silicon y se usa para indexar y consultar documentos con embeddings de 256 o 64 dimensiones reduciendo memoria y latencia.
- Sistemas RAG en local: generar embeddings de fragmentos de documentacion y consultas en una unica pasada, con normalizacion L2 lista para similitud coseno, sin depender de APIs externas.
- Clustering y deduplicacion de corpus: usar las dimensiones MRL de 64 bits para agrupar textos con coste de memoria minimo, y las de 4096 cuando se requiere maxima precision.
- Recuperacion cientifica: la evaluacion en SciFact (nDCG@10 de 0,8005 y Recall@10 de 0,9277) sugiere uso en busqueda de articulos o afirmaciones cientificas con vocabulario tecnico.
- Filtrado de contenido en pipelines de moderacion: representar mensajes y comparar contra embeddings de referencia de categorias conocidas.
- Motor de recomendacion basado en texto: indexar descripciones de producto o articulos y recuperar vecinos por similitud.
- Evaluacion comparativa de cuantizaciones: servir como referencia de fidelidad de la build 8-bit frente a BF16 y frente a la build 6-bit del mismo autor.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos con MLX CUDA sobre NVIDIA H200 contra BF16, sobre 2.170 textos y SciFact (300 queries):

| Metrica | Xylolabs MLX 8-bit |
|---|---|
| Cosino 4096 dims | 0,99971 |
| Cosino 256 dims | 0,99980 |
| Cosino 64 dims | 0,99988 |
| SciFact nDCG@10 | 0,8005 |
| SciFact Recall@10 | 0,9277 |

No se han publicado resultados comparativos frente a otros modelos de embeddings en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 8,5 GB (8.432.776.252 bytes segun el autor). La VRAM/RAM necesaria para inferencia debe estimarse a partir de este peso, no del recuento de parametros no verificado.
- Entorno previsto: Apple Silicon con MLX (`mlx`, `mlx-lm`); el autor reporta mediciones de fidelidad ejecutadas tambien con MLX CUDA sobre NVIDIA H200.
- No se documentan requisitos de VRAM concretos, GPU recomendadas ni compatibilidad con consumer GPU no Apple.
- No se documentan opciones de despliegue tipo vLLM, llama.cpp o Ollama para esta build; la ruta indicada es MLX (`wemm_mlx.load` y `wemm_mlx.encode`).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones MRL | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit | 9B | no disponible | 64 a 4096 | Apache-2.0 | safetensors (MLX) |
| Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit | 9B | no disponible | 64 a 4096 | Apache-2.0 | safetensors (MLX) |
| Xylolabs/WeMM-Embedding-Omni-9B-GGUF | 9B | no disponible | 64 a 4096 (soporta imagen) | Apache-2.0 | GGUF |
| tencent/WeMM-Embedding-Omni-9B | 9B | no disponible | 64 a 4096 | Apache-2.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estas builds mas alla de la fidelidad frente a BF16 reportada para la version 8-bit. No se han identificado en la informacion disponible otros modelos de embeddings multimodales de 9B con MRL para comparar en detalle.

## Limitaciones y advertencias

- Esta build MLX esta orientada a entradas de texto; para imagenes debe usarse la build GGUF hermana.
- El recuento de parametros (9B) no esta verificado por el autor del repositorio; el unico dato dimensional confirmado es el tamano de 8,5 GB del repositorio.
- No se documentan sesgos, composicion del dataset de entrenamiento ni idiomas soportados del modelo base.
- No hay datos de contexto maximo, latencia ni throughput publicados.
- Los benchmarks de fidelidad fueron medidos con MLX CUDA sobre H200, no en Apple Silicon; el rendimiento real en hardware de consumo puede diferir.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el aviso NOTICE incluido por el autor y la licencia del modelo base tencent/WeMM-Embedding-Omni-9B.
- Al ser una cuantizacion, existe una pequena perdida de fidelidad frente a BF16 (coseno minimo reportado 0,99971), aceptable para recuperacion pero a considerar en tareas sensibles a la precision del embedding.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Build GGUF hermana: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF
- Build MLX 6-bit hermana: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-9b-mlx-8bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq

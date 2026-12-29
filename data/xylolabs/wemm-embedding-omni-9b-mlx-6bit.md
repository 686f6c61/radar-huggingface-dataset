# Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit

## Resumen

WeMM-Embedding-Omni-9B-MLX-6bit es una cuantizacion en 6 bits, en formato MLX, del modelo de embeddings tencent/WeMM-Embedding-Omni-9B, publicada por Xylolabs y pensada para ejecucion en Apple Silicon mediante la libreria MLX. La build emplea cuantizacion afina con `group_size=64` y conserva la capacidad de generar embeddings de texto con dimension reducible gracias a MRL (Matryoshka Representation Learning), con dimensiones seleccionables entre 64 y 4096. El repositorio ocupa 6,5 GB y el artefacto pesa 6.449.118.001 bytes.

El modelo base pertenece a la familia Qwen 3.5 y esta orientado a `feature-extraction`: su funcion es producir representaciones vectoriales para busqueda semantica, recuperacion de informacion y clustering, no generar texto. La relevancia de esta build radica en que permite ejecutar un modelo de embeddings de 9.000 millones de parametros en memoria unificada de equipos Apple sin salir del ecosistema MLX, con una perdida de similitud coseno respecto a BF16 inferior al 0,2 % segun las mediciones del autor.

La model card advierte de que esta build es solo para entradas de texto; para entradas de imagen hay que usar la variante GGUF del mismo autor (Xylolabs/WeMM-Embedding-Omni-9B-GGUF). El conteo de parametros de la etiqueta no esta verificado y no debe usarse para inferir el tamano del archivo de pesos ni la VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5; base tencent/WeMM-Embedding-Omni-9B) |
| Parametros totales | 9B (denominacion del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6 bits, cuantizacion afina con group_size=64 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (cuantizado) |
| Libreria | mlx |
| Pipeline | feature-extraction |
| Dimensiones de embedding (MRL) | 64 a 4096 |
| Tamano del repositorio | 6,5 GB (artefacto de 6.449.118.001 bytes) |
| Modelo base | tencent/WeMM-Embedding-Omni-9B (commit b9a50bdfe95e) |

## Arquitectura y entrenamiento

La build es una cuantizacion post-entrenamiento del modelo tencent/WeMM-Embedding-Omni-9B, que a su vez parte de la familia Qwen 3.5 y se convierte en un modelo de embeddings mediante pooling del token final `` (ID 248077). El proceso de `encode` de la libreria `wemm_mlx` recorta la representacion a la dimension solicitada (entre 64 y 4096), convierte a BF16 y normaliza L2 en BF16. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La innovacion tecnica de esta release concreta es la cuantizacion MLX 6 bits con grupo de 64, aplicada por Xylolabs. Las mediciones del autor, realizadas con MLX CUDA en NVIDIA H200 y comparadas contra BF16 sobre 2.170 textos, muestran una similitud coseno de 0,99831 a 4096 dimensiones, 0,99886 a 256 y 0,99930 a 64, ademas de SciFact nDCG@10 de 0,8025 y Recall@10 de 0,9277 con 300 consultas.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica, recuperacion y similitud.
- Pooling del token `` (ID 248077) como representacion final.
- Dimension de embedding configurable de 64 a 4096 mediante MRL, con normalizacion L2 en BF16.
- Recorte de dimension sin reentrenamiento (Matryoshka), util para indexacion a menor coste.
- Ejecucion en MLX sobre Apple Silicon.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; es un modelo de extraccion de caracteristicas, no generativo.
- Capacidades multilingues: no disponibles (idiomas no declarados en la ficha).
- Capacidades de vision o audio: no disponibles en esta build; la model card indica que esta variante es solo de texto y que para imagenes se debe usar la variante GGUF.

## Casos de uso

- Busqueda semantica en corpus de empresa: indexar documentos con embeddings de hasta 4096 dimensiones y recuperar por similitud coseno, ejecutando la inferencia en Mac con MLX sin depender de GPU NVIDIA.
- Recuperacion aumentada (RAG) en aplicaciones locales: usar dimensiones reducidas (256 o 64) para reducir tamano de indice y latencia, aprovechando que la caida de similitud frente a BF16 es inferior al 0,2 %.
- Clustering y deduplicacion de textos: agrupar articulos, tickets o reseñas con embeddings L2-normalizados a 64 o 256 dimensiones.
- Filtrado de candidatos en pipelines de recuperacion: generar embeddings de consulta y documentos para un primer paso de reordenacion (reranking) barato antes de un modelo generativo.
- Evaluacion de calidad de datos: detectar duplicados o incoherencias en datasets de entrenamiento comparando similitud coseno entre muestras.
- Prototipado en equipos de desarrollo con Mac: la API de `wemm_mlx` permite cargar el modelo con `snapshot_download` y ejecutar la codificacion en unas pocas lineas de Python, adecuado para pruebas de concepto de sistemas de recomendacion de contenido.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con MLX CUDA en NVIDIA H200 frente a BF16, sobre 2.170 textos y SciFact (300 consultas):

| Build | Tamano (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6.449.118.001 | 0,99831 | 0,99886 | 0,99930 | 0,8025 | 0,9277 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas generativas; no son aplicables a un modelo de embeddings.

## Requisitos de hardware

- El repositorio ocupa 6,5 GB; la model card no publica requisitos de VRAM ni de memoria unificada. Por el tamano del artefacto, la carga exige al menos en torno a 6,5 GB de memoria disponible para los pesos, mas el overhead del runtime, valor a confirmar por el usuario.
- Destinado a Apple Silicon mediante MLX; no se indican GPU NVIDIA o AMD compatibles.
- Las mediciones de precision del autor se realizaron en NVIDIA H200 mediante MLX CUDA, pero la distribucion esta pensada para inferencia MLX.
- Opciones de despliegue: MLX y mlx-lm, con la libreria `wemm_mlx` incluida en el repositorio. No se documentan formulas para vLLM, llama.cpp, Ollama o TGI en esta build; la card menciona la variante GGUF para imagenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit | 9B (base) | no disponible | MLX 6 bits (safetensors) | Apache-2.0 | Hugging Face, 152 descargas |
| tencent/WeMM-Embedding-Omni-9B | 9B | no disponible | safetensors (BF16) | Apache-2.0 | Hugging Face (modelo base) |
| Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit | 9B (base) | no disponible | MLX 8 bits | Apache-2.0 | Hugging Face |
| Xylolabs/WeMM-Embedding-Omni-9B-GGUF | 9B (base) | no disponible | GGUF | Apache-2.0 | Hugging Face; soporta imagenes |

No se dispone de comparativas frente a otras familias de embeddings.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; dependen del modelo base tencent/WeMM-Embedding-Omni-9B y de su dataset de entrenamiento, no documentado en la informacion proporcionada.
- Riesgo de alucinacion: el modelo produce representaciones, no texto generado; el riesgo relevante es el de falsos positivos en recuperacion por similitud coseno en dominios fuera de distribucion.
- Limitaciones de contexto e idioma: no se han declarado la longitud de contexto ni los idiomas soportados.
- Restriccion de uso: esta build es solo para texto; para entradas de imagen hay que usar la variante GGUF.
- La cuantizacion 6 bits introduce una perdida de similitud coseno de aproximadamente 0,001-0,002 frente a BF16; en tareas sensibles conviene validar contra la version BF16.
- Restricciones de licencia: Apache-2.0, sin restricciones comerciales identificadas.
- Caveat para produccion: la receta de inferencia depende de la libreria `wemm_mlx` incluida en el snapshot (se anade al `sys.path`); no es una carga estandar de transformers o vLLM.
- El recuento de parametros de la etiqueta no esta verificado; no debe usarse para dimensionar hardware.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit
- Variante GGUF: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-9b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmarks completos: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit/tree/main/BENCHMARKS.md

# Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit

## Resumen

WeMM-Embedding-Omni-9B-MLX-6bit es una cuantizacion en 6 bits para el framework MLX de Apple del modelo de embeddings tencent/WeMM-Embedding-Omni-9B, publicada por Xylolabs. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) orientado a generar representaciones vectoriales densas de texto, con soporte de Matryoshka Representation Learning (MRL), lo que permite truncar el vector de salida a dimensiones reducidas (64, 256, 4096) sin reentrenar.

El modelo esta construido sobre la arquitectura qwen3_5 y se distribuye en formato safetensors con pesos cuantizados de forma afin (`group_size=64`), pensados para ejecutarse en Apple Silicon mediante `mlx` y `mlx-lm`. La relevancia actual estriba en que permite desplegar un encoder de 9B en hardware de consumo Apple con una perdida de fidelidad muy baja respecto a BF16 (coseno superior a 0,998 en las dimensiones evaluadas), habilitando busqueda semantica y RAG de alta calidad en local.

El repo ocupa 6,5 GB y la licencia es Apache-2.0, heredada del modelo base. La model card advierte de que esta build es solo para texto: para entradas de imagen debe usarse la variante GGUF del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, afin, `group_size=64` (existe variante MLX 8 bits del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es tencent/WeMM-Embedding-Omni-9B, un encoder de la familia qwen3_5 con 9.000 millones de parametros nominales. La build de Xylolabs aplica cuantizacion afin de 6 bits con tamano de grupo 64 sobre los pesos, manteniendo el tokenizador y la logica de pooling del original. El pooling se realiza sobre el token final `` (ID 248077), se recorta a la dimension MRL solicitada (de 64 a 4096), se convierte a BF16 y se normaliza L2 en BF16.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de esta build es la propia cuantizacion MLX 6-bit, que reduce el peso del repo a 6,45 GB con una degradacion minima frente a BF16.

## Capacidades

- Generacion de embeddings de texto densos para tareas de recuperacion y similitud semantica.
- Soporte de MRL (Matryoshka Representation Learning): permite truncar la salida a 64, 256 o 4096 dimensiones segun el compromiso entre coste y precision.
- Pooling sobre token especial `` con normalizacion L2 en BF16.
- Ejecucion nativa en Apple Silicon mediante `mlx` y `mlx-lm`.
- Extraccion de caracteristicas (`feature-extraction`) como pipeline principal.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision: no en esta build; la model card indica que para imagenes debe usarse la variante GGUF.

## Casos de uso

- Busqueda semantica local en Apple Silicon: el modelo genera embeddings de 256 o 4096 dimensiones que pueden indexarse en un almacen vectorial (FAISS, Chroma, LanceDB) ejecutandose integramente en un Mac con MLX, sin depender de la nube.
- RAG sobre documentacion tecnica: con MRL a 256 dimensiones se reduce el almacenamiento del indice y se acelera la recuperacion, manteniendo un coseno de 0,99886 frente a BF16 segun la model card.
- Deduplicacion y clustering de corpus: los embeddings normalizados permiten agrupar documentos o detectar duplicados cercanos mediante similitud coseno en pipelines batch.
- Filtrado de recuperacion en buscadores cientificos: la evaluacion SciFact (nDCG@10 de 0,8025 y Recall@10 de 0,9277) indica que el modelo es adecuado para recuperacion de evidencia en dominios cientificos.
- Clasificacion zero-shot por prototipos: comparando el embedding de un texto con embeddings de etiquetas precalculadas se puede construir un clasificador ligero sin entrenamiento adicional.
- Sistemas de recomendacion por contenido: representar items textuales (descripciones, resenas) como vectores y calcular vecinos mas cercanos para sugerir contenido similar.
- Moderacion y deteccion de similitud entre consultas: util para cache semantico de respuestas en asistentes, reduciendo llamadas a un LLM generativo cuando la consulta coincide con una previa.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos con MLX CUDA en NVIDIA H200 frente a BF16 sobre 2.170 textos (coseno a 4096, 256 y 64 dimensiones MRL) y SciFact (300 consultas):

| Build | Tamano (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6.449.118.001 | 0,99831 | 0,99886 | 0,99930 | 0,8025 | 0,9277 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo es un encoder y no un generador.

## Requisitos de hardware

- VRAM estimada: el repo pesa 6,5 GB en disco; en inferencia se necesita aproximadamente esa cantidad de memoria unificada mas el overhead de activaciones, por lo que encaja en Mac con 16 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 en configuraciones Pro/Max/Ultra) por el uso de MLX. La model card reporta mediciones en NVIDIA H200 con MLX CUDA, aunque el destino principal es Apple.
- Cabe en GPU de consumo: si, en Mac con 16 GB o mas de memoria unificada. En GPUs NVIDIA consumer no es el formato nativo (se usaria la variante GGUF).
- Opciones de despliegue: `mlx` y `mlx-lm` (libreria declarada), con `tokenizers` para el tokenizador. Para entornos CUDA o multiplataforma, usar la variante GGUF del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit | 9B (nominal) | no disponible | Apache-2.0 | safetensors MLX 6-bit | Build cuantizada para Apple Silicon |
| Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit | 9B (nominal) | no disponible | Apache-2.0 | safetensors MLX 8-bit | Variante de mayor precision del mismo autor |
| tencent/WeMM-Embedding-Omni-9B | 9B | no disponible | Apache-2.0 | safetensors BF16 | Modelo base sin cuantizar |
| Xylolabs/WeMM-Embedding-Omni-9B-GGUF | 9B (nominal) | no disponible | Apache-2.0 | GGUF | Variante para texto e imagen |

No se dispone en la informacion proporcionada de comparativas con modelos de embeddings de otros autores (por ejemplo, de la familia BGE o E5).

## Limitaciones y advertencias

- Solo texto: la model card indica explicitamente que para entradas de imagen debe usarse la variante GGUF.
- Alucinacion: al ser un encoder, no genera texto; el riesgo de alucinacion se traslada a los sistemas que consumen sus embeddings (por ejemplo, RAG que confia en recuperaciones erroneas).
- Sesgos: no disponibles en la informacion proporcionada; dependen del corpus de entrenamiento del modelo base.
- Idiomas: no disponibles; no se puede confirmar el soporte multilingue.
- Contexto: la longitud maxima de contexto no esta documentada en la informacion disponible.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar `NOTICE` del repo y la licencia del modelo base.
- Caveat de produccion: el recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el. Ademas, la build esta orientada a MLX, por lo que en entornos CUDA o Linux conviene usar la variante GGUF.
- Dependencia de ecosistema: requiere `mlx` y `mlx-lm`, lo que limita su despliegue fuera de Apple Silicon sin conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-6bit
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-MLX-8bit
- Variante GGUF: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-9b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

# Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit

## Resumen

`Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit` es una conversion cuantizada a 5 bits del modelo de embeddings multimodales `ibm-granite/granite-embedding-748m-vision-r2` de IBM, empaquetada en el formato de `mlx-vlm` para su ejecucion sobre silicio Apple (M1/M2/M3/M4) mediante el framework MLX. El modelo original es un encoder dual texto-imagen orientado a recuperacion documental multimodal y extraccion de caracteristicas, con capacidad de generar embeddings de vector unico (768 dimensiones, CLS) y embeddings multi-vector por token (128 dimensiones, estilo ColBERT con MaxSim).

La relevancia de esta variante concreta reside en que reduce el peso del repositorio a 1,063 GB frente a los 1,187 GB de la version de 8 bits, manteniendo una similitud coseno de 0,997098 en texto y 0,996270 en imagen respecto al modelo BF16 de referencia, y un 100 % de acierto top-1 tanto en recuperacion de texto como en MaxSim sobre el conjunto de evaluacion del autor. Es, por tanto, una opcion practica para desplegar busqueda semantica multimodal en portatiles y equipos Apple sin GPU dedicada.

La cuantizacion es selectiva: el encoder visual SigLIP2, los embeddings de posicion y adicionales, y las capas de normalizacion permanecen en BF16, mientras que el encoder de texto, el conector Q-Former y las matrices de proyeccion se cuantizan a 5 bits con cuantizacion afin por grupo de 64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `modernvbertr2_granite_naflex_qformer` (encoder de texto ModernVBERT + encoder visual SigLIP2 + conector Q-Former) |
| Parametros totales | 748 M (segun el identificador del modelo base; recuento no verificado en la ficha) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit affine, grupo de 64; encoder visual, posicionales y normas en BF16 |
| Idiomas soportados | no disponible (la evaluacion del autor usa 18 consultas multilingues) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo base combina un encoder de texto de la familia ModernVBERT con un encoder visual SigLIP2 y un conector Q-Former que proyecta las representaciones visuales al espacio del texto. El resultado son embeddings alineados texto-imagen que permiten tanto busqueda de documentos renderizados como busqueda por similitud entre consultas y paginas. La variante aqui descrita no reentrena el modelo: aplica una cuantizacion post-entrenamiento afin de 5 bits con tamano de grupo 64 sobre el encoder de texto, el Q-Former y las matrices de proyeccion, dejando en BF16 el encoder visual SigLIP2, los embeddings de posicion y adicionales, y las normas. La conversion se realizo desde el commit `7998c8b63ecc` del repositorio de IBM.

La model card remite al repositorio upstream para los detalles de datos de entrenamiento, composicion del dataset y evaluacion ViDoRe, por lo que esta ficha no dispone de esa informacion. El autor reporta metricas de fidelidad frente al modelo BF16 medidos en un Apple M4 con `mlx-vlm` 0.8.5 sobre 18 consultas multilingues, 18 documentos de texto y 12 paginas documentales renderizadas.

## Capacidades

- Generacion de embeddings de texto e imagen en un espacio compartido (recuperacion multimodal).
- Embeddings de vector unico de 768 dimensiones (CLS) para busqueda densa clasica.
- Embeddings multi-vector de 128 dimensiones por token con puntuacion MaxSim, en estilo ColBERT, para recuperacion de mayor precision.
- Recuperacion documental sobre paginas renderizadas (document retrieval), segun la etiqueta `document-retrieval` del repositorio.
- Extraccion de caracteristicas (`feature-extraction`) como tarea principal del pipeline.
- Soporte multilingue en la evaluacion del autor (18 consultas multilingues), aunque la lista oficial de idiomas no esta publicada.
- Servido como endpoint compatible con OpenAI `/v1/embeddings` mediante `python -m mlx_vlm.server --embedding-model`.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en corpus documentales renderizados: indexar paginas PDF o capturas como imagenes y recuperar las mas relevantes para una consulta textual mediante similitud coseno sobre embeddings CLS de 768 dimensiones. La ventana de contexto no esta publicada, pero el enfoque Q-Former con SigLIP2 esta disenado para paginas documentales completas.
- Recuperacion multimodal en aplicaciones macOS/iOS: al estar en formato MLX, el modelo se ejecuta de forma nativa en Apple Silicon, lo que permite integrar busqueda sobre documentos e imagenes directamente en apps de escritorio sin servidor externo.
- Reranking fino con MaxSim: usar los embeddings multi-vector de 128 dimensiones para reordenar los candidatos devueltos por una primera fase de recuperacion densa, aprovechando la metrica MaxSim con una MAE de 0,0504 frente al modelo BF16.
- Servicio de embeddings compatible con OpenAI: desplegar `mlx_vlm.server` como backend de `/v1/embeddings` para alimentar pipelines RAG existentes que ya hablan el protocolo de OpenAI, sustituyendo el backend sin cambiar el codigo cliente.
- Clasificacion y agrupamiento de documentos e imagenes: extraer embeddings de un lote de paginas y aplicar clustering o clasificacion por vecino mas cercano para organizar archivos por tematica.
- Prototipado en portatil Apple: con 1,063 GB de pesos, es viable cargar el modelo en un MacBook con 8-16 GB de memoria unificada para experimentar con recuperacion multimodal antes de pasar a produccion en servidor.
- Filtrado de duplicados y near-duplicates en repositorios documentales: comparar embeddings CLS de paginas para detectar versiones casi identicas de un mismo documento.

## Benchmarks y rendimiento

Metricas de fidelidad frente al modelo BF16 reportadas por el autor (Apple M4, `mlx-vlm` 0.8.5, 18 consultas multilingues, 18 documentos de texto, 12 paginas renderizadas):

| Cuantizacion | Tamano | Text cos | Image cos | Text top-1 | MaxSim top-1 | MaxSim MAE |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,187 GB | 0,999876 | 0,999849 | 100,0 % | 100,0 % | 0,0085 |
| MLX 6-bit | 1,104 GB | 0,999223 | 0,998960 | 100,0 % | 100,0 % | 0,0271 |
| **MLX 5-bit** | **1,063 GB** | **0,997098** | **0,996270** | **100,0 %** | **100,0 %** | **0,0504** |
| MLX 4-bit | 1,022 GB | 0,989382 | 0,982670 | 100,0 % | 100,0 % | 0,1061 |

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, ViDoRe) en la informacion disponible; la model card remite al repositorio upstream para la evaluacion ViDoRe.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 1,1 GB y los pesos cuantizados 1,063 GB; con overhead de ejecucion en MLX se puede estimar un consumo en torno a 1,5-2 GB de memoria unificada, aunque no hay una cifra oficial publicada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No esta pensado para CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; en GPUs NVIDIA no es directamente ejecutable con `mlx-vlm`.
- Opciones de despliegue: `mlx-vlm` (libreria Python), servidor integrado `mlx_vlm.server` con endpoint `/v1/embeddings` compatible con OpenAI. No se ofrece GGUF ni soporte para vLLM, llama.cpp, Ollama o TGI en esta variante.
- Latencia y throughput: no disponibles; las mediciones del autor se centran en fidelidad numerica, no en velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs granite-embedding-748m-vision-r2 MLX 5-bit | 748 M | no disponible | 5-bit affine (grupo 64) | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs granite-embedding-748m-vision-r2 MLX 8-bit | 748 M | no disponible | 8-bit | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs granite-embedding-748m-vision-r2 MLX 4-bit | 748 M | no disponible | 4-bit | Apache 2.0 | Apple Silicon (MLX) |
| ibm-granite/granite-embedding-748m-vision-r2 (BF16) | 748 M | no disponible | sin cuantizar (BF16) | Apache 2.0 | Multiplataforma (PyTorch) |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de modelos competidores en la informacion proporcionada. Frente a la version de 4 bits, la de 5 bits mejora la fidelidad coseno de texto de 0,989382 a 0,997098 y reduce la MAE de MaxSim a la mitad (0,0504 frente a 0,1061) a cambio de 41 MB adicionales. Frente a la de 8 bits, sacrifica 0,0028 de similitud coseno en texto y 0,0036 en imagen a cambio de 124 MB menos.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto ni responde preguntas; solo devuelve representaciones vectoriales.
- La evaluacion de fidelidad del autor se realizo sobre un conjunto reducido (18 consultas, 18 documentos de texto y 12 paginas), por lo que las metricas de 100 % top-1 no son extrapolables a corpus grandes o dominios especializados.
- La cuantizacion a 5 bits introduce una degradacion medible en MaxSim (MAE de 0,0504 frente a 0,0085 en 8-bit), relevante si se usa reranking multi-vector de alta precision.
- El formato MLX es exclusivo de Apple Silicon: no se puede cargar en CUDA ni en CPU x86 sin reconvertir.
- La lista de idiomas soportados no esta publicada; la evaluacion multilingue del autor no especifica que idiomas cubre.
- La longitud de contexto no esta documentada en la informacion disponible.
- Riesgo de sesgo y alucinacion: no hay informacion sobre sesgos del modelo base en la model card proporcionada; al tratarse de un encoder, no hay alucinacion generativa, pero si posibles sesgos en la recuperacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion del aviso de licencia; consultar el fichero NOTICE del repositorio para la atribucion de la conversion.
- El recuento de parametros del identificador (748 M) no ha sido verificado en la ficha; no debe inferirse VRAM a partir de el sin medir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit
- Metricas completas: BENCHMARKS.md y accuracy-by-size.csv (dentro del repositorio)
- Repositorio de conversion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq

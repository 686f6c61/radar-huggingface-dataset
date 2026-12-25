# Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit

## Resumen

`Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit` es una cuantizacion en 8 bits de los pesos del modelo multimodal de embeddings `ibm-granite/granite-embedding-748m-vision-r2` de IBM, preparada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria `mlx-vlm`. El modelo original resuelve la tarea de recuperacion de documentos multimodales: genera representaciones vectoriales (embeddings) alineadas para consultas de texto, documentos de texto y paginas de documento renderizadas como imagen, dentro de un mismo espacio vectorial.

La cuantizacion aplica aritmetica afin de 8 bits con grupos de 64 elementos al codificador de texto, al conector Q-Former y a las matrices de proyeccion, mientras que el codificador visual SigLIP2, las posiciones, los embeddings adicionales y las capas de normalizacion se mantienen en BF16. El resultado es un repositorio de 1,2 GB que produce embeddings tanto de vector unico (CLS de 768 dimensiones) como multivector estilo ColBERT (128 dimensiones con MaxSim), con una perdida de fidelidad muy baja frente a BF16 segun las mediciones del autor.

Es relevante ahora porque permite ejecutar un modelo de recuperacion multimodal de casi 750 millones de parametros en portatiles y equipos de sobremesa con chip Apple M-series, sin GPU dedicada, habilitando RAG sobre PDFs y documentos escaneados en local. La licencia Apache 2.0, heredada del modelo base de IBM, facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernvbertr2_granite_naflex_qformer (codificador de texto tipo ModernBERT + codificador visual SigLIP2 + conector Q-Former) |
| Parametros totales | nombre del modelo: 748M; recuento de parametros no verificado en la informacion disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afin con grupo de 64 (text encoder, Q-Former y proyecciones); SigLIP2, posiciones, embeddings adicionales y normas en BF16 |
| Idiomas soportados | no disponible (la evaluacion del autor cubre 18 consultas multilingues) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx-vlm) |

Otros datos: tamano del repositorio 1,2 GB (1,187 GB segun la tabla de precision del autor), commits del modelo base `7998c8b63ecc`, creado el 2026-12-07, descargas 229, likes 0.

## Arquitectura y entrenamiento

El modelo base de IBM sigue una arquitectura de doble torre: un codificador de texto ModernBERT con atencion nativa flexible (naflex) y un codificador visual SigLIP2, unidos por un conector Q-Former que alinea las representaciones de imagen con las de texto. El modelo generado por Xylolabs es una conversion cuantizada: no se ha reentrenado. La cuantizacion se aplica en 8 bits con grupos de 64 elementos sobre el codificador de texto, el Q-Former y las matrices de proyeccion, dejando en BF16 el codificador SigLIP2 completo, los embeddings de posicion y adicionales y las capas de normalizacion, lo que reduce el impacto sobre la precision de las representaciones visuales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO del modelo base en la informacion proporcionada; el autor remite a la model card de `ibm-granite/granite-embedding-748m-vision-r2` para esos detalles. Destaca el soporte de dos modalidades de representacion: embedding de vector unico (CLS de 768 dimensiones) y embeddings por token de 128 dimensiones para puntuacion MaxSim estilo ColBERT, lo que permite recuperacion en dos fases (retrieval grueso y reranking fino).

## Capacidades

- Generacion de embeddings multimodales: consultas de texto, documentos de texto y paginas de documento renderizadas como imagen, alineadas en un espacio vectorial comun.
- Recuperacion de documentos (document retrieval), incluida la recuperacion visual sobre paginas escaneadas o renderizadas.
- Embeddings de vector unico (768 dimensiones, CLS) para busqueda semantica y reranking rapido.
- Embeddings multivector por token (128 dimensiones) con puntuacion MaxSim para reranking de alta precision.
- Procesamiento multilingue: la evaluacion del autor cubre 18 consultas multilingues; los idiomas concretos no estan disponibles.
- Extraccion de caracteristicas (pipeline `feature-extraction`) integrable en pipelines de busqueda y RAG.
- No consta soporte de tool calling, agentes, generacion de texto autoregresiva, vision generativa ni modo de razonamiento: es un modelo de embeddings, no de chat.

## Casos de uso

- RAG sobre documentos escaneados: indexar paginas renderizadas como imagen y recuperarlas con consultas de texto en un unico espacio vectorial, sin pipeline OCR previo.
- Busqueda semantica empresarial: indexar corpus mixtos (PDFs, presentaciones renderizadas, texto plano) y servir un endpoint `/v1/embeddings` compatible con OpenAI via `python -m mlx_vlm.server --embedding-model ...`.
- Recuperacion en dos fases: usar el embedding CLS de 768 dimensiones para recuperar candidatos y la puntuacion MaxSim de 128 dimensiones para rerankear, replicando la evaluacion del autor.
- Aplicaciones locales en Apple Silicon: desplegar el modelo en un Mac con M4 sin GPU dedicada, aprovechando que el repositorio ocupa 1,187 GB y usa MLX.
- Asistentes documentales offline: demostraciones o entornos con requisitos de privacidad donde los documentos no pueden salir del dispositivo.
- Filtrado y deduplicacion de documentos: comparar embeddings de paginas para detectar duplicados o documentos casi identicos.
- Evaluacion de calidad de cuantizacion: servir como referencia de comparativa frente a las variantes 6, 5 y 4 bits del mismo autor.

## Benchmarks y rendimiento

El autor publica mediciones en Apple M4 con `mlx-vlm` 0.8.5 frente a BF16, sobre 18 consultas multilingues, 18 documentos de texto y 12 paginas renderizadas:

| Cuantizacion | Tamano | Cos texto | Cos imagen | Top-1 texto | Top-1 MaxSim | MAE MaxSim |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,187 GB | 0,999876 | 0,999849 | 100,0% | 100,0% | 0,0085 |
| Xylolabs MLX 6-bit | 1,104 GB | 0,999223 | 0,998960 | 100,0% | 100,0% | 0,0271 |
| Xylolabs MLX 5-bit | 1,063 GB | 0,997098 | 0,996270 | 100,0% | 100,0% | 0,0504 |
| Xylolabs MLX 4-bit | 1,022 GB | 0,989382 | 0,982670 | 100,0% | 100,0% | 0,1061 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, ViDoRe) en la informacion proporcionada; el autor remite a la model card del modelo base para ViDoRe.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 1,187 GB; la inferencia cabe holgadamente en 2-3 GB de memoria unificada teniendo en cuenta activaciones y la imagen procesada. No se dispone de una cifra oficial de pico de memoria.
- Plataforma objetivo: Apple Silicon (mediciones del autor en Apple M4); no se proporcionan datos para GPU NVIDIA o AMD.
- GPU recomendadas: no disponible para CUDA; el modelo esta en formato MLX y requiere el runtime MLX. Equivalentes de VRAM estimada: una RTX 4090 o A100 no son aplicables directamente sin convertir el modelo.
- Cabe en GPU de consumo: si, en cualquier Mac con chip M-series (memoria unificada), al ocupar el repositorio 1,187 GB.
- Opciones de despliegue: `mlx-vlm` (`load("Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit")`), servidor `mlx_vlm.server` con endpoint `/v1/embeddings` compatible con OpenAI. vLLM, llama.cpp, Ollama y TGI no estan soportados en la informacion disponible (formato MLX).
- Latencia y throughput: no disponibles; no se publican medidas por consulta o por documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs granite-embedding-748m-vision-r2-MLX-8bit | 748M | no disponible | Cos texto 0,999876; MaxSim MAE 0,0085 vs BF16 | Apache 2.0 | MLX 8-bit safetensors |
| ibm-granite/granite-embedding-748m-vision-r2 (base) | 748M | no disponible | referencia BF16 | Apache 2.0 | safetensors |
| Xylolabs granite-embedding-748m-vision-r2-MLX-4bit | 748M | no disponible | Cos texto 0,989382; MaxSim MAE 0,1061 | Apache 2.0 | MLX 4-bit, 1,022 GB |
| Xylolabs granite-embedding-748m-vision-r2-MLX-6bit | 748M | no disponible | Cos texto 0,999223; MaxSim MAE 0,0271 | Apache 2.0 | MLX 6-bit, 1,104 GB |

No se dispone de datos de otros modelos comparables (por ejemplo, alternativas de embeddings visuales de otros fabricantes) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings: no genera texto, no mantiene conversaciones y no soporta tool calling ni agentes.
- La evaluacion de precision del autor se limita a 18 consultas, 18 documentos y 12 paginas; la muestra es pequena y los resultados no garantizan el mismo comportamiento en corpus grandes o dominios especializados.
- Los resultados de benchmarks estandar (ViDoRe, MMLU y otros) no estan publicados en la informacion disponible; solo se ha medido la fidelidad frente a BF16, no la calidad absoluta.
- Uso restringido a Apple Silicon con MLX: no hay pesos GGUF, no hay soporte de CUDA y no se puede desplegar en vLLM, TGI, llama.cpp u Ollama sin conversion.
- Riesgo de sesgos y de alucinacion en la recuperacion: no hay informacion sobre analisis de sesgos del modelo base; como cualquier retriever, puede recuperar fragmentos irrelevantes si el umbral de similitud no se calibra.
- El conector Q-Former y el codificador de texto estan cuantizados a 8 bits: el error acumulado es minimo (MAE MaxSim 0,0085) pero existe frente a BF16.
- Idiomas soportados no documentados explicitamente; no se puede asumir cobertura multilingue mas alla de lo probado por el autor.
- Licencia Apache 2.0 heredada del modelo base; se recomienda revisar la model card de `ibm-granite/granite-embedding-748m-vision-r2` para condiciones de datos de entrenamiento y uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Variante 6-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit
- Variante 5-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/granite-embedding-748m-vision-r2-mlx-8bit/
- Repositorio mlx-vlm (fork de Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas completas: `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio del modelo.

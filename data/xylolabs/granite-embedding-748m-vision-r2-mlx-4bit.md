# Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit

## Resumen

`Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit` es una cuantizacion en 4 bits (afina, grupo 64) del modelo multimodal de embeddings `ibm-granite/granite-embedding-748m-vision-r2` de IBM, convertida a formato `mlx-vlm` para su ejecucion en hardware Apple Silicon. El modelo original combina un codificador de texto y un codificador de vision SigLIP2 con un conector Q-Former, y produce representaciones vectoriales de 768 dimensiones para recuperacion de documentos e imagenes, ademas de embeddings multi-vector de 128 dimensiones estilo ColBERT.

La relevancia de esta version radica en que reduce el peso del checkpoint a 1,022 GB (frente a los 1,187 GB de la variante 8-bit y al modelo BF16 original) manteniendo, segun el autor, una similitud coseno de 0,989382 en texto y 0,982670 en imagen respecto a BF16, con top-1 del 100 % en las 18 consultas multilingues y 12 paginas de documento evaluadas. Esto permite ejecutar un modelo de embeddings multimodal de 748 millones de parametros en Macs con memoria unificada, algo inviable con el checkpoint completo en BF16.

Es una ficha de un artefacto de cuantizacion, no de un modelo base nuevo: la arquitectura, el entrenamiento y las capacidades subyacentes corresponden al modelo de IBM, mientras que las innovaciones propias de esta variante son la conversion a MLX y el esquema de cuantizacion parcial (solo el codificador de texto, el Q-Former y las matrices de proyeccion se cuantizan; SigLIP2, posiciones y normas permanecen en BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de embeddings: codificador de texto + codificador de vision SigLIP2 + conector Q-Former (`modernvbertr2_granite_naflex_qformer`) |
| Parametros totales | 748 millones (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (texto, Q-Former y proyecciones); BF16 para SigLIP2, embeddings posicionales y normas |
| Idiomas soportados | no disponible (la evaluacion del autor usa 18 consultas multilingues) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx-vlm`) |
| Tamano del repo | 1,1 GB |
| Dimension del embedding | 768 (vector unico CLS) y 128 por token (ColBERT MaxSim) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo base `ibm-granite/granite-embedding-748m-vision-r2` sigue la arquitectura `modernvbertr2_granite_naflex_qformer`: un codificador de texto basado en ModernBERT con atencion naflex (atencion de longitud variable que procesa secuencias sin relleno), un codificador visual SigLIP2 y un conector Q-Former que alinea las representaciones de imagen con el espacio textual. El resultado son dos tipos de salida: un embedding unico de 768 dimensiones por documento o consulta, y embeddings por token de 128 dimensiones para puntuacion multi-vector tipo ColBERT.

Esta variante concreta no ha sido reentrenada: es una conversion de pesos realizada por Xylolabs a partir del commit `7998c8b63ecc` del modelo de IBM. La cuantizacion aplica 4 bits afines con grupo de 64 solo al codificador de texto, al Q-Former y a las matrices de proyeccion, dejando en BF16 el codificador visual SigLIP2, los embeddings de posicion adicionales y las capas de normalizacion. Los datos de entrenamiento, el numero de tokens y el proceso de ajuste (si lo hubo) no se detallan en la informacion disponible y deben consultarse en la model card del modelo base de IBM.

## Capacidades

- Generacion de embeddings de texto para recuperacion y similitud semantica (vector unico de 768 dimensiones).
- Generacion de embeddings de imagen y de paginas de documento renderizadas, alineados en el mismo espacio que el texto.
- Recuperacion multimodal texto-a-imagen, imagen-a-texto y documento-a-consulta.
- Embeddings multi-vector por token (128 dimensiones) con puntuacion MaxSim estilo ColBERT para reranking fino.
- Procesamiento de consultas multilingues (la evaluacion del autor cubre 18 consultas multilingues).
- Integracion con servidor OpenAI-compatible mediante `mlx_vlm.server` para exponer `/v1/embeddings`.
- No es un modelo generativo: no produce texto, codigo ni razonamiento conversacional; su tarea es `feature-extraction`.

## Casos de uso

- Recuperacion de documentos empresariales (RAG): indexar paginas renderizadas de PDF y consultas textuales en el mismo espacio vectorial de 768 dimensiones para recuperar las paginas relevantes antes de pasar el contexto a un LLM generativo.
- Busqueda visual en catalogos: indexar imagenes de producto con SigLIP2 y recuperar por descripcion textual; el modelo mantiene la alineacion texto-imagen tras la cuantizacion (coseno de imagen 0,982670 frente a BF16).
- Reranking de resultados de busqueda: usar los embeddings por token de 128 dimensiones y `score_multi_vector` (MaxSim) para reordenar los candidatos devueltos por un recuperador bi-encoder, con un coste de inferencia adicional bajo.
- Extraccion de caracteristicas para clasificacion y clustering: generar embeddings de documentos o imagenes y alimentar con ellos clasificadores ligeros, sistemas de deduplicacion o agrupacion tematica.
- Asistentes de analisis de informes financieros: el ejemplo de la model card consulta "How much did revenue grow in Q3?" contra paginas renderizadas; el modelo permite localizar la pagina y el fragmento relevante sin OCR previo.
- Despliegue local en Mac para prototipado: con 1,022 GB de pesos en 4 bits y `mlx-vlm`, un equipo Apple Silicon puede servir un endpoint `/v1/embeddings` compatible con OpenAI para pruebas de pipelines RAG sin GPU dedicada.
- Moderacion y busqueda de contenido en archivos multimedia: indexar capturas o imagenes y recuperarlas por consulta textual en un unico indice vectorial.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion, medidos en Apple M4 con `mlx-vlm` 0.8.5 frente a BF16, sobre 18 consultas multilingues, 18 documentos de texto y 12 paginas de documento renderizadas:

| Cuantizacion | Tamano | Coseno texto | Coseno imagen | Top-1 texto | Top-1 MaxSim | MAE MaxSim |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,187 GB | 0,999876 | 0,999849 | 100,0 % | 100,0 % | 0,0085 |
| MLX 6-bit | 1,104 GB | 0,999223 | 0,998960 | 100,0 % | 100,0 % | 0,0271 |
| MLX 5-bit | 1,063 GB | 0,997098 | 0,996270 | 100,0 % | 100,0 % | 0,0504 |
| MLX 4-bit (esta ficha) | 1,022 GB | 0,989382 | 0,982670 | 100,0 % | 100,0 % | 0,1061 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, BEIR, ViDoRe) para esta cuantizacion; la model card remite a la del modelo base de IBM para la evaluacion ViDoRe.

## Requisitos de hardware

- Inferencia orientada a Apple Silicon mediante MLX; no hay soporte CUDA en este artefacto.
- Peso del checkpoint: 1,022 GB en 4 bits; el repo ocupa 1,1 GB. La memoria real necesaria es mayor por las activaciones, el codificador SigLIP2 en BF16 y el procesamiento de imagenes de alta resolucion.
- Cabe en cualquier Mac con memoria unificada de 8 GB o superior; se recomienda 16 GB para lotes de paginas renderizadas.
- No es ejecutable en GPU NVIDIA con este formato; para CUDA habria que usar el modelo base `ibm-granite/granite-embedding-748m-vision-r2` en BF16 o convertirlo a otro runtime.
- Opciones de despliegue: `mlx-vlm` (libreria Python) y `mlx_vlm.server` para un endpoint `/v1/embeddings` compatible con OpenAI.
- Latencia y throughput: no disponibles; el autor solo indica que las mediciones se hicieron en Apple M4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Runtime |
|---|---|---|---|---|---|
| Xylolabs granite-embedding-748m-vision-r2-MLX-4bit | 748 M | no disponible | Texto + imagen | Apache 2.0 | MLX (Apple) |
| Xylolabs granite-embedding-748m-vision-r2-MLX-8bit | 748 M | no disponible | Texto + imagen | Apache 2.0 | MLX (Apple) |
| ibm-granite/granite-embedding-748m-vision-r2 (BF16) | 748 M | no disponible | Texto + imagen | Apache 2.0 | Multiples (referencia) |
| Xylolabs granite-embedding-748m-vision-r2-MLX-6bit / 5-bit | 748 M | no disponible | Texto + imagen | Apache 2.0 | MLX (Apple) |

La comparativa relevante es interna a la familia de cuantizaciones: la variante 4-bit es la mas pequena (1,022 GB) a costa de un MAE MaxSim de 0,1061 frente a 0,0085 en 8-bit, manteniendo el top-1 al 100 % en la muestra evaluada. No se dispone de datos comparativos con otros modelos de embeddings multimodales en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de precision se limita a 18 consultas, 18 documentos y 12 paginas; es una muestra pequena y no garantiza el mismo comportamiento en corpus grandes o dominios especializados.
- El MAE MaxSim de 0,1061 en 4-bit es mas de diez veces superior al de 8-bit (0,0085); para tareas de reranking fino conviene validar contra BF16 en el corpus propio.
- Solo es ejecutable en el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni safetensors estandar para vLLM, llama.cpp o TGI en este repositorio.
- Es un modelo de embeddings, no generativo: no responde preguntas ni produce texto.
- Los idiomas soportados no estan documentados en esta ficha; la evaluacion multilingue del autor no especifica que lenguas cubre.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- Licencia Apache 2.0, permisiva para uso comercial, pero se debe conservar el aviso de atribucion del archivo NOTICE y la licencia del modelo base de IBM.
- El recuento de parametros de 748 M procede del nombre del modelo base y no ha sido verificado; no debe usarse para estimar VRAM.
- Al ser una conversion de terceros (Xylolabs) y no un lanzamiento oficial de IBM, la reproducibilidad y el soporte dependen del mantenedor del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Variante 8-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit
- Variante 5-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/granite-embedding-748m-vision-r2-mlx-4bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de conversion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas completas: BENCHMARKS.md y accuracy-by-size.csv en el repositorio de Hugging Face

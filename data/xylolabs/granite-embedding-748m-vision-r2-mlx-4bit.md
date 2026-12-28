# Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit

## Resumen

`Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit` es una cuantizacion de 4 bits en formato MLX del modelo de embeddings multimodales `ibm-granite/granite-embedding-748m-vision-r2` de IBM. Se trata de un modelo de extraccion de caracteristicas disenado para recuperacion documental multimodal: genera embeddings de texto y de imagenes (paginas de documentos renderizadas) en un espacio compartido, lo que permite buscar fragmentos textuales dentro de corpus visuales y viceversa.

La version original esta construida sobre una arquitectura `modernvbertr2_granite_naflex_qformer` de 748 millones de parametros, con un codificador de vision SigLIP2 y un conector Q-Former que alinea las representaciones visuales con las textuales. La variante de Xylolabs conserva en BF16 el codificador de vision, las embeddings de posicion y las normas, mientras que cuantiza a 4 bits (afin, grupo 64) el codificador de texto, el conector Q-Former y las matrices de proyeccion.

Su relevancia practica radica en que reduce el peso del repositorio a 1,022 GB (frente a los 1,187 GB de la version de 8 bits), manteniendo una similitud coseno de 0,989382 en texto y 0,982670 en imagen respecto al modelo BF16, y un top-1 del 100 % en las pruebas publicadas por el autor. Esta pensado para ejecutarse en hardware Apple Silicon mediante la libreria `mlx-vlm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernvbertr2_granite_naflex_qformer (codificador de texto tipo ModernBERT + codificador de vision SigLIP2 + conector Q-Former) |
| Parametros totales | 748 M (segun el identificador del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (texto, Q-Former y proyecciones); BF16 para el codificador de vision, embeddings de posicion y normas |
| Idiomas soportados | no disponible (la evaluacion del autor usa 18 consultas multilingues, sin listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema `modernvbertr2_granite_naflex_qformer`: un codificador de texto basado en ModernBERT procesa las consultas y los documentos textuales, mientras que un codificador de vision SigLIP2 procesa las imagenes de paginas. Un conector Q-Former y matrices de proyeccion alinean ambos dominios en un espacio de embeddings compartido. El modelo produce dos tipos de representacion: un embedding de documento de 768 dimensiones (vector CLS de un solo vector) y embeddings por token de 128 dimensiones para puntuacion tipo ColBERT MaxSim.

La cuantizacion aplicada por Xylolabs es affine de 4 bits con grupo de 64 y afecta al codificador de texto, al conector Q-Former y a las matrices de proyeccion; el codificador de vision SigLIP2, las embeddings de posicion y adicionales, y las capas de normalizacion se mantienen en BF16. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada; la model card remite a la ficha del modelo upstream de IBM para esos detalles.

## Capacidades

- Generacion de embeddings de texto para consultas y documentos.
- Generacion de embeddings de imagen para paginas de documentos renderizadas.
- Recuperacion multimodal texto-a-imagen, imagen-a-texto y texto-a-texto dentro de un mismo espacio vectorial comun.
- Puntuacion de similitud coseno sobre embeddings CLS de 768 dimensiones.
- Puntuacion multi-vector tipo ColBERT MaxSim mediante `score_multi_vector` con embeddings de 128 dimensiones por token.
- Uso como modelo de `feature-extraction` dentro del pipeline de `mlx-vlm`.
- Servicio compatible con OpenAI mediante `python -m mlx_vlm.server --embedding-model ...` exponiendo `/v1/embeddings`.
- Procesamiento de consultas multilingues segun la evaluacion del autor (18 consultas multilingues en las pruebas).
- No dispone de generacion de texto, tool calling, razonamiento agentico ni capacidades de audio en la informacion disponible.

## Casos de uso

- Recuperacion documental multimodal en local: indexar paginas de PDF renderizadas como imagenes y recuperar la pagina relevante ante una consulta textual, usando el embedding de imagen y el de texto en el mismo espacio vectorial. Es adecuado por su reducido peso en 4 bits y por funcionar en Apple Silicon sin GPU dedicada.
- Busqueda semantica sobre corpus mixtos texto-imagen: construir un indice con `pages.text_embeds` y consultar con `queries.text_embeds` mediante producto punto; el modelo permite cubrir tanto documentos textuales como capturas o paginas escaneadas.
- Reranking multi-vector: aplicar `score_multi_vector` entre `token_embeddings` de consulta y documento para refinar los resultados de una primera fase de recuperacion, con puntuacion MAXSIM sobre embeddings de 128 dimensiones.
- Clasificacion de informes financieros: la model card muestra como ejemplo la consulta "How much did revenue grow in Q3?" aplicada a paginas de documentos, un caso tipico de extraccion de evidencia en informes trimestrales escaneados.
- Servicio de embeddings compatible con OpenAI en arquitecturas cliente-servidor: levantar `mlx_vlm.server` con este modelo y consumir `/v1/embeddings` desde aplicaciones que ya usan la API de OpenAI, sin cambiar el codigo cliente.
- Prototipado de RAG híbrido documento-imagen: usar los embeddings concatenados o alternativos para alimentar bases vectoriales y responder preguntas sobre manuales tecnicos con figuras y tablas.
- Evaluacion de cuantizaciones en entornos de desarrollo: al publicar el autor las metricas frente a BF16, 5, 6 y 8 bits, el modelo sirve de referencia para medir el impacto de la cuantizacion en tareas de recuperacion.
- Indexacion offline en portatiles Mac: el tamano de 1,022 GB permite mantener el indice y el modelo en memoria en equipos con 16 GB o mas de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, ViDoRe) en la informacion disponible. El autor publica metricas comparativas de fidelidad respecto al modelo BF16 medido en Apple M4 con `mlx-vlm` 0.8.5 sobre 18 consultas multilingues, 18 documentos de texto y 12 paginas renderizadas:

| Cuantizacion | Tamano | Text cos | Image cos | Text top-1 | MaxSim top-1 | MaxSim MAE |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,187 GB | 0,999876 | 0,999849 | 100,0 % | 100,0 % | 0,0085 |
| MLX 6-bit | 1,104 GB | 0,999223 | 0,998960 | 100,0 % | 100,0 % | 0,0271 |
| MLX 5-bit | 1,063 GB | 0,997098 | 0,996270 | 100,0 % | 100,0 % | 0,0504 |
| MLX 4-bit | 1,022 GB | 0,989382 | 0,982670 | 100,0 % | 100,0 % | 0,1061 |

La ficha remite a `BENCHMARKS.md` y `accuracy-by-size.csv` para las metricas completas, pero no se dispone de los resultados numericos de ViDoRe ni de otros benchmarks en la informacion proporcionada.

## Requisitos de hardware

- El repositorio ocupa 1,1 GB (1,022 GB segun la tabla del autor para el conjunto de pesos), por lo que la memoria necesaria para cargar el modelo y ejecutar inferencia es del orden de 2 a 4 GB en memoria unificada o VRAM, dependiendo del tamano de lote y de las imagenes procesadas; el autor no publica cifras de VRAM medidas.
- Diseñado y medido en Apple Silicon (Apple M4); requiere el stack MLX y la libreria `mlx-vlm` (version de referencia 0.8.5).
- No se proporcionan GPU NVIDIA recomendadas ni datos de compatibilidad con CUDA, A100, H100 o RTX 4090 en la informacion disponible.
- No se dispone de datos de despliegue en vLLM, llama.cpp, Ollama ni TGI; el despliegue documentado es el servidor `mlx_vlm.server` con endpoint `/v1/embeddings` compatible con OpenAI.
- No se publican cifras de latencia ni de throughput mas alla del tamano del repo y las metricas de similitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit | 748 M | no disponible | 4-bit MLX (grupo 64) | Apache 2.0 | Hugging Face | Text cos 0,989382, Image cos 0,982670 frente a BF16 |
| Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit | 748 M | no disponible | 8-bit MLX | Apache 2.0 | Hugging Face | 1,187 GB; Text cos 0,999876, Image cos 0,999849 |
| Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit | 748 M | no disponible | 6-bit MLX | Apache 2.0 | Hugging Face | 1,104 GB; Text cos 0,999223 |
| Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit | 748 M | no disponible | 5-bit MLX | Apache 2.0 | Hugging Face | 1,063 GB; Text cos 0,997098 |
| ibm-granite/granite-embedding-748m-vision-r2 | 748 M | no disponible | BF16 | Apache 2.0 | Hugging Face | Modelo base; referencia de fidelidad en las pruebas del autor |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una deriva medible respecto al BF16: similitud coseno de 0,989382 en texto y 0,982670 en imagen, y un MaxSim MAE de 0,1061 frente a 0,0085 en la version de 8 bits. En corpus muy sensibles o con documentos atipicos puede degradar el ranking.
- Las metricas de fidelidad se midieron sobre un conjunto pequeno (18 consultas, 18 documentos, 12 paginas); no se han publicado evaluaciones a gran escala ni sobre ViDoRe en la informacion disponible.
- No se especifica la lista de idiomas soportados; la evaluacion solo menciona 18 consultas multilingues, por lo que el rendimiento fuera de esos idiomas es desconocido.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni comportamiento en dominios especializados.
- La licencia Apache 2.0 permite uso comercial, pero el aviso del autor remite a la ficha upstream de IBM para la atribucion y detalles de datos de entrenamiento; debe conservarse el aviso NOTICE.
- Al ser un modelo de embeddings, no genera respuestas por si mismo: cualquier sistema de pregunta-respuesta que lo use debe integrarlo en un pipeline de recuperacion y un modelo generativo aparte.
- Orientado a hardware Apple con MLX y `mlx-vlm`; no se documenta soporte para inferencia en CUDA ni en los servidores habituales (vLLM, TGI, llama.cpp) en la informacion disponible.
- El autor indica que el recuento de parametros no esta verificado; el tamano de 748 M procede del identificador del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Version MLX 8-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit
- Version MLX 6-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-6bit
- Version MLX 5-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-5bit
- Guia en el Model Zoo: https://modelzoo.xylolabs.com/m/granite-embedding-748m-vision-r2-mlx-4bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

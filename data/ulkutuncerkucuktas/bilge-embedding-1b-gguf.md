# UlkuTuncerKucuktas/Bilge-embedding-1B-GGUF

## Resumen

Bilge-embedding-1B-GGUF es una coleccion no oficial de cuantizaciones en formato GGUF del modelo de embeddings Bilge-embedding-1B, desarrollado originalmente por TUBITAK BILGEM. La conversión y publicacion la realiza el usuario UlkuTuncerKucuktas y su proposito es facilitar la inferencia local del modelo de embeddings mediante llama.cpp y otros motores compatibles con GGUF, reduciendo el consumo de memoria y eliminando la dependencia de PyTorch o transformers.

El modelo base tiene 1.268.058.144 parametros (aproximadamente 1.270 millones) y esta orientado a la tarea de similitud semantica entre frases (sentence-similarity) y extraccion de caracteristicas (feature-extraction). Soporta turco (tr) e ingles (en), lo que lo hace relevante para pipelines de recuperacion de informacion y busqueda semantica en contextos bilingues turco-ingles, un nicho con pocas alternativas abiertas de calidad.

La coleccion incluye ocho variantes de cuantizacion, desde BF16 (2,54 GB) hasta Q2_K (0,61 GB), con metricas de rendimiento publicadas sobre el benchmark WebFAQ-TR. La licencia es bilge-community-1.0, una licencia comunitaria propia de BILGEM que no es de codigo abierto estandar y requiere revision antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings basado en transformer; detalles de la arquitectura del base no especificados en la informacion proporcionada) |
| Parametros totales | 1.268.058.144 (aproximadamente 1,27 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea n_ctx=2048 |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF |
| Tarea principal | sentence-similarity / feature-extraction (embeddings) |
| Modelo base | BILGEM-AI/Bilge-embedding-1B |
| Cuantizado por | UlkuTuncerKucuktas (no oficial) |
| Tamano del repositorio | 8,0 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Bilge-embedding-1B (numero de capas, dimensiones de atencion, mecanismo de pooling para generar embeddings, etc.). Por el tipo de tarea (sentence-similarity) y el tamano (aproximadamente 1,27 mil millones de parametros), se trata de un modelo encoder de tipo transformer entrenado para producir representaciones vectoriales de frases y pasajes. Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO o tecnicas de contraste tipo InfoNCE) no estan disponibles en la informacion proporcionada.

La aportacion de este repositorio es exclusivamente la cuantizacion a GGUF mediante herramientas compatibles con llama.cpp. La model card incluye una tabla comparativa de rendimiento entre la version original en transformers y cada cuantizacion GGUF, evaluada sobre WebFAQ-TR y midiendo memoria de GPU y tokens por segundo. No se documentan innovaciones tecnicas adicionales en el proceso de cuantizacion mas alla de las cuantizaciones estandar K-quant de llama.cpp.

## Capacidades

- Generacion de embeddings de frases y pasajes para tareas de similitud semantica y recuperacion de informacion.
- Extraccion de caracteristicas (feature-extraction) a partir de texto.
- Soporte bilingue turco-ingles, con ejemplos de uso en turco en la model card.
- Compatibilidad con el pipeline sentence-similarity de Hugging Face y con endpoints compatibles.
- Uso mediante llama_cpp con opcion embedding=True, incluyendo normalizacion de vectores.
- No es un modelo generativo: no produce texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso, y no tiene capacidades de vision ni audio.

## Casos de uso

- Busqueda semantica bilingue turco-ingles: indexar documentos en turco y consultar en turco o ingles usando similitud coseno sobre los embeddings normalizados generados por el modelo.
- Sistemas de recuperacion aumentada (RAG) en turco: generar embeddings de pasajes y preguntas para recuperar fragmentos relevantes antes de pasar el contexto a un LLM generativo.
- Clasificacion de textos por similitud: asignar etiquetas comparando el embedding de un texto nuevo con embeddings de prototipos por categoria, sin reentrenar el modelo.
- Deduplicacion y agrupamiento de documentos: calcular embeddings de un corpus y agrupar por cercania vectorial para detectar duplicados o temas recurrentes.
- Motores de recomendacion basados en contenido: representar articulos o productos como vectores y recomendar elementos con embeddings cercanos al historial del usuario.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (0,83 GB) y Q3_K_M (0,72 GB) permiten ejecutar el modelo en CPU o en GPU consumer con poca VRAM, manteniendo una puntuacion WebFAQ-TR cercana a la version BF16 (71,55 y 71,17 frente a 71,75).
- Filtrado y moderacion semantica: comparar el embedding de una consulta con vectores de referencia para detectar contenido cercano a categorias prohibidas o sensibles.

## Benchmarks y rendimiento

La model card publica resultados sobre WebFAQ-TR, memoria de GPU y velocidad de inferencia para cada variante:

| Variante | Tamano (GB) | WebFAQ-TR | Memoria GPU (GB) | Tokens/s |
|---|---|---|---|---|
| Original con transformers | 2,54 | 71,69 | 3,35 | 28934 |
| BF16.gguf | 2,54 | 71,75 | 3,94 | 52658 |
| Q8_0.gguf | 1,35 | 71,76 | 2,82 | 41397 |
| Q6_K.gguf | 1,05 | 71,73 | 2,51 | 28240 |
| Q5_K_M.gguf | 0,94 | 71,63 | 2,40 | 32885 |
| Q4_K_M.gguf | 0,83 | 71,55 | 2,30 | 30032 |
| Q3_K_M.gguf | 0,72 | 71,17 | 2,18 | 30471 |
| Q2_K.gguf | 0,61 | 70,06 | 2,07 | 27900 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, lo cual es coherente con un modelo de embeddings y no de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,07 GB (Q2_K) y 3,94 GB (BF16) segun la tabla publicada; la version Q4_K_M requiere aproximadamente 2,30 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16; las cuantizaciones Q4_K_M y Q3_K_M caben en GPUs consumer de gama media y baja (por ejemplo, RTX 3060, RTX 4060 o superiores). No se especifican modelos concretos en la informacion proporcionada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, y tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (llama_cpp en Python, con embedding=True), y por extension cualquier runtime compatible con GGUF que soporte extraccion de embeddings; el ejemplo oficial usa n_gpu_layers=-1, n_ctx=2048, n_batch=2048 y n_ubatch=2048.
- Latencia y throughput estimados: la model card reporta entre 27900 y 52658 tokens/s segun la variante, medidos en el entorno de la model card; no se detalla el hardware exacto empleado en esas mediciones.
- Recursos de computo: las cuantizaciones se generaron y evaluaron en TRUBA, la infraestructura HPC nacional de TUBITAK ULAKBIM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Bilge-embedding-1B-GGUF (este) | 1,27 mil millones | no disponible | tr, en | bilge-community-1.0 | GGUF | Cuantizacion no oficial; WebFAQ-TR hasta 71,76 |
| Bilge-embedding-1B (base) | 1,27 mil millones | no disponible | tr, en | bilge-community-1.0 | safetensors (transformers) | Version original de TUBITAK BILGEM; WebFAQ-TR 71,69 |
| Alternativas de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de modelos comparables en la informacion disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base frente a sus cuantizaciones.

## Limitaciones y advertencias

- Modelo no generativo: solo produce embeddings; no sirve para generacion de texto, razonamiento, codigo ni dialogue.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion Q2_K degrada notablemente la puntuacion WebFAQ-TR (70,06 frente a 71,75 en BF16); se recomienda Q4_K_M o superior para produccion.
- Licencia bilge-community-1.0: no es una licencia open source estandar; es necesario revisar el enlace de licencia de BILGEM antes de cualquier uso comercial o redistribucion.
- Repositorio no oficial: no es una publicacion de TUBITAK BILGEM; la model card lo declara explicitamente.
- No se documenta la longitud de contexto maxima del modelo base; el ejemplo usa 2048 tokens, por lo que contextos mayores requieren verificacion.
- Riesgo de sesgos y alucinacion no evaluado en la informacion disponible; al ser un modelo de embeddings, el riesgo se manifiesta como recuperaciones erroneas o similitudes mal calibradas.
- No se proporcionan datos sobre el dataset de entrenamiento ni sobre evaluaciones de robustez o seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/UlkuTuncerKucuktas/Bilge-embedding-1B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
- Portal TRUBA: https://portal.truba.gov.tr
- Convocatoria nacional de acceso a MareNostrum 5: https://indico.truba.gov.tr/e/marenostrum5
- BSC AI Factory: https://bsc-aifactory.eu

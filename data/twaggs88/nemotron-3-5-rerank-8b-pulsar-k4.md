# twaggs88/Nemotron-3.5-Rerank-8B-pulsar-k4

## Resumen

Nemotron-3.5-Rerank-8B-pulsar-k4 es un contenedor listo para servir del modelo de reranking nvidia/Nemotron-3.5-Rerank-8B-BF16, publicado por el usuario twaggs88 del proyecto pulsar. Se trata de una cuantizacion EXL3 de 4,0 bits por peso del tronco de texto del modelo original: las capas lineales del decoder (attention q/k/v/o y MLP gate/up/down) estan cuantizadas, mientras que la cabeza de puntuacion, los embeddings, las normas, la torre de vision y el proyector multimodal se conservan en BF16 tal como los distribuye NVIDIA.

El modelo resuelve el problema de reranking en pipelines de recuperacion de informacion: dada una consulta y una lista de documentos, devuelve una puntuacion de relevancia ordenada. Lo relevante de esta variante es que reduce el peso en disco a 5,7 GB (tamano del repo 10,5 GB) y permite ejecutar un reranker de 8,38B parametros en GPU Turing (sm_75), incluyendo soporte multimodal para documentos compuestos por imagen y texto con un maximo de 16.384 tokens por par consulta-documento.

La arquitectura deriva de Ministral-3-8B-Instruct-2512 (familia Mistral 3, Apache-2.0) y hereda la licencia OpenMDW-1.1 de NVIDIA. Requiere pulsar v0.5.9-beta.3 o superior y expone una API compatible con el formato Cohere/Jina en `POST /v1/rerank`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia Mistral 3) con torre de vision y cabeza de puntuacion; tronco de texto cuantizado con EXL3 |
| Parametros totales | 8,38B (el recuento automatico del Hub da 4.678.965.248 porque cuenta los bytes empaquetados de EXL3 como parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens por par consulta-documento |
| Tipos de cuantizacion | EXL3 4,0 bpw en lineales del decoder; BF16 en cabeza de puntuacion, embeddings, normas, torre de vision y proyector |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (modelo base Mistral-3-8B-Instruct-2512 bajo Apache-2.0) |
| Formato de pesos | safetensors dentro de un contenedor pulsar (EXL3 empaquetado) |

## Arquitectura y entrenamiento

El modelo base nvidia/Nemotron-3.5-Rerank-8B-BF16 es un reranker de 8,38B parametros construido sobre Ministral-3-8B-Instruct-2512, con arquitectura transformer decoder y una cabeza de puntuacion que produce un logit por par consulta-documento. La version publicada por twaggs88 cuantiza el tronco de texto a EXL3 4,0 bpw mediante exllamav3 1.6.4, usando 250 filas de calibracion de 2048 tokens y codebook `mul1`, y reempaqueta los pesos byte a byte en el formato de contenedor de pulsar. La torre de vision y el proyector multimodal se mantienen en BF16 sin cuantizar.

No se dispone de datos sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La innovacion tecnica destacable de esta publicacion es la cuantizacion agresiva del tronco de texto con evaluacion cuantitativa de la degradacion: frente al mismo modelo en f32 sobre CPU, la mayor diferencia de puntuacion en 17 pares de hasta 5.100 tokens fue de 0,0029 sin cambios en el orden; frente al BF16 original en f32, la diferencia oscilo entre -0,006 y +0,032 sin alterar el orden. En el ambito multimodal, la mayor diferencia frente al modelo original en f32 con el codigo de NVIDIA fue de 0,022 en 12 documentos (6 imagenes solas y 6 imagenes con texto), tambien sin cambios en el orden.

## Capacidades

- Reranking de pares consulta-documento con puntuacion de relevancia sigmoide del logit de la cabeza (`raw_scores: true` devuelve el logit bruto).
- Soporte de documentos multimodales: un documento puede ser imagen PNG o JPEG en base64, o imagen con texto asociado; la consulta es solo texto y se admiten hasta 128 imagenes por peticion, una por documento.
- API compatible con Cohere/Jina en `POST /v1/rerank`, con parametro `top_n` y resultados ordenados de mejor a peor.
- Modo sin vision (`--no-vision`) para omitir la torre de vision cuando solo se rerankean textos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes y razonamiento multi-paso: no disponible (el modelo esta especializado en `text-ranking`).
- Modo de pensamiento o etiquetas think: no disponible.

## Casos de uso

- Reranking en pipelines RAG de produccion: tras una busqueda hibrida por vectores y BM25, se envian los 30 mejores candidatos a `/v1/rerank` para reordenarlos con el modelo; el autor reporta un aumento del MRR de 0,80 a 0,93 en 22 preguntas de documentos empresariales propios.
- Busqueda documental multimodales en productos tecnicos: documentos compuestos por capturas, diagramas o esquemas con texto pueden enviarse como imagen mas texto en una sola peticion, aprovechando la torre de vision en BF16 sin perdida cuantizada, hasta 16.384 tokens por par.
- Atencion al cliente con base de conocimiento: la ventana de 16.384 tokens por par permite rerankear fragmentos largos de politicas o manuales, ordenando los pasajes mas relevantes antes de generar la respuesta.
- Despliegue economico en GPU Turing (Quadro RTX 5000): al pesar 5,7 GB en disco frente al BF16 original, permite servir reranking en hardware legacy sin multiplicar el coste de VRAM; el autor confirma pruebas en tarjetas sm_75.
- Sistemas de compliance y e-discovery: ordenar miles de fragmentos extensos (hasta 5.100 tokens medidos) por relevancia frente a una consulta legal, con API HTTP autenticable por JSON y resultados deterministas reproducibles (SHA256SUMS cubre todos los ficheros).
- Revision de articulos con imagenes: moderacion o clasificacion de publicaciones que combinan imagen y texto, enviando hasta 128 imagenes por peticion y ordenando por relevancia completa frente a una consulta como "articulos que muestran diagramas de circuito con errores".
- Evaluacion de calidad de recuperacion en investigacion: comparativa sobre benchmarks propios de NDCG/MRR contra el BF16 original; la variante EXL3 mantiene el orden de documentos en los 17 pares y 12 documentos medidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo proporciona metricas internas de fidelidad frente al modelo base:

| Comparacion | Diferencia maxima de puntuacion | Orden de documentos |
|---|---|---|
| EXL3 quantizado vs mismos pesos en f32 (CPU) | 0,0029 | sin cambios |
| Original BF16 en f32 vs EXL3 4,0 bpw | -0,006 a +0,032 | sin cambios |
| Torre de vision: original f32 (codigo NVIDIA) vs contenedor | 0,022 en puntuacion bruta | sin cambios |

Rendimiento de recuperacion medido por el autor: MRR de 0,80 a 0,93 al rerankear los 30 mejores resultados de busqueda hibrida en 22 preguntas de documentos propios.

## Requisitos de hardware

- VRAM estimada: unos 6-7 GB para los pesos 5,7 GB mas el overhead de inferencia y buffers de atencion; no se han publicado cifras exactas de VRAM en la model card.
- GPU recomendadas por el autor: Quadro RTX 5000 (Turing, sm_75) como plataforma probada; el README indica compilaciones `CUDA_ARCH=sm_86` para RTX A6000 y `sm_120f` para DGX Spark.
- Compatibilidad consumer: el autor no publica pruebas en GPUs consumer de gama RTX; sm_75 encaja con equivalencias arquitectonicas de las series RTX 20xx y T4, pero no hay confirmacion oficial.
- Opciones de despliegue: solo el motor pulsar (v0.5.9-beta.3 o superior) con servidor `pulsar-server`; no hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican cifras de tokens por segundo ni latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| twaggs88/Nemotron-3.5-Rerank-8B-pulsar-k4 | 8,38B | 16.384 tokens por par | contenedor pulsar (EXL3 + BF16) | OpenMDW-1.1 | Multimodal; requiere pulsar |
| nvidia/Nemotron-3.5-Rerank-8B-BF16 | 8,38B | no disponible | BF16 | OpenMDW-1.1 | Modelo base sin cuantizar; mayor VRAM |
| Mistralai/Ministral-3-8B-Instruct-2512-BF16 | ~8B | no disponible | BF16 | Apache-2.0 | Instruct general, no reranker; origen del tronco |
| Alternativas de reranking de 7-8B | no disponible | no disponible | no disponible | no disponible | No se dispone de modelos comparables en la informacion |

## Limitaciones y advertencias

- La distribucion de puntuaciones es baja: pasajes relevantes obtuvieron entre 0,06 y 0,17 y los no relacionados alrededor de 0,02; un umbral de corte de 0,1 descartaria la mayoria de resultados validos, por lo que no se deben reutilizar umbrales calibrados para otros rerankers.
- Dependencia estricta de pulsar v0.5.9-beta.3 o superior: versiones anteriores rechazan el contenedor.
- La licencia OpenMDW-1.1 es "other" segun el Hub; es necesario consultar los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial, y ademas respetar Apache-2.0 del modelo base (ver NOTICE y THIRD_PARTY_NOTICES.md).
- La consulta es solo texto: no se admite reranking de una consulta multimodal.
- Limite de 128 imagenes por peticion, una por documento, en PNG o JPEG inline.
- El modelo esta especializado en ranking y no ofrece generacion de texto, tool calling ni razonamiento; usarlo como modelo instructivo no es su proposito.
- La calibracion EXL3 usa 250 filas de 2048 tokens; el autor no documenta sesgos especificos ni comportamiento en idiomas distintos al de la calibracion.
- Los resultados de calidad (MRR 0,80 a 0,93) proceden de un conjunto pequeno de 22 preguntas y no son extrapolables sin evaluacion propia.
- El recuento automatico de parametros del Hub (4,678,965,248) es incorrecto por el empaquetado EXL3; el dato real es 8,38B.
- Riesgo de alucinacion no aplicable directamente (no genera texto), pero si es posible un ranking erroneo en documentos ambiguos; no se han publicado evaluaciones fuera del dominio del autor.

## Enlaces

- Hugging Face: https://huggingface.co/twaggs88/Nemotron-3.5-Rerank-8B-pulsar-k4
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Modelo origen del tronco: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio pulsar: https://github.com/tylerwagler/pulsar
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/

# Xylolabs/clairic-GGUF

## Resumen

Clairic GGUF es la distribucion cuantizada en formato GGUF de Cloudflare/clairic, un modelo multimodal de 27B parametros construido como fine-tune de Qwen3.8-27B y orientado a extraccion estructurada de informacion a partir de texto e imagenes. La publica Xylolabs, que se ha encargado de la conversion a GGUF y de la generacion de las cuantizaciones, manteniendo el codigo de llama.cpp como runtime de referencia. El resultado es un paquete listo para desplegar en entornos locales y servidores con aceleracion consumer o profesional, sin necesidad de infraestructura de entrenamiento.

El modelo base pertenece a la familia Qwen3.5 segun las etiquetas del repositorio, con 26.895.998.464 parametros totales en los pesos safetensors originales, e incorpora un codificador visual que se distribuye aparte como proyector multimodal (`mmproj-clairic-BF16.gguf`, 931 MB). La variante GGUF conserva ese codificador de vision, de modo que admite entradas image-text-to-text, pero omite dos componentes del checkpoint original: la cabeza de extraccion tipada de Cloudflare y el bloque de prediccion multi-token no utilizado.

La relevancia de esta ficha radica en que ofrece un abanico amplio de cuantizaciones (desde Q2_K de 11,1 GB hasta Q8_0 de 28,6 GB) con metricas de fidelidad publicadas frente a inferencia en f32 sobre pesos BF16, lo que permite elegir el compromiso entre calidad y memoria de forma informada. Esta orientado a cargas de trabajo de extraccion de informacion estructurada, salida JSON con esquema y procesamiento de documentos con imagen, y su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.8-27B; incluye codificador visual y proyector mmproj |
| Parametros totales | 26.895.998.464 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K segun hardware y configuracion; 32K en GPUs de 24 GB con Q4_K_M |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, Q2_K; proyector multimodal en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con codificador visual separado, empaquetado en llama.cpp mediante el fichero `mmproj-clairic-BF16.gguf`. El modelo base Cloudflare/clairic es un fine-tune de Qwen/Qwen3.8-27B especializado en extraccion estructurada, y la distribucion GGUF conserva el codificador de vision pero elimina la cabeza de extraccion tipada propia de Cloudflare y el bloque de prediccion multi-token que el checkpoint original no utiliza. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion principal de esta publicacion no esta en el entrenamiento sino en el proceso de cuantizacion: se ha generado una matriz de importancia (`clairic.imatrix.gguf`, 23,38 MB) que guia las cuantizaciones IQ, y se han medido la divergencia KL media y la tasa de acuerdo top-1 frente a inferencia en f32 sobre pesos BF16 en texto mixto. Esa matriz permite que las cuantizaciones de 3 y 4 bits mantengan una fidelidad razonable (Q4_K_M: KL 0,0518 y top-1 93,93%; IQ4_XS: KL 0,0611 y top-1 92,42%) a costa de una perdida acusada en Q2_K (KL 0,2348 y top-1 84,86%). El runtime recomendado es llama.cpp build e4b620af1 o superior, con soporte de plantilla Jinja y de esquemas JSON para salida estructurada.

## Capacidades

- Generacion de texto y razonamiento sobre entradas textuales, con soporte de modo de razonamiento configurable mediante el parametro `enable_thinking` de la plantilla de chat.
- Procesamiento de imagenes: el pipeline es image-text-to-text y el proyector multimodal permite pasar imagenes junto al prompt.
- Extraccion de informacion estructurada: el modelo esta especializado en producir salidas tipadas y JSON que siguen un esquema proporcionado en la peticion (`response_format` con `json_schema` en llama-server o `--json-schema` en llama-cli).
- Salida estructurada garantizada por esquema, adecuada para pipelines de ingestion de documentos y formularios.
- Soporte de tool calling y function calling a traves de la plantilla Jinja de llama.cpp (`--jinja`).
- Capacidades conversacionales multi-turno con contexto largo, hasta 256K tokens en hardware con memoria suficiente.
- Capacidades multilingues: no se detallan idiomas soportados en la informacion disponible.
- No se documentan capacidades de audio ni de vision mas alla del pipeline image-text-to-text declarado.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo recibe la imagen del documento y un esquema JSON con los campos a extraer, y devuelve la estructura rellenada; la especializacion del modelo base en extraccion estructurada y el soporte de `json_schema` reducen la necesidad de post-procesado.
- Digitalizacion de formularios escaneados: con el proyector multimodal y contexto de 32K en una RTX 4090, se pueden procesar lotes de formularios en local manteniendo los datos dentro de la infraestructura propia.
- Enriquecimiento de tickets de soporte: a partir de capturas de pantalla o correos, el modelo extrae campos como producto, version, mensaje de error y pasos de reproduccion en un esquema fijo, lo que alimenta directamente un sistema de ticketing.
- Procesamiento de documentos legales o contractuales: con 128K o 256K de contexto en GPUs de 48 GB o superiores, se pueden analizar contratos completos y extraer clausulas, fechas y partes implicadas en JSON estructurado.
- Pipelines de ingestion de datos para analitica: la salida JSON validada contra esquema permite conectar el modelo a un ETL que escriba directamente en una base de datos relacional sin pasos intermedios de parseo.
- Asistente conversacional sobre imagenes: en despliegues con llama-server, el modelo puede mantener conversaciones multi-turno en las que el usuario adjunta imagenes y consulta su contenido, con contexto de hasta 256K tokens en un H100 o B200.
- Automatizacion de back-office con agentes: el soporte de tool calling permite encadenar el modelo con funciones externas (consultas a CRM, APIs de validacion) para flujos de varios pasos donde la salida debe respetar un contrato de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente publica metricas de fidelidad de las cuantizaciones frente a inferencia en f32 sobre pesos BF16, medidas en texto mixto:

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Q8_0 | 28,62 GB | 0,0100 | 98,25% |
| Q6_K | 22,11 GB | 0,0161 | 97,35% |
| Q5_K_M | 19,36 GB | 0,0237 | 95,97% |
| Q4_K_M | 16,78 GB | 0,0518 | 93,93% |
| Q4_K_S | 15,63 GB | 0,0566 | 93,55% |
| IQ4_XS | 15,35 GB | 0,0611 | 92,42% |
| Q3_K_M | 13,55 GB | 0,1333 | 89,36% |
| IQ3_M | 12,82 GB | 0,1393 | 88,59% |
| Q2_K | 11,10 GB | 0,2348 | 84,86% |

Tambien se publican mediciones de velocidad con llama-bench:

| Hardware | Fichero | Prompt processing | Generacion | Contexto medido |
|---|---|---:|---:|---:|
| Mac mini M4, 32 GB (Metal) | Q4_K_M | pp512: 62,69 tok/s | tg128: 5,81 tok/s | profundidad 0 |
| Mac mini M4, 32 GB (Metal) | Q4_K_M | pp512: 60,09 tok/s | tg128: 5,71 tok/s | profundidad 4096 |
| MacBook Pro M5 Max, 128 GB (Metal) | Q4_K_M | pp512: 776,53 tok/s | tg128: 26,41 tok/s | profundidad 0 |
| MacBook Pro M5 Max, 128 GB (Metal) | Q4_K_M | pp512: 597,18 tok/s | tg128: 25,59 tok/s | profundidad 4096 |

## Requisitos de hardware

- VRAM estimada: desde 11,1 GB con Q2_K hasta 28,6 GB con Q8_0; el proyector multimodal anade 931 MB en BF16.
- GPU consumer: cabe en una RTX 4090 o RTX 3090 de 24 GB con Q4_K_M (16,8 GB) y contexto de 32K; en una RTX 5090 de 32 GB se puede usar Q6_K (22,1 GB) con 64K de contexto.
- GPU profesional: RTX 6000 Ada o dos GPUs de 24 GB permiten Q8_0 con 128K; una H100 de 80 GB, una H200 de 141 GB, una B200 de 192 GB o una B300 de 288 GB permiten Q8_0 con 256K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max y M5 Ultra (128, 256 y 512 GB) soportan Q8_0 con 256K de contexto.
- Despliegue: llama.cpp es el runtime de referencia (llama-server, llama-cli, llama-bench); se requiere build e4b620af1 o superior. No se mencionan integraciones con vLLM, TGI ni Ollama en la informacion disponible.
- Rendimiento medido: en un Mac mini M4 con Q4_K_M se obtienen 62,69 tok/s de prompt processing y 5,81 tok/s de generacion; en un MacBook Pro M5 Max con Q4_K_M, 776,53 tok/s de prompt processing y 26,41 tok/s de generacion a profundidad 0. No hay mediciones publicadas en GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/clairic-GGUF | 26,9B | hasta 256K segun hardware | Apache 2.0 | GGUF | Especializado en extraccion estructurada, multimodal |
| Cloudflare/clairic | 26,9B | no disponible | Apache 2.0 | safetensors | Modelo base, incluye cabeza de extraccion tipada y bloque de prediccion multi-token |
| Qwen/Qwen3.8-27B | 27B | no disponible | no disponible | safetensors | Modelo original del que deriva el fine-tune |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre si, por lo que la comparativa se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- Las cuantizaciones de 2 y 3 bits degradan notablemente la fidelidad: Q2_K baja a 84,86% de acuerdo top-1 y Q3_K_M a 89,36%, lo que puede ser insuficiente para extraccion estructurada critica.
- La cabeza de extraccion tipada de Cloudflare y el bloque de prediccion multi-token no estan incluidos en los ficheros GGUF; el comportamiento del modelo puede diferir del original en tareas de extraccion tipada.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingue no esta garantizado en produccion.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo o alucinacion en la informacion disponible.
- El modelo esta especializado en extraccion estructurada; su uso como modelo generalista de conversacion o razonamiento no esta validado por el autor.
- El contexto maximo de 256K depende del hardware y de la cuantizacion; en GPUs de 24 GB el contexto practico se reduce a 32K.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Cloudflare/clairic y de Qwen3.8-27B antes de desplegar.
- El runtime requiere llama.cpp build e4b620af1 o superior; versiones anteriores pueden no soportar el proyector multimodal o la plantilla Jinja.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/clairic-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Codigo de llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/clairic-GGUF/blob/main/LICENSE
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/clairic-GGUF/resolve/main/kl-dark.png
- Grafico de precision top-1: https://huggingface.co/Xylolabs/clairic-GGUF/resolve/main/top1-dark.png

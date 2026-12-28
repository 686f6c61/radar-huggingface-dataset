# Xylolabs/WeMM-Embedding-9B-GGUF

## Resumen

WeMM-Embedding-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal de embeddings tencent/WeMM-Embedding-9B, publicada por Xylolabs para su uso en llama.cpp. El modelo realiza extraccion de caracteristicas (feature-extraction) tanto de texto como de imagenes, generando embeddings normalizados que pueden reducirse a dimensiones menores mediante Matryoshka Representation Learning (MRL), lo que permite elegir el equilibrio entre tamano del vector y precision.

El repo principal contiene pesos GGUF en varias cuantizaciones (desde Q2_K de ~3,5 GB hasta Q8_0-XL de ~11,3 GB) y un proyector multimodal `WeMM-Embedding-9B-mmproj-F16.gguf` de 0,92 GB para entradas de imagen. Incluye el script `wemm_embed.py` para el pooling del prefijo BF16 y la generacion de embeddings en varias dimensiones.

Es relevante porque permite ejecutar un modelo de embedding multimodal de ~7,9 mil millones de parametros en GPUs de consumo (una GPU de 12 GB aloja Q8_0 con 32K de contexto), algo no trivial con el modelo original en BF16. La licencia Apache-2.0 facilita su uso comercial y su integracion en pipelines de recuperacion de informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en transformer multimodal (modelo base tencent/WeMM-Embedding-9B); arquitectura detallada no disponible en la informacion proporcionada |
| Parametros totales | 7.935.693.312 (~7,9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de ejemplo con llama.cpp (soporta 32K segun la seccion de hardware) |
| Tipos de cuantizacion | GGUF: Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M, Q2_K, ademas de mmproj-F16 para imagenes |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) y archivo mmproj-F16.gguf para el proyector multimodal |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint tencent/WeMM-Embedding-9B (commit `00c52839de57`). Xylolabs publica los pesos cuantizados en GGUF para ejecucion con llama.cpp, con cuantizacion asistida por imatrix. La arquitectura interna del modelo base (tipo de atencion, composicion del vision encoder, datos de entrenamiento, tokens vistos, uso de RLHF/DPO) no esta detallada en la informacion disponible.

La innovacion practica de esta publicacion es el soporte de Matryoshka Representation Learning (MRL): el cliente `wemm_embed.py` realiza pooling del token final `` y normaliza el prefijo BF16 de la dimension solicitada (4096, 256, 64, etc.). Ademas se proporciona un proyector multimodal separado en F16 que permite procesar imagenes junto con texto, habilitando recuperacion y comparacion entre modalidades con el mismo espacio de embeddings.

## Capacidades

- Generacion de embeddings de texto con dimension configurable mediante MRL (4096, 256, 64 y otras dimensiones por prefijo).
- Generacion de embeddings de imagen mediante el proyector `mmproj-F16.gguf` (recuperacion imagen-texto y texto-imagen).
- Recuperacion multimodal: busqueda I2C (image to caption) y C2I (caption to image), con resultados de ejemplo sobre Flickr30k.
- Similitud semantica y busqueda semantica sobre textos y documentos.
- Ejecucion local con llama.cpp via `llama-server --embeddings --pooling last`, y compatibilidad con endpoints (tag `endpoints_compatible`).
- No se describen capacidades de generacion de texto, tool calling ni agentes: el pipeline es `feature-extraction`.

## Casos de uso

- Busqueda semantica de documentos: usar los embeddings MRL para indexar un corpus y recuperar pasajes por similitud de coseno; la reduccion a 256 o 64 dimensiones reduce el coste de almacenamiento y las busquedas vectoriales con perdida minima de precision (coseno >0,99 frente a BF16 en las cuantizaciones Q4_K_M y superiores).
- Recuperacion imagen-texto: indexar imagenes con el proyector F16 y consultarlas con texto natural; en los datos del autor sobre 300 imagenes de Flickr30k con Q8_0, el recall@1 es del 94,3% (I2C) y 96,3% (C2I).
- Clasificacion y deduplicacion de contenido multimodal: comparar embeddings de imagenes y textos para detectar contenido duplicado o agrupar materiales similares en pipelines de curaduria.
- Sistemas RAG locales sin la nube: desplegar con llama.cpp en una GPU de 12 GB (Q8_0 con 32K de contexto) para construir un pipeline de recuperacion offshore con licencia Apache-2.0.
- Busqueda cientifica sobre literatura: los datos de SciFact muestran nDCG@10 en torno a 0,62 con Q8_0 y recall@10 de ~0,77–0,82, adecuado para recuperacion de documentos cientificos con queries cortas.
- Prototipado de recomendadores y sistemas de similitud visual: generar embeddings de producto (texto e imagen) y calcular vecinos mas cercanos para recomendaciones.
- Verificacion de calidad de cuantizacion: usar `accuracy.csv` y `wemm_embed.py` para medir la perdida de coseno frente al modelo BF16 y elegir la cuantizacion que mejor encaje con la VRAM disponible.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Similitud coseno media frente a BF16 sobre 2.170 textos (dimensiones 4096, 256 y 64) y evaluacion en SciFact (300 queries):

| Cuantizacion | Tamano (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XL | 11.345.722.176 | 0,99980 | 0,99985 | 0,99991 | 0,6188 | 0,7731 |
| Q8_0 | 8.445.754.176 | 0,99948 | 0,99961 | 0,99977 | 0,6209 | 0,7698 |
| Q6_K | 6.524.085.696 | 0,99879 | 0,99909 | 0,99948 | 0,6174 | 0,7764 |
| Q5_K_M | 5.767.882.176 | 0,99764 | 0,99820 | 0,99895 | 0,6240 | 0,7848 |
| Q4_K_M | 5.485.995.456 | 0,99553 | 0,99663 | 0,99803 | 0,6171 | 0,7764 |
| Q3_K_M | 4.185.662.912 | 0,97315 | 0,97968 | 0,98750 | 0,6451 | 0,7820 |
| IQ3_M | 3.977.520.576 | 0,97208 | 0,97925 | 0,98772 | 0,6212 | 0,7742 |
| Q2_K | 3.492.701.632 | 0,93622 | 0,95184 | 0,97145 | 0,6452 | 0,8178 |

Las cuantizaciones por debajo de 4,5 bpw (marcadas con asterisco en la card) estan pensadas para equipos con memoria limitada. En imagenes (300 imagenes de Flickr30k, Q8_0 + mmproj-F16), la similitud coseno media frente a BF16 es de 0,99575. Comparativas con modelos similares no disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: Q8_0 cabe en una GPU de 12 GB con 32K de contexto (dato del autor); Q8_0-XL ronda los 11,3 GB solo en pesos, por lo que requiere ~16 GB o mas; Q4_K_M requiere ~5,5 GB de pesos mas overhead; Q2_K ~3,5 GB.
- GPU recomendadas: cualquier GPU consumer de 12 GB (p. ej. RTX 3060 12 GB, RTX 4070) para Q8_0; RTX 4090 (24 GB) para Q8_0-XL o contextos largos; A100/H100 para despliegues en produccion con lotes grandes y paralelismo.
- Cabe en GPU consumer: si, en cuantizaciones Q2_K a Q8_0 segun el modelo de GPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embeddings --pooling last -ngl 99 -c 8192`), servidor compatible con endpoints; se requiere ademas el proyector `mmproj-F16.gguf` para imagenes y `wemm_embed.py` para el pooling MRL.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/WeMM-Embedding-9B-GGUF | ~7,9B | Hasta 32K | Si (texto + imagen) | Apache-2.0 | GGUF en Hugging Face (llama.cpp) |
| tencent/WeMM-Embedding-9B | ~7,9B (mismo modelo base) | no disponible | Si | Apache-2.0 | Pesos originales en Hugging Face |
| Otros modelos de embedding comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. La diferencia clave frente al checkpoint original es el formato GGUF y el script de pooling MRL para llama.cpp, que permite ejecutarlo en GPUs de consumo.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M, IQ3_M, Q2_K) degradan la similitud coseno frente a BF16 hasta 0,936 en Q2_K; solo recomendables en escenarios con memoria muy limitada.
- El modelo es de feature-extraction: no genera texto ni soporta tool calling; no debe emplearse como modelo conversacional.
- Para entradas de imagen es obligatorio usar el proyector `mmproj-F16.gguf`; se desaconseja otro proyector o cuantizacion no documentada.
- Los resultados de SciFact muestran nDCG@10 en torno a 0,62–0,65, lo que indica margen de mejora en recuperacion cientifica de alta precision; validar en el dominio concreto antes de produccion.
- Idioma de soporte no especificado en la informacion disponible; conviene evaluar el comportamiento en castellano antes de desplegar.
- El repo pesa 50,2 GB por la cantidad de cuantizaciones: descargar solo los archivos necesarios (p. ej. `Q8_0` y `mmproj-F16`) para evitar transferencias innecesarias.
- Licencia Apache-2.0 con archivos `LICENSE` y `NOTICE`: revisar las obligaciones de atribucion antes de redistribuir.
- Riesgo de sesgos y alucinaciones no evaluado en la informacion proporcionada; los embeddings heredan los sesgos del modelo base tencent/WeMM-Embedding-9B.

## Enlaces

- Repo GGUF: https://huggingface.co/Xylolabs/WeMM-Embedding-9B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-9B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/wemm-embedding-9b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp

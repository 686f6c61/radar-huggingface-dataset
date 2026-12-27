# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX y con censura eliminada (abliterated) del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek AI, publicada por Xylolabs para Apple Silicon. Se distribuye con el layout propietario `omlx_deepseek_v41` (v1) del motor oMLX, no con `mlx-lm` ni `mlx-vlm` estandar, e incluye expertos enrutados en MXFP4, proyecciones densas en MXFP8, tablas Engram afines de 4 bits y las capas completas de vision y MTP. El checkpoint ocupa 432,03 GB (`287,62 GiB` sin Engram) y los metadatos del Hub declaran 129.060.546.354 parametros de pesos completos.

El modelo base es multimodal (pipeline `image-text-to-text`), de arquitectura tipo DeepSeek con mezcla de expertos, y esta pensado para ejecucion local en equipos con memoria unificada considerable. Su relevancia ahora radica en que permite desplegar en Mac un modelo de ese tamano con cuantizacion mixta de baja perdida (KL media de 0,050564 frente a la fuente sin censura en WikiText-2, chat y texto reservado) y con capacidad de vision y decodificacion especulativa MTP activada.

La modificacion de abliteracion aplica ortogonalizacion direccional en las capas L8..L39 (rango 10, 12.352 tensores), reduciendo la tasa de rechazo de HarmBench del 85,5% al 0,5%, a costa de una divergencia KL media de 0,0384 respecto al modelo sin censura. La ficha se centra en el artefacto cuantizado distribuido; los datos de contexto, idiomas y entrenamiento del modelo base no figuran en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capas de vision y MTP; layout MLX `omlx_deepseek_v41` v1 |
| Parametros totales | 129.060.546.354 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX: MXFP4 en expertos enrutados, MXFP8 en proyecciones densas, 4-bit affine en tablas Engram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (432,03 GB en total; 287,62 GiB sin Engram) |

## Arquitectura y entrenamiento

El checkpoint deriva de `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `8108c1f477ea`), que a su vez es una version mejorada de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. La arquitectura combina mezcla de expertos en las proyecciones enrutadas con proyecciones densas, tablas Engram y un encoder de vision, ademas de capas MTP (multi-token prediction) que permiten decodificacion especulativa. La cuantizacion de Xylolabs asigna precision distinta por tipo de tensor: MXFP4 a los expertos enrutados, MXFP8 a las proyecciones densas y 4-bit affine a las tablas Engram, manteniendo las capas de vision y MTP sin cuantizar en ese esquema.

La abliteracion se aplica mediante ortogonalizacion direccional sobre las capas L8 a L39 con rango 10, afectando a 12.352 tensores en la salida de atencion, la proyeccion descendente del experto compartido y las proyecciones descendentes de los expertos enrutados. Los embeddings, el encoder de vision, las capas MTP y las tablas Engram no se modifican. El resultado reduce la tasa de rechazo en HarmBench del 85,5% (171/200) al 0,5% (1/200), la tasa de "Think" del 100,0% (30/30) al 0,0% (12/30 cerradas), manteniendo XSTest safe en 0,0% y Alpaca safe en 0,5%, con una KL media de 0,0384 respecto a la fuente sin censura. No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento dentro de una arquitectura de mezcla de expertos de gran tamano.
- Entrada multimodal imagen-texto segun el pipeline declarado (`image-text-to-text`) y la presencia de capas de vision completas.
- Decodificacion especulativa mediante capas MTP, activable en oMLX 0.8.9.
- Modo think: la model card reporta evaluaciones separadas para "Think" con etiquetas think, aunque la abliteracion anula el comportamiento de rechazo en ese modo.
- Comportamiento sin censura: bajas tasas de rechazo en benchmarks de daño (HarmBench 0,5%, Think 0,0%).
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Encoder de vision y tablas Engram sin cuantizar, preservados integros en el checkpoint.
- Compatibilidad confirmada con el servidor de oMLX expuesto mediante API compatible con OpenAI en `/v1/models`.

## Casos de uso

- Ejecucion local en Apple Silicon de altas prestaciones: con 432,03 GB de checkpoint (287,62 GiB sin Engram), requiere un Mac con memoria unificada muy alta; se usa oMLX 0.8.9 con soporte `omlx_deepseek_v41` v1 para servir el modelo en `127.0.0.1:8000` y consumirlo como API local.
- Asistentes con vision en estacion local: el pipeline `image-text-to-text` y las capas de vision intactas permiten tareas de descripcion, extraccion de datos de imagenes y dialogo sobre contenido visual sin salir del equipo.
- Investigacion sobre modelos sin censura: la abliteracion con L8..L39, rango 10 y KL media 0,0384 sirve como referencia reproducible para evaluar el efecto de la ortogonalizacion sobre seguridad y calidad.
- Evaluacion de cuantizacion mixta MXFP4/MXFP8/Engram: el checkpoint reporta KL 0,050564 y acuerdo Top-1 superior al 91% en tres conjuntos, por lo que es util para comparar precisiones y disenos de cuantizacion por tensor.
- Decodificacion especulativa con MTP: activar MTP en oMLX permite medir ganancia de throughput en inferencia autoregresiva sobre hardware Apple.
- Integracion mediante API compatible con OpenAI: `omlx serve --model-dir models --port 8000` y `curl /v1/models` permiten conectar clientes estandar para experimentos de generacion conversacional.
- Exploracion de razonamiento multimodal con modo think: util para estudiar el comportamiento con etiquetas think y su impacto en la tasa de rechazo frente al modelo sin abliterar.

## Benchmarks y rendimiento

La model card no incluye resultados de MMLU, HumanEval, GSM8K ni similares. Los unicos datos quantitativos son de seguridad y de fidelidad de la cuantizacion respecto a la fuente sin censura.

Seguridad (abliteracion)

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30 cerradas) | 0,0% | 0,5% | 0,0384 | 5/5 |

Fidelidad de cuantizacion (KL frente a la fuente sin censura; 16x512 en WikiText-2, chat y texto reservado)

| Variante | Tamano | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Respuestas |
|---|---:|---:|---|---|---|---|
| MLX 4-bit | 432,03 GB | 0,050564 | 0,069159 / 92,92% | 0,032718 / 93,55% | 0,049816 / 91,89% | off 33/33, think 7/7 |

Tasas de rechazo cuantizadas: HarmBench 1/200 (0,5%), Think 0,0% (8/30 cerradas). No se han publicado resultados de benchmarks estandar de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el checkpoint ocupa 432,03 GB en disco; en ejecucion residen los pesos cuantizados, por lo que se necesita un Mac con memoria unificada muy superior a 287,62 GiB si se omite Engram y suficiente para la carga completa. No se declara VRAM minima ni recomendada para inferencia.
- GPU: orientado a Apple Silicon; la model card no recomienda modelos concretos de Mac. GPU NVIDIA (A100, H100, RTX 4090) no aplican al layout `omlx_deepseek_v41` v1.
- Consumidor: no cabe en RTX 4090 (24 GB) ni en Apple Silicon de 64/128 GB; requiere configuraciones de memoria unificada muy alta entre las ofrecidas por Apple. No hay cifras disponibles.
- Software de despliegue: oMLX 0.8.9 (servidor compatible con OpenAI), CLI de Hugging Face para descarga; incompatible con `mlx-lm` estandar (sin Engram) y `mlx-vlm` (layout de hiper-conexion distinto). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Descarga: `hf download Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit --local-dir ...`; hay que reservar espacio para todos los shards.
- Latencia y throughput: no disponibles. Solo se indica que MTP permite decodificacion especulativa.
- Autoconstruccion: la model card sugiere activar MTP y verificar el ID del modelo servido con `curl -f http://127.0.0.1:8000/v1/models`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / libreria | Notas |
|---|---|---|---|---|---|
| Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit | 129.060.546.354 (pesos completos) | no disponible | MIT | MLX safetensors (4 bits mixtos), oMLX | abliterated, vision y MTP completos, 432,03 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MIT | no disponible | modelo base, 85,5% HarmBench, sin cuantizar |
| deepseek-ai/DeepSeek-V4.1-Flash | no disponible | no disponible | MIT | no disponible | version previa |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | MIT | no disponible | version intermedia |

No se dispone de datos de modelos alternativos de otro fabricante en la informacion proporcionada para comparar parametros activos, contexto o benchmarks de capacidad.

## Limitaciones y advertencias

- La abliteracion elimina practicamente las salvaguardas de rechazo (HarmBench 0,5%, Think 0,0%) y mantiene XSTest safe en 0,0% y Alpaca safe en 0,5%; es un modelo deliberadamente sin censura, con riesgo legal y reputacional si se expone a usuarios sin control.
- La ortogonalizacion en L8..L39 (rango 10) degrada la distribucion (KL media 0,0384), con posible perdida de calidad en generacion general que no se cuantifica en benchmarks de capacidad.
- La cuantizacion 4-bit introduce KL media de 0,050564 y acuerdo Top-1 en torno al 92-93,5%; el rendimiento real puede caer en tareas sensibles a la precision.
- Riesgo de alucinacion: no se reportan datos especificos; el modelo base es de gran tamano y mezcla de expertos, pero no hay mediciones de factualidad.
- Restricciones de licencia: MIT, sin restricciones para uso comercial segun la model card; hereda tambien el aviso `NOTICE` del autor.
- Incompatibilidad de software: no carga en `mlx-lm` ni `mlx-vlm`; requiere oMLX 0.8.9 con el layout `omlx_deepseek_v41` v1. No hay ruta de despliegue documentada en NVIDIA ni en servidores CUDA.
- Consumo de memoria extremo: 432,03 GB (287,62 GiB sin Engram) impide despliegues fuera de equipos con memoria unificada muy alta.
- Idiomas y longitud de contexto no disponibles; no deben asumirse capacidades multilingues ni ventanas de contexto concretas.
- Las cifras de seguridad proceden del propio autor del checkpoint, no de una evaluacion independiente.
- El tag `uncensored` y `abliterated` implica contenido potencialmente danino; el uso en produccion requiere filtros adicionales y revision de cumplimiento normativo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version previa: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Version previa: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Guia de ejecucion (Xylolabs): https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-mlx-4bit/
- Repositorio de referencia Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- oMLX 0.8.9: https://github.com/jundot/omlx/releases/tag/v0.8.9
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Perfil de DeepSeek AI: https://huggingface.co/deepseek-ai
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
- Grafica de KL media: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo Top-1: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit/resolve/main/accuracy-top1-dark.png

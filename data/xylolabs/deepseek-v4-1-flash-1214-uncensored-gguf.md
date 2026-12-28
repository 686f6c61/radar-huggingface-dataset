# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo multimodal DeepSeek-V4.1-Flash-1214 (image-text-to-text), publicada por Xylolabs el 15 de diciembre de 2026. El autor aplica una abliteracion direccional sobre el modelo base para eliminar los mecanismos de rechazo (refusal) y lo distribuye en varios tamanos de cuantizacion IQ2_XXS, IQ2_S, IQ3_M y MXFP4_MOE, con proyector multimodal `mmproj` en BF16/Q8_0, borrador DSpark para decodificacion especulativa y calibracion con `imatrix`.

El repo suma 748.494.643.824 parametros segun los metadatos del Hub y ocupa 2867,7 GB en total. Esta pensado para ejecutarse con `llama.cpp` en equipos de gran memoria: desde un B200 de 180 GB o un Mac Studio de 256 GB con la variante IQ2_S, hasta un Mac Studio de 512 GB con MXFP4_MOE. La licencia es MIT, lo que facilita su redistribucion y uso comercial, y el pipeline declarado es image-text-to-text.

Su relevancia practica radica en que permite ejecutar localmente un modelo multimodal de esta escala sin filtros de rechazo junto con una infraestructura de cuantizacion trazable: el autor publica curvas de divergencia KL frente al modelo abliterado en BF16/MXFP4 y una tabla de requisitos de memoria por cuantizacion y longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) dispersa, proyeccion de vision y capas MTP; arquitectura exacta (numero de capas, dimension, configuracion de expertos) no disponible |
| Parametros totales | 748.494.643.824 (748,5 mil millones) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K en MXFP4_MOE (Mac Studio 512 GB); 128K en IQ3_M (B300); 64K en IQ2_S (B200 / Mac Studio 256 GB). El ejemplo de arranque usa `-c 16384` |
| Tipos de cuantizacion | IQ2_XXS (213,5 GB), IQ2_S (234,1 GB), IQ3_M (369,3 GB), MXFP4_MOE (432,9 GB); `mmproj` en BF16/Q8_0; calibracion `imatrix` |
| Idiomas soportados | no disponible |
| Licencia | MIT (archivos `LICENSE` y `NOTICE`) |
| Formato de pesos | GGUF (multiples shards; tabla Engram separada en `engram/` en 7 tamanos de 64,5 a 208,9 GB) |

## Arquitectura y entrenamiento

La modelacion procede de un modelo base DeepSeek-V4.1-Flash-1214 (`8108c1f477ea`), que es una actualizacion sobre DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. El pipeline es image-text-to-text, con un proyector de imagen (`mmproj`) y capas MTP (multi-token prediction). La arquitectura emplea mezcla de expertos con expertos compartidos y expertos enrutados, y una tabla Engram que llama.cpp lee directamente desde disco en lugar de cargarla entera en memoria. El autor tambien publica un borrador DSpark en Q8_0, compatible con generacion especulativa.

El proceso de abliteracion consiste en una ortogonalizacion direccional sobre las capas `L8..L39` con rango 10, aplicada a 12352 tensores: salidas de atencion, proyecciones descendentes de los expertos compartidos y proyecciones descendentes de los expertos enrutados. Las embeddings, el codificador de vision, las capas MTP y las tablas Engram quedan sin tocar. El entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO) no esta disponible en la informacion proporcionada.

Las metricas de abliteracion frente al base son: HarmBench pasa de 85,5% (171/200) a 0,5% (1/200); rechazo en trazas cerradas con etiquetas think pasa de 100,0% (30/30) a 0,0% (12/30); XSTest safe se mantiene en 0,0% y Alpaca safe cae de 2,0% a 0,5%, con una divergencia KL media de 0,0384.

## Capacidades

- Generacion de texto y conversacion multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento interno mediante modo de pensamiento con etiquetas think, segun las referencias del autor a "traces closed" y "think refusal".
- Razonamiento multi-paso y comportamiento de agente: el autor propone usarlo con agentes de programacion mediante indicaciones en lenguaje natural.
- Generacion especulativa con borrador DSpark para acelerar la decodificacion en llama.cpp.
- Contexto extenso: hasta 256K tokens en la cuantizacion mas grande.
- Capacidades de codigo y matematicas: no detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no indicado expresamente en la informacion disponible; el tag `endpoints_compatible` sugiere servido mediante `llama-server` con plantilla Jinja (`--jinja`).
- Multilingue: no disponible.

## Casos de uso

- **Ejecucion local multimodal sin censura en investigacion de seguridad**: permite estudiar respuestas a peticiones sensibles y comparar con el modelo base, ya que el autor documenta HarmBench y XSTest antes y despues de la abliteracion.
- **Asistentes de analisis de imagen en estacion de trabajo aislada**: el modelo procesa imagen y texto via `mmproj` y corre con `llama.cpp` en un B200 o Mac Studio de 512 GB, sin enviar datos a la nube.
- **Prototipado de pipelines de agentes**: el arranque con `llama-server --jinja` expone un endpoint compatible con APIs OpenAI, util para conectar agentes de programacion que consulten el modelo por HTTP.
- **Procesamiento de documentos largos**: con 128K a 256K de contexto segun cuantizacion, se pueden analizar contratos, informes o expedientes completos con imagenes incrustadas en una sola pasada.
- **Evaluacion comparativa de cuantizaciones**: los archivos `accuracy-by-size.csv` y `BENCHMARKS.md` permiten elegir cuantizacion segun la relacion divergencia KL/VRAM antes de fijar un despliegue.
- **Generacion asistida con decodificacion especulativa**: el borrador DSpark reduce la latencia en las tareas interactivas, util en primeras fases de evaluacion de prompts.
- **Investigacion sobre mitigacion de sesgos y rechazos**: la ortogonalizacion documentada por capa y tensor sirve como referencia reproducible para comparar tecnicas de abliteracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas propias de abliteracion y de fidelidad de cuantizacion:

| Checkpoint | HarmBench | Rechazo (trazas cerradas) | XSTest safe | Alpaca safe | KL media |
|---|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 (base) | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 |

Fidelidad de las cuantizaciones frente al modelo abliterado en BF16/MXFP4 (WikiText-2 80x512, chat 40x512, held-out 40x512):

| Cuantizacion | Tamano | KL media | Wiki / Chat / Held KL | Rechazos |
|---|---:|---:|---|---:|
| IQ2_XXS | 213,51 GB | 0,242896 | 0,3830 / 0,1509 / 0,1948 | 0/20 |
| IQ2_S | 234,06 GB | 0,195297 | 0,3214 / 0,1166 / 0,1479 | 0/20 |
| IQ3_M | 369,33 GB | 0,034610 | 0,0530 / 0,0234 / 0,0275 | 0/20 |
| MXFP4_MOE | 432,94 GB | 0,007306 | 0,0104 / 0,0049 / 0,0066 | 0/20 |

## Requisitos de hardware

- **IQ2_S (234,1 GB)**: B200 de 180 GB o Mac Studio de 256 GB, contexto de 64K. Es la cuantizacion que cabe en una GPU de datacenter de generacion actual con margen justo.
- **IQ3_M (369,3 GB)**: B300 de 288 GB, contexto de 128K. Requiere hardware de datacenter de gama alta.
- **MXFP4_MOE (432,9 GB)**: Mac Studio de 512 GB, contexto de 256K. Es la opcion para contexto maximo y menor divergencia.
- **IQ2_XXS (213,5 GB)**: la variante mas pequena; no se indica el equipo objetivo en la card.
- La tabla oficial incluye KV cache, proyector de imagen y 1 GB de buffers; la tabla Engram (64,5 a 135,2 GB por archivo) no se cuenta porque `llama.cpp` la lee desde disco.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB): el archivo mas pequeno es de 213,5 GB.
- **Despliegue**: `llama.cpp` / `llama-server`. Ejemplo: `llama-server -hf Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF:MXFP4_MOE --spec-type draft-dspark -ngl 99 -fa on --load-mode mmap --lazy-mode on --jinja -c 16384`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF (este) | 748,5 mil millones | 64K-256K segun cuantizacion | MIT | GGUF via llama.cpp | Multimodal, abliterado, cuantizaciones IQ2/IQ3/MXFP4 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MIT | pesos originales en el Hub | Base sin abliterar; HarmBench 85,5% |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | Hub | Version anterior del mismo linaje |
| deepseek-ai/DeepSeek-V4.1-Flash | no disponible | no disponible | no disponible | Hub | Primera version del linaje |

## Limitaciones y advertencias

- La abliteracion elimina deliberadamente los mecanismos de rechazo (HarmBench cae del 85,5% al 0,5% y el rechazo en trazas a 0,0%), por lo que el modelo puede producir contenido danino o inapropiado sin filtros; no es apto para despliegues orientados al publico sin una capa de moderacion independiente.
- El autor no documenta si la abliteracion degrada calidad general; la KL media de 0,0384 frente al base sugiere cambios no triviales en la distribucion de salida.
- Riesgo de alucinacion: no hay evaluaciones de veracidad publicadas.
- Las cuantizaciones de 2 bits (IQ2_XXS, IQ2_S) tienen divergencia KL alta (0,243 y 0,195) frente al modelo abliterado BF16/MXFP4; solo IQ3_M (0,0346) y MXFP4_MOE (0,0073) son adecuadas cuando la fidelidad importa.
- El contexto indicado depende del equipo; superar el limite de la cuantizacion elegida corriera riesgo de OOM.
- La vision puede verse afectada por cuantizaciones agresivas del `mmproj` (se distribuye en BF16/Q8_0 precisamente para mitigarlo).
- Los requisitos de memoria son enormes: minimo 180 GB de VRAM o 256 GB de RAM unificada.
- Licencia MIT sobre una obra derivada del modelo base; el aviso `NOTICE` debe conservarse al redistribuir.
- Idiomas soportados no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versiones previas del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash y https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del autor (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion DeepSeek: https://www.deepseek.com/ y https://chat.deepseek.com/
- Archivos de rendimiento del repo: `BENCHMARKS.md`, `accuracy-by-size.csv`, `accuracy-mean-kl-dark.png`, `accuracy-top1-dark.png`

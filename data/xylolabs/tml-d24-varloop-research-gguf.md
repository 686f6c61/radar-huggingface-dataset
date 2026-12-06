# Xylolabs/TML-d24-varloop-research-GGUF

## Resumen

TML-d24-varloop-research es un modelo multimodal de tipo image-text-to-text desarrollado por Thinking Machines, distribuido en formato GGUF por Xylolabs. Se trata de un transformer con arquitectura MoE (Mixture of Experts) que incorpora un mecanismo propietario denominado "inkling", caracterizado por un bucle de iteracion configurable (loop count) que por defecto se ejecuta tres veces. El modelo base cuenta con 26.070.390.272 parametros totales (aproximadamente 26,07 mil millones) segun los pesos en safetensors, y esta disenado tanto para generacion de texto como para comprension de imagenes.

La relevancia de esta ficha radica en que Xylolabs publica una version cuantizada en NVFP4 lista para llama.cpp, con un proyector de vision separado y sin el drafter MTP del modelo original. Esto permite ejecutar un modelo multimodal de 26B en GPUs de consumo como la RTX 4090 o la RTX 3090 con 24 GB de VRAM, o en una RTX 5090 con 32 GB, manteniendo una fidelidad respecto a BF16 muy alta (KL de 0,0026 en WikiText-2 para la variante completa).

El modelo se distribuye bajo licencia Apache 2.0, aunque el uso esta sujeto a la Model Acceptable Use Policy de Thinking Machines. El repositorio GGUF ocupa 41,5 GB e incluye dos variantes de pesos (NVFP4 y NVFP4-Lite) mas dos proyectores de vision en BF16 y Q8_0. La ventana de contexto efectiva depende del hardware: desde 32K en 24 GB hasta 1M en configuraciones de 80 GB o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mecanismo "inkling" y bucle de iteracion configurable |
| Parametros totales | 26.070.390.272 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens (segun hardware); 32K en 24 GB, 64K en 32 GB, 512K en 48 GB |
| Tipos de cuantizacion | NVFP4, NVFP4-Lite; proyectores de vision en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (llama.cpp), safetensors en el modelo base |
| Tamano del repo | 41,5 GB |
| Proyector de vision | Separado (mmproj), en BF16 (641,81 MB) o Q8_0 (345,91 MB) |
| Drafter MTP | Omitido en esta conversion GGUF |
| Version minima de llama.cpp | b12611 o posterior |
| Loop count por defecto | 3 (configurable con `--override-kv inkling2_loop.loop.count=int:N`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con capas de mezcla de expertos (MoE) y un mecanismo propietario denominado "inkling", que introduce un bucle de iteracion configurable en el paso de inferencia. Por defecto, el bucle se ejecuta tres veces, lo que sugiere un esquema de refinamiento iterativo interno que puede ajustarse en tiempo de carga mediante la clave `inkling2_loop.loop.count`. La model card no detalla el numero de expertos, el numero de parametros activos por token ni la composicion exacta del dataset de entrenamiento.

La conversion a GGUF realizada por Xylolabs incorpora un proyector de vision independiente y omite el drafter MTP (Multi-Token Prediction) del modelo original, lo que afecta a las capacidades de decodificacion especulativa. Los pesos se cuantizan en NVFP4 con escalas por experto, un detalle critico: versiones de llama.cpp anteriores a b12611 ignoran esas escalas y producen salidas incorrectas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la mezcla de datos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline declarado como image-text-to-text.
- Comprension de imagenes mediante proyector de vision separado (mmproj en BF16 o Q8_0).
- Razonamiento iterativo interno mediante el bucle "inkling" configurable (por defecto tres iteraciones).
- Ejecucion en llama.cpp con soporte de plantilla Jinja (`--jinja`), lo que habilita formato de chat estructurado.
- Uso solo-texto posible omitiendo el proyector de vision.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente; el bucle iterativo sugiere cierta capacidad de refinamiento.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en estacion de trabajo local: con una RTX 4090 o 3090 (24 GB) y el archivo NVFP4-Lite (17,6 GB), se puede desplegar un asistente que procese imagenes y texto con 32K de contexto, adecuado para analisis de documentos escaneados o capturas de pantalla.
- Analisis de imagenes tecnicas en entornos sin conexion: el proyector de vision BF16 permite describir diagramas, planos o graficos directamente en llama.cpp, sin depender de APIs externas, lo que resulta util en entornos industriales o de investigacion con requisitos de privacidad.
- Procesamiento de documentos largos con contexto extendido: en una H100 (80 GB) o H200 (141 GB) se alcanza 1M de tokens de contexto, lo que permite resumir o consultar corpus extensos (informes anuales, expedientes, libros tecnicos) en una sola pasada.
- Chat conversacional multi-turno con plantilla Jinja: el soporte de `--jinja` en llama-server facilita integraciones con frameworks que esperan formato de chat estandar, util para prototipos de atencion al cliente o asistentes internos.
- Investigacion sobre arquitecturas MoE con bucle iterativo: el parametro `inkling2_loop.loop.count` permite experimentar con el numero de iteraciones internas y medir su impacto en calidad y latencia, un caso de uso orientado a equipos de investigacion.
- Despliegue en hardware unificado (Mac Studio M5 Max/Ultra, DGX Spark): con 128 GB o mas de memoria unificada se puede ejecutar la variante NVFP4 completa (22,9 GB) con contexto de hasta 1M, apropiado para laboratorios que no disponen de GPUs dedicadas de datacenter.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 frente a BF16 publicados en la model card permiten usar este modelo como referencia para estudiar el impacto de NVFP4 en modelos MoE multimodales.

## Benchmarks y rendimiento

La model card incluye unicamente metricas de fidelidad de cuantizacion frente a BF16 (divergencia KL y acuerdo top-1), no resultados de tareas estandar como MMLU, HumanEval o GSM8K.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 | 22,92 GB | 0,0026 | 97,8% | 0,0142 | 96,9% | 0,0025 | 97,8% |
| NVFP4-Lite | 17,63 GB | 0,0034 | 97,6% | 0,0194 | 96,4% | 0,0030 | 97,4% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17,6 GB para NVFP4-Lite y 22,9 GB para NVFP4 en pesos de texto; anadir 0,35 GB (Q8_0) o 0,64 GB (BF16) si se usa vision.
- GPU de consumo: RTX 4090 o RTX 3090 (24 GB) con NVFP4-Lite y contexto de 32K; RTX 5090 (32 GB) con NVFP4 y contexto de 64K.
- GPU profesional: RTX 6000 Ada o 2 x 24 GB (48 GB) con NVFP4 y contexto de 512K.
- Datacenter: H100 (80 GB), H200 (141 GB), B200 (192 GB) o B300 (288 GB) con NVFP4 y contexto de 1M.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256/512 GB) con NVFP4 y contexto de 1M.
- Opciones de despliegue: llama.cpp (llama-server) version b12611 o posterior; el tag `endpoints_compatible` sugiere compatibilidad con endpoints alojados. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas que permitan una comparativa rigurosa con alternativas. A continuacion se comparan unicamente aspectos estructurales y de despliegue.

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TML-d24-varloop-research (Xylolabs GGUF) | 26,07B (MoE) | Hasta 1M segun hardware | GGUF NVFP4 / NVFP4-Lite | Apache 2.0 | Hugging Face, llama.cpp |
| Modelo base thinkingmachines/TML-d24-varloop-research | 26,07B (MoE) | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Alternativas de ~26B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Requiere llama.cpp b12611 o posterior: versiones anteriores ignoran las escalas NVFP4 por experto y generan salidas incorrectas, lo que constituye un riesgo critico en produccion.
- El drafter MTP del modelo original esta omitido, por lo que se pierde la decodificacion especulativa y el throughput puede ser menor que con el modelo base.
- El proyector de vision es un archivo separado; olvidar `--mmproj` desactiva silenciosamente las capacidades multimodales.
- El contexto maximo depende del hardware: en 24 GB se limita a 32K, muy por debajo del 1M alcanzable en GPUs de datacenter.
- El bucle "inkling" por defecto es 3; modificarlo con `--override-kv` puede alterar calidad y latencia de forma no documentada.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion.
- Licencia Apache 2.0, pero el uso esta sujeto a la Model Acceptable Use Policy de Thinking Machines; es necesario revisar dicha politica antes de un despliegue comercial.
- No hay resultados publicados de benchmarks de tareas, por lo que la calidad real en MMLU, codigo o matematicas no puede verificarse a partir de la informacion disponible.
- El repositorio registra 0 likes y 7970 descargas, lo que sugiere una adopcion aun limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Licencia: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/TML-d24-varloop-research-GGUF/blob/main/BENCHMARKS.md
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Model Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq

# NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-3.140bpw

## Resumen

Qwen4-35B-A3B-NeoQuant-EXL3-3.140bpw es una cuantizacion de 3,140 bits por peso (bpw) en formato EXL3, realizada por NeoAiLabs sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de una variante orientada a la inferencia en memoria reducida: el repositorio ocupa 24,4 GB en disco y, segun la model card, requiere unos 14,2 GiB de VRAM en GPU durante la inferencia de texto, gracias a que la tabla de ngram embeddings se transmite desde disco (`ngram_stream_from_disk=True`) en lugar de cargarse completa en memoria de video.

El modelo base es un MoE multimodal (pipeline image-text-to-text) de la familia Qwen4, con 35B de parametros nominales y 3B activos por token, segun la nomenclatura A3B. La cuantizacion conserva capacidades de vision (vision en 6 bits) y de prediccion multi-token (MTP en 4 bits), y utiliza una cabeza de salida (`lm_head`) tambien en 6 bits. La calibracion se realizo sobre una traza canonica en BF16 de 493.000 tokens generada por el propio modelo base.

La relevancia de esta ficha radica en que permite ejecutar un MoE multimodal de 35B en hardware de gama relativamente contenida (la model card reporta mediciones en una NVIDIA GB10 / DGX Spark), con una penalizacion de calidad medible pero acotada: perplejidad de 1,7815 frente a 1,5385 del BF16 de referencia. Es una opcion practica para despliegues con VRAM limitada que necesiten contexto largo (hasta 128k validado en prefill) y capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (familia Qwen4, tag `qwen4_moe`); detalles finos no disponibles en la informacion proporcionada |
| Parametros totales | 8.163.221.120 (segun safetensors del repo cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 128k validado en prefill; el modelo base declara 1M de contexto (no benchmarkeado en esta cuantizacion) |
| Tipos de cuantizacion | EXL3 a 3,140 bpw lineal, `lm_head` 6 bits, vision 6 bits, MTP 4 bits, politica `-hq` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de tipo multimodal, con 35B de parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un denso equivalente. La cuantizacion EXL3 de NeoAiLabs aplica una politica `-hq` con almacenamiento lineal de 3,140 bpw, manteniendo en mayor precision las partes mas sensibles: cabeza de salida en 6 bits, torre de vision en 6 bits y modulo de prediccion multi-token (MTP) en 4 bits. El proceso de calibracion es autocontenido: se genero una traza canonica en BF16 de 493.000 tokens con el propio modelo base y se uso para ajustar los parametros de cuantizacion.

Una innovacion operativa destacable es la gestion de la tabla `ngram_embedding.safetensors` (8,0-15,7 GB), que ExLlamaV3 transmite desde disco por defecto (`ngram_stream_from_disk=True`). Esto desacopla el tamano del repositorio del consumo de VRAM, permitiendo que un modelo de 24,4 GB en disco se ejecute con unos 14,2 GiB de memoria de video en inferencia de texto. La model card no detalla la composicion del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO; esa informacion debe consultarse en la model card de Qwen/Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision cuantizada a 6 bits.
- Prediccion multi-token (MTP) integrada, cuantizada a 4 bits, que puede acelerar la decodificacion.
- Contexto largo: prefill validado hasta 128k tokens en esta cuantizacion; el modelo base declara hasta 1M.
- Generacion de codigo y matematicas: capacidades propias de la familia Qwen4 (sin benchmarks especificos en la informacion disponible).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible; consultar la model card del modelo base.
- Modo thinking: la model card menciona que las mediciones de velocidad se hicieron con thinking desactivado, lo que implica que el modelo base dispone de modo thinking con etiquetas think.
- Despliegue via ExLlamaV3 v1.7.0 con tokenizer canonico de Qwen4 (`trust_remote_code=True`).

## Casos de uso

- Inferencia multimodal en hardware de gama media: con unos 14,2 GiB de VRAM para texto, el modelo cabe en GPUs de 16-24 GB, lo que permite desplegar un MoE de 35B con vision en estaciones de trabajo o nodos compactos como la GB10.
- Analisis de documentos con imagenes y texto largo: la combinacion de vision y contexto validado de 128k permite procesar informes escaneados, capturas o diagramas junto con su texto asociado en una sola pasada.
- Asistentes conversacionales multi-turno: el contexto largo y la naturaleza MoE (3B activos) permiten mantener historiales extensos con latencia de decodificacion de 63,4 tok/s en C=1 y 207,0 tok/s agregados en C=8 sobre GB10.
- Procesamiento por lotes de alto rendimiento: el throughput agregado de 207 tok/s en concurrencia 8 y el prefill de 3.685 tok/s a 32k lo hacen adecuado para pipelines de resumen, clasificacion o extraccion sobre grandes volumenes de texto.
- Prototipado y evaluacion de modelos Qwen4 en local: al ser una cuantizacion de 24,4 GB con licencia Apache 2.0, sirve para experimentar con las capacidades del modelo base sin infraestructura de datacenter.
- Razonamiento con modo thinking desactivado para tareas de baja latencia: la model card mide rendimiento con thinking off, lo que sugiere un uso practico en aplicaciones interactivas donde se prioriza velocidad sobre profundidad de razonamiento.
- Despliegue en entornos con almacenamiento rapido y VRAM limitada: el streaming de la tabla de ngram embeddings desde disco permite separar el coste de almacenamiento del de memoria de video, util en nodos con NVMe y GPU modesta.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad (perplejidad y KL) y de velocidad medidas por NeoAiLabs sobre una traza canonica en BF16 de 54.089 tokens (referencia BF16: PPL 1,5385; suelo de ruido PPL/KL 1,5411 / 0,0264) y sobre NVIDIA GB10 (DGX Spark) con ExLlamaV3 v1.7.0, temperatura 0, thinking off y sin modelo draft.

| Metrica | 3.140bpw | 4.139bpw | 5.137bpw | 6.136bpw | BF16 referencia |
|---|---:|---:|---:|---:|---:|
| Almacenamiento (bpw) | 3,140 | 4,139 | 5,137 | 6,136 | 16 |
| Tamano en disco | 24,4 GB | 31,2 GB | 37,9 GB | 44,7 GB | no disponible |
| VRAM GPU (texto) | ~14,2 GiB | ~18,1 GiB | ~21,9 GiB | ~25,9 GiB | no disponible |
| Smoke tests | 8/8 | 8/8 | 8/8 | 8/8 | - |
| Perplejidad (PPL) | 1,7815 | 1,6289 | 1,5789 | 1,5568 | 1,5385 |
| KL medio | 0,1653 | 0,0798 | 0,0486 | 0,0344 | 0,0264 (suelo) |
| Decodificacion C=1 | 63,4 tok/s | 58,6 tok/s | 52,6 tok/s | 49,8 tok/s | no disponible |
| Decodificacion C=8 (agregado) | 207,0 tok/s | 195,9 tok/s | 176,9 tok/s | 189,0 tok/s | no disponible |
| Prefill 32k | 3.685 tok/s | 3.518 tok/s | 3.420 tok/s | 3.406 tok/s | no disponible |
| Prefill 128k | 3.666 tok/s | 3.507 tok/s | 3.415 tok/s | 3.418 tok/s | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La validacion es exclusivamente de texto: vision y contexto de 1M no fueron benchmarkeados por separado.

## Requisitos de hardware

- VRAM estimada para inferencia de texto: ~14,2 GiB en esta cuantizacion de 3,140 bpw (pico asignado por PyTorch con `ngram_stream_from_disk=True`). Anadir ~2,5 GB de cache KV para 128k de contexto.
- VRAM para las variantes de mayor precision: ~18,1 GiB (4,139 bpw), ~21,9 GiB (5,137 bpw) y ~25,9 GiB (6,136 bpw).
- GPU recomendadas: NVIDIA GB10 (DGX Spark) es la plataforma medida por el autor. Por VRAM, encajan GPUs consumer de 16-24 GB (por ejemplo, RTX 4090 de 24 GB) para la variante de 3,140 bpw; las variantes de 5-6 bpw requieren 24-32 GB. No hay mediciones publicadas en A100/H100 en la informacion disponible.
- Cabe en GPU consumer: si, la variante de 3,140 bpw con ~14,2 GiB deja margen en tarjetas de 16 GB; las de 4-6 bpw encajan en 24 GB.
- Almacenamiento: el repo ocupa 24,4 GB e incluye la tabla `ngram_embedding.safetensors` (8,0-15,7 GB) que se transmite desde disco; se recomienda NVMe rapido para no penalizar la latencia.
- Opciones de despliegue: ExLlamaV3 v1.7.0 (libreria nativa del formato EXL3). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput medidos (GB10, thinking off, sin draft): 63,4 tok/s en decodificacion C=1, 207,0 tok/s agregados en C=8, prefill de 3.685 tok/s a 32k y 3.666 tok/s a 128k.
- Tokenizer: usar el tokenizer canonico de Qwen4 con `trust_remote_code=True` en lugar de un fallback Jinja generico.

## Comparativa con modelos similares

La comparativa mas directa es con las otras cuantizaciones de la misma familia NeoQuant EXL3 del propio modelo base, ademas de la referencia BF16.

| Modelo | Parametros | Contexto | PPL | VRAM texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B NeoQuant EXL3 3.140bpw (este) | 35B totales / 3B activos | 128k validado (1M declarado en base) | 1,7815 | ~14,2 GiB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B NeoQuant EXL3 4.139bpw | 35B / 3B | idem | 1,6289 | ~18,1 GiB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B NeoQuant EXL3 6.136bpw | 35B / 3B | idem | 1,5568 | ~25,9 GiB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16 base) | 35B / 3B | 1M declarado | 1,5385 | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar ni de comparaciones con modelos de otros autores en la informacion proporcionada, por lo que no es posible establecer una comparativa cruzada con alternativas de otras familias.

## Limitaciones y advertencias

- Perdida de calidad medible: la perplejidad sube de 1,5385 (BF16) a 1,7815 y el KL medio de 0,0264 (suelo de ruido) a 0,1653; es la variante de menor fidelidad de la familia NeoQuant EXL3.
- Validacion solo de texto: vision y contexto de 1M no fueron benchmarkeados por separado; el rendimiento multimodal y en contextos muy largos es incierto.
- Dependencia de disco: la tabla de ngram embeddings se transmite desde disco; un almacenamiento lento degrada la latencia y el throughput.
- Compatibilidad limitada: formato EXL3 especifico de ExLlamaV3 v1.7.0; no se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Tokenizer: usar el canonico de Qwen4 con `trust_remote_code=True`; un fallback Jinja generico puede producir resultados incorrectos.
- Idiomas soportados: no disponible en la informacion proporcionada; verificar en la model card del modelo base.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; aplican los del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Qwen/Qwen4-35B-A3B por si anaden condiciones adicionales.
- Contexto de 128k: requiere ~2,5 GB adicionales de cache KV, lo que puede exceder la VRAM disponible en GPUs de 16 GB.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-3.140bpw
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4.139bpw: https://huggingface.co/NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-4.139bpw
- Variante 5.137bpw: https://huggingface.co/NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-5.137bpw
- Variante 6.136bpw: https://huggingface.co/NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-6.136bpw
- Repositorio de ExLlamaV3: https://github.com/turboderp-org/exllamav3

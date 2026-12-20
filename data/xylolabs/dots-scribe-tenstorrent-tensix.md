# Xylolabs/dots.scribe-Tenstorrent-Tensix

## Resumen

dots.scribe-Tenstorrent-Tensix es una conversion cuantizada del modelo dots.scribe de dots-studio, empaquetada en el formato nativo de tiles Tensix de Tenstorrent. El modelo base es un sistema de reconocimiento automatico del habla (ASR) y diarizacion de hablantes disenado para escenarios de "cocktail party", es decir, conversaciones con multiples hablantes que se solapan. La version que nos ocupa aplica cuantizacion GPTQ con formatos bfp4 y bfp8 para reducir el peso a 19,86 GB, manteniendo los expertos MoE del thinker en bfloat4_b, las proyecciones de atencion en bfloat8_b y el encoder de audio de 32 capas, embeddings, routers, norms y LM head en BF16.

El modelo base esta construido sobre la arquitectura Qwen3-Omni MoE Thinker y se especializa en detectar y transcribir habla solapada en lugar de descartarla, devolviendo quien hablo, cuando y que dijo en un unico objeto JSON valido contra esquema. Segun la model card del modelo base, alcanza un 91,90% de recall de solapamiento sostenido y un 5,43% de DER en el benchmark ciego CHiME-8 NOTSOFAR-1.

Esta variante concreta es relevante porque permite desplegar el modelo sobre hardware Tenstorrent (Tensix) con pesos empaquetados en tiles, algo que no ofrece directamente el checkpoint BF16 original. Su licencia Apache-2.0 y su base sobre transformers la hacen integrable en pipelines existentes, aunque el formato bfp4-packed requiere herramientas especificas para su carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-Omni MoE Thinker (transformer MoE con encoder de audio de 32 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfp4 (expertos MoE, bfloat4_b), bfp8 (proyecciones de atencion, bfloat8_b), BF16 (encoder de audio, embeddings, routers, norms, LM head) |
| Idiomas soportados | no disponible (la evaluacion del modelo base incluye splits bilingues ingles/coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpeta `bfp4-packed/`, 19,86 GB) |

## Arquitectura y entrenamiento

El modelo base dots.scribe se construye sobre la arquitectura Qwen3-Omni MoE Thinker. Segun la model card de esta variante cuantizada, el checkpoint contiene 48 capas de expertos MoE en el thinker, un encoder de audio de 32 capas, embeddings, routers, norms y LM head. La torre de vision no se incluye en este paquete. La cuantizacion aplicada es GPTQ con formatos bfp (block floating point) propios de Tenstorrent: los expertos MoE se almacenan en bfloat4_b y las proyecciones de atencion en bfloat8_b, mientras que el resto de componentes permanecen en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card del modelo base menciona que el sistema esta disenado para deteccion de habla solapada y diarizacion end-to-end sin ventanas deslizantes ni diarizadores externos, lo que sugiere un entrenamiento especifico orientado a escenarios de multiples hablantes. La evaluacion de la cuantizacion se realizo en NVIDIA H200 (PyTorch) comparando contra el checkpoint BF16 del thinker en WikiText-2, chat, texto held-out y splits bilingues ingles/coreano.

## Capacidades

- Reconocimiento automatico del habla (ASR) en escenarios de multiples hablantes.
- Deteccion y transcripcion de habla solapada (overlap speech) con alta recall.
- Diarizacion de hablantes end-to-end, sin necesidad de diarizadores externos.
- Salida estructurada en JSON valido contra esquema, con formato de quien hablo, cuando y que dijo.
- Formatos de salida adicionales: RTTM, SRT y VTT (segun la model card del modelo base).
- Procesamiento de audio con encoder de 32 capas.
- Evaluacion bilingue ingles/coreano en el modelo base.
- Compatibilidad con la libreria transformers y con endpoints compatibles.
- Capacidad de ejecucion en hardware Tenstorrent (Tensix) mediante pesos empaquetados en tiles.

## Casos de uso

- Transcripcion de reuniones multiparticipante: el modelo puede procesar sesiones de reunion donde varios hablantes se solapan, devolviendo transcripcion con etiquetas de hablante y marcas temporales en JSON o SRT. Su capacidad de detectar solapamiento evita perder intervenciones que otros sistemas descartarian.
- Generacion de subtitulos para contenido audiovisual: la salida en SRT y VTT permite integrar el modelo en pipelines de subtitulado automatico, con diarizacion incluida para identificar quien habla en cada fragmento.
- Analisis forense de audio: la combinacion de ASR y diarizacion en una sola pasada facilita la revision de grabaciones con multiples voces, generando un registro estructurado con marcas temporales.
- Sistemas de actas automaticas: el JSON valido contra esquema permite alimentar directamente bases de datos o sistemas de gestion documental con la transcripcion segmentada por hablante y tiempo.
- Despliegue en hardware Tenstorrent: esta variante cuantizada esta pensada para ejecutarse en aceleradores Tensix (Blackhole, Wormhole), lo que permite integrar ASR y diarizacion en entornos edge o servidores con hardware Tenstorrent sin depender de GPUs NVIDIA.
- Evaluacion de calidad de llamadas en centros de contacto: el modelo puede transcribir y separar hablantes en grabaciones de llamadas, facilitando el analisis de conversaciones con solapamiento frecuente.
- Investigacion en procesamiento de habla: el checkpoint cuantizado sirve como base para experimentos de eficiencia en hardware Tenstorrent, con la posibilidad de desempaquetar a BF16 mediante la herramienta tensix-bfp-gptq.

## Benchmarks y rendimiento

La model card de esta variante cuantizada proporciona datos de fidelidad de la cuantizacion frente al checkpoint BF16 del thinker, medidos en NVIDIA H200 (PyTorch):

| Carpeta | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs `bfp4-packed/` | 19,86 GB | 0.017229 | 0.014337 | 0.014874 | 0.015480 | 94,06% |

La model card del modelo base reporta los siguientes resultados en el benchmark ciego CHiME-8 NOTSOFAR-1 (160 sesiones, canal unico):

| Metrica | Valor |
|---|---|
| Recall de solapamiento sostenido (SOR@0.6s) | 91,90% |
| DER@0.25s | 5,43% |
| tcp@5s | 23,25% |

Segun la model card del modelo base, el recall de solapamiento sostenido alcanza un 84,57% de media en 6 splits bilingues de reunion, con una ventaja de +21 a +67 puntos sobre modelos end-to-end competidores. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete `bfp4-packed/` ocupa 19,86 GB en disco. La carga en memoria depende del runtime; el modelo base BF16 requiere bastante mas memoria, pero esta variante esta disenada para ejecutarse en hardware Tenstorrent Tensix.
- GPU recomendadas: la evaluacion de fidelidad se realizo en NVIDIA H200 (PyTorch). Para ejecucion nativa en Tensix se requiere hardware Tenstorrent (Blackhole, Wormhole).
- Cabe en consumer GPU: no disponible. El tamano de 19,86 GB en bfp4-packed sugiere que no cabe en GPUs consumer de 16 GB; en GPUs de 24 GB (RTX 4090) requeriria verificacion adicional no disponible.
- Opciones de despliegue: la model card menciona compatibilidad con transformers y endpoints compatibles. Para el formato bfp4-packed se requiere la herramienta tensix-bfp-gptq (comandos `verify` y `unpack`). La model card del modelo base menciona vLLM v0.32.0 y Python 3.10-3.14. No se confirma soporte de llama.cpp, Ollama o TGI para esta variante.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dots.scribe-Tenstorrent-Tensix | no disponible | no disponible | ASR + diarizacion con solapamiento, cuantizado bfp4/bfp8 para Tensix | Apache-2.0 | Hugging Face (Xylolabs) |
| dots.scribe (BF16) | no disponible | no disponible | ASR + diarizacion con solapamiento, checkpoint completo | Apache-2.0 | Hugging Face (dots-studio) |
| dots.scribe-fp8 | no disponible | no disponible | ASR + diarizacion con solapamiento, cuantizado FP8 | Apache-2.0 | Hugging Face (dots-studio) |

No se dispone de datos suficientes para comparar con modelos de ASR y diarizacion de otros fabricantes (Whisper, PyAnnote, etc.) en terminos de parametros, contexto o rendimiento, ya que la informacion proporcionada no incluye esos datos.

## Limitaciones y advertencias

- La cuantizacion bfp4/bfp8 introduce una perdida de fidelidad respecto al checkpoint BF16: el Mean KL de 0,015480 y el Top-1 de 94,06% indican una degradacion medible, aunque moderada.
- El paquete omite la torre de vision del modelo base, por lo que no soporta tareas de vision.
- El formato bfp4-packed requiere herramientas especificas (tensix-bfp-gptq) para verificar y desempaquetar; no es un formato safetensors estandar cargable directamente por transformers sin conversion.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion en transcripcion, ni limitaciones de contexto o idioma para esta variante.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE para conocer las modificaciones respecto al modelo base.
- La model card indica que es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- No se dispone de datos de latencia, throughput ni requisitos de VRAM verificados para esta variante cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/dots.scribe-Tenstorrent-Tensix
- Modelo base (BF16): https://huggingface.co/dots-studio/dots.scribe
- Modelo base (FP8): https://huggingface.co/dots-studio/dots.scribe-fp8
- Repositorio de la herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio del modelo base: https://github.com/studio-dots-ai/dots.scribe
- Documentacion de uso del modelo base: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Coleccion dots.scribe en Hugging Face: https://huggingface.co/collections/dots-studio/dotsscribe
- Sitio de dots studio: https://studio.dots.ai/

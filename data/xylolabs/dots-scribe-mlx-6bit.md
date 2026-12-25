# Xylolabs/dots.scribe-MLX-6bit

## Resumen

dots.scribe-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo dots.scribe, desarrollado por dots studio y redistribuido por Xylolabs para Apple Silicon. El modelo base es un sistema de reconocimiento automatico del habla (ASR) y diarizacion de hablantes disenado para escenarios de "cocktail party", es decir, reuniones con multiples hablantes que se solapan en el tiempo. Su propuesta diferencial es la deteccion de habla solapada con alta exhaustividad: segun la model card del modelo base, alcanza un 91,9 % de recall sostenido en solapamientos y un 5,4 % de DER (Diarization Error Rate) en el benchmark ciego CHiME-8 NOTSOFAR-1.

La arquitectura subyacente es `qwen3_omni_moe`, un transformer con mezcla de expertos (MoE) que integra un encoder de audio de 32 capas y un encoder de vision, ademas de proyecciones del modelo de lenguaje, expertos MoE, embeddings y `lm_head`. La cuantizacion aplicada por Xylolabs es afin de 6 bits con `group_size=64` sobre esas componentes, manteniendo en BF16 el encoder de audio, el encoder de vision, las normalizaciones y los tensores 1D; las puertas del router quedan en 8 bits. El repositorio ocupa 27,2 GB.

Es relevante ahora porque ofrece una via practica de ejecutar un modelo ASR multimodal de gran tamano en hardware Apple Silicon mediante MLX, con una perdida de fidelidad medida y documentada frente al checkpoint BF16 (KL medio de 0,008701 y 95,75 % de acuerdo top-1). La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`qwen3_omni_moe`), con encoder de audio de 32 capas y encoder de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afin con `group_size=64` (MLX); router gates en 8 bits; encoder de audio, encoder de vision, normas y tensores 1D en BF16 |
| Idiomas soportados | no disponible (la model card del modelo base indica ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base dots.scribe emplea una arquitectura `qwen3_omni_moe`: un transformer con mezcla de expertos que combina un encoder de audio de 32 capas con un encoder de vision y un modelo de lenguaje MoE. La model card del modelo base menciona un mecanismo denominado TM2S ("How TM2S Works"), pero no se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion destacable de esta version concreta es la cuantizacion realizada por Xylolabs: cuantizacion afin de 6 bits con `group_size=64` aplicada a las proyecciones del modelo de lenguaje, los expertos MoE, los embeddings y el `lm_head`, con puertas del router en 8 bits y componentes sensibles (encoders, normas, tensores 1D) preservados en BF16. La model card reporta metricas de fidelidad frente al BF16 medidas en PyTorch sobre NVIDIA H200, con TF32 desactivado y respuestas en BF16 (6 de 7 correctas).

## Capacidades

- Reconocimiento automatico del habla (ASR) con transcripcion de audio.
- Diarizacion de hablantes: identificacion de quien habla en cada segmento.
- Deteccion de habla solapada con alta exhaustividad (recall sostenido del 91,9 % segun el modelo base).
- Procesamiento multimodal: incluye encoder de vision, aunque la model card no detalla las tareas de vision soportadas.
- Formatos de salida estructurados: JSON, RTTM, SRT y VTT.
- Ejecucion en Apple Silicon mediante MLX y la libreria `mlx-vlm`.
- Soporte de prompts en lenguaje natural para transcribir y diarizar audio.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones multiparticipe: el modelo puede transcribir y diarizar sesiones con varios hablantes que se solapan, generando salida RTTM o SRT apta para actas automaticas. Su recall de solapamiento del 91,9 % lo hace adecuado para reuniones reales donde las intervenciones se pisan.
- Generacion de subtitulos para video: la salida en SRT y VTT permite producir subtitulos con identificacion de hablante directamente desde el audio, sin postprocesado de diarizacion.
- Analisis forense o de compliance de grabaciones: la combinacion de transcripcion y diarizacion con salida JSON estructurada facilita indexar conversaciones y atribuir intervenciones a cada participante.
- Asistentes de notas en local para Apple Silicon: al estar cuantizado en MLX, puede ejecutarse en un Mac con chip Apple sin depender de la nube, lo que resulta util para datos sensibles de reuniones internas.
- Investigacion en ASR y diarizacion: sirve como checkpoint de referencia cuantizado para reproducir experimentos sobre CHiME-8 NOTSOFAR-1 y comparar el impacto de la cuantizacion de 6 bits frente a BF16.
- Pipelines de atencion al cliente con grabaciones: permite transcribir llamadas, separar al agente del cliente y exportar el resultado en JSON para su analisis posterior.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente al modelo BF16 (medidas en PyTorch sobre NVIDIA H200), no benchmarks de tarea ASR para esta version cuantizada:

| Build | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 34,815 GB | 0,005419 | 0,003567 | 0,003540 | 0,004175 | 96,95 % | 6/7 |
| Xylolabs MLX 6-bit | 27,185 GB | 0,011045 | 0,007710 | 0,007347 | 0,008701 | 95,75 % | 6/7 |

Para el modelo base dots.scribe, la model card cita un 91,9 % de recall sostenido en solapamientos y un 5,4 % de DER en el benchmark ciego CHiME-8 NOTSOFAR-1 (160 sesiones, canal unico). No se han publicado en la informacion disponible resultados de benchmarks de tarea (WER, MMLU, HumanEval, GSM8K) para esta version cuantizada.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 27,2 GB, por lo que la inferencia requiere al menos ese espacio de pesos en memoria unificada o VRAM, mas el overhead de activaciones y del encoder de audio en BF16.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (la model card esta orientada a MLX y Apple Silicon).
- GPU NVIDIA: no es el objetivo de esta build; las metricas de fidelidad se midieron en H200 en PyTorch, pero la inferencia de esta cuantizacion MLX esta pensada para Apple Silicon.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate`), con soporte de entrada de audio y prompt de transcripcion y diarizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/dots.scribe-MLX-6bit | 27,2 GB (6 bits) | no disponible | Mean KL 0,008701; Top-1 95,75 % frente a BF16 | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/dots.scribe-MLX-8bit | 34,8 GB (8 bits) | no disponible | Mean KL 0,004175; Top-1 96,95 % frente a BF16 | Apache 2.0 | Hugging Face (MLX) |
| dots-studio/dots.scribe (BF16) | no disponible | no disponible | 91,9 % recall de solapamiento; 5,4 % DER en CHiME-8 NOTSOFAR-1 | Apache 2.0 | Hugging Face |
| dots-studio/dots.scribe-fp8 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion: no se reporta informacion especifica; en tareas ASR el riesgo se manifiesta como transcripciones incorrectas en audio ruidoso o con solapamiento extremo.
- La cuantizacion de 6 bits introduce una perdida medible frente a BF16 (Mean KL 0,008701 frente a 0,004175 del 8-bit), por lo que en aplicaciones sensibles conviene validar con datos propios o usar la build de 8 bits.
- Idiomas: la model card del modelo base indica ingles; no hay informacion sobre soporte multilingue en esta ficha.
- La longitud de contexto no esta disponible, lo que limita planificar audios muy largos sin troceado previo.
- Requiere hardware Apple Silicon y la libreria MLX; no es directamente desplegable en GPUs NVIDIA con vLLM en esta build.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y NOTICE; el proyecto es una iniciativa comunitaria independiente y no esta afiliado a Tenstorrent Inc.
- El alcance del recuento de parametros no esta verificado en la metadata de Hugging Face; no debe inferirse el tamano del modelo a partir de ese dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/dots.scribe-MLX-6bit
- Modelo base: https://huggingface.co/dots-studio/dots.scribe
- Revision upstream: https://huggingface.co/dots-studio/dots.scribe/tree/bb1f044bdc562e2738e748abdb571dc9ceb57008
- Checkpoint FP8: https://huggingface.co/dots-studio/dots.scribe-fp8
- Build MLX 8-bit: https://huggingface.co/Xylolabs/dots.scribe-MLX-8bit
- Build Tenstorrent Tensix: https://huggingface.co/Xylolabs/dots.scribe-Tenstorrent-Tensix
- Repositorio GitHub: https://github.com/studio-dots-ai/dots.scribe
- Documentacion de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Demo interactiva: https://studio-dots-ai.github.io/dots.scribe/
- Coleccion en Hugging Face: https://huggingface.co/collections/dots-studio/dotsscribe
- Sitio de dots studio: https://studio.dots.ai/
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

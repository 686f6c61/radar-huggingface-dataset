# Xylolabs/dots.scribe-NVFP4

## Resumen

dots.scribe-NVFP4 es una version cuantizada en NVFP4 (formato FP4 E2M1 de NVIDIA ModelOpt) del modelo dots.scribe de dots-studio, un sistema de reconocimiento automatico del habla (ASR) y diarizacion de hablantes disenado especificamente para escenarios de "cocktail party" con solapamiento de voces. El modelo base emplea la arquitectura Qwen3-Omni MoE Thinker y esta orientado a la deteccion de habla solapada en reuniones multiparticipante, con una tasa de acierto reportada del 91,9 % en recall de solapamiento sostenido y un 5,4 % de DER en el benchmark ciego CHiME-8 NOTSOFAR-1.

La version NVFP4 reduce el peso del checkpoint a 20,471 GB manteniendo el codificador de audio de 32 capas en BF16, y se distribuye bajo licencia Apache 2.0. Es relevante porque permite desplegar un modelo de diarizacion y transcripcion de alta precision en GPUs con menor huella de memoria, aunque el propio autor advierte de que esta build puede perder bastante precision en vLLM debido a escalas guardadas por separado que vLLM fusiona, y recomienda usar el checkpoint original hasta que se publique una version corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-Omni MoE Thinker (transformer MoE multimodal con codificador de audio de 32 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 (ModelOpt), modos W4A16 y W4A4; codificador de audio en BF16 |
| Idiomas soportados | no disponible (la model card del modelo base indica ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 20,5 GB) |

## Arquitectura y entrenamiento

El modelo deriva de dots-studio/dots.scribe (revision `bb1f044bdc`), construido sobre la arquitectura Qwen3-Omni MoE Thinker. Incluye un codificador de audio de 32 capas que en esta build cuantizada permanece en BF16, mientras que el resto de capas se cuantizan a NVFP4 E2M1 mediante ModelOpt. El modelo base esta disenado con un enfoque "overlap-first": detecta y transcribe explicitamente habla solapada sin necesidad de ventanas deslizantes ni diarizadores externos, y produce salidas en JSON, RTTM, SRT y VTT.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona un informe tecnico "coming soon" y describe un mecanismo interno denominado TM2S, pero no detalla su funcionamiento en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (ASR) con transcripcion de audio.
- Diarizacion de hablantes integrada en el propio modelo.
- Deteccion de habla solapada de alta recall (metrica SOR@0.6s reportada en 91,90 %).
- Salida estructurada en multiples formatos: JSON, RTTM, SRT y VTT.
- Procesamiento end-to-end sin diarizadores externos ni ventanas deslizantes.
- Capacidad multimodal de audio (pipeline `automatic-speech-recognition`, arquitectura omni).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones multiparticipante: el modelo gestiona conversaciones con voces solapadas y atribuye cada segmento a un hablante, lo que lo hace adecuado para actas automaticas de reuniones de trabajo donde varias personas hablan a la vez.
- Generacion de subtitulos SRT/VTT: la salida nativa en formato de subtitulos permite integrar el modelo en pipelines de transcripcion de video o podcast sin postprocesado adicional.
- Analisis de llamadas de atencion al cliente: la diarizacion integrada permite separar agente y cliente en grabaciones de call center y exportar el resultado en JSON o RTTM para analitica posterior.
- Sistemas de actas judiciales o sanitarias: la deteccion de solapamiento y la salida RTTM facilitan la trazabilidad por hablante en entornos donde la precision de atribucion es critica.
- Investigacion en diarizacion y ASR: el checkpoint cuantizado sirve como referencia reproducible para comparar el impacto de NVFP4 frente a BF16 en tareas de habla solapada.
- Despliegue en entornos con VRAM limitada: al reducir el peso a 20,471 GB, permite ejecutar el modelo en GPUs donde la version BF16 no cabria, siempre que se acepte la perdida de precision documentada.
- Indexacion y busqueda de archivos de audio: la salida JSON estructurada con marcas de hablante y tiempos facilita la construccion de indices de busqueda sobre grabaciones largas.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con PyTorch sobre los splits WikiText-2 (80x512), chat nativo (39x512) y held-out (40x512):

| Modo | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| W4A16 | 20,471 GB | 0,029343 | 0,023515 | 0,018657 | 0,023838 | 93,33 % | 5/7 |
| W4A4 | 20,471 GB | 0,065516 | 0,048093 | 0,046498 | 0,053369 | 89,83 % | 6/7 |

El modelo base reporta, en el benchmark ciego CHiME-8 NOTSOFAR-1 (160 sesiones), un 91,90 % de recall de habla solapada sostenida (SOR@0.6s), un 5,43 % de DER@0.25s y un 23,25 % de tcp@5s. No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 20,471 GB, por lo que se necesita al menos esa cantidad de memoria mas overhead de activaciones y del codificador de audio en BF16; no se especifica una cifra exacta de VRAM total.
- GPU recomendadas: la medicion de precision se realizo en NVIDIA H200; no se documentan otras GPU recomendadas.
- Compatibilidad con GPU de consumo: no disponible; con 20,471 GB de pesos no cabe en GPUs de consumo habituales (24 GB o menos) sin tecnicas adicionales.
- Opciones de despliegue: transformers (libreria declarada) y vLLM (v0.32.0 segun los badges del modelo base), con la advertencia expresa de que esta build puede perder bastante precision en vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/dots.scribe-NVFP4 | no disponible | no disponible | Mean KL 0,0238 (W4A16) / 0,0534 (W4A4) frente a BF16 | Apache 2.0 | Hugging Face (22 descargas) |
| dots-studio/dots.scribe (BF16) | no disponible | no disponible | 91,9 % SOR@0.6s, 5,43 % DER@0.25s en CHiME-8 NOTSOFAR-1 | Apache 2.0 | Hugging Face |
| dots-studio/dots.scribe-fp8 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Xylolabs/dots.scribe-Tenstorrent-Tensix | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Advertencia explicita del autor: esta build puede perder bastante precision en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona; se recomienda usar el checkpoint original dots-studio/dots.scribe hasta que se publique una version corregida.
- La cuantizacion NVFP4 introduce degradacion medible frente a BF16 (Mean KL de 0,0238 en W4A16 y 0,0534 en W4A4).
- El codificador de audio permanece en BF16, por lo que el ahorro de memoria no es completo.
- Riesgo de alucinacion en transcripciones: no se documentan tasas especificas en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles en esta ficha (la model card del modelo base indica ingles).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del proyecto.
- Proyecto comunitario independiente: no esta afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a dicha empresa.
- El informe tecnico del modelo base estaba marcado como "coming soon" en la informacion disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/dots.scribe-NVFP4
- Modelo base: https://huggingface.co/dots-studio/dots.scribe
- Revision upstream: https://huggingface.co/dots-studio/dots.scribe/tree/bb1f044bdc562e2738e748abdb571dc9ceb57008
- Checkpoint FP8 del modelo base: https://huggingface.co/dots-studio/dots.scribe-fp8
- Coleccion dots.scribe: https://huggingface.co/collections/dots-studio/dotsscribe
- Version Tenstorrent Tensix: https://huggingface.co/Xylolabs/dots.scribe-Tenstorrent-Tensix
- Repositorio GitHub: https://github.com/studio-dots-ai/dots.scribe
- Documentacion de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Demo interactiva: https://studio-dots-ai.github.io/dots.scribe/
- Sitio de dots studio: https://studio.dots.ai/
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq

# zenlm/zen-custom-voice

## Resumen

Zen Custom Voice (repositorio `zenlm/zen-custom-voice`) es un modelo open-weight de sintesis de voz (text-to-speech) con adaptacion zero-shot de voces personalizadas, desarrollado por Zen LM en co-desarrollo entre Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation, una entidad 501(c)(3). Forma parte de la suite de audio de Zen LM junto a Zen TTS 1.7B, Zen TTS 0.6B y Zen Voice Design.

El modelo resuelve el problema de la clonacion de voz sin reentrenamiento: a partir de una referencia de audio corta, permite adaptar el timbre y el estilo de una voz concreta en inferencia zero-shot. Segun los metadatos del Hub, el checkpoint contiene 1.916.676.352 parametros (~1,9 B), se distribuye en formato `safetensors`, ocupa 4,5 GB en el repositorio y se etiqueta con el pipeline `text-to-speech`.

Es relevante ahora porque ofrece una alternativa con licencia Apache-2.0, ejecutable con la libreria `transformers` y con etiquetas de compatibilidad con endpoints, en un momento en el que la mayoria de los modelos de clonacion de voz de calidad publicados usan licencias restrictivas o no comercializables. El soporte de idiomas documentado se limita a ingles (`en`) y chino (`zh`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_tts` (familia Qwen3 TTS; detalles internos no disponibles) |
| Parametros totales | 1.916.676.352 (~1,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (los pesos se publican en safetensors; la cuantizacion GGUF/ONNX no esta documentada) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card etiqueta el modelo con `qwen3_tts`, lo que lo situa en la familia de modelos TTS derivados de la arquitectura Qwen3 TTS. No se publican en la informacion disponible detalles sobre el número de capas, el codec de audio, la tasa de frames ni la composicion exacta del dataset de entrenamiento.

El autor indica que el modelo esta orientado a sintesis de voz con adaptacion zero-shot de voz personalizada. No hay informacion disponible sobre volumen de horas de audio, regimen de entrenamiento (pretraining, fine-tuning, RLHF/DPO) ni innovaciones tecnicas concretas como decodificacion especulativa, attention linear o codecs de baja tasa. La etiqueta `12hz` presente en los metadatos del Hub sugiere un codec de audio a 12 Hz de tasa de frames, pero la model card no desarrolla esa especificacion, por lo que debe tratarse como dato no verificado en la documentacion del autor.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto escrito, con pipeline `text-to-speech`.
- Adaptacion zero-shot de voz personalizada (voice cloning) a partir de audio de referencia, segun la documentacion del autor.
- Soporte de two idiomas documentados: ingles (`en`) y chino (`zh`).
- Compatibilidad con la libreria `transformers` y con endpoints (etiqueta `endpoints_compatible`).
- Integracion en la suite de audio de Zen LM junto a Zen TTS 1.7B, Zen TTS 0.6B y Zen Voice Design.
- Capacidades adicionales (streaming, control de prosodia, SSML, tool calling, agentes, vision, audio de entrada a texto) no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con voz de marca: el modelo permite sintetizar respuestas en ingles y chino con una voz propia de la organizacion mediante adaptacion zero-shot, sin reentrenar pesos para cada cliente.
- Doctaje de audios y locuciones de producto: generacion de narraciones consistentes para videos e interfaces a partir de una referencia de voz del locutor.
- Accesibilidad y lectura en voz alta: conversion de articulos, documentacion y mensajes a audio en aplicaciones educativas o de soporte.
- Generacion de audiolibros y podcasts sinteticos: produccion de contenido largo en `en` y `zh` con voces personalizadas aprobadas por derechos.
- Pruebas de UX y prototipado de interfaces de voz: generacion rapida de clips con diferentes timbres para validar guiones y flujos conversacionales antes de contratar locuciones reales.
- Doblaje y localizacion interna: creacion de pistas de audio en ingles y chino para materiales formativos, con la voz del personal autorizado.
- Simulacion de escenarios en investigacion de ASR: generacion de corpus sinteticos con voces variadas para evaluar sistemas de reconocimiento de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MOS, WER de transcripcion inversa, similitud de hablante (SECS) ni comparativas con otros modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,9 B de parametros en `safetensors` (fp16/bf16), el peso ocupa aproximadamente 3,8-4 GB; con cuantizacion a 8 bits, en torno a 2 GB; con 4 bits, alrededor de 1,1-1,5 GB. La model card no cifra requisitos oficiales.
- GPU recomendadas: tarjetas con 8 GB o mas de VRAM para ejecucion en precision completa o media, como RTX 3070/4060 Ti, RTX 4080, RTX 4090, A10, L4, A100 o H100 segun el volumen de peticiones concurrentes.
- GPUs de consumo: el modelo cabe en GPU de consumo con 6-8 GB si se aplica cuantizacion; la viabilidad exacta no esta documentada por el autor.
- Opciones de despliegue: la libreria indicada es `transformers`, por lo que puede servirse con TGI o con un wrapper Python; no hay soporte documentado de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Comentario |
|---|---|---|---|---|---|---|
| Zen Custom Voice (`zenlm/zen-custom-voice`) | ~1,9 B | no disponible | en, zh | Apache-2.0 | safetensors | Clonacion zero-shot, pipeline text-to-speech |
| Zen TTS 1.7B (`zenlm/zen-tts-1.7b`) | ~1,7 B (segun nombre) | no disponible | no disponible | no disponible | no disponible | Mismo autor; TTS sin clonacion documentada |
| Zen TTS 0.6B (`zenlm/zen-tts-0.6b`) | ~0,6 B (segun nombre) | no disponible | no disponible | no disponible | no disponible | Version reducida del mismo autor |
| Zen Voice Design (`zenlm/zen-voice-design`) | no disponible | no disponible | no disponible | no disponible | no disponible | Mismo autor; diseno de voz en lugar de clonacion |

Los datos de los modelos comparables provienen unicamente de los nombres y enlaces citados en la propia model card; no se dispone de especificaciones detalladas para una comparativa tecnica cuantitativa.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino: no hay soporte documentado de castellano ni de otros idiomas.
- La model card no documenta metricas de calidad ni evaluaciones comparativas, por lo que el rendimiento real en produccion debe validarse de forma independiente.
- La clonacion de voz tiene implicaciones legales y eticas: es responsabilidad del usuario obtener consentimiento del hablante referenciado y cumplir la normativa aplicable de proteccion de datos y de derechos de imagen y voz.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio por si recogen atribuciones adicionales.
- No hay informacion disponible sobre sesgos por hablante, genero, acento o 方言, ni sobre riesgo de alucinacion acustica en textos largos.
- No se documentan requisitos de VRAM, latencia, soporte de cuantizacion ni caudal de peticiones, lo que complica el dimensionamiento previo en produccion.
- El slug del repositorio se conserva por compatibilidad de enlaces y no coincide con el nombre comercial del producto, un detalle a tener en cuenta en automatizaciones que resuelvan modelos por nombre.
- Las etiquetas `text-generation` y `endpoints_compatible` de los metadatos del Hub pueden confundir a herramientas que filtren por tarea; el pipeline real documentado es `text-to-speech`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen-custom-voice
- Zen LM: https://zenlm.io
- Documentacion: https://docs.zenlm.io
- Blog: https://blog.zenlm.io
- Papers: https://papers.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Coleccion Zen TTS: https://huggingface.co/collections/zenlm/zen-3-tts-speech-and-voice-design
- Zen TTS 1.7B: https://huggingface.co/zenlm/zen-tts-1.7b
- Zen TTS 0.6B: https://huggingface.co/zenlm/zen-tts-0.6b
- Zen Voice Design: https://huggingface.co/zenlm/zen-voice-design

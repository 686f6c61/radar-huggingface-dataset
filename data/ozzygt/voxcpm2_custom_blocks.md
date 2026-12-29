# OzzyGT/voxcpm2_custom_blocks

## Resumen

VoxCPM2 en formato Modular Diffusers es una implementación comunitaria de bloques `ModularPipelineBlocks` para el modelo de texto a voz VoxCPM2 de OpenBMB. El repositorio, mantenido por el usuario OzzyGT, no contiene pesos nuevos: expone la arquitectura de VoxCPM2 como bloques componibles de la librería `diffusers` (>=0.41.0) y delega los pesos en el repositorio `OzzyGT/voxcpm2_diffusers`. El modelo base convierte texto en voz en 30 idiomas, con capacidad de clonación de voz a partir de un clip de referencia y de diseño de voz mediante una descripción en lenguaje natural.

La relevancia de esta ficha radica en que permite integrar VoxCPM2 en pipelines de `diffusers` junto con otros modelos generativos, con soporte de streaming por fragmentos, control de pasos de inferencia y parámetros de longitud de habla (`max_patches_per_token`, `max_attempts`). Requiere PyTorch, `transformers>=5.0.0`, `soundfile` y `soxr`, y aproximadamente 5 GiB de VRAM para inferencia en `bfloat16`. La licencia es Apache-2.0, la misma que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo de texto a voz de VoxCPM2; detalles internos no especificados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo usa `torch.bfloat16`) |
| Idiomas soportados | Segun la model card, 30 idiomas (el metadato del repositorio declara `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos alojados en `OzzyGT/voxcpm2_diffusers` (formato concreto no disponible); bloques `ModularPipelineBlocks` cargados con `trust_remote_code=True` |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna de VoxCPM2 en la documentacion proporcionada: no se especifica si se trata de un transformer autorregresivo, un modelo de difusion o un hibrido, ni el numero de parametros. El repositorio `OzzyGT/voxcpm2_custom_blocks` es una capa de integracion que envuelve el modelo base `openbmb/VoxCPM2` en bloques modulares de `diffusers`, de modo que el pipeline se construye con `ModularPipelineBlocks.from_pretrained` e `init_pipeline()`.

Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas del modelo original. Lo que si se describe es el mecanismo de inferencia: generacion por pasos (`num_inference_steps`, 10 por defecto), control de la duracion del habla mediante `max_patches_per_token` (6 por defecto, 3 en el ejemplo) y reintentos automaticos con `max_attempts` (3 por defecto) cuando la locucion resulta demasiado larga. El control de estilo se realiza insertando una descripcion de voz y emocion entre parentesis al inicio del texto, y la clonacion se activa pasando `reference_audio` o, para mayor fidelidad, `prompt_audio` junto con `prompt_text`.

## Capacidades

- Generacion de texto a voz con control de estilo mediante descripciones en parentesis (edad, timbre, emocion, volumen).
- Diseno de voz sin referencia: sin descripcion se obtiene una voz aleatoria; con descripcion se dirige el timbre y la emocion.
- Clonacion de voz a partir de un clip de referencia (`reference_audio`) o continuacion de un clip con transcripcion exacta (`prompt_audio` + `prompt_text`).
- Streaming de audio mediante callback (`audio_chunk_callback`), que entrega fragmentos a medida que se generan.
- Soporte multilingue declarado de 30 idiomas en el modelo base.
- Control fino de la duracion del habla con `max_patches_per_token` y reintentos con `max_attempts`.
- Reproducibilidad mediante semillas (`torch.Generator`), con variacion de interpretacion entre semillas.
- Integracion con el ecosistema `diffusers` como bloques modulares componibles.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada distinto de la referencia de voz.

## Casos de uso

- Audiolibros y narracion multilingue: el modelo permite generar locuciones en 30 idiomas y dirigir la interpretacion con descripciones de voz y emocion, lo que facilita mantener un estilo narrativo consistente por capitulo mediante semillas fijas.
- Doblaje y localizacion de contenido: combinando `reference_audio` con el texto traducido se puede aproximar la voz de un hablante original en otro idioma, siempre con permiso del titular de la voz.
- Asistentes de voz con streaming: el callback `audio_chunk_callback` entrega audio mientras se genera, adecuado para respuestas habladas de baja latencia en interfaces conversacionales.
- Prototipado de personajes para videojuegos y animacion: las descripciones en parentesis permiten generar voces diferenciadas (capitan anciano, nino, anciana) sin necesidad de grabaciones, usando distintas semillas para variar la interpretacion.
- Accesibilidad y lectura de contenido: conversion de articulos, documentacion o avisos a audio para usuarios con discapacidad visual, con control de velocidad mediante indicaciones como "(slightly faster, cheerful tone)".
- Generacion de material educativo y podcast: produccion de locuciones para cursos o boletines con multiples voces y emociones a partir de texto, integrable en pipelines de `diffusers`.
- Pruebas de integracion en pipelines generativos: al ser bloques `ModularPipelineBlocks`, se puede encadenar la salida de audio con otros modelos del ecosistema `diffusers` (por ejemplo, postprocesado o mejora de audio).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5 GiB para inferencia en `bfloat16`, segun la model card.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con al menos 5 GiB de VRAM disponible en `bfloat16` deberia ser suficiente.
- GPU de consumo: cabe en tarjetas de gama media y alta con 8 GiB o mas (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores); no se confirma soporte en GPUs con menos de 5 GiB.
- Despliegue: el ejemplo usa PyTorch con `diffusers>=0.41.0` y `transformers>=5.0.0`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Streaming: la model card advierte de que el modelo debe permanecer completo en GPU para transmitir; el offloading lo ralentiza mucho.
- Latencia y throughput: no disponibles. El numero de pasos por defecto es 10 y puede aumentarse a costa de velocidad.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de modelos comparables (parametros, contexto, rendimiento ni licencia de alternativas).

## Limitaciones y advertencias

- La carga requiere `trust_remote_code=True`, lo que ejecuta codigo Python descargado del Hub; solo debe usarse con repositorios de confianza y revisando el codigo.
- Los pesos no estan en este repositorio, sino en `OzzyGT/voxcpm2_diffusers`; hay que cargar ambos.
- La clonacion de voz solo debe realizarse con permiso del propietario de la voz; es una advertencia explicita de la model card.
- Con `reference_audio`, las emociones resultan mas suaves que sin clip de referencia; para mayor fidelidad hay que aportar tambien `prompt_audio` y `prompt_text` con la transcripcion exacta.
- Sin descripcion de voz al inicio del texto, la voz generada es aleatoria, lo que dificulta la reproducibilidad si no se fija semilla.
- Cada semilla produce una interpretacion distinta; conviene probar varias.
- En modo streaming, `max_attempts` se fuerza a 1 y el audio demasiado largo se corta en lugar de regenerarse.
- El metadato del repositorio declara solo `en` como idioma, aunque la model card menciona 30 idiomas en el modelo base; conviene verificar el soporte real por idioma.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de calidad del habla.
- Licencia Apache-2.0: permite uso comercial, pero se deben respetar las condiciones de la licencia y el archivo NOTICE del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OzzyGT/voxcpm2_custom_blocks
- Pesos: https://huggingface.co/OzzyGT/voxcpm2_diffusers
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Codigo del modelo original: https://github.com/OpenBMB/VoxCPM
- Licencia: https://huggingface.co/OzzyGT/voxcpm2_custom_blocks/blob/main/LICENSE
- NOTICE: https://huggingface.co/OzzyGT/voxcpm2_custom_blocks/blob/main/NOTICE
- Audio de ejemplo: https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/voxcpm2/lighthouse_scene.wav

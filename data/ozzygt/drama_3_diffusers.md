# OzzyGT/drama_3_diffusers

## Resumen

Drama 3 Diffusers es una conversión al ecosistema Diffusers del modelo de síntesis de voz fishaudio/drama-3, publicada por el usuario OzzyGT. Se trata de un modelo de text-to-speech con capacidad de clonación de voz y de generación de diálogos con múltiples hablantes, distribuido en formato safetensors y empaquetado como pipeline modular de Diffusers. Su relevancia radica en que permite ejecutar un modelo TTS de última generación dentro de las herramientas estándar de Hugging Face Diffusers, con soporte para etiquetas de estilo (emociones, pausas, susurros) y referencias de audio para clonación.

El repositorio ocupa 41,2 GB y requiere versiones recientes de las librerías: Diffusers 0.41.0 o superior, Transformers 5.3.0 o superior y soundfile. La model card indica que la inferencia necesita aproximadamente 29 GiB de VRAM y 33 GiB de RAM de sistema, aunque con la caché MoE configurada a 64 slots el consumo baja a unos 21 GiB de VRAM. Está pensado para generar audio de diálogo con varios hablantes en una sola pasada, lo que lo diferencia de los TTS convencionales de un solo turno.

La licencia es la Fish Audio Community License, que restringe la clonación de voces de personas reales sin consentimiento y prohíbe ofrecer la generación de voz como servicio alojado, además de limitar el uso comercial a licenciatarios con ingresos anuales inferiores a 500.000 USD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para TTS con backbone MoE, segun la referencia a cache MoE en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16 para el backbone y float32 para decoder y codec) |
| Idiomas soportados | 82 idiomas, entre ellos zh, en, ja, ko, es, pt, ar, ru, fr, de, sv, it, tr, no, nl, cy, eu, ca, da, gl, ta, hu, fi, pl, et, hi, la, ur, th, vi, jw, bn, yo, sl, cs, sw, nn, he, ms, uk, id, kk, bg, lv, my, tl, sk, ne, fa, af, el, bo, hr, ro, sn, mi, yi, am, be, km, is, az, sd, br, sq, ps, mn, ht, ml, sr, sa, te, ka, bs, pa, lt, kn, si, hy, mr, as, gu, fo |
| Licencia | Fish Audio Community License (other) |
| Formato de pesos | safetensors (pipeline modular de Diffusers) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la informacion proporcionada. La model card menciona un "backbone" sobre el que se aplica una cache MoE (mixture of experts), lo que sugiere una arquitectura con capas de mezcla de expertos y un decodificador de audio separado (audio_decoder) y un codec, ambos cargados en float32 mientras el backbone usa bfloat16. El pipeline se organiza como ModularPipelineBlocks, un formato de Diffusers que permite componer bloques de inferencia de forma modular.

Tampoco se detallan los datos de entrenamiento: numero de tokens, composicion del dataset, ni si hubo etapas de RLHF o DPO. La model card unicamente indica que el modelo es una conversion del original fishaudio/drama-3 construida con Fish Audio, y que la unica modificacion respecto al original es el empaquetado para Diffusers. La innovacion tecnica destacable es el soporte de etiquetas de estilo en el prompt (emociones como [excited], [skeptical], [laughing], [whisper], [sighs], pausas con [pause]) y la posibilidad de definir multiples hablantes con <|speaker:N|>, ademas de la clonacion de voz mediante reference_audio y reference_text.

## Capacidades

- Generacion de voz a partir de texto (text-to-speech) en 82 idiomas.
- Clonacion de voz zero-shot: se pasa un clip como reference_audio y su transcripcion como reference_text.
- Generacion de dialogos con multiples hablantes en una sola pasada mediante etiquetas <|speaker:N|>.
- Control de estilo y prosodia mediante etiquetas entre corchetes: emociones, susurros, risas, suspiros y pausas.
- Soporte de etiquetas think si la model card las menciona (no aparecen en la informacion proporcionada).
- No se documenta soporte de tool calling, function calling, agentes ni vision o audio de entrada mas alla de la referencia de audio para clonacion.

## Casos de uso

- Doblaje y localizacion de contenido: el modelo puede generar voces en cualquiera de los 82 idiomas soportados y clonar una voz de referencia, lo que permite doblar un video manteniendo la identidad vocal del actor original, siempre que se cuente con su consentimiento segun la licencia.
- Produccion de audiolibros y podcasts: la generacion de dialogos multi-hablante con etiquetas de emocion y pausas permite crear escenas conversacionales completas en una sola inferencia, reduciendo el trabajo de postproduccion.
- Prototipado de asistentes de voz: los desarrolladores pueden integrar el pipeline modular de Diffusers en sus aplicaciones para generar respuestas habladas con control de estilo, usando la cache MoE para reducir el consumo de VRAM.
- Accesibilidad: conversion de texto a voz con voces personalizadas para lectores de pantalla o sistemas de asistencia, aprovechando la clonacion de voz para preservar la identidad del usuario.
- Generacion de contenido para videojuegos: NPCs con voces distintas y expresiones emocionales controladas por etiquetas, generadas en tiempo de desarrollo o pre-generadas por lotes.
- Investigacion en sintesis de voz: el formato Diffusers y la posibilidad de cargar bloques personalizados permiten experimentar con el modelo, modificar la cache MoE o sustituir componentes del pipeline para estudiar el comportamiento del TTS en distintos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 29 GiB de VRAM en configuracion por defecto y unos 21 GiB con la cache MoE configurada a 64 slots (segun la model card).
- RAM de sistema: aproximadamente 33 GiB.
- GPU recomendadas: no se especifican modelos concretos, pero por el consumo de VRAM se requiere una GPU profesional (A100 40/80 GB, H100) o una consumer de gama alta con 24 GB solo si se usa la cache MoE reducida; con 21 GiB de VRAM una RTX 4090 de 24 GB podria ser suficiente en el mejor de los casos, aunque no esta confirmado en la informacion disponible.
- Cabe en GPU consumer: posiblemente en RTX 4090 con la configuracion de cache MoE reducida, no confirmado.
- Opciones de despliegue: Diffusers (>=0.41.0) con ModularPipelineBlocks y bloques personalizados de OzzyGT/drama_3_custom_blocks; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos TTS, por lo que no es posible establecer una comparativa rigurosa.

## Limitaciones y advertencias

- La licencia Fish Audio Community License no permite clonar la voz de una persona real sin su consentimiento.
- No se permite ofrecer la generacion de voz a terceros como servicio alojado.
- El uso comercial esta limitado a licenciatarios con ingresos anuales inferiores a 500.000 USD.
- El modelo requiere versiones muy recientes de Diffusers y Transformers, lo que puede complicar la integracion en entornos con dependencias fijas.
- El consumo de VRAM es elevado (hasta 29 GiB), lo que excluye la mayoria de GPUs de consumo sin configuracion reducida.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o calidad por idioma; se recomienda validar el audio generado en produccion.
- La model card no documenta limites de longitud de texto de entrada ni de duracion de audio generado.
- Al ser una conversion no oficial del modelo original, puede haber diferencias de comportamiento respecto a fishaudio/drama-3.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OzzyGT/drama_3_diffusers
- Modelo base original: https://huggingface.co/fishaudio/drama-3
- Bloques personalizados: https://huggingface.co/OzzyGT/drama_3_custom_blocks
- Ejemplos de audio: https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/drama_3/dialogue.wav
- Licencia: LICENSE (en el repositorio)
- Aviso legal: NOTICE (en el repositorio)

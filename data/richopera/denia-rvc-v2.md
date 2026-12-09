# Richopera/Denia-rvc-v2

## Resumen

Denia-rvc-v2 es un modelo de conversión de voz (voice conversion, no text-to-speech) entrenado con la arquitectura RVC v2 sobre los pesos preentrenados oficiales, utilizando el software Applio de IAHispano como marco de entrenamiento. Convierte una grabación vocal existente (canto o habla) al timbre de Denia (达妮娅), personaje de *Wuthering Waves* doblado al chino por 戈昕宇. El modelo opera a 40 kHz con vocoder HiFi-GAN, extracción de tono mediante RMVPE y representaciones de contenido ContentVec.

El repositorio contiene 20 checkpoints (uno cada 10 épocas, de 10e a 200e, ~55 MB cada uno) y un índice de recuperación de características de 487 MB con 154.306 frames, reutilizable con cualquier checkpoint. El entrenamiento se realizó sobre 548 archivos fuente (59,1 minutos, 1.675 segmentos tras segmentación automática) durante 200 épocas y 42.200 pasos con batch size 8, en una RTX 4090 durante aproximadamente 3 horas y 11 minutos, con un `loss_gen` final de 33,584.

Es relevante para quienes trabajan en doblaje, producción musical y pipelines de audio-to-audio con modelos pequeños y desplegables en hardware de consumo. No es un modelo de lenguaje ni un TTS: no acepta texto como entrada. La licencia es personalizada (Richopera Voice Model License v2.0) y restringe el uso comercial y la redistribución de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (retrieval-based voice conversion) con vocoder HiFi-GAN a 40 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (audio-to-audio; segmentacion manual de audio larga) |
| Tipos de cuantizacion | no disponible (checkpoints `.pth` en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | zh (chino); el timbre es de doblaje chino |
| Licencia | richopera-voice-model-license-v2.0 (uso personal no comercial; redistribucion de pesos con permiso escrito) |
| Formato de pesos | `.pth` (checkpoints) + `.index` (indice de recuperacion de caracteristicas) |

## Arquitectura y entrenamiento

RVC v2 es una arquitectura de conversion de voz basada en recuperacion: extrae caracteristicas de contenido con ContentVec, estima el tono con RMVPE y genera el audio objetivo con un decoder y vocoder HiFi-GAN a 40 kHz. El indice `Denia.index` almacena 154.306 frames de caracteristicas del conjunto de entrenamiento y se consulta en inferencia para mejorar la similitud timbrica; es compatible con los 20 checkpoints, por lo que no es necesario cambiarlo al alternar entre ellos.

El dataset se compilo a partir de dialogos de historia, lineas de combate y perfiles de personaje del juego, excluyendo clips con reverberacion excesiva. Consta de 548 archivos fuente y 59,1 minutos que, tras segmentacion automatica, dieron 1.675 segmentos. El entrenamiento se ejecuto con Applio durante 200 epocas y 42.200 pasos (batch size 8) en una RTX 4090 de 24 GB, con un tiempo total de 3 h 11 min y `loss_gen` final de 33,584. El tono mediano del audio de entrenamiento es de 252 Hz (percentiles 10 y 90: 197 Hz y 365 Hz), medido frame a frame con RMVPE. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Conversion de timbre audio-a-audio: transforma una pista vocal existente al timbre de Denia, preservando prosodia y contenido linguistico.
- Conversion de canto: funciona sobre voces cantadas, con ajuste manual de tono en semitonos.
- Conversion de habla: admite entrada hablada, aunque el dataset de entrenamiento es solo de habla y el rendimiento en notas sostenidas depende del modelo base RVC v2.
- Extraccion de tono robusta mediante RMVPE, con guia de desplazamiento en semitonos documentada.
- Control de similitud mediante Search Feature Ratio (0,50–0,75) y del indice de recuperacion.
- Procesamiento de audio largo mediante la opcion Split Audio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo de lenguaje.
- No soporta vision ni audio de entrada/salida mas alla de la conversion de voz.

## Casos de uso

- Doblaje de contenido de fans: conversion de una grabacion de voz propia al timbre de Denia para videos de YouTube o TikTok, usando pistas vocales aisladas y secas separadas previamente con UVR o MSST.
- Produccion de covers musicales: aplicar el modelo a una pista vocal separada de una cancion, ajustando el tono en semitonos (por ejemplo, −2 para voces femeninas agudas, +7 para voces masculinas graves) y mezclando despues con la instrumental.
- Prototipado de personajes en videojuegos: generacion rapida de muestras de voz para un personaje en fase de preproduccion, sin necesidad de contratar locucion, siempre que el uso sea no comercial.
- Investigacion en conversion de voz: banco de pruebas reproducible con 20 checkpoints para estudiar el efecto de las epocas en la calidad timbrica y la inteligibilidad.
- Educacion y demos de RVC: ejemplo completo de pipeline Applio (ContentVec + RMVPE + HiFi-GAN) con dataset e indices publicados, util para ensenar el flujo de entrenamiento.
- Localizacion de contenido: adaptacion de canciones o dialogos en chino a un timbre concreto para pruebas de doblaje antes de la produccion final.
- Creacion de audiolibros o podcasts de fans: conversion de narraciones habladas a un timbre consistente, con la precaucion de que el humming y las notas muy agudas se degradan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento (`loss_gen` final de 33,584), el tamano del dataset (59,1 minutos, 1.675 segmentos) y estadisticas de tono (mediana 252 Hz; p10 197 Hz; p90 365 Hz). No hay comparaciones numericas con otros modelos de conversion de voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los checkpoints (~55 MB) y el indice (487 MB), el modelo es ligero y cabe holgadamente en GPUs de consumo.
- GPU de entrenamiento documentada: RTX 4090 (24 GB) en instancia UCloud con AMD EPYC de 16 vCPU y 62 GB de RAM; el entrenamiento completo tardo ~3 h 11 min.
- GPU recomendadas para inferencia: cualquier GPU con al menos 4–6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradas. Tambien puede ejecutarse en CPU, con mayor latencia.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas modernas.
- Opciones de despliegue: Applio (flujo documentado), y por compatibilidad de formato RVC v2, herramientas del ecosistema RVC que acepten checkpoints `.pth` e indices `.index`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Richopera/Denia-rvc-v2 | Conversion de voz RVC v2, 40 kHz | no disponible | no aplica | Richopera Voice Model License v2.0 (no comercial) | Hugging Face, 49 descargas |
| Richopera/Denia-gpt-sovits-v2proplus | TTS (texto a voz) | no disponible | no aplica | no disponible en la informacion | Hugging Face |
| IAHispano/Applio (base) | Framework/marco RVC | no disponible | no aplica | no disponible en la informacion | Hugging Face / GitHub |

La comparacion principal es con el modelo GPT-SoVITS del mismo autor: aquel genera voz a partir de texto y maneja mejor el humming y el habla sostenida, mientras que Denia-rvc-v2 requiere una grabacion vocal de entrada y esta especializado en conversion de timbre. No se dispone de datos de benchmarks para comparar calidad objetiva entre ambos.

## Limitaciones y advertencias

- Requiere pistas vocales secas y aisladas; la musica de fondo o la reverberacion introducen ruido y distorsionan el timbre objetivo.
- Las notas muy agudas pueden sonar tensas o con zumbido, y parte del timbre de la cantante original puede filtrarse.
- Las vocalizaciones densas y el vibrato reducen la inteligibilidad; las baladas lentas funcionan mejor.
- El humming a boca cerrada suena apagado; el autor recomienda usar su modelo GPT-SoVITS para ese caso.
- Al bajar el tono, las respiraciones se vuelven mas prominentes; puede ser necesario reducirlas antes de la conversion.
- El dataset de entrenamiento es solo de habla, por lo que el rendimiento en canto depende del modelo base RVC v2.
- La licencia permite uso personal no comercial y publicacion no comercial con atribucion; la redistribucion de pesos originales o derivados requiere permiso escrito previo.
- El modelo no esta afiliado a los desarrolladores del juego, a la actriz de voz ni a otros titulares de derechos; la licencia no concede derechos sobre las grabaciones originales, la imagen del personaje ni la interpretacion vocal.
- Riesgo de uso indebido: la conversion de voz sin consentimiento puede vulnerar derechos de imagen y de la voz; verificar la titularidad del audio de entrada y de la pista instrumental.
- No se documentan sesgos especificos mas alla de la dependencia del timbre y del idioma chino del material de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Richopera/Denia-rvc-v2
- Dataset de voz: https://huggingface.co/datasets/Richopera/Denia-voice
- Modelo GPT-SoVITS del mismo autor: https://huggingface.co/Richopera/Denia-gpt-sovits-v2proplus
- Modelo base Applio: https://huggingface.co/IAHispano/Applio
- Repositorio Applio: https://github.com/IAHispano/Applio
- Licencia (ingles): https://huggingface.co/Richopera/Denia-rvc-v2/blob/main/LICENSE_en.md
- Licencia (chino): https://huggingface.co/Richopera/Denia-rvc-v2/blob/main/LICENSE.md
- README en chino: https://huggingface.co/Richopera/Denia-rvc-v2/blob/main/README_zh.md
- Web oficial de Wuthering Waves: https://wutheringwaves.kurogames.com/en/main/
- Ejemplo de audio con acompanamiento (world.execute(me);, −1): https://img.imgbed.dev/file/1795201632051_world_execute_me_denia_minus1_mix.m4a
- Ejemplo de audio con acompanamiento (小小, −1): https://img.imgbed.dev/file/1795201624013_xiao_xiao_denia_minus1_mix.m4a
- Ejemplo de vocal aislada (Strangers, −2): https://img.imgbed.dev/file/1795201622841_jia_yi_bing_ding_denia_minus2_vocals.m4a
- Ejemplo de vocal aislada (她的梦, 0): https://img.imgbed.dev/file/1795201623405_ta_de_meng_denia_0_vocals.m4a
- Ejemplo de vocal aislada (梦想天空, +2): https://img.imgbed.dev/file/1795201620265_meng_xiang_tian_kong_denia_plus2_vocals.m4a
- DOI: https://doi.org/10.57967/hf/11756

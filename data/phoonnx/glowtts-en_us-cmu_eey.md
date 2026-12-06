# Phoonnx/glowtts-en_us-cmu_eey

## Resumen

Glow-TTS en_us-cmu_eey es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS desarrollada originalmente por Rhasspy dentro del proyecto Larynx. El modelo ha sido empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx, una biblioteca de TTS en Python pensada para entornos OVOS (Open Voice OS). Convierte fonemas gruut en IPA a un espectrograma mel, que posteriormente es transformado en audio por el vocoder hifigan-multi-vctk-small.

Se trata de un modelo ligero (el repositorio ocupa aproximadamente 0,1 GB) especializado exclusivamente en ingles estadounidense (en-US). No es un modelo de lenguaje generativo ni un sistema TTS de extremo a extremo basado en transformers de gran escala, sino un modelo acustico de sintesis por flujo normalizador (normalizing flow) combinado con un vocoder neuronal externo. Su relevancia radica en su caracter compacto y su integracion con el ecosistema de asistentes de voz open source, no en capacidades de razonamiento o generacion de texto.

La informacion disponible sobre el modelo es limitada: se trata de un artefacto empaquetado a partir de una publicacion upstream de Rhasspy (Larynx v1.0), sin model card detallada sobre datos de entrenamiento, numero de parametros o resultados de evaluacion. La licencia no esta registrada en el repositorio de Hugging Face, lo que constituye una advertencia importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico con flujo normalizador) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo acustico de sintesis de voz que emplea un flujo normalizador (normalizing flow) para modelar la distribucion de espectrogramas mel condicionada a la secuencia de fonemas de entrada. A diferencia de los sistemas TTS autorregresivos, Glow-TTS realiza la alineacion entre texto y audio de forma monotona mediante un mecanismo de busqueda (monotonic alignment search), lo que permite una sintesis rapida y paralela. El modelo genera un espectrograma mel que despues es convertido a forma de onda por el vocoder HiFi-GAN (en este caso, la variante hifigan-multi-vctk-small).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino. El modelo procede de la publicacion upstream de Rhasspy Larynx v1.0, un proyecto orientado a sintesis de voz de codigo abierto para asistentes. El empaquetado realizado por Phoonnx se limita a exportar el modelo a ONNX y a integrarlo con la libreria scriptconv para la normalizacion de texto y la fonemizacion mediante gruut.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles estadounidense.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generacion de espectrogramas mel que se transforman en audio mediante el vocoder HiFi-GAN.
- Integracion con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Uso programatico en Python a traves de TTSModelManager y el metodo synthesize_wav.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada exclusivamente al ingles estadounidense.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra como plugin TTS nativo (ovos-tts-plugin-phoonnx) y permite dotar de voz a asistentes domoticos open source en ingles, con una huella de almacenamiento minima (~0,1 GB).
- Lectura de notificaciones y alertas: sintesis de frases cortas para sistemas de aviso en tiempo real, aprovechando la generacion paralela de Glow-TTS que evita la latencia de los modelos autorregresivos.
- Accesibilidad para personas con discapacidad visual: conversion de texto a voz en aplicaciones de escritorio o moviles en ingles, con un modelo ligero que puede ejecutarse en CPU.
- Prototipado rapido de interfaces de voz: desarrolladores que necesitan un TTS funcional en ingles sin depender de servicios en la nube, usando la API de phoonnx en Python.
- Generacion de audio para contenido educativo o narracion automatizada en ingles: sintesis de parrafos completos frase a frase con un vocoder HiFi-GAN de calidad aceptable.
- Integracion en pipelines de CI/CD para pruebas de audio: generacion reproducible de archivos WAV de referencia en tests automatizados de sistemas de voz.
- Sistemas embebidos y dispositivos de bajo consumo: al ser un modelo ONNX compacto, puede desplegarse en entornos con recursos limitados donde otros TTS de mayor tamano no cabrian.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (~0,1 GB) el modelo es muy ligero y probablemente funciona en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente. Una RTX 4090 o A100 estarian sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: ONNX Runtime a traves de la libreria phoonnx; integracion con OVOS mediante ovos-tts-plugin-phoonnx.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Contexto / entrada |
|---|---|---|---|---|---|
| Glow-TTS en_us-cmu_eey (este) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Fonemas IPA por frase |
| Otros modelos Glow-TTS de la coleccion Phoonnx | Glow-TTS + HiFi-GAN | segun variante | ONNX | other | Fonemas IPA por frase |
| Piper (Rhasspy) | VITS / otros | multilingue | ONNX | MIT (segun variante) | Texto/fonemas |
| Coqui TTS (XTTS) | Transformer autoregresivo | multilingue | varios | segun modelo | Texto |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La licencia no esta registrada en el repositorio ("other"); es imprescindible consultar la publicacion upstream de Rhasspy Larynx antes de cualquier uso comercial.
- El modelo solo soporta ingles estadounidense (en-US); no es multilingue.
- Requiere entrada en fonemas gruut (IPA), no texto libre directo; la normalizacion y fonemizacion dependen de scriptconv y del extra scriptconv[gruut].
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Riesgo de alucinacion en el sentido de pronunciacion incorrecta o prosodia deficiente en palabras fuera del vocabulario o nombres propios, aunque no se dispone de evaluacion cuantitativa.
- No hay informacion publicada sobre sesgos, datos de entrenamiento ni evaluacion de calidad (MOS).
- La dependencia del vocoder hifigan-multi-vctk-small implica que la calidad final del audio depende de ese componente adicional.
- El repositorio tiene muy pocas descargas (85) y cero likes, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-cmu_eey
- Upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_eey-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder hifigan-multi-vctk-small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small

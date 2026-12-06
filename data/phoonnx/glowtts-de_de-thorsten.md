# Phoonnx/glowtts-de_de-thorsten

## Resumen

Glow-TTS de_de-thorsten es un modelo de sintesis de voz (text-to-speech) en aleman, empaquetado en formato ONNX por Phoonnx a partir del modelo original publicado por Rhasspy dentro del proyecto Larynx v1.0. El modelo genera espectrogramas mel a partir de fonemas IPA del aleman (variedad de-DE) mediante la arquitectura Glow-TTS, y la forma de onda final la produce un vocoder HiFi-GAN separado (hifigan-multi-vctk-small). La voz concreta corresponde a "thorsten", un hablante masculino aleman ampliamente utilizado en corpus TTS de codigo abierto.

El modelo no es un LLM ni un modelo generativo de proposito general: es un sistema acustico especializado de TTS, orientado a sintesis de voz de un solo hablante y un solo idioma. Su relevancia practica reside en que se distribuye como artefacto ONNX ligero (0,1 GB de repositorio) listo para inferencia en CPU, integrable en asistentes de voz como OVOS/Mycroft mediante el plugin ovos-tts-plugin-phoonnx, sin necesidad de GPU ni de frameworks de deep learning pesados.

El modelo tiene un uso limitado y muy especifico: sintesis de voz offline en aleman para asistentes, domotica y aplicaciones embebidas. No dispone de datos publicados de rendimiento, no declara licencia concreta y su model card remite a la release upstream de Larynx para cualquier verificacion legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN (hifigan-multi-vctk-small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; la entrada es una frase en fonemas) |
| Tipos de cuantizacion | no disponible (el artefacto distribuido es ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | other (sin licencia registrada; se indica consultar la release upstream) |
| Formato de pesos | ONNX (repositorio de 0,1 GB) |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo acustico basado en normalizing flows que modela la distribucion condicional de espectrogramas mel dado un texto en fonemas. A diferencia de los modelos autorregresivos tipo Tacotron, Glow-TTS realiza una alineacion monotona mediante un mecanismo de busqueda (monotonic alignment search) durante el entrenamiento, lo que permite generar espectrogramas completos en paralelo y con latencia baja. La salida del modelo acustico es un espectrograma mel que posteriormente se convierte en audio mediante el vocoder HiFi-GAN, un generador convolucional que sintetiza forma de onda a partir del mel.

El modelo original fue entrenado por Rhasspy como parte de Larynx v1.0, un proyecto de TTS local para asistentes de voz. No se dispone en la informacion proporcionada de datos sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste fino o alineacion adicional. La innovacion tecnica relevante en este empaquetado es la conversion a ONNX y la integracion con el front-end de texto de phoonnx/scriptconv, que normaliza el texto y lo convierte a fonemas gruut antes de la inferencia.

## Capacidades

- Sintesis de voz en aleman (de-DE) de un unico hablante (voz "thorsten").
- Generacion de audio a partir de texto plano en aleman, con normalizacion y fonemizacion previa mediante gruut.
- Salida en fichero WAV mediante la API `synthesize_wav` de phoonnx.
- Inferencia en CPU gracias al formato ONNX y al tamano reducido del modelo.
- Integracion como plugin de TTS en OVOS/Mycroft (`ovos-tts-plugin-phoonnx`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni vision.
- No soporta otros idiomas distintos del aleman.
- No dispone de modo thinking ni de capacidades multimodales.

## Casos de uso

- Asistentes de voz locales en aleman: el modelo se integra en OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx` y permite que un asistente domestico responda en aleman sin enviar texto a servicios en la nube, lo que es adecuado por privacidad y por funcionamiento offline.
- Domotica y dispositivos embebidos: al ejecutarse en CPU con un artefacto ONNX de 0,1 GB, puede desplegarse en Raspberry Pi o mini-PC para anuncios de voz en aleman (avisos de sensores, estados de dispositivos) sin GPU.
- Lectura de textos y accesibilidad: conversion de articulos, notificaciones o contenido web en aleman a audio para personas con discapacidad visual, usando la API `synthesize_wav` para generar ficheros WAV por lotes.
- Generacion de audiolibros o podcasts de bajo coste: sintesis por lotes de parrafos en aleman con una voz consistente, adecuada para contenido informativo donde no se requiere expresividad emocional.
- Pruebas y prototipado de pipelines TTS: al ser un modelo pequeno y con una API Python sencilla, sirve para validar front-ends de fonemizacion (gruut) y cadenas texto-a-voz antes de migrar a modelos mayores.
- Sistemas de anuncios publicos o kioscos: sintesis de mensajes cortos en aleman en entornos con recursos limitados, donde la latencia de un modelo Glow-TTS en CPU es suficiente para frases de una o dos lineas.
- Investigacion en TTS: referencia reproducible para comparar arquitecturas de flujo normalizador y vocoders HiFi-GAN en aleman dentro de experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al ser un modelo ONNX de 0,1 GB, la huella de memoria es del orden de cientos de MB y cabe holgadamente en CPU.
- GPU recomendadas: no se requieren; el modelo esta pensado para inferencia en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero no aporta ventaja documentada.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo, aunque el caso de uso natural es CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Vocoder | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| glowtts-de_de-thorsten (este modelo) | Glow-TTS | de-DE | hifigan-multi-vctk-small | ONNX | other (sin registrar) | Hugging Face (Phoonnx) |
| Piper (rhasspy/piper-voices) | VITS | multiidioma (incluye de-DE) | integrado en VITS | ONNX | MIT en la mayoria de voces | Hugging Face y GitHub |
| Larynx v1.0 original (Rhasspy) | Glow-TTS | multiidioma (incluye de-DE) | HiFi-GAN | tarball de release | segun release upstream | GitHub releases |
| Coqui TTS (modelos de-DE) | Tacotron2 / VITS / otros | de-DE | segun modelo | checkpoint PyTorch | MPL 2.0 en el toolkit | GitHub y Hugging Face |

La comparativa se limita a modelos de TTS local de tamano pequeno y un solo hablante; no se dispone de datos de rendimiento (MOS, latencia) para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Modelo de un solo hablante y un solo idioma: no sintetiza otras voces ni otros idiomas distintos del aleman de-DE.
- No se han publicado metricas de calidad (MOS) ni evaluaciones objetivas; la calidad real de la sintesis no esta documentada en la informacion disponible.
- Licencia sin registrar: la model card indica explicitamente que no hay licencia registrada y remite a la release upstream de Larynx. Antes de un uso comercial es imprescindible verificar los terminos del proyecto Larynx original.
- Riesgo de errores de pronunciacion en palabras fuera de vocabulario, nombres propios, siglas o numeros, dependiendo de la cobertura del fonemizador gruut.
- Dependencia de un front-end externo (scriptconv con extra `scriptconv[gruut]`) y de un vocoder descargado por separado; un fallo en cualquiera de las dos piezas impide la sintesis.
- El modelo genera espectrogramas; la calidad final depende del vocoder HiFi-GAN asociado, no solo del modelo acustico.
- No es un modelo de lenguaje: no razona, no responde preguntas ni mantiene conversaciones; solo convierte texto en audio.
- Sin soporte documentado de cuantizacion adicional ni de aceleracion por GPU especifica; el rendimiento en produccion a gran escala no esta caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-de_de-thorsten
- Release upstream de Larynx v1.0 (modelo original): https://github.com/rhasspy/larynx/releases/download/v1.0/de-de_thorsten-glow_tts.tar.gz
- Vocoder HiFi-GAN empaquetado: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv

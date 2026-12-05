# Phoonnx/vits-eu_es-antton-ahotts

## Resumen

vits-eu_es-antton-ahotts es un modelo de sintesis de voz (text-to-speech) en euskera (eu-ES) basado en la arquitectura VITS, desarrollado originalmente por el HiTZ Center (Universidad del Pais Vasco) como HiTZ/TTS-eu_antton y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. Resuelve la conversion de texto a audio en euskera con una voz concreta (Antton), partiendo de una representacion fonemica en alfabeto IPA generada por el fonemizador AhoTTS.

El modelo se distribuye como un artefacto ONNX ligero (0,1 GB de repositorio) pensado para inferencia local y despliegue en asistentes de voz, especialmente dentro del ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx. Su relevancia radica en cubrir una lengua de bajos recursos como el euskera con un modelo de codigo abierto bajo licencia Apache 2.0 y con un pipeline de normalizacion de texto ya integrado.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los datos exactos de entrenamiento en la documentacion proporcionada; la model card se limita a describir la arquitectura VITS, el idioma y el front-end fonemico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la entrada es una frase en eu-ES) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | euskera (eu-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas AhoTTS en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |
| Autor upstream | HiTZ Center (HiTZ/TTS-eu_antton) |
| Empaquetado | Phoonnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder generativo y un discriminador adversarial entrenado con aprendizaje adversario, lo que permite generar formas de onda directamente a partir de la secuencia de entrada sin necesidad de un vocoder externo separado. La model card no detalla el numero de parametros ni la configuracion exacta de las capas.

En cuanto al entrenamiento, la informacion disponible no incluye el volumen de datos, la composicion del corpus ni si se aplicaron tecnicas de RLHF o ajuste fino. Lo que si se documenta es el front-end: el texto se normaliza y convierte a fonemas mediante scriptconv, en concreto el fonemizador AhoTTSPhonemizer del modulo scriptconv_copyleft.phonemizers.eu, instalado con el extra scriptconv[eu]. La salida del modelo es audio WAV sintetizado a partir de esos fonemas IPA.

## Capacidades

- Sintesis de voz (text-to-speech) en euskera (eu-ES) a partir de texto plano.
- Conversion de texto a fonemas IPA mediante el fonemizador AhoTTS integrado en scriptconv.
- Generacion de audio en formato WAV mediante la API synthesize_wav de phoonnx.
- Integracion como plugin de TTS en asistentes de voz OVOS (ovos-tts-plugin-phoonnx).
- Uso local en Python a traves de TTSModelManager y la voz hitz/eu_antton-vits.
- No se documentan capacidades de clonacion de voz, control de emocion, multilinguismo ni tool calling; es un modelo exclusivamente TTS y monoidioma.

## Casos de uso

- Asistentes de voz en euskera: integrado en OVOS mediante mycroft.conf, el modelo permite dotar a un asistente domestico de respuestas habladas en eu-ES con la voz Antton, sin depender de servicios en la nube.
- Lectura de contenido en euskera: conversion de articulos, noticias o documentacion a audio para consumo en movilidad o accesibilidad, usando la API synthesize_wav sobre frases normalizadas por scriptconv.
- Accesibilidad para personas con discapacidad visual: sintesis de texto de interfaces o documentos en euskera, aprovechando que el modelo es ligero (0,1 GB) y puede ejecutarse en local.
- Prototipado de aplicaciones de voz: al ser un artefacto ONNX pequeno, sirve para validar pipelines TTS en euskera en entornos de desarrollo sin infraestructura GPU dedicada.
- Sistemas de anuncios o avisos automatizados: generacion de locuciones en euskera para transporte publico, comercios o servicios municipales, donde se requiere una voz consistente y reproducible.
- Investigacion en TTS para lenguas de bajos recursos: el modelo sirve como linea base reproducible (VITS + AhoTTS) para experimentos de sintesis en euskera y comparaciones con otros sistemas.
- Educacion y aprendizaje de euskera: generacion de audio de pronunciacion a partir de texto para materiales didacticos, apoyandose en la representacion fonemica IPA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la arquitectura VITS, la inferencia es viable en CPU.
- GPU recomendadas: no se especifican; para uso en produccion con muchas peticiones concurrentes se puede emplear cualquier GPU moderna con ONNX Runtime, aunque no hay datos oficiales.
- GPU de consumo: previsiblemente cabe en cualquier GPU de consumo e incluso en CPU, dado el reducido tamano del modelo, aunque no se documenta oficialmente.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS y ejecucion ONNX mediante ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Parametros |
|---|---|---|---|---|---|
| vits-eu_es-antton-ahotts (este) | VITS | eu-ES | Apache 2.0 | ONNX | no disponible |
| HiTZ/TTS-eu_antton (upstream) | VITS | eu-ES | Apache 2.0 | no disponible | no disponible |
| Otros modelos VITS empaquetados por Phoonnx | VITS | varios | Apache 2.0 (segun cada modelo) | ONNX | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo monoidioma: solo soporta euskera (eu-ES); el texto en otras lenguas producira una sintesis incorrecta o ininteligible.
- Dependencia del front-end: requiere el fonemizador AhoTTS (scriptconv[eu]) para generar la entrada IPA; un texto mal normalizado degrada la calidad del audio.
- Voz unica: solo se ofrece la voz Antton; no hay variantes de hablante ni control de prosodia o emocion documentados.
- Riesgo de artefactos y alucinacion acustica: como todo modelo TTS generativo, puede producir pronunciaciones erroneas en palabras fuera del dominio de entrenamiento o nombres propios.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse con un corpus limitado puede presentar una prosodia poco diversa.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo upstream HiTZ/TTS-eu_antton y de las dependencias (scriptconv, phoonnx).
- Despliegue: la libreria phoonnx se instala con la etiqueta --pre, lo que indica que puede tratarse de una version preliminar con posibles cambios de API.
- No se documentan requisitos de hardware ni latencias, por lo que la planificacion de produccion debe hacerse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-eu_es-antton-ahotts
- Modelo upstream: https://huggingface.co/HiTZ/TTS-eu_antton
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65

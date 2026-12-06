# Phoonnx/vits-hf_community_anzorq_kbd-vits-tts-male

## Resumen

Este repositorio contiene un modelo de sintesis de voz (text-to-speech) de tipo VITS para el idioma kabardiano (codigo ISO 639-3 `kbd`), con voz masculina. El modelo original fue entrenado por el usuario `anzorq` y aqui aparece reempaquetado por Phoonnx en formato ONNX para su uso con la libreria de inferencia `phoonnx`, una herramienta de TTS en Python orientada a entornos OVOS (Open Voice OS). No se trata, por tanto, de un modelo de lenguaje generativo sino de un sistema acustico-neural completo de sintesis de voz.

La relevancia de esta ficha es acotada: se trata de un modelo de nicho, con solo 93 descargas y sin likes, orientado a una lengua minoritaria del Caucaso con escasisima representacion en el ecosistema de TTS. Su interes tecnico reside en el empaquetado ONNX y en la integracion con el pipeline de normalizacion textual de `scriptconv`, que convierte grafemas directamente en entrada del modelo sin fonemizacion intermedia.

No se dispone de informacion sobre el tamano de parametros, el numero de horas de audio de entrenamiento ni el contexto linguistico del corpus. La model card es minima y se limita a describir el uso mediante la libreria `phoonnx` y la procedencia del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS, variacional con normalizing flows y discriminador adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | kabardiano (`kbd`) |
| Licencia | MIT |
| Formato de pesos | ONNX (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en normalizing flows y un discriminador adversarial multi-periodo, entrenada con perdida adversarial y de reconstruccion espectral. El modelo original de `anzorq` se distribuye aqui en formato ONNX para inferencia sin dependencia de PyTorch en produccion.

No se dispone de informacion sobre el corpus de entrenamiento (horas de audio, numero de hablantes, composicion del dataset), ni sobre si se aplicaron tecnicas de aumentacion o fine-tuning. La model card solo indica que la entrada de texto son "caracteres del texto" procesados mediante `GraphemePhonemizer` de `scriptconv`, es decir, un front-end basado en grafemas sin conversion fonetica explicita, lo cual es habitual en lenguas con ortografia relativamente transparente o con recursos foneticos limitados.

## Capacidades

- Sintesis de voz a partir de texto en kabardiano (`kbd`), con voz masculina.
- Generacion de audio en formato WAV mediante la API `voice.synthesize_wav(text, wav_file)` de `phoonnx`.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`), configurable via `mycroft.conf`.
- Front-end de texto basado en grafemas (`GraphemePhonemizer`), sin fonemizacion dependiente de diccionario.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- No se documentan capacidades multilingues mas alla del kabardiano.

## Casos de uso

- Asistentes de voz para hablantes de kabardiano: el modelo puede integrarse en OVOS como modulo TTS para responder en la lengua del usuario, cubriendo un hueco practicamente inexistente en el ecosistema de asistentes open source.
- Lectura de contenido en kabardiano: conversion de articulos, noticias o documentacion a audio para accesibilidad o consumo pasivo, usando la API `synthesize_wav` directamente en Python.
- Preservacion linguistica: generacion de material audio para aprendizaje o documentacion de una lengua minoritaria del Caucaso noroccidental, con licencia MIT que permite redistribucion.
- Sistemas de anuncios o avisos automatizados en kabardiano: integracion en pipelines de mensajeria de voz para transporte, administracion publica o servicios locales.
- Prototipado de interfaces de voz en investigacion sobre lenguas de bajos recursos: al ser ONNX y ligero (0,1 GB), permite experimentar con front-ends alternativos o comparar con otros TTS para `kbd`.
- Aplicaciones offline en dispositivos embebidos: el formato ONNX y el tamano reducido del repositorio facilitan el despliegue en Raspberry Pi u otros equipos sin GPU, dentro del stack `phoonnx`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se dispone de metricas MOS, MCD, WER ni comparaciones objetivas con otros sistemas TTS para kabardiano.

## Requisitos de hardware

- VRAM estimada: no disponible. Por el tamano del repositorio (0,1 GB) se infiere un modelo pequeno, probablemente ejecutable en CPU sin problemas, pero no hay confirmacion oficial.
- GPU recomendadas: no disponible. Un modelo VITS de este tamano suele funcionar en CPU; no se documenta requisito de GPU.
- Cabe en GPU consumer: muy probablemente si, dado el tamano de pesos; sin datos oficiales.
- Opciones de despliegue: `phoonnx` (Python) y plugin `ovos-tts-plugin-phoonnx` para OVOS. Al estar en ONNX, podria ejecutarse con ONNX Runtime, aunque no se documenta oficialmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la informacion proporcionada otros modelos TTS para kabardiano con los que comparar parametros, contexto o rendimiento. Como referencia de categoria, VITS es la misma familia arquitectonica que otros sistemas TTS end-to-end open source (por ejemplo, los empaquetados en la coleccion VITS de Phoonnx), pero no se dispone de datos comparativos para este idioma concreto.

## Limitaciones y advertencias

- Modelo de nicho con muy poca validacion externa: 93 descargas y 0 likes en el momento de la consulta, sin benchmarks publicos.
- Ausencia total de informacion sobre el corpus de entrenamiento: se desconoce la calidad, diversidad y cobertura del audio, lo que impide estimar sesgos de hablante, prosodia o cobertura lexica.
- Front-end basado en grafemas: puede producir pronunciaciones incorrectas en palabras con ortografia no transparente o prestamos, al no usar fonemizacion basada en diccionario.
- Idioma unico (`kbd`): no es utilizable para otras lenguas sin reentrenamiento.
- Riesgo de alucinacion acustica: como todo TTS, puede generar artefactos, ruido o prosodia incorrecta en entradas fuera de dominio, aunque no se documenta su magnitud.
- Licencia MIT: permite uso comercial y modificacion, pero el autor del empaquetado no ofrece garantias sobre el modelo upstream; conviene verificar la procedencia de los datos de entrenamiento originales.
- Dependencia de la libreria `phoonnx` en version pre-release (`pip install --pre phoonnx`), lo que implica posible inestabilidad de API.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_anzorq_kbd-vits-tts-male
- Modelo upstream: https://huggingface.co/anzorq/kbd-vits-tts-male
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65

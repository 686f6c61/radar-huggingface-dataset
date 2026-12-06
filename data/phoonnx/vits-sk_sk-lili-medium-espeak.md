# Phoonnx/vits-sk_sk-lili-medium-espeak

## Resumen

vits-sk_sk-lili-medium-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX homonima. El modelo original procede de Rhasspy, concretamente de la voz `sk_SK/lili/medium` del repositorio `rhasspy/piper-voices`, y ha sido reempaquetado para ejecutarse con la libreria phoonnx en Python y en el ecosistema OVOS. Su funcion es convertir texto en eslovaco (sk-SK) en audio inteligible, tomando como entrada fonemas espeak en alfabeto IPA.

El modelo es de proposito especifico: no es un modelo de lenguaje general, sino un sintetizador neuronal de voz de tamano medio. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace muy ligero y apto para despliegue en entornos con recursos limitados, incluidos dispositivos de borde. Su relevancia actual es limitada pero practica: cubre la sintesis de voz en eslovaco dentro de un ecosistema de asistentes de voz open source, y sirve como referencia de empaquetado ONNX de voces Piper.

Es importante senalar que este repositorio ha sido reemplazado por una version posterior, `Phoonnx/vits-sk_sk-lili-medium-espeak-v2`, en la que el autor original reentreno la voz sobre los modelos base de Piper 1.5. Por tanto, se trata de una ficha de un artefacto historico o de compatibilidad, no de la version recomendada para nuevos despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (sintesis de voz neuronal extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | eslovaco (sk-SK) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de sintesis de voz neuronal extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial en entrenamiento. VITS genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado en inferencia, lo que simplifica el despliegue. La entrada de texto se procesa mediante fonemizacion con espeak-ng (fonemas en alfabeto IPA), y la libreria phoonnx se encarga de la normalizacion y conversion mediante su componente scriptconv.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste por preferencias, ya que se trata de un modelo TTS y no de un modelo de lenguaje. La model card indica que la voz original fue entrenada por Rhasspy y posteriormente reentrenada sobre los modelos base de Piper 1.5 en la version v2; esta ficha corresponde a la version anterior, no reentrenada. No se documentan innovaciones tecnicas adicionales mas alla del propio esquema VITS y del empaquetado ONNX para phoonnx.

## Capacidades

- Sintesis de voz a partir de texto en eslovaco (sk-SK), con salida en formato WAV.
- Entrada basada en fonemas espeak en alfabeto IPA, con normalizacion de texto previa mediante scriptconv.
- Ejecucion en Python a traves de phoonnx (`TTSModelManager`) y en el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js, con entrada espeak o unicode.
- No incluye generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidad multilingue limitada exclusivamente al eslovaco.
- No dispone de modo de razonamiento (thinking mode), vision ni audio de entrada.

## Casos de uso

- Asistentes de voz en eslovaco: integracion en OVOS como motor TTS mediante el plugin `ovos-tts-plugin-phoonnx`, configurando la voz `piper/sk_SK-lili-medium` en `mycroft.conf` para respuestas habladas del asistente.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en eslovaco en sistemas de monitorizacion o domotica, aprovechando el bajo peso del modelo (0,1 GB) para ejecucion local.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en aplicaciones de escritorio o web en eslovaco, con despliegue en el navegador mediante phoonnx.js.
- Prototipado de interfaces conversacionales: generacion rapida de audio de prueba en eslovaco durante el desarrollo de chatbots o IVR, sin depender de servicios en la nube.
- Sistemas embebidos y de borde: despliegue en dispositivos con recursos limitados gracias al formato ONNX y al reducido tamano del repositorio.
- Generacion de contenido audio para pruebas automatizadas: sintesis de frases de referencia en eslovaco en pipelines de evaluacion de calidad de voz o de reconocimiento automatico del habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB, por lo que el modelo cabe holgadamente en memoria de cualquier GPU consumer.
- GPU recomendadas: no se especifican; al ser un modelo TTS ligero en ONNX, puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js en navegador. Requiere espeak-ng instalado o el extra `phoonnx[espeak]` (espyak).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-sk_sk-lili-medium-espeak (este) | VITS | sk-SK | MIT | ONNX | Version reemplazada por v2 |
| Phoonnx/vits-sk_sk-lili-medium-espeak-v2 | VITS | sk-SK | MIT | ONNX | Reentrenada sobre Piper 1.5; reemplaza a este modelo |
| rhasspy/piper-voices sk_SK/lili/medium | VITS | sk-SK | MIT | Piper/ONNX | Fuente original upstream |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo reemplazado: la model card indica explicitamente que la version v2 sustituye a este repositorio; no se recomienda para nuevos despliegues.
- Dependencia de espeak-ng: la fonemizacion requiere espeak-ng; el uso de espyak puede producir errores de pronunciacion en algunas palabras, segun advierte el autor.
- Cobertura linguistica unica: solo eslovaco (sk-SK); no soporta otros idiomas.
- Ambito limitado a TTS: no realiza comprension, razonamiento ni generacion de texto; no debe evaluarse como modelo de lenguaje.
- Sesgos: no se documentan sesgos especificos, pero al ser una voz sintetica unica puede no representar la diversidad de acentos o registros del eslovaco.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la sintesis puede producir pronunciaciones incorrectas ante texto no normalizado o fonemas mal convertidos.
- Licencia MIT: permite uso comercial, si bien conviene verificar la licencia declarada upstream en rhasspy/piper-voices.
- Sin datos de rendimiento: no hay benchmarks publicados que permitan evaluar la calidad objetiva de la sintesis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-sk_sk-lili-medium-espeak
- Version sucesora: https://huggingface.co/Phoonnx/vits-sk_sk-lili-medium-espeak-v2
- Upstream (Piper voices): https://huggingface.co/rhasspy/piper-voices/tree/main/sk/sk_SK/lili/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65

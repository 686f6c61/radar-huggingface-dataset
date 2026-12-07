# Phoonnx/vits-en_us-m_ailabs-low-gruut

## Resumen

vits-en_us-m_ailabs-low-gruut es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su conjunto de voces Mimic 3 y reempaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en ingles estadounidense a audio, tomando como entrada fonemas gruut en alfabeto IPA en lugar de texto plano, lo que requiere un front-end de fonemizacion previo.

Se trata de un modelo de voz concreto (una voz masculina, identificada como "m-ailabs_low" en el catalogo de Mimic 3), no de un modelo de lenguaje de gran escala. Su relevancia actual reside en que permite sintesis de voz local, ligera y sin dependencias de servicios en la nube, integrable en asistentes de voz open source como OVOS/Mycroft mediante el plugin ovos-tts-plugin-phoonnx.

El repositorio ocupa aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos TTS ligeros aptos para ejecucion en CPU. La informacion disponible no detalla el numero de parametros ni la longitud de contexto, ya que en TTS estos conceptos no aplican del mismo modo que en modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema end-to-end de sintesis de voz que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado conjuntamente. VITS permite generar audio de forma directa desde fonemas sin necesidad de un vocoder separado, lo que simplifica el despliegue y reduce la latencia.

Los datos de entrenamiento no se detallan en la informacion proporcionada. El modelo procede del catalogo mimic3-voices de Mycroft AI, donde la voz "m-ailabs_low" corresponde a una voz masculina de baja calidad (low), presumiblemente entrenada con el corpus M-AILABS. No se especifica el numero de horas de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino posteriores. El empaquetado en ONNX lo realiza Phoonnx para su ejecucion con la libreria del mismo nombre.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, previa conversion a fonemas gruut (IPA).
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con el ecosistema OVOS/Mycroft a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion local sin dependencia de servicios en la nube.
- Voz unica masculina de baja calidad (low), orientada a entornos con recursos limitados.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS/Mycroft como motor TTS para leer respuestas del asistente en ingles, funcionando en CPU y sin conexion a internet.
- Lectura de notificaciones y alertas: en sistemas embebidos o domoticos, el modelo puede sintetizar mensajes cortos en ingles con bajo consumo de recursos gracias a su tamano de 0,1 GB.
- Accesibilidad: conversion de texto a voz para aplicaciones de lectura de pantalla en ingles estadounidense, donde la latencia baja y la ejecucion local son prioritarias.
- Pruebas y desarrollo de pipelines TTS: sirve como voz de referencia para validar integraciones con phoonnx y scriptconv antes de desplegar voces de mayor calidad.
- Generacion de audio para prototipos: en entornos de investigacion, permite generar muestras de voz rapidamente sin depender de APIs externas.
- Sistemas de respuesta por voz en kioscos o dispositivos: al ser un modelo ligero, puede desplegarse en hardware modesto para anuncios hablados en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que funcione en CPU sin GPU dedicada.
- GPU recomendadas: no disponible; no se requiere GPU para un modelo de este tamano.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft; requiere `scriptconv[gruut]` para la fonemizacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamano |
|---|---|---|---|---|---|
| vits-en_us-m_ailabs-low-gruut | VITS | en-US | CC-BY-SA-4.0 | ONNX | 0,1 GB |
| Otras voces Mimic 3 (mimic3-voices) | VITS | varios | CC-BY-SA-4.0 (segun upstream) | ONNX | variable |
| Modelos VITS de la coleccion Phoonnx | VITS | varios | variable | ONNX | variable |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo unicamente en ingles estadounidense; no soporta otros idiomas.
- Requiere un front-end de fonemizacion gruut; no acepta texto plano directamente sin scriptconv.
- Voz de baja calidad (low); la naturalidad y prosodia seran inferiores a voces de mayor calidad.
- Riesgo de errores de pronunciacion en palabras fuera del dominio de entrenamiento o en siglas y numeros mal normalizados.
- Licencia CC-BY-SA-4.0: permite uso comercial pero obliga a atribucion y a compartir obras derivadas bajo la misma licencia; revisar implicaciones antes de uso en produccion.
- No se han publicado datos de sesgos, cobertura del dataset ni evaluaciones de calidad subjetiva (MOS).
- Al ser un modelo TTS, no aplican capacidades de razonamiento, codigo o tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-m_ailabs-low-gruut
- Upstream (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/en_US/m-ailabs_low
- phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65

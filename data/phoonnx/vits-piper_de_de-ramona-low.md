# Phoonnx/vits-piper_de_DE-ramona-low

## Resumen

`Phoonnx/vits-piper_de_DE-ramona-low` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, originalmente entrenado por Rhasspy dentro del proyecto Piper y reempaquetado por Phoonnx en formato ONNX para su uso con la libreria `phoonnx`. El modelo corresponde a la voz alemana `de_DE/ramona` en su variante `low`, es decir, la configuracion de menor coste computacional y menor calidad relativa dentro de la gama de voces Piper para aleman.

El modelo resuelve el problema de la sintesis de voz local y ligera: convierte texto en aleman en audio sin necesidad de GPU ni de servicios en la nube, con un tamano de repositorio de aproximadamente 0,1 GB. Es relevante para aplicaciones de asistente por voz, sistemas embebidos y entornos OVOS/Mycroft, donde el coste por inferencia y el consumo de recursos son criticos. La entrada no es texto plano directo, sino fonemas generados con espeak-ng en alfabeto IPA, lo que exige un front-end fonemizador antes de la sintesis.

La licencia es MIT, lo que facilita su integracion en productos comerciales. El modelo esta pensado para el idioma aleman de Alemania (`de-DE`) y se distribuye como pesos ONNX dentro del ecosistema Phoonnx, con integracion directa en Python y en el plugin `ovos-tts-plugin-phoonnx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech, extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; variante `low` de Piper) |
| Idiomas soportados | aleman (`de-DE`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz extremo a extremo que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial en entrenamiento. El modelo genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado en inferencia. La variante `low` de Piper reduce el tamano y el coste computacional en comparacion con las variantes `medium` y `high`, a cambio de una calidad de audio inferior.

El modelo original fue entrenado por Rhasspy como parte del proyecto Piper sobre el dataset de voces `piper-voices`. No se dispone en la informacion proporcionada del numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning especifico. La innovacion practica de este reempaquetado es la conversion a ONNX y la integracion con el front-end `scriptconv`, que normaliza el texto y lo convierte a fonemas espeak-ng antes de la sintesis.

## Capacidades

- Sintesis de voz en aleman (`de-DE`) a partir de texto normalizado y fonemizado.
- Generacion de audio en formato WAV mediante `voice.synthesize_wav`.
- Integracion con espeak-ng como fonemizador (obligatorio para una pronunciacion correcta).
- Soporte del plugin `ovos-tts-plugin-phoonnx` para asistentes OVOS/Mycroft.
- Ejecucion en CPU sin GPU dedicada, gracias al formato ONNX y a la variante `low`.
- Uso en navegador mediante `phoonnx.js` (voces VITS con entrada espeak o unicode).
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Asistente por voz local en OVOS/Mycroft: el modelo se selecciona como voz `piper/de_DE-ramona-low` en `mycroft.conf` y sintetiza las respuestas del asistente en aleman sin conexion a internet, con un coste de recursos muy bajo.
- Sintesis en dispositivos embebidos y Raspberry Pi: al ser una variante `low` en ONNX y ocupar ~0,1 GB, puede ejecutarse en CPU en hardware de gama baja para lectura de notificaciones o avisos.
- Lectura de textos y accesibilidad: conversion de articulos o mensajes a audio en aleman para personas con discapacidad visual, integrado en pipelines de Python mediante `phoonnx`.
- Generacion de avisos y locuciones en aplicaciones de automatizacion del hogar: frases cortas de estado (temperatura, alarmas, recordatorios) sintetizadas en tiempo real en un servidor domestico.
- Prototipado rapido de interfaces de voz: al instalarse con `pip install --pre phoonnx` y cargarse desde el gestor de modelos, permite validar una experiencia de voz en aleman en pocas lineas de codigo.
- Generacion de audio en el navegador con `phoonnx.js`: demos y aplicaciones web que necesitan TTS en aleman sin backend, usando la entrada espeak o unicode.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecucion en CPU.
- GPU recomendadas: no necesarias; opcionalmente cualquier GPU compatible con ONNX Runtime.
- Cabe en GPU consumer: si, aunque no es necesario; el modelo es de tamano reducido (~0,1 GB).
- Opciones de despliegue: `phoonnx` (Python), `ovos-tts-plugin-phoonnx` (OVOS/Mycroft), `phoonnx.js` (navegador).
- Dependencia externa: espeak-ng instalado en el sistema (`apt install espeak-ng`) o el extra `phoonnx[espeak]` con el port espyak.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| `Phoonnx/vits-piper_de_DE-ramona-low` | VITS (variante low) | de-DE | ~0,1 GB | MIT | ONNX |
| Otras voces Piper `de_DE` (p. ej. variantes medium/high) | VITS | de-DE | mayor que low | MIT (upstream) | ONNX |
| Modelos TTS neuronales de mayor tamano (p. ej. basados en difusion o autoregresivos) | variable | multilingue | varios GB | variable | safetensors/ONNX |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para cuantificar diferencias de calidad o latencia frente a alternativas.

## Limitaciones y advertencias

- Solo soporta aleman (`de-DE`); no es multilingue.
- La calidad de audio es la de la variante `low`, inferior a las variantes `medium` y `high` de Piper.
- Requiere fonemizacion previa con espeak-ng; sin el, o usando espyak, algunas palabras pueden pronunciarse incorrectamente.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluaciones de calidad en la informacion disponible.
- Es un modelo TTS: no genera texto, no razona y no soporta tool calling ni agentes.
- La licencia MIT del upstream permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento originales de Piper.
- El modelo esta reempaquetado por un tercero (Phoonnx); la responsabilidad del mantenimiento recae en ese repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-piper_de_DE-ramona-low
- Upstream Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/de/de_DE/ramona/low
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo

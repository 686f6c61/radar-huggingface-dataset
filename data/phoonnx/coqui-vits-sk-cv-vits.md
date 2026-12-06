# Phoonnx/coqui-vits-sk-cv-vits

## Resumen

Phoonnx/coqui-vits-sk-cv-vits es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en eslovaco (sk-SK) en audio inteligible, empleando una entrada basada en caracteres (graphemes) en lugar de fonemas, lo que simplifica el front-end de texto.

La relevancia de este modelo radica en su caracter practico: es un empaquetado listo para produccion de un modelo VITS preentrenado, distribuido bajo licencia BSD-3-Clause, lo que permite uso comercial sin restricciones adicionales. Con un tamano de repositorio de 0,1 GB, esta disenado para despliegues ligeros, incluidos entornos embebidos y asistentes de voz como OVOS.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica en TTS) ni los detalles del dataset de entrenamiento mas alla de que proviene de Common Voice en eslovaco. El modelo esta orientado exclusivamente a la sintesis de voz en eslovaco y no soporta otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | eslovaco (sk-SK) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un modelo generativo de extremo a extremo que combina un codificador de texto, un prior variacional y un decodificador basado en flujo normalizador y HiFi-GAN para generar waveforms directamente a partir del texto. VITS es conocido por producir voz de alta calidad con un unico paso de inferencia, sin necesidad de vocoder externo.

El modelo original fue entrenado por Coqui sobre el corpus Common Voice en eslovaco (sk-SK), segun se indica en la model card. No se especifican el numero de horas de audio, el numero de tokens ni si se aplicaron tecnicas de RLHF o fine-tuning adicional. El front-end de texto utiliza `GraphemePhonemizer` de la libreria scriptconv, que normaliza el texto y lo convierte directamente en graphemes, sin conversion fonetica explicita.

## Capacidades

- Sintesis de voz (text-to-speech) en eslovaco a partir de texto escrito.
- Entrada basada en graphemes: no requiere un diccionario fonetico externo.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada exclusivamente al eslovaco.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede integrarse en OVOS o en sistemas domoticos para leer respuestas en eslovaco, gracias a su tamano reducido (0,1 GB) y a su formato ONNX optimizado para inferencia en CPU.
- Lectura de notificaciones y alertas: en aplicaciones de monitorizacion o sistemas de alerta temprana, el modelo sintetiza mensajes cortos en eslovaco con baja latencia.
- Accesibilidad para personas con discapacidad visual: conversion de texto de pantalla o documentos a voz en eslovaco, desplegable localmente sin dependencia de servicios en la nube.
- Audiolibros y contenido educativo: generacion de narraciones en eslovaco para materiales formativos, aunque la calidad y naturalidad deben evaluarse por frase.
- Pruebas de integracion en pipelines TTS: util como modelo de referencia para validar el funcionamiento de phoonnx y scriptconv en entornos de desarrollo.
- Prototipado rapido de interfaces de voz: al estar empaquetado para phoonnx, permite incorporar TTS en eslovaco en pocas lineas de codigo sin entrenamiento previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que quepa en memoria RAM/VRAM de menos de 1 GB, aunque no se confirma.
- GPU recomendadas: no disponible; el modelo esta pensado para inferencia en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio, aunque no se especifica.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx/coqui-vits-sk-cv-vits | no disponible | no aplica | sk-SK | BSD-3-Clause | ONNX |
| Coqui TTS VITS (original) | no disponible | no aplica | multiidioma | BSD-3-Clause (segun modelo) | PyTorch |
| Piper TTS | no disponible | no aplica | multiidioma | MIT (mayoria) | ONNX |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta eslovaco; no es adecuado para otros idiomas.
- Al ser un modelo TTS, no realiza razonamiento, generacion de texto ni comprension semantica.
- Riesgo de pronunciacion incorrecta en palabras extranas, siglas o nombres propios no presentes en el corpus de entrenamiento.
- La calidad de sintesis puede degradarse en frases muy largas o con puntuacion atipica.
- No se han publicado evaluaciones de sesgos ni de naturalidad (MOS) en la informacion disponible.
- La licencia BSD-3-Clause permite uso comercial, pero se recomienda verificar la procedencia de los datos de Common Voice y las condiciones de la licencia original de Coqui.
- No se especifican restricciones adicionales para produccion, pero la ausencia de benchmarks y de documentacion sobre el entrenamiento limita la evaluacion de riesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-sk-cv-vits
- Modelo original Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--sk--cv--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65

# Phoonnx/vits-cy_gb-bu_tts-medium

## Resumen

vits-cy_gb-bu_tts-medium es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su uso con la libreria ONNX homonima. El modelo convierte texto en gales (variedad cy-GB) a audio inteligible, tomando como entrada fonemas en alfabeto IPA generados mediante espeak-ng. Su proposito es ofrecer sintesis de voz ligera y ejecutable en local para una lengua de bajos recursos como el gales, sin depender de servicios en la nube.

El modelo se distribuye en formato ONNX dentro de un repositorio de apenas 0,1 GB, lo que lo hace adecuado para entornos con recursos limitados, dispositivos embebidos o asistentes de voz que requieren baja latencia. Forma parte de la coleccion de voces VITS que Phoonnx empaqueta para su ecosistema, que incluye integracion con OVOS (Open Voice OS) mediante el plugin ovos-tts-plugin-phoonnx.

La relevancia actual reside en su caracter abierto (licencia MIT) y en su enfoque en una lengua minoritaria, un caso donde los modelos TTS comerciales suelen tener cobertura escasa. No se dispone de informacion publica sobre el numero de parametros ni sobre el volumen del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | gales (cy-GB) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder generativo basado en normalizing flows y un discriminador adversarial entrenado con perdidas de reconstruccion y adversariales. Este diseno permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder externo, lo que reduce la complejidad del pipeline y la latencia de inferencia.

El modelo es una adaptacion de la voz original de Piper para gales (cy_GB/bu_tts/medium) publicada por Rhasspy. No se dispone de informacion sobre el numero de horas de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning especifico en la informacion proporcionada. La innovacion practica del empaquetado de Phoonnx es la integracion del front-end de texto: la normalizacion y la fonemizacion se delegan en la libreria scriptconv, que usa espeak-ng para producir los fonemas IPA que consume el modelo.

## Capacidades

- Sintesis de voz a partir de texto en gales (cy-GB) con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante espeak-ng (a traves de scriptconv).
- Ejecucion en local sobre ONNX, sin dependencia de servicios externos.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en navegador a traves de phoonnx.js (entrada espeak o unicode).
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada al gales; no cubre otras lenguas.

## Casos de uso

- Asistentes de voz en gales: integracion como motor TTS en OVOS o en asistentes domesticos para responder en gales con baja latencia y sin conexion.
- Lectura de contenido web en gales: sintesis de articulos o noticias para usuarios con discapacidad visual o preferencia por consumo audio.
- Accesibilidad en aplicaciones: conversion de texto de interfaz a voz para hablantes de gales en entornos de escritorio o moviles con recursos limitados.
- Senaletica y anuncios automatizados: generacion de avisos hablados en estaciones, aeropuertos o comercios donde se requiera gales.
- Aprendizaje de idiomas: produccion de audio de referencia para estudiantes de gales, con pronunciacion basada en fonemas IPA controlados.
- Prototipado de productos de voz: uso del modelo en fases de prueba por su tamano reducido (0,1 GB) y licencia MIT, sin costes de API.
- Investigacion en TTS para lenguas de bajos recursos: punto de partida o baseline para experimentos de sintesis en gales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del repositorio (0,1 GB) se espera un consumo de memoria muy bajo, apto para CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para inferencia en CPU mediante ONNX.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido, aunque no se confirma en la informacion.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamano |
|---|---|---|---|---|---|
| vits-cy_gb-bu_tts-medium (este) | VITS | cy-GB | MIT | ONNX | 0,1 GB |
| Otras voces Piper (rhasspy/piper-voices) | VITS | Multiples | MIT (segun upstream) | ONNX | Variable |
| Voces VITS de la coleccion Phoonnx | VITS | Multiples | MIT | ONNX | Variable |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura limitada al gales (cy-GB); no sintetiza otras lenguas.
- Dependencia de espeak-ng para la fonemizacion; con el port espyak algunos fonemas difieren y pueden producir pronunciaciones incorrectas.
- Riesgo de errores de pronunciacion en palabras extranjeras, siglas o numeros mal normalizados por el front-end.
- No se dispone de informacion sobre sesgos de voz (genero, edad, acento) ni sobre la diversidad del dataset de entrenamiento.
- La licencia MIT permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento originales de Piper.
- Modelo TTS: no apto para tareas de razonamiento, codigo o agentes; su evaluacion debe centrarse en inteligibilidad y naturalidad del audio.
- No se han publicado metricas objetivas (MOS, WER) que permitan validar la calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-cy_gb-bu_tts-medium
- Upstream Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/cy/cy_GB/bu_tts/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65

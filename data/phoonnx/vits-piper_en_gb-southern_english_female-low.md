# Phoonnx/vits-piper_en_GB-southern_english_female-low

## Resumen

Este repositorio contiene un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, empaquetado por Phoonnx para su uso con la libreria ONNX del mismo nombre. El modelo original procede de Rhasspy, concretamente de la coleccion piper-voices, y corresponde a una voz femenina de ingles britanico meridional (en_GB-southern_english_female) en su variante de calidad baja. Phoonnx se limita a redistribuir los pesos en formato ONNX y a proporcionar la integracion con su propia libreria de inferencia.

El modelo resuelve el problema de la sintesis de voz local y ligera: al ser una variante "low", esta pensada para ejecutarse en hardware modesto (CPU, Raspberry Pi, dispositivos embebidos) con baja latencia, a costa de una calidad de audio inferior a las variantes medium o high de Piper. Es relevante en el ecosistema OVOS (Open Voice OS) y en asistentes de voz autoalojados, donde el coste computacional y el tamano del modelo (0,1 GB de repositorio) son factores criticos.

La entrada de texto se realiza mediante fonemas espeak (alfabeto IPA), no texto plano directo: la libreria phoonnx delega la normalizacion y fonemizacion en scriptconv, que a su vez invoca espeak-ng. Esto condiciona tanto el despliegue como la calidad de pronunciacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; variante "low" del modelo Piper original) |
| Idiomas soportados | en-GB (ingles britanico) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Frecuencia de muestreo de salida | no disponible |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Autor original | Rhasspy (piper-voices) |
| Empaquetador | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruccion y de adversario. El modelo aprende a mapear secuencias de fonemas a formas de onda directamente, sin vocoder externo, lo que simplifica el despliegue. En esta variante "low", el modelo tiene un numero reducido de canales y capas respecto a las variantes medium y high de Piper, lo que explica su menor huella y su velocidad en CPU.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card no los detalla. El modelo original fue entrenado por Rhasspy como parte del proyecto Piper, que utiliza datos de voz de dominio publico y sintesis fonetica via espeak-ng. La innovacion practica de este empaquetado es la conversion a ONNX y la integracion con phoonnx y scriptconv, que gestionan la fonemizacion y la normalizacion de texto.

## Capacidades

- Sintesis de voz a partir de texto en ingles britanico, con salida en fichero WAV.
- Fonemizacion mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Ejecucion local en CPU sin GPU, gracias al formato ONNX y al tamano reducido.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Uso en navegador a traves de phoonnx.js (demo en tigregotico.pt/demo).
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.
- No dispone de modo "thinking" ni razonamiento; no es un modelo de lenguaje.

## Casos de uso

- Asistentes de voz autoalojados en OVOS: el modelo se selecciona en `mycroft.conf` con el plugin `ovos-tts-plugin-phoonnx` y proporciona respuestas habladas en ingles britanico con baja latencia en CPU.
- Lectura de notificaciones y alertas en dispositivos embebidos (Raspberry Pi, placas ARM): el tamano de 0,1 GB y la inferencia ONNX permiten ejecutarlo sin GPU y con consumo de memoria reducido.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en aplicaciones de escritorio o moviles, usando phoonnx como backend Python.
- Sistemas de megafonia o anuncios automatizados en entornos controlados: la voz femenina en-GB es adecuada para mensajes pregrabados o generados dinamicamente en ingles britanico.
- Pruebas y desarrollo de pipelines TTS: sirve como voz de referencia ligera para validar integraciones con phoonnx y scriptconv antes de pasar a variantes de mayor calidad.
- Sintesis en el navegador: mediante phoonnx.js se puede generar audio en cliente sin enviar texto a servidores externos, util para demos y prototipos de privacidad.
- Educacion y aprendizaje de idiomas: generacion de pronunciacion en ingles britanico meridional para ejercicios de escucha, siempre que se valide la calidad fonetica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (MOS, WER, RTF) ni comparaciones numericas con otras voces.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU el modelo es muy pequeno (repositorio de 0,1 GB), por lo que cabe en cualquier GPU consumer con varios GB de VRAM.
- GPU recomendadas: no es necesario GPU; funciona en CPU. Cualquier GPU moderna (RTX 3060 o superior) puede acelerar la inferencia, pero no es requisito.
- Cabe en consumer GPU: si, en cualquier GPU con al menos 1-2 GB de VRAM; tambien en Raspberry Pi y dispositivos ARM.
- Opciones de despliegue: phoonnx (Python), OVOS con `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la variante "low" esta disenada para baja latencia en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Calidad | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (piper en_GB southern_english_female low) | VITS | en-GB | baja (variante low) | MIT | ONNX | Hugging Face, phoonnx, OVOS |
| piper-voices en_GB southern_english_female medium | VITS | en-GB | media | MIT | ONNX | Hugging Face (rhasspy/piper-voices) |
| piper-voices en_GB southern_english_female high | VITS | en-GB | alta | MIT | ONNX | Hugging Face (rhasspy/piper-voices) |
| Otras voces Piper en_GB (p. ej. alba, northern_english_male) | VITS | en-GB | variable | MIT | ONNX | Hugging Face (rhasspy/piper-voices) |

La comparativa se limita a la familia Piper, ya que no se dispone de datos de benchmarks ni de otros modelos TTS en la informacion proporcionada. Las variantes medium y high del mismo modelo ofrecen mayor calidad a cambio de mas computo y tamano.

## Limitaciones y advertencias

- Solo sintetiza voz en ingles britanico; no soporta otros idiomas ni acentos.
- Es una variante "low": la calidad de audio es inferior a las variantes medium y high de Piper; puede presentar artefactos y pronunciacion imperfecta.
- Depende de espeak-ng para la fonemizacion; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, como advierte la model card.
- No es un modelo de lenguaje: no razona, no genera texto, no soporta tool calling ni agentes.
- Riesgo de alucinacion no aplica en el sentido de texto, pero la fonemizacion automatica puede producir pronunciaciones incorrectas en palabras ambiguas, siglas o nombres propios.
- La licencia MIT permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento originales de Piper y las condiciones de espeak-ng (GPL) si se redistribuye el binario.
- El repositorio tiene pocas descargas (87) y cero likes en el momento de la consulta; no hay evidencia de validacion comunitaria extensa.
- No se dispone de informacion sobre frecuencia de muestreo de salida ni sobre el rendimiento medido (RTF, MOS), lo que dificulta planificar capacidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-piper_en_GB-southern_english_female-low
- Modelo original (Piper): https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_GB/southern_english_female/low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65

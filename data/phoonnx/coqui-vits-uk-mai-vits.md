# Phoonnx/coqui-vits-uk-mai-vits

## Resumen

`coqui-vits-uk-mai-vits` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, originalmente entrenado por Coqui para el idioma ucraniano (variante `uk-UA`) sobre el corpus M-AILABS. El modelo se distribuye empaquetado en formato ONNX por el proyecto Phoonnx, que lo adapta para su libreria de inferencia TTS homonima, disponible tanto en Python como en el ecosistema OVOS (OpenVoiceOS).

El modelo resuelve la conversion de texto a audio en ucraniano mediante un front-end basado en grafemas: el texto se normaliza y se convierte directamente en caracteres de entrada, sin pasar por un fonemizador fonetico completo. Esto simplifica el pipeline pero limita la generalizacion ante palabras fuera del vocabulario de entrenamiento o grafias ambiguas.

Es relevante para desarrolladores que necesiten sintesis de voz en ucraniano dentro de asistentes de voz open source (OVOS/Mycroft) o en pipelines TTS ligeros, ya que el paquete ocupa aproximadamente 0,1 GB y se ejecuta sobre ONNX Runtime sin requerir GPU. La licencia BSD-3-Clause facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS, Coqui TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por caracteres, sin ventana definida) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | ucraniano (`uk-UA`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Entrada de texto | grafemas (caracteres del texto) |
| Front-end | `GraphemePhonemizer` de scriptconv |
| Tamano del repo | ~0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura generativa end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial multi-periodo, junto con un decoder HiFi-GAN para la generacion de forma de onda. El modelo produce audio directamente a partir de la secuencia de entrada sin necesidad de un vocoder externo.

El modelo original fue entrenado por Coqui y publicado en el release v0.8.0 de Coqui TTS bajo el identificador `tts_models--uk--mai--vits`, empleando el corpus M-AILABS en ucraniano. No se dispone de informacion sobre el numero de tokens, horas de audio, composicion exacta del dataset ni sobre el uso de RLHF/DPO en la informacion proporcionada. El front-end utiliza grafemas en lugar de fonemas, lo que implica que la normalizacion textual recae en scriptconv antes de la sintesis.

## Capacidades

- Sintesis de voz en ucraniano (`uk-UA`) a partir de texto plano.
- Generacion de audio WAV mediante `voice.synthesize_wav(text, wav_file)` en phoonnx.
- Entrada basada en grafemas: no requiere un fonemizador fonetico externo.
- Integracion como plugin TTS en OVOS (`ovos-tts-plugin-phoonnx`) configurable via `mycroft.conf`.
- Ejecucion sobre ONNX Runtime, sin dependencia de GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidades multilingues limitadas exclusivamente al ucraniano.

## Casos de uso

- Asistentes de voz open source: integracion en OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx` para dotar al asistente de respuestas habladas en ucraniano, seleccionando la voz `coqui/uk-mai-vits` en la configuracion.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en aplicaciones de monitorizacion o domotica para usuarios ucranianos, aprovechando el bajo peso del paquete (~0,1 GB) y la inferencia en CPU.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o interfaces de accesibilidad en ucraniano, ejecutandose localmente sin enviar texto a servicios en la nube.
- Generacion de audiolibros o contenido narrado: sintesis por lotes de parrafos de texto en ucraniano con salida WAV, adecuada para prototipos y contenido de dominio publico.
- Sistemas de anuncios publicos o transporte: generacion de avisos pregrabados en ucraniano para aplicaciones de megafonia o paneles informativos.
- Pruebas y desarrollo de pipelines TTS: uso como voz de referencia en experimentos de sintesis, comparacion de front-ends (grafemas frente a fonemas) o evaluacion de latencia en entornos ONNX.
- Integracion en aplicaciones de escritorio o moviles: al ejecutarse sobre ONNX Runtime y ocupar poco espacio, puede embeberse en aplicaciones que requieran TTS offline en ucraniano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse sobre ONNX Runtime en CPU, no requiere VRAM dedicada.
- GPU recomendadas: no aplica; el modelo esta disenado para inferencia en CPU. Cualquier GPU con soporte ONNX Runtime podria acelerar la inferencia, pero no se documentan requisitos.
- Cabe en GPU consumer: si, aunque no es necesario; el paquete de ~0,1 GB puede residir en memoria RAM de cualquier equipo moderno.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, ONNX Runtime.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| coqui-vits-uk-mai-vits | VITS | ucraniano (uk-UA) | no disponible | BSD-3-Clause | ONNX | Hugging Face (Phoonnx) |
| Coqui TTS `tts_models--uk--mai--vits` | VITS | ucraniano (uk-UA) | no disponible | BSD-3-Clause | PyTorch (upstream) | GitHub Coqui TTS v0.8.0 |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios idiomas | no disponible | segun modelo | ONNX | Hugging Face (Phoonnx) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ucraniano; no es multilingue y no debe usarse con texto en otros idiomas.
- El front-end basado en grafemas puede producir pronunciaciones incorrectas en palabras con grafias ambiguas, prestamos o nombres propios fuera del corpus de entrenamiento.
- Riesgo de artefactos y prosodia limitada en frases largas o con puntuacion atipica, comun en modelos VITS entrenados sobre corpus acotados como M-AILABS.
- No se documentan sesgos especificos, pero al derivar del corpus M-AILABS puede reflejar las caracteristicas demograficas y de estilo de dicho corpus (voz unica, registro de lectura).
- No se dispone de informacion sobre el numero de parametros ni sobre variantes cuantizadas, lo que limita la planificacion de recursos.
- La licencia BSD-3-Clause permite uso comercial, pero se recomienda verificar la procedencia del corpus M-AILABS y las condiciones del modelo upstream de Coqui.
- El paquete esta pensado para la libreria phoonnx; su uso fuera de ella requiere conversion o carga manual del ONNX.
- No apto para tareas de razonamiento, generacion de texto, codigo o agentes: es exclusivamente un modelo TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-uk-mai-vits
- Modelo upstream (Coqui TTS v0.8.0): https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--uk--mai--vits.zip
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65

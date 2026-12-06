# Phoonnx/coqui-vits-fr-css10-vits

## Resumen

El modelo `coqui-vits-fr-css10-vits`, publicado por Phoonnx bajo el identificador `Phoonnx/coqui-vits-fr-css10-vits`, es un modelo de sintesis de voz (text-to-speech) en frances basado en la arquitectura VITS desarrollada originalmente por Coqui. Phoonnx no entrena el modelo, sino que lo empaqueta en formato ONNX para su uso con su libreria de inferencia `phoonnx`, lo que permite ejecutar la sintesis sin depender del framework original de Coqui TTS.

El modelo parte del checkpoint oficial `tts_models--fr--css10--vits` de Coqui TTS v0.8.0, entrenado sobre el corpus CSS10 (un dataset multilingue de audio de dominio publico con transcripciones). El front-end de texto es puramente a nivel de grafemas: no emplea fonemizacion fonetica, sino que convierte directamente los caracteres del texto frances en la secuencia de entrada del modelo mediante el `GraphemePhonemizer` de la libreria `scriptconv`.

Es relevante para desarrolladores que necesitan un motor TTS ligero, de codigo abierto (licencia BSD-3-Clause) y desplegable en local para sintesis en frances, especialmente dentro del ecosistema OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`. Su tamano de repositorio (0,1 GB) y su formato ONNX lo hacen adecuado para entornos con recursos limitados o para integracion en asistentes de voz autoalojados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (red generativa condicional variacional con decoder HiFi-GAN integrado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX; se desconoce si el autor publica variantes cuantizadas) |
| Idiomas soportados | frances (`fr`) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (empaquetado para la libreria `phoonnx`) |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo basado en HiFi-GAN y un discriminador adversarial entrenado de forma conjunta. El modelo original fue entrenado por Coqui sobre el corpus CSS10, un conjunto de audio de dominio publico con transcripciones alineadas, y distribuido como parte de la coleccion de modelos oficiales de Coqui TTS v0.8.0.

El empaquetado de Phoonnx no modifica los pesos ni el entrenamiento: unicamente exporta el modelo a ONNX y lo integra en su pipeline de inferencia. El front-end de texto es a nivel de grafemas (`GraphemePhonemizer` de `scriptconv`), lo que implica que el modelo aprende la relacion entre caracteres y audio sin una capa explicita de fonemizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en TTS).

## Capacidades

- Sintesis de voz en frances a partir de texto plano.
- Conversion texto-a-habla end-to-end con decoder neural (calidad de voz natural propia de VITS).
- Entrada basada en grafemas: acepta texto frances sin necesidad de transcripcion fonetica manual.
- Integracion con la libreria `phoonnx` para inferencia en Python.
- Soporte como plugin TTS para el ecosistema OVOS/Mycroft (`ovos-tts-plugin-phoonnx`).
- Generacion de audio en formato WAV mediante la API `synthesize_wav`.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento (es un modelo exclusivamente TTS).

## Casos de uso

- Asistentes de voz autoalojados en frances: el modelo se integra como modulo TTS en OVOS/Mycroft mediante `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en local sin dependencia de servicios en la nube.
- Lectura de notificaciones y alertas en frances: sintesis de mensajes cortos en sistemas de monitorizacion, domotica o aplicaciones de accesibilidad, donde el tamano reducido (0,1 GB) permite ejecucion en dispositivos modestos.
- Generacion de audiolibros o contenido narrado en frances: el modelo puede sintetizar parrafos completos por fragmentos y concatenar los WAV resultantes en un pipeline de postproduccion.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan un TTS frances rapido de integrar en demos o pruebas de concepto sin coste de licencia (BSD-3-Clause permite uso comercial).
- Accesibilidad web: conversion de contenido textual frances a audio para lectores de pantalla o aplicaciones de lectura asistida, ejecutandose en el propio servidor o dispositivo.
- Investigacion en TTS: base reproducible para experimentos de comparacion de arquitecturas, evaluacion de front-ends de grafemas frente a fonemas, o fine-tuning sobre dominios especificos en frances.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,1 GB) se trata de un modelo pequeno que cabe holgadamente en GPUs de gama baja e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 o superior, RTX 3060, RTX 4090) es mas que suficiente; el modelo tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos unos pocos cientos de MB de memoria libre.
- Opciones de despliegue: libreria `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/coqui-vits-fr-css10-vits | VITS | Frances | no aplica | BSD-3-Clause | ONNX | Hugging Face, phoonnx, OVOS |
| Coqui TTS fr-css10-vits (upstream) | VITS | Frances | no aplica | BSD-3-Clause | Checkpoint Coqui TTS | GitHub Coqui TTS releases |
| Otros modelos VITS empaquetados por Phoonnx | VITS | Multiples idiomas | no aplica | Segun upstream | ONNX | Coleccion VITS de Phoonnx en Hugging Face |

El modelo es funcionalmente equivalente al checkpoint upstream de Coqui TTS, con la diferencia de estar exportado a ONNX y empaquetado para `phoonnx`. No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente TTS: no realiza comprension de texto, razonamiento ni generacion de texto.
- Entrenado unicamente en frances; el texto en otros idiomas producira una pronunciacion incorrecta o ininteligible.
- Front-end basado en grafemas: puede fallar en palabras con pronunciacion irregular, siglas, numeros o caracteres especiales no contemplados por `scriptconv`.
- Riesgo de artefactos acusticos y prosodia poco natural en frases largas o con puntuacion atipica, inherente a los modelos VITS entrenados sobre corpus limitados como CSS10.
- No se dispone de informacion sobre sesgos de voz (genero, acento, edad) ni sobre la diversidad de hablantes del corpus CSS10.
- La licencia BSD-3-Clause permite uso comercial, pero se recomienda verificar la procedencia y licencia del corpus CSS10 subyacente antes de un despliegue en produccion.
- El modelo depende de la libreria `phoonnx` (y de `scriptconv` para el front-end), lo que limita su portabilidad fuera de ese ecosistema.
- No hay garantias de calidad ni mantenimiento por parte del autor original (Coqui ceso operaciones); el empaquetado lo mantiene la comunidad Phoonnx.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-fr-css10-vits
- Checkpoint upstream de Coqui TTS: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--fr--css10--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS

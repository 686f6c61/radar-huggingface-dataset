# Phoonnx/vits-ca_es-upc_ona-x_low

## Resumen

`vits-ca_es-upc_ona-x_low` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su biblioteca ONNX de TTS. El modelo original procede de la colección `rhasspy/piper-voices`, concretamente de la voz `ca/ca_ES/upc_ona/x_low`, desarrollada por Rhasspy dentro del ecosistema Piper. Se trata, por tanto, de una voz catalana (ca-ES) de calidad "x_low", es decir, la variante más ligera de la familia, pensada para inferencia rápida y con requisitos de recursos mínimos.

El modelo resuelve el problema de la síntesis de voz en catalán en entornos con recursos limitados: asistentes de voz locales, sistemas embebidos, aplicaciones de escritorio o pipelines de OVOS (Open Voice OS). Su empaquetado en formato ONNX y su integración con la librería phoonnx permiten ejecutarlo tanto en Python como en el navegador mediante phoonnx.js, sin depender de servicios en la nube.

La relevancia actual radica en su licencia MIT, su reducido tamaño (repo de 0.0 GB según Hugging Face) y su integración con el front-end de fonemización espeak-ng, lo que lo convierte en una opción práctica para despliegues de TTS offline en catalán dentro de asistentes de voz de código abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por fonemas) |
| Tipos de cuantización | no disponible (pesos ONNX; variante x_low del upstream) |
| Idiomas soportados | catalán (ca-ES) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Autor original | Rhasspy (upstream: piper-voices) |
| Empaquetado por | Phoonnx |
| Librería | phoonnx |
| Pipeline | text-to-speech |
| Descargas | 105 |
| Likes | 0 |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de síntesis de voz que combina un codificador de texto, un prior variacional condicionado por texto, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de dominio temporal y espectral. El resultado es un modelo que genera audio directamente a partir de fonemas sin necesidad de un vocoder externo, con latencia baja y calidad razonable para su tamaño.

En este caso concreto, el modelo es una reempaquetadura de la voz `upc_ona` en su variante `x_low` del repositorio `rhasspy/piper-voices`. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). La innovación destacable es el empaquetado en ONNX para phoonnx, que permite ejecución multiplataforma (Python, OVOS y navegador vía phoonnx.js) y el uso de espeak-ng como fonemizador de entrada, con la alternativa del port espyak cuando no se dispone de espeak-ng nativo.

## Capacidades

- Síntesis de voz en catalán (ca-ES) a partir de texto escrito.
- Conversión de texto a fonemas IPA mediante espeak-ng (o espyak como alternativa).
- Generación de audio en formato WAV mediante la API `synthesize_wav`.
- Integración con OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js (con entrada espeak o unicode).
- Inferencia ONNX optimizada para entornos con recursos limitados (variante x_low).
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz locales en catalán: integración en OVOS mediante `ovos-tts-plugin-phoonnx` para dar respuestas habladas en catalán sin conexión a internet, aprovechando el reducido tamaño del modelo.
- Sistemas embebidos y dispositivos de bajo consumo: la variante x_low y el formato ONNX permiten ejecutar la síntesis en Raspberry Pi u otros dispositivos con CPU modesta, sin GPU dedicada.
- Lectura de textos en catalán para accesibilidad: conversión de documentos, noticias o artículos a audio WAV para personas con discapacidad visual o para consumo en formato podcast.
- Aplicaciones web con TTS en el navegador: mediante phoonnx.js se puede sintetizar voz catalana en el cliente, sin enviar texto a servidores externos, lo que mejora la privacidad.
- Generación de avisos y notificaciones habladas: sistemas de megafonía, domótica o transporte público que necesiten anuncios en catalán con latencia baja.
- Prototipado rápido de interfaces conversacionales: gracias a la licencia MIT y a la instalación sencilla (`pip install --pre phoonnx`), es adecuado para validar flujos de voz antes de invertir en modelos de mayor calidad.
- Localización de videojuegos o aplicaciones: generación de diálogos de relleno en catalán durante fases de desarrollo, sustituibles posteriormente por voces de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de variante x_low, es esperable que funcione en CPU sin GPU dedicada, aunque no se especifican cifras.
- GPU recomendadas: no disponible; no se requiere GPU para el funcionamiento típico de esta variante.
- ¿Cabe en GPU de consumo? Sí, con toda probabilidad, dado el reducido tamaño del repositorio (0.0 GB) y la naturaleza x_low del modelo, aunque no se detallan modelos concretos.
- Opciones de despliegue: phoonnx (Python), plugin OVOS (`ovos-tts-plugin-phoonnx`), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS VITS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-ca_es-upc_ona-x_low (este) | VITS | ca-ES | MIT | ONNX | Hugging Face / phoonnx |
| Otras voces piper-voices ca_ES (upc_ona medium/high) | VITS | ca-ES | MIT | ONNX | Hugging Face / Piper |
| Otras voces piper-voices de otros idiomas | VITS | varios | MIT | ONNX | Hugging Face / Piper |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Calidad de voz limitada: la variante x_low prioriza velocidad y tamaño reducido sobre naturalidad, por lo que la calidad será inferior a variantes medium o high del mismo upstream.
- Dependencia de espeak-ng: si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, según advierte la propia model card.
- Cobertura lingüística restringida al catalán (ca-ES); no soporta otros idiomas ni cambio de voz.
- Riesgo de pronunciación incorrecta en palabras con grafías ambiguas, neologismos, siglas o nombres propios, al depender de la fonemización automática.
- Sin datos publicados sobre sesgos acústicos, demográficos o de género en la voz generada.
- Aunque la licencia es MIT, conviene verificar las condiciones del upstream `rhasspy/piper-voices` para usos comerciales concretos.
- No apta para tareas de razonamiento, generación de texto ni comprensión; es exclusivamente un modelo TTS.
- El número de descargas (105) y la ausencia de likes sugieren una adopción todavía muy limitada, con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ca_es-upc_ona-x_low
- Upstream (Piper voices, ca_ES/upc_ona/x_low): https://huggingface.co/rhasspy/piper-voices/tree/main/ca/ca_ES/upc_ona/x_low
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65

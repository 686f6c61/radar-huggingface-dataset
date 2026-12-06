# Phoonnx/vits-eu-maider-espeak

## Resumen

vits-eu-maider-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por itzune y empaquetado por Phoonnx para su libreria ONNX de TTS llamada phoonnx. El modelo genera audio a partir de texto en euskera (codigo de idioma `eu`) y toma como entrada fonemas en alfabeto IPA producidos por espeak-ng, lo que lo vincula a la cadena de fonemizacion de esa herramienta.

El modelo deriva del proyecto original itzune/maider-tts y se distribuye como un artefacto ONNX de aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos ligeros aptos para inferencia en CPU y dispositivos de bajos recursos. Su pipeline declarado es text-to-speech y su licencia es Apache 2.0.

Es relevante ahora por dos motivos: por un lado, cubre una lengua de bajos recursos como el euskera dentro de un ecosistema TTS abierto; por otro, el autor advierte de que este repositorio ha sido reemplazado por una version retreinada (vits-eu-maider-espeak-v2) sobre los modelos base de Piper 1.5, por lo que se recomienda evaluar esa variante para nuevos despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (sintesis de voz extremo a extremo, ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada de texto/fonemas) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | euskera (`eu`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz condicional de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial, junto con un alineamiento monotono aprendido. En este caso, el modelo consume fonemas en IPA generados por espeak-ng a traves del fonemizador `EspeakPhonemizer` de la libreria scriptconv, y produce audio directamente en formato WAV mediante la API de phoonnx.

La model card no detalla el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o ajuste fino especifico. Si se indica que el autor original es itzune y que la voz procede de itzune/maider-tts, y que posteriormente el proyecto upstream retreno la voz sobre los modelos base de Piper 1.5, dando lugar a una version v2 que reemplaza a este repositorio. No se documentan innovaciones tecnicas adicionales mas alla del empaquetado ONNX para phoonnx y la integracion con el ecosistema OVOS.

## Capacidades

- Sintesis de voz a partir de texto en euskera, con salida en fichero WAV.
- Entrada basada en fonemas IPA generados por espeak-ng, lo que permite control fino de la pronunciacion si se proporcionan fonemas directamente.
- Integracion con la libreria phoonnx, que expone una API de gestion de voces (`TTSModelManager`) y permite cargar la voz `piper_community/itzune/eu-maider-medium`.
- Soporte como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`), configurable mediante `mycroft.conf`.
- Ejecucion en navegador a traves de phoonnx.js, con demo publica.
- No se documentan capacidades de clonacion de voz, control de emocion, multilenguaje ni tool calling, al tratarse de un modelo TTS puro.

## Casos de uso

- Sintesis de voz para asistentes en euskera: el modelo puede integrarse en OVOS como modulo TTS para responder oralmente a comandos de voz, aprovechando el plugin oficial y la configuracion via `mycroft.conf`.
- Lectura de contenido en euskera: conversion de articulos, noticias o documentacion a audio para aplicaciones de accesibilidad o consumo pasivo, dado el bajo peso del modelo (0,1 GB) y su viabilidad en CPU.
- Generacion de audiolibros o podcast automatizados en euskera: el modelo permite sintetizar textos largos por fragmentos y concatenar los WAV resultantes en un pipeline de postproduccion.
- Sistemas de navegacion o anuncios por voz en euskera: integracion en dispositivos embebidos o de bajos recursos gracias al formato ONNX y a la ausencia de requisitos de GPU dedicada.
- Prototipado de interfaces conversacionales en euskera: uso en entornos de desarrollo para validar flujos de voz antes de invertir en modelos comerciales, con la ventaja de la licencia Apache 2.0.
- Investigacion en TTS para lenguas de bajos recursos: el modelo sirve como linea base reproducible para comparar tecnicas de fonemizacion (espeak-ng frente a espyak) y de empaquetado ONNX en euskera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, es probable que la inferencia se realice en CPU sin necesidad de GPU, aunque no se confirma en la documentacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del artefacto sugiere que cabe en cualquier equipo, pero no se aportan datos de latencia ni de aceleracion por hardware.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS y phoonnx.js para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-eu-maider-espeak (este) | VITS | eu | Apache 2.0 | ONNX | Version reemplazada por v2 |
| vits-eu-maider-espeak-v2 | VITS | eu | no disponible | ONNX | Retrenada sobre Piper 1.5; reemplaza a este repositorio |
| itzune/maider-tts | VITS | eu | Apache 2.0 | no disponible | Proyecto upstream original |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio esta marcado como reemplazado por vits-eu-maider-espeak-v2; para nuevos desarrollos conviene evaluar la version v2.
- La calidad de pronunciacion depende de espeak-ng; si se usa la alternativa espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, segun advierte la model card.
- Solo soporta euskera (`eu`); no es multilingue.
- No se documentan sesgos linguisticos, pero al entrenarse sobre una voz concreta puede presentar limitaciones de naturalidad o cobertura en registros y dominios no representados en el dataset original.
- Riesgo de alucinacion acustica o artefactos en entradas fuera de distribucion (textos muy largos, caracteres no normalizables, siglas) no cuantificado en la documentacion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento originales de itzune/maider-tts, no detallados en la model card.
- El modelo no incluye normalizacion de texto propia; depende de scriptconv para la conversion a fonemas, lo que anade una dependencia externa en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-eu-maider-espeak
- Version v2: https://huggingface.co/Phoonnx/vits-eu-maider-espeak-v2
- Upstream: https://huggingface.co/itzune/maider-tts
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo: https://tigregotico.pt/demo
- Coleccion VITS: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65

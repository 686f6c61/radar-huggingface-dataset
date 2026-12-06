# Phoonnx/vits-hf_community_MahtaFetrat_Mana-Persian-Piper

## Resumen

vits-hf_community_MahtaFetrat_Mana-Persian-Piper es un modelo de sintesis de voz (text-to-speech) de tipo VITS, empaquetado por Phoonnx a partir del modelo original MahtaFetrat/Mana-Persian-Piper de la autora MahtaFetrat. Su funcion es convertir texto en persa (fa-IR) en audio inteligible, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. El repositorio contiene los pesos en formato ONNX y esta disenado para ser consumido por la libreria phoonnx, la cual tambien ofrece integracion con el asistente OVOS.

El modelo resuelve el problema de la sintesis de voz en persa dentro del ecosistema de asistentes de voz open source, donde las opciones de calidad para este idioma son escasas. Su relevancia radica en que es un componente ligero (0,1 GB de repositorio) y de licencia MIT, lo que facilita su integracion en aplicaciones de escritorio, asistentes embebidos y demos web mediante phoonnx.js.

Se trata de un modelo VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), una arquitectura end-to-end que combina un encoder de texto, un decoder acustico y un vocoder en un solo modelo. No se dispone de informacion sobre el numero de parametros ni la longitud de contexto, ya que son datos no aplicables o no publicados para este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por frases) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | persa (fa-IR) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de sintesis de voz end-to-end que integra en una sola red el encoder de texto, el decoder acustico y el vocoder, entrenado con aprendizaje adversarial (GAN) y modelado variacional. La entrada no es texto crudo sino fonemas en alfabeto IPA obtenidos mediante espeak-ng, lo que requiere que el usuario instale espeak-ng o utilice el extra de phoonnx que incluye el port espyak. El front-end de texto se gestiona con la libreria scriptconv, concretamente con el `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card no los detalla. El modelo original proviene de MahtaFetrat/Mana-Persian-Piper, y el empaquetado en ONNX para phoonnx es obra de Phoonnx. No se documentan innovaciones tecnicas adicionales mas alla de las propias de VITS.

## Capacidades

- Sintesis de voz a partir de texto en persa (fa-IR), con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante espeak-ng para alimentar el modelo.
- Generacion de audio de una sola frase por llamada (`synthesize_wav`).
- Integracion con el asistente OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, agentes, razonamiento multi-paso ni vision; es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al persa; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz en persa: integrado en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, el modelo permite que un asistente domestico responda en persa con una voz neuronal ligera y de licencia MIT.
- Lectura de noticias o articulos: el modelo puede sintetizar frases en persa para aplicaciones de lectura por voz, procesando el texto con espeak-ng y generando WAV por frase.
- Accesibilidad para personas con discapacidad visual: conversion de contenido textual en persa a audio para lectores de pantalla o aplicaciones de asistencia.
- Demos web interactivas: mediante phoonnx.js, el modelo puede ejecutarse en el navegador para prototipos de TTS en persa sin backend, usando la demo de tigregotico.pt.
- Sistemas de anuncios o avisos automatizados: generacion de mensajes de voz en persa para aplicaciones de transporte, comercio o telefonia, con latencia baja por el tamano reducido del modelo.
- Investigacion en TTS de bajo resource: sirve como base ligera para experimentos de sintesis en persa, al ser un modelo VITS empaquetado en ONNX y con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB, por lo que la inferencia cabe en CPU y en GPUs de gama baja.
- GPU recomendadas: no se especifican; por el tamano, cualquier GPU consumer (GTX 1050, RTX 3060, etc.) o incluso CPU es suficiente.
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin OVOS `ovos-tts-plugin-phoonnx`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Contexto/entrada |
|---|---|---|---|---|---|
| vits-hf_community_MahtaFetrat_Mana-Persian-Piper | VITS | persa (fa-IR) | MIT | ONNX | fonemas IPA |
| MahtaFetrat/Mana-Persian-Piper (upstream) | VITS | persa (fa-IR) | MIT | no disponible | fonemas IPA |
| Otros VITS de la coleccion Phoonnx | VITS | varios | segun modelo | ONNX | fonemas espeak/unicode |

La comparativa se limita al modelo upstream y a la coleccion de modelos VITS empaquetados por Phoonnx, ya que no se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta persa (fa-IR); no es multilingue.
- Requiere espeak-ng instalado o el extra `phoonnx[espeak]`; con espyak algunos fonemas difieren y pueden pronunciarse mal.
- La entrada debe ser texto normalizado y convertido a fonemas IPA; no acepta texto crudo directamente sin el front-end de scriptconv.
- Riesgo de alucinacion no aplica en el sentido de texto generado, pero puede producir pronunciaciones incorrectas en palabras no cubiertas por el fonemizador.
- No se documentan sesgos especificos, aunque al ser un modelo entrenado en persa puede reflejar sesgos del corpus original.
- Licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo upstream y de espeak-ng (GPL) en despliegues comerciales.
- Modelo de un solo hablante segun la informacion disponible; no se documenta control de prosodia o emocion.
- No apto para tareas de razonamiento, codigo o vision.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_MahtaFetrat_Mana-Persian-Piper
- Modelo upstream: https://huggingface.co/MahtaFetrat/Mana-Persian-Piper
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65

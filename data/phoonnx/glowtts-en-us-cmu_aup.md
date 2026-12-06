# Phoonnx/glowtts-en-us-cmu_aup

## Resumen

Glow-TTS en-US CMU AUP es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy como parte del proyecto Larynx y empaquetado posteriormente por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en ingles estadounidense en representaciones foneticas IPA (fonemas gruut) y genera un espectrograma que, junto con el vocoder HiFi-GAN multi-VCTK small, produce audio sintetizado.

Se trata de un modelo compacto (el repositorio ocupa aproximadamente 0,1 GB) orientado a sintesis de voz ligera y desplegable en entornos con recursos limitados, como asistentes de voz embebidos. Su integracion con el ecosistema OVOS (Open Voice OS) y el plugin `ovos-tts-plugin-phoonnx` lo hace relevante para proyectos de asistentes de voz open source que necesitan un motor TTS local, sin dependencias de servicios en la nube.

La relevancia actual del modelo radica en su formato ONNX y su empaquetado especifico para phoonnx, que simplifica la inferencia multiplataforma. No obstante, se trata de un modelo heredado (Larynx v1.0) con soporte limitado a un unico idioma y sin datos publicos de benchmarks o rendimiento detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flow-based generative model para TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no LLM) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small |
| Entrada de texto | fonemas gruut (alfabeto IPA) |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que modela directamente la alineacion entre texto y espectrograma sin necesidad de un aligner externo, a diferencia de arquitecturas como Tacotron 2. El modelo transforma fonemas de entrada en un espectrograma mel, que posteriormente es convertido a audio por el vocoder HiFi-GAN. La version empaquetada por Phoonnx corresponde al release v1.0 de Larynx de Rhasspy, en la variante `en-us_cmu_aup`, que emplea el diccionario de pronunciacion CMU para el ingles estadounidense.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino especifico en la informacion proporcionada. El modelo original de Rhasspy fue entrenado sobre corpus de voz publicos, pero los detalles concretos no estan documentados en esta ficha.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Conversion de texto a fonemas IPA mediante el fonemizador gruut.
- Generacion de espectrogramas mel a partir de fonemas.
- Integracion con el vocoder HiFi-GAN multi-VCTK small para producir audio final.
- Soporte de inferencia via ONNX Runtime, lo que permite despliegue multiplataforma.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, agentes, vision ni audio de entrada.
- No dispone de modo de razonamiento ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede integrarse en OVOS o sistemas Mycroft para sintetizar respuestas habladas en ingles, con un peso reducido (~0,1 GB) que permite ejecucion en dispositivos de bajos recursos.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en aplicaciones de domotica o sistemas de monitorizacion, gracias a la baja latencia de un modelo TTS compacto.
- Generacion de audiolibros o podcasts automatizados: conversion de texto largo a audio en ingles estadounidense, aunque sin control fino de prosodia mas alla del modelo base.
- Accesibilidad: lectura en voz alta de contenido textual para usuarios con discapacidad visual en aplicaciones de escritorio o web que requieran TTS local.
- Pruebas y desarrollo de pipelines TTS: el formato ONNX y la integracion con phoonnx lo hacen util como referencia para comparar con otros motores TTS en entornos de investigacion.
- Sistemas de respuesta vocal en kioscos o terminales: sintesis de instrucciones y mensajes pregrabados en ingles para interfaces interactivas sin conexion a internet.
- Prototipado rapido de interfaces conversacionales: su instalacion via pip y su API Python simplifican la integracion en prototipos de asistentes de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es muy ligero (~0,1 GB en disco) y probablemente puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de pequeno tamano, cualquier GPU moderna o incluso CPU es suficiente.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer (e incluso sin GPU).
- Opciones de despliegue: ONNX Runtime a traves de la libreria phoonnx; integracion con OVOS mediante `ovos-tts-plugin-phoonnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| Glow-TTS en-US CMU AUP (este) | Glow-TTS + HiFi-GAN | en-US | ONNX | other | no aplica |
| Piper TTS (Rhasspy) | VITS | Multiples | ONNX | MIT (mayoria) | no aplica |
| Coqui TTS (XTTS) | VITS / autoregresivo | Multiples | PyTorch | MPL-2.0 / CPML | no aplica |
| Larynx (original) | Glow-TTS | Multiples | PyTorch | MIT | no aplica |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con corpus de voz en ingles, puede presentar sesgos de pronunciacion o prosodia en nombres propios o terminos poco frecuentes.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero puede generar pronunciaciones incorrectas o artefactos en palabras fuera del diccionario CMU.
- Limitaciones de contexto o idioma: solo soporta ingles estadounidense (en-US) y requiere fonemas gruut como entrada, lo que limita su uso directo con texto sin normalizacion previa.
- Restricciones de licencia: la licencia figura como "other" y no hay licencia registrada para este empaquetado; es imprescindible consultar el release upstream de Rhasspy/Larynx antes de cualquier uso comercial.
- Caveat para produccion: modelo heredado (Larynx v1.0) sin mantenimiento activo documentado; la calidad de sintesis puede ser inferior a la de modelos TTS mas recientes.
- Dependencia de un vocoder externo (HiFi-GAN multi-VCTK small) que phoonnx descarga automaticamente; su disponibilidad debe verificarse.
- No dispone de control de emocion, estilo ni hablante multiple.

## Enlaces

- [Hugging Face: Phoonnx/glowtts-en-us-cmu_aup](https://huggingface.co/Phoonnx/glowtts-en-us-cmu_aup)
- [Repositorio upstream (Rhasspy Larynx v1.0)](https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_aup-glow_tts.tar.gz)
- [Phoonnx (GitHub)](https://github.com/TigreGotico/phoonnx)
- [Scriptconv (GitHub)](https://github.com/TigreGotico/scriptconv)
- [Coleccion Glow-TTS en Hugging Face](https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3)
- [Vocoder HiFi-GAN multi-VCTK small](https://huggingface.co/Phoonnx/hifigan-multi-vctk-small)

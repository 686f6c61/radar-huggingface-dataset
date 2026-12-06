# Phoonnx/glowtts-fr-fr-tom

## Resumen

Glow-TTS fr-FR Tom es un modelo de sintesis de voz (text-to-speech) en formato ONNX, empaquetado por Phoonnx a partir de los pesos originales publicados por Rhasspy dentro del proyecto Larynx v1.0. El modelo genera espectrogramas a partir de fonemas IPA en frances de Francia (fr-FR) y delega la conversion a audio en un vocoder HiFi-GAN externo (hifigan-multi-vctk-small). No se trata de un modelo de lenguaje generativo, sino de un sistema acustico TTS de tipo no autorregresivo basado en la arquitectura Glow-TTS.

Su relevancia practica radica en que permite sintesis de voz local, ligera y sin dependencias de servicios en la nube, integrable en asistentes de voz open source como OVOS/Mycroft mediante el plugin ovos-tts-plugin-phoonnx. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues en dispositivos con recursos limitados y para pipelines de sintesis por lotes.

La ficha se basa unicamente en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos no documentados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (TTS acustico no autorregresivo, basado en normalizing flows) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; procesa una frase por sintesis) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | fr-FR (frances de Francia) |
| Licencia | other (sin licencia registrada; consultar la release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small (HiFi-GAN) |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es una arquitectura de sintesis de voz que combina un encoder de texto basado en transformer con un decodificador de normalizing flows (Glow), lo que permite generar espectrogramas mel de forma paralela y no autorregresiva. La alineacion entre texto y audio se aprende mediante monotonic alignment search, sin necesidad de alineaciones externas. El modelo original fue entrenado por Rhasspy como parte de Larynx v1.0; la model card no detalla el numero de tokens de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino preferencial (no aplicable en TTS de este tipo).

El paquete de Phoonnx no reentrena el modelo: convierte los pesos originales a ONNX y los integra en su pipeline, donde la normalizacion de texto y la fonemizacion se delegan a la libreria scriptconv (fonemizador GruutPhonemizer del modulo scriptconv.phonemizers.mul, instalado con el extra scriptconv[gruut]). La salida del modelo es un espectrograma que el vocoder HiFi-GAN transforma en audio; phoonnx descarga automaticamente el vocoder junto con la voz. No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal.

## Capacidades

- Sintesis de voz en frances de Francia (fr-FR) a partir de texto plano.
- Conversion de texto a fonemas IPA mediante gruut antes de la inferencia.
- Generacion de espectrogramas mel y sintesis de audio WAV mediante el vocoder HiFi-GAN.
- Integracion con asistentes de voz OVOS/Mycroft a traves del plugin ovos-tts-plugin-phoonnx.
- Uso programatico en Python mediante TTSModelManager y la API voice.synthesize_wav.
- Ejecucion local en formato ONNX, sin dependencia de APIs externas.
- No soporta tool calling, function calling, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.
- Capacidad multilingue limitada al frances; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz locales en OVOS/Mycroft: el modelo se selecciona como voz en mycroft.conf mediante el plugin ovos-tts-plugin-phoonnx, permitiendo respuestas habladas en frances sin enviar texto a servicios externos.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o domotica: la sintesis ONNX ligera (repo de 0,1 GB) permite generar avisos de voz en tiempo de ejecucion en equipos modestos.
- Generacion por lotes de audiolibros o contenido de audio en frances: la naturaleza no autorregresiva de Glow-TTS permite sintetizar frases de forma paralela, lo que facilita el procesamiento de grandes volumenes de texto.
- Prototipado de interfaces conversacionales en frances: el pipeline phoonnx + scriptconv permite iterar rapidamente sobre la normalizacion de texto y la fonemizacion sin reentrenar el modelo.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o aplicaciones de apoyo a personas con discapacidad visual en entornos francoparlantes.
- Pruebas de regresion de pipelines TTS: al estar empaquetado en ONNX con una API estable, sirve como voz de referencia para validar cambios en la capa de normalizacion o en el vocoder.
- Investigacion en TTS: comparacion de arquitecturas Glow-TTS frente a modelos autorregresivos o de difusion en un entorno reproducible y ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano del repositorio (0,1 GB) se espera un consumo de memoria muy bajo, aunque no se documenta una cifra oficial.
- GPU recomendadas: no disponible. Al ser un modelo ONNX de pequeno tamano, es probable que funcione en CPU y en GPU consumer, pero no se confirma en la documentacion.
- Cabe en GPU consumer: no confirmado oficialmente; el tamano del artefacto sugiere que si, pero no se aporta dato verificado.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glow-TTS fr-FR Tom (Phoonnx) | Glow-TTS + HiFi-GAN | fr-FR | ONNX | other (sin registrar) | Hugging Face, via phoonnx |
| Otras voces Larynx v1.0 (Rhasspy) | Glow-TTS + HiFi-GAN | multiples idiomas | tar.gz original | segun release upstream | GitHub Rhasspy/Larynx |
| Modelos Piper (sucesor de Larynx) | VITS | multiples idiomas | ONNX | MIT (segun proyecto) | Hugging Face, GitHub |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros estructurales y disponibilidad.

## Limitaciones y advertencias

- La licencia figura como "other" y la model card indica que no hay licencia registrada para este modelo: es imprescindible revisar la release upstream de Rhasspy/Larynx antes de cualquier uso comercial.
- El modelo solo cubre frances de Francia (fr-FR); no se documentan otros idiomas ni variantes regionales.
- La entrada debe ser texto en frances que scriptconv pueda normalizar y fonemizar con gruut; textos con caracteres especiales, siglas o idiomas mezclados pueden producir pronunciaciones incorrectas.
- Al ser un modelo TTS, no razona ni responde a instrucciones: no debe evaluarse con criterios de LLM (MMLU, HumanEval, etc.).
- Riesgo de artefactos acusticos y prosodia limitada en frases largas o con puntuacion atipica, comun en arquitecturas Glow-TTS; no se documenta una evaluacion formal de calidad (MOS) en la informacion disponible.
- Dependencia de un vocoder externo (hifigan-multi-vctk-small) que phoonnx descarga automaticamente; un fallo en esa descarga impide la sintesis.
- No se documentan sesgos especificos, pero al ser una voz concreta ("Tom") puede no representar la diversidad de hablantes del frances.
- Para produccion, conviene fijar la version de phoonnx y scriptconv, ya que la API se distribuye como pre-release (pip install --pre phoonnx).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-fr-fr-tom
- Repositorio upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/fr-fr_tom-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small

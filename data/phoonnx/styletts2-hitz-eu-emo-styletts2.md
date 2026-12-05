# Phoonnx/styletts2-hitz-eu-emo-styletts2

## Resumen

StyleTTS2 eu-emo es un modelo de sintesis de voz (text-to-speech) para euskera, desarrollado originalmente por el centro HiTZ (Universidad del Pais Vasco) y empaquetado en formato ONNX por Phoonnx para su uso con la libreria de inferencia phoonnx. El modelo parte del checkpoint upstream HiTZ/StyleTTS2-eu_emo y anade control de emocion, ofreciendo seis voces predefinidas que combinan dos hablantes (antton y maider) con tres estados emocionales (happy, neutral, sad).

La relevancia de este modelo reside en su especializacion: es uno de los pocos recursos TTS open source disponibles publicamente para euskera con control emocional explicito, un idioma con escasa representacion en el ecosistema de sintesis de voz. Su empaquetado en ONNX y su integracion con phoonnx y OVOS lo hacen desplegable en entornos Python y en asistentes de voz basados en Mycroft/OVOS sin necesidad de herramientas propietarias.

El repositorio ocupa 0,3 GB y la licencia declarada es Apache-2.0, lo que facilita su adopcion tanto en investigacion como en productos comerciales. No se dispone de informacion publica sobre el tamano en parametros, la longitud de contexto ni los datos exactos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (TTS neuronal con difusion y discriminadores de estilo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados; no se documentan variantes) |
| Idiomas soportados | euskera (eu-ES) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (empaquetado para phoonnx) |
| Entrada de texto | fonemas ahotts en alfabeto IPA |
| Voces incluidas | 6 (antton/maider x happy/neutral/sad) |
| Tamano del repositorio | 0,3 GB |
| Libreria de inferencia | phoonnx |

## Arquitectura y entrenamiento

El modelo se basa en StyleTTS2, una arquitectura de sintesis de voz que combina un generador con decodificacion por difusion, un discriminador de estilo y un modelo de duracion para el alineamiento fonema-a-audio. StyleTTS2 se caracteriza por su capacidad de generar habla natural con control de prosodia y estilo, y en esta variante concreta se anade una dimension emocional que permite seleccionar entre estados happy, neutral y sad mediante la eleccion de la voz correspondiente.

El checkpoint original fue entrenado por HiTZ Center para euskera. La informacion proporcionada no detalla el numero de horas de audio, la composicion del dataset, ni si se emplearon tecnicas de RLHF o fine-tuning especifico para las emociones. El modelo empaquetado por Phoonnx mantiene los pesos del upstream y anade la infraestructura de inferencia ONNX y el front-end de texto: la normalizacion y la conversion a fonemas se delega en la libreria scriptconv, que usa el fonemizador AhoTTSPhonemizer para euskera (extra `scriptconv[eu]`). La entrada al modelo son fonemas en alfabeto IPA, no texto crudo.

## Capacidades

- Sintesis de voz en euskera (eu-ES) a partir de texto, con conversion automatica a fonemas IPA mediante AhoTTS.
- Control emocional explicito: tres estados (happy, neutral, sad) por cada uno de los dos hablantes (antton y maider).
- Multiples voces predefinidas: hitz/eu-antton-happy, hitz/eu-antton-neutral, hitz/eu-antton-sad, hitz/eu-maider-happy, hitz/eu-maider-neutral, hitz/eu-maider-sad.
- Generacion de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecucion sobre runtime ONNX, sin dependencia de frameworks de deep learning completos.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en euskera con OVOS/Mycroft: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz deseada en la configuracion y obtener respuestas habladas en euskera con el estado emocional adecuado al contexto de la interaccion.
- Lectura de contenido en euskera para accesibilidad: conversion de articulos, noticias o documentos a audio para personas con discapacidad visual o dificultades lectoras, usando la voz neutral como opcion por defecto.
- Interfaces conversacionales con matiz emocional: aplicaciones de atencion al cliente o companeros virtuales que alternan entre voz happy y neutral segun el tono del dialogo, mejorando la naturalidad percibida.
- Locucion automatizada de contenidos multimedia: generacion de narraciones para videos, podcasts o audiolibros en euskera, eligiendo la voz y emocion que mejor encajen con el guion.
- Prototipado de productos de voz para el mercado vasco: al ser Apache-2.0 y ONNX, permite integrar TTS en aplicaciones comerciales sin coste de licencia ni dependencia de APIs externas.
- Investigacion en sintesis de voz emocional: el modelo sirve como baseline reproducible para estudios sobre prosodia y emocion en lenguas de bajos recursos, comparando las seis voces disponibles.
- Sistemas de anuncios y senalizacion publica: generacion de mensajes de voz dinamicos en euskera para transporte, comercios o espacios publicos, con la ventaja de ejecutarse localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,3 GB, por lo que el modelo cabe holgadamente en GPUs de consumo y probablemente en CPU.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de memoria es suficiente por el tamano del artefacto; no se documentan requisitos minimos oficiales.
- Cabe en GPU de consumo: si, dado el reducido tamano del repositorio (0,3 GB en ONNX).
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, y runtime ONNX Runtime subyacente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Emocion | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx/styletts2-hitz-eu-emo-styletts2 | Euskera (eu-ES) | StyleTTS2 | Si (happy/neutral/sad) | Apache-2.0 | ONNX |
| HiTZ/StyleTTS2-eu_emo (upstream) | Euskera (eu-ES) | StyleTTS2 | Si | Apache-2.0 | Checkpoint original |
| Otros modelos StyleTTS2 de la coleccion Phoonnx | Multiples idiomas | StyleTTS2 | Segun variante | Apache-2.0 | ONNX |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre euskera (eu-ES); no es multilingue y no acepta texto en otros idiomas.
- Requiere un front-end especifico (AhoTTS mediante scriptconv) para convertir texto a fonemas IPA; no funciona con texto crudo sin ese paso.
- La salida emocional esta limitada a tres estados predefinidos y dos hablantes; no hay control continuo de emocion ni clonacion de voz.
- Riesgo de alucinacion o artefactos acusticos inherente a los modelos TTS, especialmente en entradas fuera de dominio, palabras extranas o puntuacion atipica.
- No se documentan sesgos de habla, acento o genero mas alla de los dos hablantes incluidos; la representacion de variedades dialectales del euskera no esta especificada.
- Aunque la licencia declarada es Apache-2.0, conviene verificar las condiciones del checkpoint upstream HiTZ/StyleTTS2-eu_emo antes de un uso comercial a gran escala.
- El modelo se distribuye como artefacto ONNX empaquetado para phoonnx; no se documentan conversiones a GGUF ni soporte en llama.cpp u otros runtimes.
- La fecha de creacion del repositorio (2026-11-14) y la ausencia de likes y documentacion de benchmarks sugieren un recurso reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-hitz-eu-emo-styletts2
- Modelo upstream: https://huggingface.co/HiTZ/StyleTTS2-eu_emo
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7

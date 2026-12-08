# Phoonnx/vits-ur_pk-aegis_female-medium-espeak

## Resumen

vits-ur_pk-aegis_female-medium-espeak es una voz de sintesis de voz (text-to-speech) en urdu de Pakistan (ur-PK) basada en la arquitectura VITS del ecosistema Piper. El modelo original fue entrenado por mahwizzzz y publicado en el repositorio rhasspy/piper-voices; TigreGotico Lda lo ha convertido a formato ONNX para su uso con la libreria phoonnx, sin modificar los pesos. La voz es femenina, de calidad media y de un unico hablante, con una frecuencia de muestreo de 22050 Hz.

El modelo resuelve la necesidad de sintesis de voz local y ligera para urdu, un idioma con escasa cobertura en sistemas TTS de codigo abierto. Su grafo ONNX ocupa 63,5 MB en fp32, lo que permite ejecucion en CPU sin GPU, con un factor de tiempo real (RTF) de 0,037 medido en un Intel Core i9-11900H. La entrada de texto se convierte a fonemas mediante espeak-ng (voz ur) en alfabeto IPA.

Es relevante para desarrolladores que construyen asistentes de voz, lectores de pantalla o sistemas de atencion automatizada en urdu dentro de entornos con recursos limitados, y para quienes integran TTS en el ecosistema OVOS/Mycroft mediante el plugin ovos-tts-plugin-phoonnx. La licencia MIT facilita su uso comercial, aunque la calidad medida (WER de 0,233 en fp32) la situa en un rango de calidad media, no de produccion de alta fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Piper), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de contexto) |
| Tipos de cuantizacion | fp32 (unica version publicada; int8 descartada por fallar el umbral de WER) |
| Idiomas soportados | ur-PK (urdu de Pakistan) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Frecuencia de muestreo | 22050 Hz |
| Hablantes | 1 (femenino) |
| Fonemizador | espeak-ng, voz ur, alfabeto IPA |
| Puntuacion entrenada | coma, punto, exclamacion, interrogacion, dos puntos, punto y coma |
| Tamano del grafo | 63,5 MB (fp32) |
| Pico de RSS | 259,4 MB |
| Modelo base | rhasspy/piper-voices (relacion: quantized) |
| Entrenador original | mahwizzzz |
| Conversion | TigreGotico Lda |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un predictor de duraciones, un flujo normalizador y un decodificador generativo basado en GAN, todo entrenado de forma conjunta. En el caso de Piper, la variante "medium" reduce el tamano del modelo a costa de calidad, lo que explica el grafo de 63,5 MB y el WER medido de 0,233. La entrada no es texto crudo sino fonemas IPA generados por espeak-ng con la voz ur, por lo que la calidad final depende de la precision del fonemizador.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card indica explicitamente "Training data: Not recorded upstream" y "Base model: Not recorded". Tampoco se documenta el checkpoint de entrenamiento, que no esta en este repositorio. La conversion a ONNX se realizo sin alterar los pesos, y la unica innovacion tecnica destacable es el pipeline de control de calidad: verificacion automatica mediante ASR (whisper-large-v3-turbo) sobre tres frases de FLORES-200 devtest, con umbral de WER que descarto la version int8 (diferencia de 0,067 frente al maximo permitido de 0,05).

## Capacidades

- Sintesis de voz a partir de texto en urdu (ur-PK) con salida WAV a 22050 Hz.
- Conversion de texto a fonemas IPA mediante espeak-ng (voz ur); requiere espeak-ng instalado o el puerto espyak incluido en phoonnx.
- Respeto de puntuacion de clausula (, . ! ? : ;) en la sintesis con phoonnx 1.96.1a1 y posteriores.
- Voz femenina unica, sin soporte de cambio de hablante ni de estilo.
- Ejecucion en CPU sin GPU, con RTF de 0,037 (mediana de 3 ejecuciones, 4 hilos) y pico de memoria de 259,4 MB.
- Integracion con OVOS/Mycroft mediante el plugin ovos-tts-plugin-phoonnx.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente un modelo TTS.
- Capacidad multilingue limitada a urdu; no se documenta soporte de otros idiomas.

## Casos de uso

- Asistentes de voz en urdu para OVOS/Mycroft: la voz se selecciona en mycroft.conf mediante el plugin ovos-tts-plugin-phoonnx y sintetiza respuestas del asistente en local, sin depender de servicios en la nube, gracias a su bajo consumo (259,4 MB de RSS).
- Lectores de pantalla y accesibilidad: conversion de texto en urdu a audio para usuarios con discapacidad visual, ejecutable en equipos sin GPU dedicada por su RTF de 0,037 en CPU.
- Sistemas de anuncios y avisos automatizados: generacion de mensajes hablados en urdu para transporte publico, comercios o edificios, donde la calidad media es suficiente y la licencia MIT permite uso comercial.
- Prototipado rapido de interfaces conversacionales en urdu: el modelo permite validar flujos de dialogo y pronunciacion antes de invertir en una voz de mayor calidad o en entrenamiento propio.
- Educacion y aprendizaje de urdu: sintesis de frases y vocabulario para aplicaciones de aprendizaje de idiomas, con control de la puntuacion para pausas naturales.
- Integracion en pipelines de CI/CD para pruebas de regresion de TTS: el modelo sirve como referencia estable (WER 0,233 en fp32) para comparar cambios en fonemizadores o en el codigo de sintesis.
- Despliegue en dispositivos de borde: el grafo de 63,5 MB y la ejecucion en CPU permiten embeber la voz en dispositivos con recursos limitados, como Raspberry Pi o mini-PC, para aplicaciones de domotica con voz en urdu.

## Benchmarks y rendimiento

Los unicos datos publicados son los de control de calidad del propio autor, medidos con ASR whisper-large-v3-turbo sobre tres frases de FLORES-200 devtest en un Intel Core i9-11900H a 2,50 GHz:

| Metrica | fp32 | int8 |
|---|---|---|
| Resultado de la verificacion | pasa | no publicada |
| WER | 0,233 | 0,300 |
| Caracteres por segundo | 12,4 a 13,4 | - |
| Longitud int8 / fp32 | - | 0,93 a 1,00 |
| Tamano del grafo | 63,5 MB | - |
| Pico de RSS | 259,4 MB | - |
| RTF (mediana de 3, 4 hilos) | 0,037 | - |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con un pico de memoria de 259,4 MB.
- GPU recomendadas: no aplica; cualquier GPU es innecesaria para este modelo.
- Cabe en cualquier equipo consumer: el grafo de 63,5 MB y el RSS de 259,4 MB permiten ejecucion en portatiles, mini-PC y dispositivos de borde.
- CPU de referencia: Intel Core i9-11900H a 2,50 GHz, con RTF de 0,037 usando 4 hilos (la sintesis tarda aproximadamente el 3,7 % de la duracion del audio generado).
- Opciones de despliegue: libreria phoonnx (pip install --pre phoonnx), plugin ovos-tts-plugin-phoonnx para OVOS/Mycroft, y ejecucion directa del grafo ONNX con ONNX Runtime.
- Dependencia obligatoria: espeak-ng instalado en el sistema (por ejemplo, apt install espeak-ng) o el puerto espyak incluido en phoonnx[espeak]; este ultimo puede pronunciar mal algunas palabras por diferencias foneticas.
- Latencia y throughput: no se publican valores absolutos de latencia; el RTF de 0,037 implica que un segundo de audio se genera en unos 37 ms en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano | Licencia | Calidad medida |
|---|---|---|---|---|---|
| vits-ur_pk-aegis_female-medium-espeak | VITS (Piper) ONNX | ur-PK | 63,5 MB | MIT | WER 0,233 (fp32) |
| Otras voces de rhasspy/piper-voices | VITS (Piper) | Multiples idiomas | Variable | MIT | no disponible en esta ficha |
| Modelos TTS multilingues de gran tamano (p. ej. familia XTTS) | no disponible | Multiples | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas concretas en la informacion proporcionada; la comparativa se limita a senalar que esta voz es una conversion ONNX de una voz Piper ya existente y que su principal diferencia frente a modelos TTS multilingues de gran tamano es el enfoque en un unico idioma con recursos minimos.

## Limitaciones y advertencias

- Calidad media: el WER de 0,233 en fp32 indica una tasa de error de transcripcion notable; no es adecuada para produccion de alta fidelidad sin revision humana.
- Dependencia del fonemizador: la calidad depende de espeak-ng; el uso del puerto espyak puede producir pronunciaciones incorrectas en algunas palabras.
- Sin version int8: la cuantizacion int8 fue descartada por superar el umbral de WER (diferencia de 0,067 frente al maximo de 0,05), por lo que no hay alternativa mas ligera publicada.
- Un solo hablante y un solo idioma: no soporta cambio de voz, estilo ni otros idiomas distintos del urdu de Pakistan.
- Sin datos de entrenamiento documentados: no se conoce la composicion del dataset, lo que impide evaluar sesgos de origen, acentos regionales o cobertura lexica.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar pronunciaciones erroneas o artefactos en palabras fuera del vocabulario o en texto sin puntuacion adecuada.
- Licencia MIT: permite uso comercial y modificacion, pero se exige atribucion a mahwizzzz como entrenador original de la voz.
- Verificacion limitada: el control de calidad se realizo sobre solo tres frases de FLORES-200 devtest, por lo que la cobertura de la evaluacion es reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ur_pk-aegis_female-medium-espeak
- Modelo original upstream: https://huggingface.co/rhasspy/piper-voices/tree/e9c8a39444359388adaa94255becb37a5a2b8e51/ur/ur_PK/aegis_female/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- TigreGotico: https://tigregotico.pt

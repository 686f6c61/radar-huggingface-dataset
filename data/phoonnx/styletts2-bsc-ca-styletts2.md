# Phoonnx/styletts2-bsc-ca-styletts2

## Resumen

StyleTTS2-ca-bsc_lt-espeak es un modelo de sintesis de voz (text-to-speech) en catalan empaquetado en formato ONNX por Phoonnx para su libreria de inferencia `phoonnx`. El modelo original procede de BSC-LT (Barcelona Supercomputing Center - Language Technologies), concretamente del modelo `BSC-LT/styletts2-catalan-multispeaker`, que Phoonnx ha convertido y redistribuido para su uso con su propia libreria de TTS basada en ONNX.

La arquitectura subyacente es StyleTTS2, un sistema de sintesis neuronal que combina un encoder de estilo con decodificacion adversaria para generar voz natural y permite clonacion de hablante a partir de audio de referencia. El modelo es multihablante: el paquete expone doce voces catalanas predefinidas (ca-bet, ca-eli, ca-eva, ca-jan, ca-mar, ca-ona, ca-pau, ca-pep, ca-pol, ca-styletts2, ca-teo, ca-uri). La entrada de texto se convierte a fonemas IPA mediante espeak-ng o el port espyak.

Es relevante para desarrolladores que necesiten sintesis de voz en catalan con despliegue ligero (ONNX, 0,8 GB de repositorio) e integracion en asistentes de voz como OVOS mediante el plugin `ovos-tts-plugin-phoonnx`. La licencia GPL-3.0 condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (sintesis de voz neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados) |
| Idiomas soportados | catalan (ca) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (libreria `phoonnx`) |

## Arquitectura y entrenamiento

StyleTTS2 es una arquitectura de sintesis de voz que emplea un encoder de texto y estilo junto con un decodificador generativo entrenado con objetivos adversarios, lo que le permite producir habla natural y realizar clonacion de hablante a partir de audio de referencia. El modelo original de BSC-LT es multihablante y esta entrenado para catalan. La entrada de texto no es caracteres crudos sino fonemas en alfabeto IPA generados por espeak-ng (o por el port espyak incluido en el extra `phoonnx[espeak]`).

No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, el numero de tokens ni si se aplicaron tecnicas de RLHF o ajuste por preferencias; estos datos no aparecen en la informacion proporcionada. El empaquetado de Phoonnx no modifica el entrenamiento del modelo, solo su formato de despliegue (ONNX) y su integracion con `scriptconv` para normalizacion de texto y fonemizacion.

## Capacidades

- Sintesis de voz en catalan a partir de texto, con salida en fichero WAV.
- Multihablante: doce voces catalanas predefinidas (ca-bet, ca-eli, ca-eva, ca-jan, ca-mar, ca-ona, ca-pau, ca-pep, ca-pol, ca-styletts2, ca-teo, ca-uri).
- Clonacion de hablante desde audio de referencia, segun indica la model card.
- Fonemizacion mediante espeak-ng (recomendado) o el port espyak; la model card advierte que algunos fonemas de espyak difieren y pueden producir palabras mal pronunciadas.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion y conversion de texto a traves de la libreria `scriptconv`.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo de sintesis de voz.

## Casos de uso

- Asistentes de voz en catalan sobre OVOS: se selecciona la voz en `mycroft.conf` con el modulo `ovos-tts-plugin-phoonnx` y el modelo sintetiza las respuestas del asistente en catalan sin depender de servicios en la nube.
- Lectura de contenido para accesibilidad: conversion de articulos, avisos o documentos a audio en catalan para personas con discapacidad visual, usando la API `synthesize_wav` sobre frases individuales.
- Audiolibros y narracion automatizada: el caracter multihablante permite alternar entre las doce voces para distintos personajes o secciones de un texto.
- Generacion de avisos y locuciones para sistemas de megafonia o transporte publico en catalan, donde se requiere una voz consistente y predecible.
- Prototipado de interfaces conversacionales en catalan: integracion en pipelines Python mediante `TTSModelManager` para pruebas de UX de voz antes de invertir en un servicio TTS comercial.
- Clonacion de voz para demos personalizadas: a partir de un audio de referencia se puede generar una voz concreta para presentaciones o contenidos de marca, siempre dentro de los terminos de la GPL-3.0.
- Investigacion en sintesis de voz en lenguas minoritarias: sirve como linea base reproducible en ONNX para comparar con otros sistemas TTS en catalan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,8 GB, por lo que la huella en memoria es moderada y compatible con GPU de gama media.
- GPU recomendadas: no se especifican en la model card. Por el tamano del paquete, es razonable esperar ejecucion en GPU consumer, aunque no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: probablemente si, dado el tamano del repositorio, pero no confirmado por el autor.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecucion ONNX Runtime subyacente. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/styletts2-bsc-ca-styletts2 | StyleTTS2 | Catalan | GPL-3.0 | ONNX | Hugging Face |
| BSC-LT/styletts2-catalan-multispeaker | StyleTTS2 | Catalan | GPL-3.0 | no disponible | Hugging Face |
| Otros modelos StyleTTS2 de la coleccion Phoonnx | StyleTTS2 | Segun modelo | Segun modelo | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) en la informacion proporcionada, por lo que la comparacion se limita a parametros estructurales y de licencia.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso en productos propietarios o servicios cerrados puede quedar condicionado por las obligaciones de copyleft de esta licencia; conviene revisarlo con asesoria legal antes de produccion.
- Dependencia de espeak-ng: si se usa el port espyak en lugar de espeak-ng, la model card advierte que algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Solo catalan: no hay soporte multilingue declarado; el campo de idiomas de Hugging Face figura como no disponible, aunque la model card indica `ca`.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede producir prosodia incorrecta, omisiones o artefactos en textos con abreviaturas, numeros o nombres propios no cubiertos por la normalizacion de `scriptconv`.
- Sin datos de sesgo: no se documentan sesgos de voz, acento o genero en la informacion disponible.
- Entrada por frase: el modelo no maneja contexto largo; el texto debe trocearse y sintetizarse por fragmentos.
- Modelo empaquetado por un tercero (Phoonnx) sobre el original de BSC-LT: la calidad final depende del proceso de exportacion a ONNX, no documentado en detalle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-bsc-ca-styletts2
- Modelo original: https://huggingface.co/BSC-LT/styletts2-catalan-multispeaker
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7

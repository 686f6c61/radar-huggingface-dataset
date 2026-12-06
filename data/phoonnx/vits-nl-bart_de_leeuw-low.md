# Phoonnx/vits-nl-bart_de_leeuw-low

## Resumen

vits-nl-bart_de_leeuw-low es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su suite de voces Mimic 3 y empaquetado por Phoonnx en formato ONNX para su libreria de TTS. El modelo genera audio a partir de texto en neerlandes (nl), tomando como entrada fonemas IPA producidos por el fonemizador gruut. Su identificador interno en el ecosistema phoonnx es `mimic3/nl/bart-de-leeuw_low`.

El modelo resuelve el problema de la sintesis de voz local y ligera para una unica voz en neerlandes. Al tratarse de una variante "low" del catalogo de Mycroft, esta pensada para entornos con recursos limitados, como asistentes de voz embebidos, sistemas OVOS o aplicaciones de escritorio que necesitan TTS sin depender de servicios en la nube. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma su orientacion a despliegues ligeros.

Su relevancia actual radica en que forma parte del ecosistema phoonnx/OVOS, una alternativa open source a los servicios comerciales de sintesis de voz. La licencia CC-BY-SA-4.0 permite uso comercial con atribucion y compartir igual, y el formato ONNX facilita la inferencia en CPU sin necesidad de GPU. No obstante, la informacion publica disponible es muy limitada: no se detallan parametros, contexto (no aplica a TTS) ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; variante "low" del catalogo original) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |
| Autor original | Mycroft AI |
| Empaquetado | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento. Genera audio directamente a partir de fonemas sin necesidad de un vocoder separado, lo que simplifica el pipeline de inferencia. En este caso, la entrada no es texto crudo sino fonemas IPA generados por el fonemizador gruut, que phoonnx invoca a traves de la libreria scriptconv.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF o ajuste fino. El modelo original procede del repositorio MycroftAI/mimic3-voices, en la ruta `voices/nl/bart-de-leeuw_low`, y Phoonnx lo ha convertido a ONNX para su uso con su libreria. La etiqueta "low" indica una variante de menor calidad o menor coste computacional dentro del catalogo de voces de Mimic 3, aunque no se especifican los detalles tecnicos de esa distincion.

## Capacidades

- Sintesis de voz (text-to-speech) en neerlandes a partir de texto escrito.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generacion de audio en formato WAV a traves de la API `synthesize_wav` de phoonnx.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`), seleccionable en `mycroft.conf`.
- Inferencia en CPU mediante ONNX, sin requerir GPU.
- Uso como voz unica (`mimic3/nl/bart-de-leeuw_low`) dentro del gestor de voces de phoonnx.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz embebidos en OVOS: el modelo se integra como plugin de TTS y permite que un asistente local responda en neerlandes sin enviar texto a servicios en la nube, gracias a su inferencia ONNX en CPU.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: se puede invocar `synthesize_wav` para convertir mensajes de sistema en audio, con un coste de almacenamiento de solo 0,1 GB.
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz en neerlandes para lectores de pantalla o aplicaciones de lectura, al poder ejecutarse localmente y sin latencia de red.
- Sistemas de informacion publica en kioscos o paneles: generacion de anuncios hablados en neerlandes en dispositivos con recursos limitados, aprovechando la variante "low" para hardware modesto.
- Prototipado de interfaces conversacionales: al ser un modelo pequeno y de licencia abierta, sirve para validar flujos de voz en neerlandes antes de invertir en voces comerciales de mayor calidad.
- Educacion y aprendizaje de idiomas: reproduccion de frases en neerlandes para ejercicios de pronunciacion, integrada en aplicaciones de escritorio mediante la API de phoonnx.
- Automatizacion de contenidos en pipelines de audio: conversion por lotes de textos a WAV en scripts Python usando el gestor de voces de phoonnx.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso de ejecucion en CPU; el repositorio ocupa ~0,1 GB, por lo que la memoria necesaria es muy reducida.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de ~0,1 GB, no requiere GPU y puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, aunque no es necesario; cualquier GPU moderna puede ejecutarlo, pero el diseno esta orientado a CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| vits-nl-bart_de_leeuw-low (este) | VITS | nl | ~0,1 GB | CC-BY-SA-4.0 | ONNX | Variante "low" de Mycroft, empaquetada por Phoonnx |
| Otras voces Mimic 3 nl | VITS | nl | no disponible | CC-BY-SA-4.0 | ONNX | Mismo catalogo MycroftAI/mimic3-voices |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | variable | variable | ONNX | Coleccion completa en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales y de licencia.

## Limitaciones y advertencias

- Modelo unicamente en neerlandes; no soporta otros idiomas.
- No se han publicado datos sobre sesgos del dataset de entrenamiento ni sobre la calidad de la voz en distintos registros.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero la sintesis puede producir pronunciaciones incorrectas en palabras fuera del vocabulario o nombres propios.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir igual: cualquier obra derivada debe distribuirse bajo la misma licencia, lo que puede ser restrictivo para productos comerciales cerrados.
- La variante "low" implica menor calidad de audio que las variantes de mayor coste del catalogo de Mycroft; no se especifica la diferencia exacta.
- Dependencia del fonemizador gruut y de la libreria scriptconv para la conversion de texto a fonemas; errores en esa etapa afectan directamente a la sintesis.
- No hay informacion sobre el numero de parametros ni sobre el rendimiento objetivo, lo que dificulta estimar la calidad frente a alternativas.
- El pipeline esta marcado como text-to-speech, pero no se documentan metricas de naturalidad (MOS) ni de inteligibilidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Phoonnx/vits-nl-bart_de_leeuw-low)
- [Repositorio original MycroftAI/mimic3-voices (voz bart-de-leeuw_low)](https://github.com/MycroftAI/mimic3-voices/tree/master/voices/nl/bart-de-leeuw_low)
- [Coleccion VITS de Phoonnx en Hugging Face](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)

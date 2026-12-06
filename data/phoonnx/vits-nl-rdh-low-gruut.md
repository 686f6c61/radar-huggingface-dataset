# Phoonnx/vits-nl-rdh-low-gruut

## Resumen

vits-nl-rdh-low-gruut es un modelo de sintesis de voz (text-to-speech) en neerlandes basado en la arquitectura VITS, originalmente desarrollado por Mycroft AI dentro del proyecto mimic3-voices y empaquetado por Phoonnx para su uso con la libreria ONNX phoonnx. El modelo convierte texto en neerlandes, previamente fonemizado con gruut en alfabeto IPA, en audio sintetizado. Su identificador interno en phoonnx es `mimic3/nl/rdh_low`, lo que indica una variante de calidad baja ("low") del conjunto de voces neerlandesas de Mycroft.

El modelo resuelve el problema de la sintesis de voz offline y ligera para aplicaciones de asistencia por voz, especialmente en el ecosistema OVOS (Open Voice OS), donde se integra mediante el plugin `ovos-tts-plugin-phoonnx`. Al estar empaquetado en formato ONNX y con un tamano de repositorio de solo 0,1 GB, esta pensado para despliegues con recursos limitados, como dispositivos embebidos o asistentes de voz locales.

La relevancia actual del modelo es acotada: se trata de una voz heredada de Mycroft AI reempaquetada, con 104 descargas y sin likes en Hugging Face, y su utilidad principal radica en su integracion con el stack phoonnx/OVOS mas que en innovaciones tecnicas propias. La informacion disponible sobre parametros, contexto y datos de entrenamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo condicional de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. VITS es conocida por generar audio de forma directa desde fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino especifico. El modelo original procede del repositorio MycroftAI/mimic3-voices (voz `nl/rdh_low`), y la version de Phoonnx es un reempaquetado en ONNX para su ejecucion con la libreria phoonnx. La entrada de texto se procesa mediante `GruutPhonemizer` de `scriptconv.phonemizers.mul`, que normaliza el texto y lo convierte a fonemas gruut en alfabeto IPA.

## Capacidades

- Sintesis de voz (text-to-speech) en neerlandes a partir de texto escrito.
- Fonemizacion de entrada mediante gruut en alfabeto IPA.
- Generacion de audio en formato WAV a traves de la API `synthesize_wav` de phoonnx.
- Integracion como plugin de TTS en el ecosistema OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecucion local y offline mediante ONNX.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de vision, audio de entrada ni modo de razonamiento.
- Capacidad multilingue limitada exclusivamente al neerlandes.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona en `mycroft.conf` como modulo TTS y proporciona respuestas habladas en neerlandes sin conexion a internet, adecuado por su bajo peso (0,1 GB) y formato ONNX.
- Lectura de notificaciones y alertas en dispositivos embebidos: al ser una voz "low" de baja carga computacional, puede sintetizar mensajes cortos en tiempo real en hardware modesto.
- Accesibilidad para personas con discapacidad visual: conversion de texto en neerlandes a audio para lectores de pantalla en entornos de escritorio o moviles con recursos limitados.
- Automatizacion del hogar: respuestas habladas en neerlandes para asistentes de domotica que requieran un TTS ligero y local.
- Pruebas y desarrollo de pipelines TTS: util como voz de referencia para validar la integracion de phoonnx y scriptconv antes de migrar a voces de mayor calidad.
- Generacion de audio para prototipos de interfaces conversacionales: permite iterar rapidamente en demos en neerlandes sin depender de servicios en la nube.
- Kioscos o terminales de informacion publica: anuncios pregrabados dinamicamente en neerlandes con bajo consumo de recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,1 GB, por lo que el modelo cabe holgadamente en memoria de cualquier GPU consumer.
- GPU recomendadas: no se especifican; por su tamano, cualquier GPU con al menos 1-2 GB de memoria libre es suficiente, incluidas GTX 1050, RTX 3050 o superiores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecucion ONNX Runtime. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-nl-rdh-low-gruut | VITS | nl | CC-BY-SA-4.0 | ONNX | Hugging Face (Phoonnx) |
| Otras voces mimic3 nl (Mycroft AI) | VITS | nl | CC-BY-SA-4.0 | varios | GitHub MycroftAI/mimic3-voices |
| Otras voces de la coleccion VITS de Phoonnx | VITS | varios | segun modelo | ONNX | Hugging Face (coleccion VITS) |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo unicamente en neerlandes; no soporta otros idiomas.
- Variante "low" de calidad, pensada para recursos limitados; la fidelidad y naturalidad del audio sera inferior a voces de mayor calidad.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling.
- Riesgo de errores de pronunciacion en palabras fuera del vocabulario o en neologismos, dependiente de la fonemizacion de gruut.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial y la distribucion de audios generados.
- La informacion sobre entrenamiento, parametros y benchmarks es muy escasa, lo que dificulta evaluar su calidad de forma objetiva.
- Proyecto heredado de Mycroft AI y reempaquetado; el mantenimiento depende de Phoonnx y del ecosistema OVOS.
- No se han publicado evaluaciones formales de sesgo ni de robustez en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-nl-rdh-low-gruut
- Repositorio upstream (Mycroft AI): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/nl/rdh_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65

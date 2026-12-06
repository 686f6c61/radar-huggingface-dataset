# Phoonnx/mixertts-ar-mixer128

## Resumen

mixertts-ar-mixer128 es un modelo de sintesis de voz (text-to-speech) para arabe, empaquetado por Phoonnx a partir del modelo original de nipponjo (tts-arabic-onnx). El modelo emplea la arquitectura MixerTTS y se distribuye en formato ONNX, lo que permite su ejecucion en entornos de inferencia ligeros sin dependencias de frameworks de deep learning pesados. Esta pensado para integrarse en la libreria phoonnx y en el ecosistema OVOS (Open Voice OS) mediante el plugin ovos-tts-plugin-phoonnx.

El modelo no genera audio directamente: produce un espectrograma que posteriormente es convertido a onda de audio por el vocoder hifigan-ar-nipponjo, descargado automaticamente por phoonnx junto con la voz. La entrada de texto no es texto plano en arabe estandar, sino fonemas en el alfabeto Buckwalter producidos por el fonemizador MantoqPhonemizer del paquete scriptconv_nonfree, lo que condiciona tanto el pipeline de uso como las dependencias de instalacion.

La relevancia de este modelo es acotada pero practica: cubre el hueco de TTS en arabe dentro del ecosistema phoonnx/OVOS con un artefacto ONNX de repo practicamente vacio (0.0 GB reportados) y 83 descargas. No hay datos publicados de tamano de parametros, contexto ni benchmarks, y la licencia figura como "other" sin texto registrado, lo que exige verificar la licencia upstream antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixerTTS (modelo acustico) + vocoder HiFi-GAN (hifigan-ar-nipponjo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica en TTS; la unidad de entrada es la frase a sintetizar) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | arabe (ar) |
| Licencia | other (sin texto de licencia registrado; verificar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas mantoq en alfabeto Buckwalter |
| Vocoder | hifigan-ar-nipponjo |
| Libreria | phoonnx |
| Autor original | nipponjo |
| Repo | 0.0 GB reportados, 83 descargas, 0 likes |

## Arquitectura y entrenamiento

MixerTTS es una arquitectura de sintesis de voz basada en mezcla de expertos o mezcla de capas (mixer) aplicada al modelado acustico, que transforma secuencias de fonemas en representaciones espectrales. En este caso concreto, el modelo empaquetado es un artefacto ONNX derivado de nipponjo/tts-arabic-onnx; la model card no documenta el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens de audio ni si se emplearon tecnicas de alineamiento forzado, RLHF o ajuste fino perceptual. Tampoco se detalla la innovacion concreta del bloque mixer ni la configuracion de atencion.

El pipeline completo consta de dos etapas: el modelo acustico MixerTTS genera un espectrograma a partir de fonemas mantoq, y el vocoder HiFi-GAN (hifigan-ar-nipponjo) convierte ese espectrograma en audio muestreado. La normalizacion de texto y la conversion a fonemas las realiza scriptconv mediante MantoqPhonemizer, incluido en el extra scriptconv[ar-phonemizers]. No hay informacion sobre tasa de muestreo de salida, tamano de ventana ni configuracion de entrenamiento del vocoder.

## Capacidades

- Sintesis de voz en arabe a partir de texto normalizado y convertido a fonemas mantoq en alfabeto Buckwalter.
- Generacion de espectrogramas mediante el modelo acustico MixerTTS y conversion a audio mediante vocoder HiFi-GAN.
- Integracion nativa con la libreria phoonnx en Python mediante TTSModelManager y la API voice.synthesize_wav.
- Integracion con OVOS a traves del plugin ovos-tts-plugin-phoonnx, configurable en mycroft.conf.
- Gestion de voces multiples dentro de phoonnx (merge_default_voices y seleccion por identificador de voz).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un modelo TTS.
- No se documentan capacidades multilingues: el unico idioma declarado es ar.

## Casos de uso

- Asistentes de voz en arabe sobre OVOS: el modelo se selecciona como voz en mycroft.conf y sintetiza las respuestas del asistente en tiempo de ejecucion, con el vocoder descargado automaticamente por phoonnx.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o domotica: la API synthesize_wav permite volcar el audio a un fichero WAV que se reproduce en el cliente, adecuado para mensajes cortos en arabe.
- Accesibilidad para personas con discapacidad visual: conversion de texto en arabe a voz para lectores de pantalla o interfaces de linea de comandos, aprovechando la integracion ligera vía ONNX.
- Prototipado rapido de interfaces conversacionales en arabe: al instalarse con pip install --pre phoonnx y el extra de fonemizadores, permite validar flujos TTS sin montar infraestructura de GPU ni servidores de inferencia.
- Generacion de audiolibros o contenido narrado de frases sueltas: el pipeline texto-fonema-espectrograma-audio es apropiado para sintesis por lotes de oraciones independientes.
- Pruebas de regresion de calidad TTS en arabe dentro de pipelines de CI: al ser un artefacto ONNX determinista y pequeno, se puede invocar en tests automatizados que comparan la salida espectral o el WAV generado.
- Evaluacion comparativa de vocoders: al estar el vocoder desacoplado del modelo acustico, permite sustituir hifigan-ar-nipponjo por otros vocoders compatibles para medir diferencias de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas MOS, MCD, WER de sintesis ni comparaciones objetivas con otros sistemas TTS en arabe.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un artefacto ONNX de repo reportado como 0.0 GB, es probable que quepa en CPU y en GPUs de gama baja, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. Por el formato ONNX, puede ejecutarse en CPU con ONNX Runtime y potencialmente en GPU con los execution providers correspondientes.
- Cabe en GPU de consumo: no confirmado, pero el tamano reportado del repo sugiere que si; verificar con el artefacto real descargado.
- Opciones de despliegue: phoonnx (Python) y OVOS mediante ovos-tts-plugin-phoonnx; al ser ONNX, tambien podria ejecutarse con ONNX Runtime de forma directa, aunque no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/mixertts-ar-mixer128 | ar | MixerTTS + HiFi-GAN | ONNX | other (sin texto) | Hugging Face, 83 descargas |
| nipponjo/tts-arabic-onnx (upstream) | ar | TTS arabe ONNX | ONNX | no disponible | Hugging Face |
| Otros modelos MixerTTS de la coleccion Phoonnx | varios | MixerTTS | ONNX | other | Hugging Face (coleccion mixertts) |

No se dispone de datos de parametros, contexto ni rendimiento de las alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Licencia "other" sin texto registrado: es imprescindible verificar la licencia del modelo upstream nipponjo/tts-arabic-onnx antes de cualquier uso comercial o redistribucion.
- Dependencia de un fonemizador no libre: MantoqPhonemizer se distribuye en scriptconv_nonfree mediante el extra scriptconv[ar-phonemizers], lo que puede condicionar el uso comercial.
- Entrada restringida a fonemas mantoq en alfabeto Buckwalter: no acepta texto arabe plano directamente; requiere el pipeline de normalizacion de scriptconv.
- Unico idioma soportado: arabe; no hay soporte multilingue declarado.
- Sin datos de sesgos, calidad subjetiva ni robustez ante texto ruidoso, dialectos o transliteraciones.
- Riesgo de alucinacion acustica: como todo TTS, puede producir pronunciaciones incorrectas o artefactos ante fonemas fuera de distribucion.
- Repo reportado como 0.0 GB y 0 likes: senal de empaquetado reciente o incompleto; conviene validar la integridad del artefacto descargado.
- No hay informacion sobre tasa de muestreo, latencia ni comportamiento en produccion; se recomienda evaluacion propia antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/mixertts-ar-mixer128
- Modelo upstream: https://huggingface.co/nipponjo/tts-arabic-onnx
- Vocoder: https://huggingface.co/Phoonnx/hifigan-ar-nipponjo
- Coleccion MixerTTS: https://huggingface.co/collections/Phoonnx/mixertts-6af8ea927256661d4786e3a8
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv

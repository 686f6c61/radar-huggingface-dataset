# Phoonnx/vits-af_za-google_nwu-low

## Resumen

vits-af_za-google_nwu-low es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI y empaquetado por Phoonnx para su libreria de inferencia ONNX. Convierte texto en afrikaans (variante af-ZA) a audio inteligible a partir de fonemas generados con espeak-ng en alfabeto IPA. El modelo forma parte del catalogo de voces de Mimic 3, el motor TTS de codigo abierto de Mycroft, y aqui se distribuye como pesos ONNX listos para ejecutarse en Python o en el asistente OVOS.

Se trata de un modelo compacto orientado a sintesis de voz de baja latencia, sin parametros publicados ni ventana de contexto en el sentido de los LLM (el texto de entrada se procesa por frases). Su relevancia actual radica en que permite anadir una voz en afrikaans a pipelines de asistentes de voz autoalojados sin depender de servicios en la nube, con un peso de repositorio de 0,1 GB y licencia CC-BY-SA-4.0.

La ficha describe las caracteristicas tecnicas disponibles en la informacion publicada; los datos no documentados por el autor se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (sintesis por frases; sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (el sufijo "low" indica una variante de calidad reducida del voice pack original) |
| Idiomas soportados | af-ZA (afrikaans) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (alfabeto IPA) |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python y OVOS) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un encoder de texto, un prior variacional, un decoder generativo y un discriminador adversarial en el entrenamiento, con alineamiento monotono aprendido (MAS) para alinear fonemas y audio sin necesidad de anotaciones a nivel de fotograma. El resultado es un modelo que genera waveforms directamente a partir de la secuencia de fonemas, sin vocoder externo separado.

Este checkpoint concreto procede del voice pack `af_ZA/google-nwu_low` de Mycroft AI, empaquetado por Phoonnx para su ejecucion en ONNX. La informacion disponible no detalla el numero de horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning posterior; estos datos figuran como no disponibles. El front-end de texto lo aporta la libreria scriptconv, que normaliza el texto y lo convierte a fonemas espeak mediante `EspeakPhonemizer`.

## Capacidades

- Sintesis de voz en afrikaans (af-ZA) a partir de texto plano.
- Generacion de audio WAV mediante la API `synthesize_wav` de phoonnx.
- Conversion de texto a fonemas IPA con espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Integracion con el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js con entrada espeak o Unicode.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz autoalojados en afrikaans: el modelo se integra en OVOS como modulo TTS y permite respuestas habladas sin enviar texto a servicios externos, gracias a su ejecucion local en ONNX.
- Lectura de notificaciones y alertas: con 0,1 GB de pesos, cabe en dispositivos de bajos recursos y puede sintetizar mensajes cortos en tiempo real.
- Accesibilidad para hablantes de afrikaans: conversion de articulos o documentos a audio para usuarios con discapacidad visual, procesando el texto por frases.
- Sistemas de megafonia o anuncios automatizados: generacion de locuciones pregrabadas en lote para transporte publico o comercios.
- Prototipado de interfaces conversacionales: permite validar flujos de voz en afrikaans antes de invertir en voces comerciales de mayor calidad.
- Educacion de idiomas: sintesis de frases de ejemplo en afrikaans para materiales de aprendizaje, con pronunciacion basada en fonemas IPA.
- Pruebas de regresion en pipelines TTS: al ser un modelo pequeno y determinista en su configuracion, sirve como referencia para comparar cambios en el front-end de fonemizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del repositorio (0,1 GB) se espera que la inferencia quepa holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1 GB de memoria, aunque no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), OVOS con `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador, ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-af_za-google_nwu-low | VITS | af-ZA | 0,1 GB (repo) | CC-BY-SA-4.0 | ONNX |
| Otras voces Mimic 3 (p. ej. en_UK, es_ES) | VITS | varios | variable | CC-BY-SA-4.0 | ONNX |
| Piper (voces comunitarias) | VITS | varios | variable | MIT / otras | ONNX |

La informacion disponible no incluye comparativas de calidad (MOS) ni de rendimiento frente a alternativas. Las demas voces del catalogo phoonnx comparten arquitectura y licencia, por lo que la eleccion depende del idioma y la calidad deseada.

## Limitaciones y advertencias

- Solo soporta afrikaans (af-ZA); el texto en otros idiomas producira una pronunciacion incorrecta.
- La variante "low" implica una calidad de audio reducida frente a versiones de mayor fidelidad del mismo voice pack.
- El uso de espyak en lugar de espeak-ng puede provocar errores de pronunciacion en algunas palabras, segun advierte la model card.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar artefactos o pronunciaciones erroneas en textos con nombres propios, siglas o numeros.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial.
- No hay datos publicados sobre sesgos de generacion (por ejemplo, en voces o acentos) ni sobre el dataset de entrenamiento.
- Sin benchmarks ni evaluaciones de calidad publicadas; la idoneidad para produccion debe validarse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-af_za-google_nwu-low
- Voice pack original de Mycroft AI: https://github.com/MycroftAI/mimic3-voices/tree/master/voices/af_ZA/google-nwu_low
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js (navegador): https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65

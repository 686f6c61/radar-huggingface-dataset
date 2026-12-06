# Phoonnx/glowtts-en_us-blizzard_lessac

## Resumen

GlowTTS en_us_blizzard_lessac es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy como parte del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su uso con la libreria de inferencia phoonnx. El modelo convierte texto en ingles estadounidense, previamente fonemizado con gruut, en un espectrograma que posteriormente se transforma en audio mediante el vocoder HiFi-GAN multi-VCTK small. Se trata de un modelo compacto (el repositorio ocupa aproximadamente 0,1 GB) orientado a sintesis de voz local y de baja latencia.

La relevancia de este modelo radica en su empaquetado ONNX, que permite ejecutar la sintesis sin depender de PyTorch en tiempo de inferencia y facilita su integracion en entornos embebidos, asistentes de voz y sistemas OVOS (Open Voice OS). Forma parte de una coleccion de voces Glow-TTS reempaquetadas por Phoonnx a partir de los lanzamientos originales de Larynx v1.0.

El modelo esta entrenado sobre el corpus Blizzard Lessac, una voz femenina en ingles estadounidense ampliamente utilizada en investigacion de sintesis de voz. Su licencia no esta registrada en la model card, por lo que el uso comercial requiere verificar los terminos del lanzamiento original de Rhasspy/Larynx.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flow-based, no autorregresiva) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por frase, sin ventana definida) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; verificar upstream) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en flujos normalizantes (normalizing flows) que mapea una secuencia de fonemas a un espectrograma mel de forma no autorregresiva. A diferencia de los modelos TTS autorregresivos como Tacotron 2, Glow-TTS utiliza un mecanismo de alineamiento monotono (monotonic alignment search) que aprende la correspondencia entre fonemas y frames de audio sin necesidad de alineamientos externos, lo que acelera la inferencia y mejora la estabilidad. La arquitectura combina un encoder de texto, un bloque de flujos invertibles y una capa de proyeccion al espacio mel.

El modelo fue entrenado por Rhasspy sobre el corpus Blizzard Lessac, una voz femenina en ingles estadounidense. No se dispone en la informacion proporcionada del numero de horas de audio, tokens de entrenamiento ni detalles sobre el proceso de optimizacion (RLHF, DPO u otros). La innovacion principal de este empaquetado es la conversion a ONNX y la integracion con la libreria phoonnx y el fonemizador gruut, que permite ejecutar el pipeline completo de TTS (normalizacion de texto, fonemizacion, sintesis de espectrograma y vocoder) fuera de PyTorch.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense.
- Conversion de texto a fonemas IPA mediante gruut (GruutPhonemizer de scriptconv).
- Generacion de espectrogramas mel que se convierten en audio con el vocoder HiFi-GAN multi-VCTK small.
- Ejecucion en ONNX Runtime, sin dependencia de PyTorch en inferencia.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Salida directa a fichero WAV mediante la API synthesize_wav de phoonnx.
- No soporta tool calling, function calling, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en OVOS o en un asistente domestico para convertir respuestas de texto en audio en tiempo real, gracias a su tamano reducido y a la inferencia ONNX sin PyTorch.
- Lectura de notificaciones y alertas: en sistemas embebidos o Raspberry Pi, el modelo sintetiza mensajes cortos en ingles con baja huella de memoria (~0,1 GB de pesos), adecuado para anuncios de sistema.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual en aplicaciones de escritorio, usando la API de phoonnx para generar WAV por frase.
- Pruebas de integracion continua de pipelines TTS: al ser un modelo ONNX deterministico y ligero, sirve como voz de referencia en tests automatizados de sistemas de sintesis.
- Generacion de audiolibros o contenido narrado en ingles: sintesis por frases con el fonemizador gruut para producir narraciones de forma por lotes.
- Prototipado de interfaces conversacionales: permite validar rapidamente el flujo texto-fonema-espectrograma-audio antes de migrar a modelos TTS de mayor calidad.
- Investigacion en sintesis de voz: referencia reproducible de Glow-TTS sobre Blizzard Lessac para comparativas de vocoders o fonemizadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa ~0,1 GB, por lo que la huella de memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX pequeno, puede ejecutarse en CPU y en GPU consumer de gama baja.
- Cabe en GPU consumer: si, en cualquier GPU con suficiente memoria para ONNX Runtime (practicamente todas las RTX y muchas integradas).
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin ovos-tts-plugin-phoonnx para OVOS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| Phoonnx/glowtts-en_us-blizzard_lessac | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | entrada por frase |
| Rhasspy Larynx (upstream) | Glow-TTS + vocoder | multi-idioma | PyTorch/TFLite | segun Larynx | entrada por frase |
| Otras voces Glow-TTS de la coleccion Phoonnx | Glow-TTS + HiFi-GAN | varios | ONNX | other | entrada por frase |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- No hay licencia registrada en la model card; el uso comercial requiere verificar los terminos del lanzamiento original de Rhasspy/Larynx antes de desplegarlo en produccion.
- La calidad de sintesis depende del fonemizador gruut; entradas fuera de vocabulario o con caracteres no normalizados pueden producir pronunciaciones incorrectas.
- Modelo de voz unica (Blizzard Lessac); no permite cambio de hablante ni clonacion de voz.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling.
- Riesgo de artefactos acusticos en frases muy largas o con puntuacion atipica; se recomienda sintetizar por frases.
- El vocoder asociado (hifigan-multi-vctk-small) se descarga junto con la voz; su calidad condiciona el resultado final.
- No se documentan procesos de mitigacion de sesgos ni evaluaciones de equidad; al ser una voz sintetica unica, el sesgo principal es de cobertura linguistica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-blizzard_lessac
- Upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_blizzard_lessac-glow_tts.tar.gz
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small

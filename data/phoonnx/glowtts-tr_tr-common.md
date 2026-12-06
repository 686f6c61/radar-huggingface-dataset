# Phoonnx/glowtts-tr_tr-common

## Resumen

GlowTTS-tr_tr-common es un modelo de sintesis de voz (text-to-speech) para turco de Turquia (tr-TR), desarrollado originalmente por Coqui a partir del corpus Common Voice y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. Se trata de una adaptacion del modelo oficial `tts_models--tr--common-voice--glow-tts` publicado en el release v0.6.1 de Coqui TTS, por lo que no es un entrenamiento nuevo sino una conversion y empaquetado del checkpoint original.

El modelo emplea la arquitectura Glow-TTS, un modelo de sintesis no autorregresivo basado en normalizing flows que genera espectrogramas mel a partir de texto, que despues son convertidos a audio por el vocoder HiFi-GAN `hifigan-tr_tr-common`. La entrada de texto es a nivel de caracteres (graphemes), sin fonemizacion basada en diccionario, gestionada por la libreria scriptconv del ecosistema phoonnx.

Su relevancia actual es practica: ofrece una via ligera (repositorio de 0,1 GB) y con licencia MIT para incorporar sintesis de voz en turco en aplicaciones Python y en el asistente OVOS, sin depender del stack original de Coqui TTS. El modelo esta orientado a un unico idioma y a una unica voz, lo que limita su alcance pero simplifica su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flows, no autorregresivo) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada a nivel de caracteres, sin ventana definida) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | turco de Turquia (tr-TR) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz no autorregresivo que combina normalizing flows con un alineamiento monotono latente para transformar secuencias de texto en espectrogramas mel. Al ser no autorregresivo, la generacion es paralela y por tanto mas rapida que en modelos tipo Tacotron, a costa de una expresividad prosodica mas limitada. La entrada es a nivel de caracteres (graphemes), gestionada por `GraphemePhonemizer` de scriptconv, sin conversion a fonemas mediante diccionario.

El entrenamiento original fue realizado por Coqui sobre el corpus Common Voice en turco, segun indica el nombre del checkpoint upstream. No se dispone en la informacion proporcionada de datos sobre numero de tokens, horas de audio, composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning adicional. El empaquetado por Phoonnx consiste en la conversion del checkpoint a ONNX y su integracion con el vocoder HiFi-GAN `hifigan-tr_tr-common`, que phoonnx descarga automaticamente junto con la voz.

## Capacidades

- Sintesis de voz a partir de texto en turco de Turquia, con salida en formato WAV.
- Generacion de espectrogramas mel mediante Glow-TTS y conversion a audio mediante el vocoder HiFi-GAN asociado.
- Entrada de texto a nivel de caracteres (graphemes), con normalizacion previa por scriptconv.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Una unica voz predefinida: `coqui-tr-common-voice-glow-tts`.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en turco sobre OVOS: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz en `mycroft.conf` y sintetizar respuestas del asistente sin infraestructura adicional.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o moviles en turco: el modelo convierte cadenas cortas en WAV de forma local, sin llamadas a servicios en la nube.
- Accesibilidad para personas con discapacidad visual: lectura de contenido textual en turco dentro de aplicaciones Python, con un repositorio de solo 0,1 GB que facilita su empaquetado.
- Generacion de audio para prototipos y demos: al ser un modelo ligero con licencia MIT, es adecuado para pruebas de concepto de interfaces conversacionales en turco.
- Locucion automatizada de contenido breve: avisos, menus telefonicos o mensajes de sistema donde se requiere una voz sintetica en turco y baja latencia de carga.
- Integracion en pipelines de datos: generacion por lotes de audio a partir de transcripciones en turco para aumentar datasets de ASR o para pruebas de calidad de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repositorio (0,1 GB) sugiere un modelo muy ligero que probablemente se ejecuta en CPU, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamano del artefacto es plausible que funcione en CPU sin GPU dedicada, pero no hay datos oficiales.
- Opciones de despliegue: libreria phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|---|
| Phoonnx/glowtts-tr_tr-common | Glow-TTS + HiFi-GAN | tr-TR | no disponible | no disponible | MIT | ONNX |
| Coqui tts_models--tr--common-voice--glow-tts | Glow-TTS + HiFi-GAN | tr-TR | no disponible | no disponible | MIT | checkpoint Coqui |
| Phoonnx/hifigan-tr_tr-common | HiFi-GAN (vocoder) | tr-TR | no disponible | no aplica | no disponible | ONNX |

La comparativa se limita al ecosistema Coqui y Phoonnx porque no se dispone de datos de otros modelos TTS en turco en la informacion proporcionada. El modelo es esencialmente equivalente al checkpoint upstream de Coqui, con la diferencia del empaquetado ONNX y la integracion con phoonnx.

## Limitaciones y advertencias

- Modelo monoidioma (turco de Turquia) y monovoz; no admite seleccion de hablante ni cambio de idioma.
- Entrada a nivel de caracteres sin fonemizacion por diccionario, lo que puede producir errores de pronunciacion en palabras extranas, siglas o numeros mal normalizados.
- Calidad acustica limitada por la arquitectura Glow-TTS y por el corpus Common Voice, que contiene audio de diversa calidad.
- Riesgo de alucinacion acustica (ruidos, artefactos o pronunciaciones incorrectas) en textos largos o fuera de dominio; no hay datos publicados sobre este comportamiento.
- No se dispone de informacion sobre sesgos de genero, acento o dialecto dentro del turco.
- La licencia MIT del upstream se declara en la lista de modelos de Coqui TTS; conviene verificar los terminos del corpus Common Voice para usos comerciales concretos.
- No hay benchmarks publicados que permitan comparar su calidad objetiva con otros sistemas TTS en turco.
- El modelo esta pensado para el runtime phoonnx; su uso fuera de ese ecosistema requiere convertir o adaptar los pesos ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-tr_tr-common
- Checkpoint upstream de Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--tr--common-voice--glow-tts.zip
- Vocoder HiFi-GAN: https://huggingface.co/Phoonnx/hifigan-tr_tr-common
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3

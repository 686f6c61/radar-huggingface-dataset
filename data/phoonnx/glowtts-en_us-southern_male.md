# Phoonnx/glowtts-en_us-southern_male

## Resumen

GlowTTS en_us southern male es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado por Phoonnx para su uso con la libreria ONNX phoonnx. El modelo genera espectrogramas a partir de fonemas IPA y delega la conversion a audio en el vocoder HiFi-GAN multi-VCTK small, tambien distribuido por Phoonnx. Su objetivo es ofrecer una voz masculina de ingles estadounidense con acento sureño en entornos de asistencia por voz de bajo consumo, como OVOS/Mycroft.

El modelo no es un LLM ni un transformer generativo de texto: es un sistema TTS acustico no autorregresivo que transforma secuencias de fonemas en mel-espectrogramas mediante flujos normalizantes. Su relevancia actual es practica: permite anadir una voz concreta a pipelines de sintesis en espanol de despliegue local (asistentes de voz, domotica, lectura de notificaciones) sin depender de servicios en la nube, con un peso de repositorio de aproximadamente 0,1 GB.

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face. No se han publicado resultados de benchmarks, numero de parametros ni detalles del dataset de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flujos normalizantes) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase; sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no documenta variantes cuantizadas) |
| Idiomas soportados | ingles estadounidense (en-US), variante sureña |
| Licencia | other (sin licencia registrada; consultar el release upstream de Rhasspy) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python) |

## Arquitectura y entrenamiento

Glow-TTS es un modelo TTS no autorregresivo que aprende una correspondencia entre fonemas y mel-espectrogramas mediante flujos normalizantes invertibles y un mecanismo de alineamiento monotono (MAS, monotonic alignment search) que evita necesidad de atencion autorregresiva. La salida del modelo es un espectrograma que se convierte en forma de onda con el vocoder HiFi-GAN multi-VCTK small. El modelo original procede del proyecto Larynx de Rhasspy (release v1.0) y ha sido reempaquetado en formato ONNX por Phoonnx para su ejecucion con su libreria.

El front-end de texto no forma parte del modelo: phoonnx delega la normalizacion y la fonemizacion en la libreria scriptconv, en concreto en el fonemizador Gruut (extra `scriptconv[gruut]`), que convierte el texto en-US en fonemas IPA. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones adicionales mas alla de las propias de Glow-TTS.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense con acento sureño, con salida en fichero WAV.
- Generacion de espectrogramas mediante Glow-TTS y conversion a audio con HiFi-GAN.
- Entrada basada en fonemas IPA (gruut), lo que permite control fonetico fino si se construye la secuencia manualmente.
- Integracion con OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion local en CPU o GPU a traves de ONNX Runtime (segun la libreria phoonnx).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- No dispone de modo thinking ni de capacidades multimodales.

## Casos de uso

- Asistentes de voz locales: integrar la voz en OVOS/Mycroft mediante `ovos-tts-plugin-phoonnx` para leer respuestas del asistente sin conexion a Internet, gracias al peso reducido del modelo (0,1 GB) y a la inferencia ONNX.
- Lectura de notificaciones y alertas: sintetizar mensajes cortos en ingles en sistemas de domotica o monitorizacion, donde se requiere baja latencia y no se necesita una voz de alta expresividad.
- Accesibilidad: convertir texto a voz para personas con discapacidad visual en aplicaciones de escritorio o moviles que ejecutan el modelo en local.
- Pruebas de voz y prototipado: comparar variantes de acento (en este caso sureño estadounidense) dentro de un catalogo de voces Larynx para elegir la mas adecuada en un producto.
- Generacion de audiolibros o podcasts de prueba: producir narraciones sinteticas de borradores en ingles para revision interna antes de una locucion profesional.
- Investigacion en TTS: usar el modelo como linea base Glow-TTS reproducible en ONNX para experimentos de fonemizacion, vocoders o evaluacion perceptual (MOS).
- Sistemas embebidos: desplegar sintesis en dispositivos con recursos limitados al ser un modelo pequeno en formato ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) se espera un consumo muy bajo, apto para CPU.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: probable en cualquier GPU moderna, pero no confirmada en la informacion disponible.
- Opciones de despliegue: libreria phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glowtts-en_us-southern_male (este) | Glow-TTS + HiFi-GAN | en-US (sureño) | ONNX | other (sin registrar) | Hugging Face, phoonnx |
| Otras voces Larynx Glow-TTS (Phoonnx) | Glow-TTS + HiFi-GAN | en-US y otros | ONNX | segun cada modelo | Coleccion Glow-TTS de Phoonnx |
| Piper (Rhasspy) | VITS | multiidioma | ONNX | segun modelo | GitHub/Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, RTF) en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia figura como "other" y la model card indica que no hay licencia registrada; es imprescindible revisar el release upstream de Rhasspy antes de cualquier uso comercial.
- Solo soporta ingles estadounidense con acento sureño; no es multilingue y no cubre castellano.
- Al ser un modelo TTS, puede producir pronunciaciones incorrectas ante palabras fuera de vocabulario, siglas o nombres propios no cubiertos por el fonemizador Gruut.
- No hay informacion sobre sesgos de generacion (genero, edad, acento) ni sobre la composicion del dataset de entrenamiento.
- El modelo depende de un vocoder externo (hifigan-multi-vctk-small) que phoonnx descarga junto con la voz; un fallo en esa descarga impide la sintesis.
- No apto para tareas de razonamiento, codigo, matematicas ni agentes; su unico cometido es la sintesis de voz.
- No se documentan limites de longitud de texto por inferencia; conviene procesar por frases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-southern_male
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Release upstream de Rhasspy Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_southern_english_male-glow_tts.tar.gz

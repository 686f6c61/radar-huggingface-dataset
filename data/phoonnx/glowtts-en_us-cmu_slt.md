# Phoonnx/glowtts-en_us-cmu_slt

## Resumen

Glow-TTS en_us-cmu_slt es un modelo de sintesis de voz (text-to-speech) en ingles estadounidense, empaquetado en formato ONNX por Phoonnx a partir del modelo original de Rhasspy dentro del proyecto Larynx v1.0. El modelo combina una arquitectura Glow-TTS para la generacion de espectrogramas con un vocoder HiFi-GAN (variante multi-vctk-small) que convierte esos espectrogramas en audio. La voz concreta es la de la hablante CMU SLT (cara de la base de datos CMU Arctic), de ahi el sufijo del identificador.

El modelo resuelve el problema de la sintesis de voz local y ligera: al estar exportado a ONNX y ocupar apenas 0,1 GB en el repositorio, puede ejecutarse en CPU sin GPU dedicada dentro de entornos como OVOS (Open Voice OS) o mediante la libreria phoonnx. No es un modelo de lenguaje generativo ni un TTS neuronal de gran escala como los sistemas basados en difusion o LLM; es un TTS clasico de dos etapas (espectrograma + vocoder) optimizado para inferencia rapida y despliegue embebido.

Su relevancia actual es practica: permite anadir voz sintetica a asistentes de voz open source, sistemas de accesibilidad o automatizaciones domoticas sin depender de servicios en la nube. La entrada de texto no es texto plano directo, sino fonemas gruut en alfabeto IPA, lo que exige un front-end de conversion (scriptconv con el extra gruut) antes de la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (generador de espectrogramas) + vocoder HiFi-GAN multi-vctk-small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; la entrada es una frase en fonemas) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | other (sin licencia registrada; verificar la release upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis basado en normalizing flows que aprende una correspondencia monotona entre fonemas y espectrogramas mediante alineamiento por busqueda (MAS, monotonic alignment search), sin necesidad de alineamientos externos. La etapa de generacion produce un espectrograma mel que posteriormente se convierte en forma de onda mediante el vocoder HiFi-GAN multi-vctk-small, un generador adversarial que reconstruye audio de alta fidelidad a partir de espectrogramas. El modelo forma parte de la coleccion Larynx de Rhasspy, orientada a TTS ligero para asistentes de voz.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO; estos datos no aplican del mismo modo a un TTS. La innovacion tecnica destacable es el empaquetado en ONNX para phoonnx y la integracion con el front-end scriptconv, que normaliza el texto y lo convierte a fonemas gruut en IPA. La voz se entrena sobre el corpus CMU Arctic (hablante SLT), un conjunto de referencia en sintesis de voz.

## Capacidades

- Sintesis de voz en ingles estadounidense a partir de texto, con salida en WAV.
- Generacion de espectrogramas mediante Glow-TTS y conversion a audio con HiFi-GAN.
- Entrada basada en fonemas gruut (alfabeto IPA), con normalizacion de texto delegada a scriptconv.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en CPU mediante ONNX Runtime, sin requerir GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada exclusivamente al ingles estadounidense.

## Casos de uso

- Asistentes de voz locales en OVOS: el modelo se selecciona en mycroft.conf mediante el plugin ovos-tts-plugin-phoonnx y sintetiza las respuestas del asistente en tiempo real sin conexion a internet, gracias a su tamano reducido (0,1 GB).
- Accesibilidad y lectores de pantalla: conversion de texto a voz para personas con discapacidad visual en aplicaciones de escritorio, con inferencia en CPU que no compite por recursos de GPU.
- Domotica y anuncios por voz: generacion de mensajes hablados en sistemas de hogar conectado (alertas, recordatorios, estados de sensores) donde se requiere baja latencia y ejecucion embebida.
- Prototipado de interfaces conversacionales: uso de la voz CMU SLT como voz de referencia para validar pipelines de TTS antes de pasar a voces comerciales, dado su caracter open source.
- Generacion de audio para pruebas automatizadas: sintesis de frases fijas en pipelines de CI para verificar que un sistema de audio o un asistente responde correctamente, sin depender de servicios externos.
- Sistemas de kiosco o punto de informacion: reproduccion de mensajes pregrabados dinamicamente en ingles en terminales de bajo consumo, donde una GPU dedicada no es viable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de un modelo ONNX de 0,1 GB, la inferencia en CPU es viable y la memoria necesaria es del orden de cientos de MB.
- GPU recomendadas: no se documentan; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Cabe en GPU consumer: si, aunque no es su escenario principal; cualquier GPU moderna puede ejecutar ONNX Runtime sin problema.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin ovos-tts-plugin-phoonnx para OVOS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Contexto/Tamano |
|---|---|---|---|---|---|
| glowtts-en_us-cmu_slt (este) | Glow-TTS + HiFi-GAN | en-US | ONNX | other | 0,1 GB repo |
| Otras voces Larynx (Rhasspy) | Glow-TTS + HiFi-GAN | varios | ONNX/tar | segun release | similar |
| Piper TTS | VITS | varios | ONNX | MIT | similar, orientado a embebido |
| Coqui TTS (XTTS) | basado en GPT/VITS | multilingue | PyTorch | MPL/CPML segun modelo | mayor tamano |

La informacion disponible no permite comparar metricas de calidad (MOS, WER) entre estos modelos.

## Limitaciones y advertencias

- La licencia figura como "other" y la model card indica que no hay licencia registrada: es imprescindible verificar la release upstream de Rhasspy antes de cualquier uso comercial.
- Solo soporta ingles estadounidense; no hay soporte multilingue.
- La entrada debe ser texto procesado por el front-end gruut; un uso directo sin scriptconv producira resultados incorrectos.
- Al ser un TTS clasico, puede presentar artefactos en palabras poco frecuentes, siglas o nombres propios mal fonemizados.
- No es un modelo de lenguaje: no razona, no sigue instrucciones ni mantiene conversaciones; cualquier expectativa de ese tipo es erronea.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si puede producir pronunciaciones incorrectas o audio defectuoso ante entradas fuera de distribucion.
- El rendimiento y la naturalidad dependen del vocoder HiFi-GAN multi-vctk-small, que no se ha evaluado con metricas en la informacion disponible.
- Para produccion en OVOS conviene fijar la version del plugin y del modelo, dado que el repositorio se actualizo recientemente y la licencia no esta clara.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-cmu_slt
- Release upstream de Larynx: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_slt-glow_tts.tar.gz
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-vctk-small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv

# Phoonnx/glowtts-en_us-cmu_ahw

## Resumen

Glow-TTS en_us-cmu_ahw es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado posteriormente por Phoonnx para su uso con la libreria ONNX phoonnx. El modelo convierte texto en ingles estadounidense, representado como fonemas gruut en alfabeto IPA, en un espectrograma que despues se transforma en audio mediante el vocoder HiFi-GAN multi-VCTK small. El repositorio contiene unicamente los pesos en formato ONNX (aproximadamente 0,1 GB), lo que lo hace muy ligero y apto para inferencia en CPU o en dispositivos de bajos recursos.

La relevancia de esta ficha es practica: se trata de una voz concreta dentro del ecosistema Larynx/Phoonnx, pensada para integrarse en asistentes de voz open source como OVOS o Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`. No es un modelo de proposito general ni un TTS neuronal de gran escala, sino un componente de sintesis especializado y de tamano reducido, con una unica voz y un unico idioma. Su interes radica en la facilidad de despliegue local, la ausencia de dependencias de GPU y su integracion directa en pipelines de voz autoalojados.

No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto (no aplica en el sentido de los LLM) ni los datos exactos de entrenamiento en la informacion proporcionada. La model card remite al release upstream de Larynx v1.0 para los detalles originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico generativo basado en normalizing flows) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS; entrada por frase en fonemas) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo ocupa 0,1 GB) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small (ONNX, descargado por phoonnx) |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Front-end de texto | scriptconv con `GruutPhonemizer` (extra `scriptconv[gruut]`) |
| Autor original | Rhasspy (proyecto Larynx) |
| Empaquetado | Phoonnx |
| Tamano del repositorio | 0,1 GB |
| Descargas | 85 |

## Arquitectura y entrenamiento

Glow-TTS es un modelo acustico de sintesis de voz que emplea normalizing flows para modelar la distribucion del espectrograma mel condicionada al texto, junto con un mecanismo de alineamiento monotono que evita depender de un modelo de atencion autoregresivo. En esta ficha, el modelo produce el espectrograma y delega la generacion de la forma de onda al vocoder HiFi-GAN multi-VCTK small, que phoonnx descarga junto con la voz. La entrada no es texto crudo sino fonemas gruut en IPA, normalizados y convertidos por la libreria scriptconv.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino. La model card indica que el modelo procede del release upstream `en-us_cmu_ahw-glow_tts.tar.gz` de Larynx v1.0, por lo que los detalles de entrenamiento deben consultarse en la documentacion original de Rhasspy/Larynx.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles estadounidense a partir de texto plano.
- Conversion de texto a fonemas mediante gruut y scriptconv antes de la sintesis.
- Generacion de espectrogramas mel que se convierten en audio WAV mediante el vocoder HiFi-GAN.
- Integracion con el ecosistema OVOS/Mycroft a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Una unica voz predefinida (`larynx/en-us-cmu_ahw-glow_tts`).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz autoalojados: integracion directa en OVOS o Mycroft configurando el plugin `ovos-tts-plugin-phoonnx` con la voz `larynx/en-us-cmu_ahw-glow_tts`, lo que permite respuestas habladas en local sin depender de servicios en la nube.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en ingles para sistemas de monitorizacion o domotica, aprovechando el bajo coste computacional del modelo ONNX.
- Accesibilidad: conversion de texto a voz para aplicaciones de lectura de pantalla o asistencia a personas con discapacidad visual, ejecutandose en hardware modesto.
- Pruebas y desarrollo de pipelines TTS: su tamano reducido (0,1 GB) y su formato ONNX lo hacen util como voz de referencia para validar integraciones de scriptconv y phoonnx antes de desplegar voces mayores.
- Generacion de audio para prototipos de IVR o telefonia: sintesis de prompts y mensajes pregrabados en ingles en entornos de bajos recursos.
- Educacion e investigacion: estudio comparativo de arquitecturas Glow-TTS frente a otros TTS neuronales, con una voz ligera y reproducible.
- Sistemas embebidos y edge computing: inferencia en CPU en dispositivos tipo Raspberry Pi o similares, donde no hay GPU disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de 0,1 GB, cabe holgadamente en memoria RAM y no requiere GPU.
- GPU recomendadas: no necesarias; cualquier GPU moderna puede acelerar la inferencia via ONNX Runtime, pero el modelo esta pensado para CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque no es su escenario principal.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft, ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/glowtts-en_us-cmu_ahw | Glow-TTS + HiFi-GAN | en-US | ONNX | other | Hugging Face |
| Otras voces Glow-TTS de la coleccion Phoonnx | Glow-TTS + HiFi-GAN | varias | ONNX | other | Hugging Face |
| Voces Larynx originales (Rhasspy) | Glow-TTS + vocoder | varias | tar.gz / ONNX | segun upstream | GitHub releases |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a aspectos de formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Una unica voz y un unico idioma (en-US); no soporta otros idiomas ni cambio de hablante.
- La licencia figura como "other" y la model card advierte que no hay licencia registrada: es imprescindible revisar el release upstream de Larynx antes de cualquier uso comercial.
- Al ser un modelo TTS, puede producir pronunciaciones incorrectas en palabras fuera del dominio o en texto no normalizado correctamente por gruut.
- No es un modelo de lenguaje: no razona, no responde preguntas ni mantiene conversaciones; solo sintetiza audio a partir de texto.
- La calidad de la sintesis depende del vocoder HiFi-GAN multi-VCTK small y del front-end de fonemas; errores en la fonemizacion degradan el audio.
- No hay informacion publica sobre sesgos del dataset de entrenamiento ni sobre la cobertura de acentos dentro del ingles estadounidense.
- Para produccion, conviene validar la latencia y la calidad subjetiva en el hardware objetivo, ya que no se publican metricas.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-cmu_ahw
- Upstream Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_ahw-glow_tts.tar.gz
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small

# Phoonnx/glowtts-fr-fr-siwis

## Resumen

Glow-TTS fr-FR siwis es un modelo de sintesis de voz (text-to-speech) en frances de Francia, originalmente desarrollado por Rhasspy como parte del proyecto Larynx y reempaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo esta especializado en una unica voz (siwis) y convierte fonemas IPA en espectrogramas que posteriormente son transformados en audio por el vocoder HiFi-GAN multi-VCTK small.

La arquitectura es Glow-TTS, un modelo de sintesis basado en normalizing flows que genera espectrogramas mel de forma no autorregresiva, lo que permite una inferencia rapida y paralela. No se trata de un modelo de lenguaje ni de un transformer generativo de texto: su unica funcion es la sintesis de voz a partir de texto en frances, y su relevancia actual radica en ser una pieza reutilizable dentro de stacks de asistentes de voz open source como OVOS (Open Voice OS).

El repositorio ocupa aproximadamente 0,1 GB y esta empaquetado especificamente para la libreria phoonnx, con integracion directa mediante el plugin ovos-tts-plugin-phoonnx. Al ser un modelo de voz de un solo hablante y un solo idioma, sus casos de uso son acotados pero bien definidos dentro de sistemas de asistencia vocal en frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow, generacion de espectrogramas mel) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no procesa contexto conversacional) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | frances de Francia (fr-FR) |
| Licencia | other (sin licencia registrada; consultar el release upstream de Rhasspy/Larynx) |
| Formato de pesos | ONNX |
| Vocoder asociado | hifigan-multi-vctk-small |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz basado en normalizing flows que modela la distribucion de espectrogramas mel condicionada a la secuencia de fonemas de entrada. A diferencia de los modelos autorregresivos como Tacotron 2, Glow-TTS genera el espectrograma completo de forma paralela mediante un mecanismo de alineamiento monotono, lo que reduce la latencia de inferencia. El modelo produce un espectrograma mel que despues se convierte en forma de onda mediante el vocoder HiFi-GAN multi-VCTK small.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning por preferencias; estos datos no estan documentados en la model card ni en la informacion proporcionada. El modelo original fue entrenado por Rhasspy dentro del proyecto Larynx v1.0 y posteriormente reempaquetado por Phoonnx para su distribucion en ONNX. El front-end de texto utiliza la libreria scriptconv con el fonemizador GruutPhonemizer, que normaliza el texto y lo convierte a fonemas IPA antes de la sintesis.

## Capacidades

- Sintesis de voz en frances de Francia (fr-FR) a partir de texto plano.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut integrado en scriptconv.
- Generacion de espectrogramas mel y sintesis de audio final mediante el vocoder HiFi-GAN.
- Voz unica de un solo hablante (siwis), sin soporte de clonacion ni multi-hablante.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Salida de audio en formato WAV mediante la API `synthesize_wav`.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni razonamiento multi-paso; no es un modelo de lenguaje.

## Casos de uso

- Asistentes de voz open source en frances: el modelo se integra en OVOS como modulo TTS configurable en `mycroft.conf`, permitiendo respuestas habladas en fr-FR dentro de un asistente domestico autoalojado.
- Lectura de notificaciones y alertas en sistemas embebidos: al ser un modelo ONNX ligero (0,1 GB), puede desplegarse en dispositivos de recursos limitados para leer mensajes del sistema en frances.
- Accesibilidad para personas con discapacidad visual: sintesis de contenido textual (articulos, correos, documentacion) en frances con una voz natural y una latencia baja gracias a la generacion paralela de Glow-TTS.
- Locucion automatizada de contenido breve: generacion de audios para podcasts cortos, avisos o mensajes de voz en aplicaciones francesas donde no se requiere variacion de hablante.
- Prototipado de interfaces conversacionales en frances: permite validar flujos de voz en entornos de desarrollo sin depender de servicios TTS en la nube, manteniendo la inferencia local.
- Sistemas de domotica con interfaz vocal: integracion en Raspberry Pi u otros SBC mediante phoonnx para anunciar estados de dispositivos y confirmaciones en frances.
- Pipeline de generacion de audiolibros o contenido educativo en fr-FR: uso por lotes para convertir textos largos en audio, siempre que la calidad de una unica voz sea suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la arquitectura Glow-TTS, se espera un consumo de memoria muy reducido, del orden de cientos de MB incluyendo el vocoder.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo puede ejecutarse en CPU sin problemas. GPU como RTX 3060, RTX 4090, A100 o H100 no son necesarias pero aceleraran la inferencia.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer, e incluso en CPU y en dispositivos embebidos tipo Raspberry Pi.
- Opciones de despliegue: phoonnx (Python) y el plugin ovos-tts-plugin-phoonnx para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; Glow-TTS se caracteriza por inferencia paralela no autorregresiva, lo que suele traducirse en baja latencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Voces | Licencia | Formato |
|---|---|---|---|---|---|
| glowtts-fr-fr-siwis (este) | Glow-TTS + HiFi-GAN | fr-FR | 1 (siwis) | other (sin registrar) | ONNX |
| Otros modelos Larynx de Rhasspy | Glow-TTS + HiFi-GAN | varios | variable | segun release upstream | ONNX / tarball |
| Piper (sucesor de Larynx) | VITS | varios | multiples | MIT (tipicamente) | ONNX |
| Coqui TTS (modelos fr) | Tacotron 2 / VITS / XTTS | varios | variable / multi-hablante | variable (MPL / CPML) | varios |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa con Piper, Coqui TTS u otros sistemas TTS en frances.

## Limitaciones y advertencias

- Voz unica: no permite cambiar de hablante ni clonar voces; solo genera la voz siwis.
- Idioma unico: unicamente frances de Francia (fr-FR); no soporta otros idiomas ni variantes regionales.
- Licencia sin registrar: la model card indica explicitamente que no hay licencia registrada y recomienda consultar el release upstream de Rhasspy/Larynx antes de cualquier uso, especialmente comercial.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede producir pronunciaciones incorrectas en palabras fuera del dominio, siglas, numeros o nombres propios, dependiendo de la calidad de la fonemizacion de gruut.
- Dependencia del front-end: requiere scriptconv con el extra `scriptconv[gruut]` para la conversion a fonemas IPA; un fallo en la normalizacion del texto afecta directamente a la calidad del audio.
- Vocoder externo: la calidad final depende del vocoder HiFi-GAN multi-VCTK small, que phoonnx descarga junto con la voz; no es un modelo autocontenido en un unico fichero.
- Sin soporte de contexto conversacional ni de marcas de prosodia avanzada mas alla de lo que permita el texto de entrada.
- Advertencia para produccion: al no haber benchmarks publicados ni licencia clara, conviene realizar una evaluacion propia de calidad (MOS) y una revision legal antes de desplegarlo en un producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-fr-fr-siwis
- Release upstream de Rhasspy/Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/fr-fr_siwis-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small

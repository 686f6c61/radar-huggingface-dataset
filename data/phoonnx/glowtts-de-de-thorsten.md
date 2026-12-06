# Phoonnx/glowtts-de-de-thorsten

## Resumen

Glow-TTS de-de-thorsten es un modelo de sintesis de voz (text-to-speech) para aleman de Alemania, empaquetado en formato ONNX por el proyecto Phoonnx. El modelo original procede de Rhasspy, concretamente del release v1.0 de Larynx, y se distribuye aqui como un artefacto listo para su uso con la libreria phoonnx, que permite ejecutar la sintesis tanto en Python como dentro del ecosistema OVOS (Open Voice OS).

El modelo resuelve el problema de la sintesis de voz local y offline para aleman: recibe texto, lo convierte a fonemas IPA mediante el fonemizador gruut y genera un espectrograma mel que un vocoder HiFi-GAN (hifigan-multi-vctk-small) transforma en audio. La arquitectura Glow-TTS es un modelo de alineamiento monotono basado en normalizing flows, conocido por su inferencia rapida y determinista en comparacion con modelos autorregresivos como Tacotron 2.

Su relevancia actual radica en el despliegue ligero: el repositorio ocupa aproximadamente 0,1 GB, se ejecuta sobre ONNX Runtime y esta pensado para asistentes de voz embebidos, domotica y aplicaciones de accesibilidad que necesitan TTS en aleman sin depender de servicios en la nube. La licencia no esta registrada en el repositorio, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flows, alineamiento monotono) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repositorio no documenta variantes) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | other (sin licencia registrada; consultar el release upstream de Larynx) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small (ONNX, descargado junto con la voz) |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de ejecucion | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que aprende una transformacion invertible entre la distribucion del espectrograma mel y una distribucion latente gaussiana. A diferencia de los modelos autorregresivos, utiliza un alineamiento monotono con busqueda de ruta maxima (monotonic alignment search) para aprender la correspondencia entre fonemas y frames de audio sin necesidad de alineamientos externos. Esto permite una sintesis paralela y determinista, con latencia baja y sin los fallos tipicos de atencion de Tacotron.

El modelo original fue entrenado por Rhasspy dentro del proyecto Larynx v1.0 sobre el corpus de voz Thorsten, un conjunto de grabaciones en aleman de un unico hablante masculino. No se dispone en la informacion proporcionada del numero de horas de audio, del numero de tokens ni de si se aplicaron etapas de fine-tuning o ajuste perceptual. La version publicada por Phoonnx es un empaquetado ONNX del checkpoint original, sin reentrenamiento documentado; el vocoder asociado es hifigan-multi-vctk-small, un HiFi-GAN entrenado sobre Multi-VCTK y adaptado para esta voz.

## Capacidades

- Sintesis de voz a partir de texto en aleman (de-DE) con salida en fichero WAV.
- Conversion texto a fonemas IPA mediante el fonemizador gruut (extra `scriptconv[gruut]`).
- Generacion de espectrograma mel y conversion a audio mediante vocoder HiFi-GAN.
- Inferencia local y offline sobre ONNX Runtime, sin llamadas a servicios externos.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx` y configuracion en `mycroft.conf`.
- Voz unica (single-speaker): no soporta cambio de hablante ni clonacion.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz embebidos en domotica: el modelo se ejecuta sobre ONNX Runtime en dispositivos de baja potencia y permite que un asistente local responda en aleman sin conexion a internet, usando el plugin de OVOS.
- Lectura de notificaciones y alertas en sistemas de monitorizacion: la sintesis rapida y determinista de Glow-TTS permite generar avisos de voz en tiempo real a partir de plantillas de texto en aleman.
- Accesibilidad para personas con discapacidad visual: integracion en lectores de pantalla o aplicaciones de escritorio que necesitan convertir texto aleman en audio con baja latencia y sin coste por peticion.
- Generacion de audiolibros o contenido narrado por lotes: al ser un modelo ligero y offline, se puede procesar grandes volumenes de texto en pipelines batch con un unico hablante consistente.
- Sistemas de megafonia y anuncios en transporte o comercio: sintesis de mensajes dinamicos en aleman para altavoces locales, con despliegue en hardware modesto.
- Prototipado de interfaces conversacionales en investigacion: el modelo sirve como baseline TTS en aleman para experimentos de dialogo, evaluacion de ASR o estudios de interaccion voz-texto sin depender de APIs comerciales.
- Pruebas de regresion en pipelines de voz: al ser un artefacto ONNX versionado, se puede usar para validar de forma reproducible la calidad de sintesis en integracion continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,1 GB) y la naturaleza ONNX del modelo, la huella de memoria es del orden de cientos de MB, apta para CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) puede acelerar la inferencia, pero no es requisito.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de memoria libre, aunque el caso de uso principal es CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ONNX Runtime directamente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| glowtts-de-de-thorsten (este modelo) | Glow-TTS + HiFi-GAN | de-DE | ONNX | other (sin registrar) | Hugging Face, via phoonnx |
| Piper (rhasspy/piper-voices) | VITS | Multiples, incluye de-DE | ONNX | MIT (segun proyecto Piper) | Hugging Face, via piper |
| Coqui TTS (modelos VITS/Tacotron) | VITS / Tacotron 2 | Multiples | PyTorch / ONNX | MPL-2.0 o CC-BY segun modelo | GitHub, Hugging Face |
| MMS-TTS (facebook/mms-tts-deu) | VITS | de-DE | PyTorch | CC-BY-NC 4.0 | Hugging Face |

La comparacion cuantitativa de calidad (MOS, latencia) no esta disponible en la informacion proporcionada. Piper es el sucesor natural de Larynx en el ecosistema Rhasspy y suele preferirse para nuevos despliegues por su licencia MIT y su soporte activo; este modelo se justifica cuando ya se usa phoonnx u OVOS.

## Limitaciones y advertencias

- Voz unica: solo reproduce el hablante Thorsten; no hay control de prosodia avanzado, emocion ni cambio de hablante.
- Idioma restringido: unicamente aleman de Alemania (de-DE); el texto en otros idiomas producira una pronunciacion incorrecta.
- Licencia no registrada: la model card indica explicitamente que no hay licencia registrada y que se debe consultar el release upstream de Larynx antes de usarlo. El uso comercial no esta garantizado.
- Dependencia de fonemizacion: requiere el fonemizador gruut con el extra `scriptconv[gruut]`; un texto mal normalizado degrada la calidad de sintesis.
- Riesgo de alucinacion acustica: como todo modelo generativo de audio, puede producir artefactos, ruidos o pronunciaciones erroneas en palabras fuera del vocabulario o en siglas.
- Sin benchmarks publicados: no hay datos verificables de MOS ni de comparacion objetiva con otros TTS en la informacion disponible.
- Ecosistema limitado: la libreria phoonnx esta en fase preliminar (`pip install --pre`), lo que implica posibles cambios de API.
- Modelo antiguo: procede del release v1.0 de Larynx y no incorpora las mejoras de arquitecturas mas recientes como VITS o Matcha-TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-de-de-thorsten
- Release upstream de Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/de-de_thorsten-glow_tts.tar.gz
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder hifigan-multi-vctk-small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small

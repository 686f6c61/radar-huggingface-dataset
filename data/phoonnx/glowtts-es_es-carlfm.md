# Phoonnx/glowtts-es_es-carlfm

## Resumen

glowtts-es_es-carlfm es un modelo de sintesis de voz (text-to-speech) en castellano de Espana, empaquetado en formato ONNX por Phoonnx a partir del modelo original Glow-TTS publicado por Rhasspy dentro del proyecto Larynx v1.0. No es un modelo de lenguaje: convierte texto en un espectrograma mel que posteriormente se transforma en audio mediante el vocoder HiFi-GAN `hifigan-multi-vctk-small`, descargado junto con la voz.

El modelo resuelve la generacion de voz sintetica offline y de baja latencia para asistentes de voz y aplicaciones de lectura en es-ES. Su relevancia actual radica en que Phoonnx lo integra en el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`, lo que permite desplegar TTS local sin dependencias de servicios en la nube.

La arquitectura es Glow-TTS, un modelo de sintesis no autorregresivo basado en flujo normalizante con alineamiento monotono, y la entrada de texto se procesa como fonemas gruut en alfabeto IPA. El repositorio ocupa 0,1 GB y la licencia figura como "other" sin que la model card registre terminos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flujo normalizante, sintesis no autorregresiva) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | es-ES (castellano de Espana) |
| Licencia | other (sin terminos registrados en la model card; verificar upstream) |
| Formato de pesos | ONNX |
| Vocoder | hifigan-multi-vctk-small |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis de voz no autorregresivo que aprende una transformacion invertible entre la distribucion de espectrogramas mel y una distribucion latente gaussiana mediante flujos normalizantes. El alineamiento entre texto y audio se resuelve con busqueda monotona (monotonic alignment search), lo que evita el uso de un modelo de atencion autorregresivo y permite sintesis paralela, con menor latencia que arquitecturas tipo Tacotron.

Este paquete concreto no entrena nada nuevo: es una conversion a ONNX del checkpoint `es-es_carlfm-glow_tts` publicado por Rhasspy en Larynx v1.0, junto con el vocoder HiFi-GAN `hifigan-multi-vctk-small`. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino o RLHF; esa informacion no esta disponible en el material proporcionado. El front-end de texto lo aporta la libreria scriptconv mediante el fonemizador `GruutPhonemizer`, que normaliza el texto y lo convierte a fonemas IPA antes de la inferencia.

## Capacidades

- Sintesis de voz en castellano de Espana (es-ES) a partir de texto plano.
- Conversion de texto a fonemas IPA mediante gruut, con normalizacion previa del texto por scriptconv.
- Generacion de espectrogramas mel que se transforman en audio con el vocoder HiFi-GAN incluido.
- Salida a fichero WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion nativa con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`, seleccionable en `mycroft.conf`.
- Ejecucion local en ONNX, sin necesidad de GPU ni de servicios externos.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales en OVOS: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz `larynx/es-es-carlfm-glow_tts` en la configuracion del asistente y generar respuestas habladas en es-ES sin conexion a internet.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o domotica: el modelo sintetiza frases cortas con baja latencia al ser no autorregresivo, adecuado para avisos puntuales.
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla o herramientas de escritorio que necesiten una voz castellana ligera (0,1 GB) y ejecutable en CPU.
- Sistemas de megafonia y anuncios automatizados en entornos cerrados (transporte, comercio, industria): la sintesis offline evita depender de APIs externas y garantiza disponibilidad.
- Prototipado de interfaces conversacionales: permite validar flujos de voz en castellano antes de invertir en voces comerciales o modelos neuronales de mayor tamano.
- Generacion de audiolibros o contenido educativo de forma por lotes: la API de phoonnx permite sintetizar frases a ficheros WAV de manera programatica dentro de un pipeline.
- Pruebas de regresion en pipelines de TTS: al ser un modelo ONNX determinista y ligero, sirve como referencia estable para comparar calidad acustica frente a otras voces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas MOS, tasas de error de fonemas ni comparaciones objetivas de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ejecutarse en ONNX sobre CPU, no requiere GPU dedicada.
- GPU recomendadas: no aplica; el modelo esta pensado para inferencia en CPU. Cualquier GPU compatible con ONNX Runtime podria acelerar la ejecucion, pero no se documentan requisitos.
- Cabe en cualquier equipo de consumo: el repositorio completo ocupa 0,1 GB, incluido el vocoder descargado aparte.
- Opciones de despliegue: phoonnx (Python) y el plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| glowtts-es_es-carlfm (este modelo) | Glow-TTS + HiFi-GAN | es-ES | ONNX | other | Empaquetado por Phoonnx, integracion OVOS |
| Otras voces Larynx v1.0 de Rhasspy | Glow-TTS + HiFi-GAN | varios | tarball / ONNX | segun upstream | Mismo origen, distinta voz e idioma |
| Piper (Rhasspy) | VITS | varios | ONNX | MIT (segun proyecto) | Sucesor practico de Larynx, mas voces y mejor calidad percibida |

No se dispone de datos de benchmarks que permitan comparar rendimiento objetivo con alternativas. La comparacion se limita a arquitectura, formato y licencia.

## Limitaciones y advertencias

- La licencia figura como "other" y la model card no registra terminos concretos; es imprescindible verificar la licencia del release upstream de Larynx v1.0 antes de cualquier uso comercial.
- El modelo solo soporta es-ES; no cubre otros idiomas ni variantes dialectales del castellano.
- Al ser un modelo TTS, no razona ni responde preguntas: cualquier expectativa de generacion de texto es inaplicable.
- Riesgo de pronunciacion incorrecta en palabras fuera del vocabulario o con grafias ambiguas, dependiente del fonemizador gruut y de la normalizacion de scriptconv.
- No se documentan sesgos especificos, pero al derivar de un corpus de una unica voz (carlfm) la diversidad acustica es limitada.
- No hay informacion sobre el dataset de entrenamiento, por lo que no se puede evaluar cobertura linguistica ni posibles sesgos de dominio.
- Para produccion se recomienda fijar la version del vocoder y del modelo, ya que phoonnx descarga el vocoder de forma automatica y una actualizacion podria alterar la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-es_es-carlfm
- Release upstream de Larynx v1.0: https://github.com/rhasspy/larynx/releases/download/v1.0/es-es_carlfm-glow_tts.tar.gz
- Vocoder hifigan-multi-vctk-small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3

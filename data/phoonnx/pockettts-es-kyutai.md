# Phoonnx/pockettts-es-kyutai

## Resumen

pockettts-es-kyutai es un modelo de sintesis de voz (text-to-speech) en espanol derivado de Pocket TTS de Kyutai, empaquetado en formato ONNX por el proyecto Phoonnx para su uso con la libreria de inferencia phoonnx. El modelo original procede de la rama `languages/spanish` del repositorio `kyutai/pocket-tts`, y la conversion a ONNX la realiza KevinAHM; Phoonnx se limita a empaquetar y validar el resultado para su ecosistema.

Se trata de un modelo compacto orientado a inferencia en CPU: el paquete completo en fp32 ocupa 439,5 MB y el cuantizado en int8 apenas 165,1 MB, con un factor de tiempo real (RTF) de 0,312 y 0,202 respectivamente medidos en un AMD Ryzen 5 7600 con 4 hilos. Esto lo situa en la categoria de TTS ligero, apto para asistentes de voz locales, sistemas embebidos y despliegues sin GPU.

Su relevancia actual radica en que ofrece sintesis de voz en espanol con licencia CC-BY-4.0 (permisiva para uso comercial con atribucion), empaquetada para el stack OVOS/Mycroft mediante el plugin `ovos-tts-plugin-phoonnx`, e incluye 26 voces predefinidas en castellano. La entrada de texto se realiza mediante puntos de codigo Unicode, sin fonemizacion linguistica compleja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS (Kyutai), convertida a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no LLM) |
| Tipos de cuantizacion | fp32 e int8 |
| Idiomas soportados | espanol (es) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (multiples ficheros: flow_lm_main, text_conditioner, flow_lm_flow, mimi_decoder, mimi_encoder) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pocket TTS de Kyutai, un sistema de sintesis neuronal que combina un modelo de flujo (`flow_lm_main` y `flow_lm_flow`), un acondicionador de texto (`text_conditioner`) y el codec neural Mimi de Kyutai para codificacion y decodificacion de audio (`mimi_encoder` y `mimi_decoder`). La inferencia se distribuye en cinco grafos ONNX independientes, lo que permite cuantizar selectivamente las partes mas costosas.

No se dispone de informacion sobre el numero de parametros, el volumen de datos de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o ajuste fino por preferencias. La model card no documenta el proceso de entrenamiento del modelo original; solo indica la procedencia (rama `spanish` de `kyutai/pocket-tts`) y el pipeline de conversion a ONNX.

La innovacion practica del empaquetado es la cuantizacion int8 selectiva: los ficheros `flow_lm_main_int8.onnx`, `flow_lm_flow_int8.onnx` y `mimi_decoder_int8.onnx` se cuantizan, mientras que `text_conditioner.onnx` y `mimi_encoder.onnx` permanecen en fp32 para preservar calidad. La validacion reportada muestra una tasa de error de palabra (WER) de 0,098 para la voz int8 frente a 0,314 y 0,118 en dos ejecuciones fp32, lo que sugiere que la cuantizacion no degrada la inteligibilidad en las frases de prueba.

## Capacidades

- Sintesis de voz (text-to-speech) en espanol a partir de texto Unicode.
- 26 voces predefinidas en castellano: alba, anna, azelma, bill_boerst, caro_davy, charles, cosette, eponine, estelle, eve, fantine, george, giovanni, jane, javert, jean, juergen, lola, marius, mary, michael, paul, peter_yearsley, rafael, stuart_bell y vera.
- Normalizacion y conversion de texto mediante la libreria scriptconv, con el fonemizador `UnicodeCodepointPhonemizer`.
- Generacion de audio en formato WAV mediante la API `voice.synthesize_wav()`.
- Integracion con el ecosistema OVOS/Mycroft a traves de `ovos-tts-plugin-phoonnx`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales en OVOS/Mycroft: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz en `mycroft.conf` y sintetizar respuestas del asistente sin conexion a internet, con un consumo de memoria de entre 629 MiB (int8) y 902 MiB (fp32).
- Lectura de notificaciones y alertas en aplicaciones de escritorio: el bajo RTF (0,202 en int8) permite generar frases cortas en menos de un segundo en CPU de consumo, adecuado para avisos en tiempo real.
- Sistemas de accesibilidad para personas con discapacidad visual: la licencia CC-BY-4.0 permite integrar el modelo en lectores de pantalla o aplicaciones comerciales de asistencia, siempre con atribucion.
- Domotica y altavoces inteligentes de bajo coste: al caber en 165 MB en int8, puede ejecutarse en dispositivos ARM o mini-PC sin GPU dedicada, respondiendo a comandos de voz locales.
- Generacion de audiolibros o contenido narrado en espanol: las 26 voces permiten asignar timbres distintos a personajes o secciones, y la sintesis por frases facilita el procesado por lotes.
- Pruebas automatizadas de sistemas de reconocimiento de voz: el modelo puede generar corpus sinteticos en espanol para evaluar ASR, como demuestra la propia validacion con WER reportada en la model card.
- Prototipado de interfaces conversacionales: la API de Python (`TTSModelManager`) permite integrar la sintesis en pipelines de investigacion sin depender de servicios en la nube.

## Benchmarks y rendimiento

La model card proporciona metricas de tamano, memoria y velocidad, pero no benchmarks estandar de TTS (MOS, MCD, etc.):

| Precision | Tamano | Memoria pico | RTF (menor es mejor) |
|---|---|---|---|
| fp32 | 439,5 MB | 902 MiB | 0,312 |
| int8 | 165,1 MB | 629 MiB | 0,202 |

Medido en AMD Ryzen 5 7600 con 4 hilos; RTF es la mediana de 3 ejecuciones. La validacion de inteligibilidad reporta WER de 0,098 (int8) frente a 0,314 y 0,118 (fp32) en 5 frases de comprobacion.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU.
- Memoria RAM: aproximadamente 629 MiB en int8 y 902 MiB en fp32 como pico de memoria residente al cargar la voz y sintetizar una frase.
- GPU: no requiere GPU; no se documenta soporte CUDA ni aceleracion por GPU en la informacion disponible.
- CPU: funciona en CPU de consumo; las mediciones se realizaron en un AMD Ryzen 5 7600 con 4 hilos. Cualquier CPU x86-64 moderna deberia ser suficiente.
- Despliegue: libreria phoonnx (`pip install --pre phoonnx`), con integracion en OVOS mediante `ovos-tts-plugin-phoonnx`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS ONNX).
- Latencia y throughput: RTF de 0,202 (int8) y 0,312 (fp32) en la CPU de referencia, lo que implica sintesis mas rapida que tiempo real.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la informacion proporcionada. A continuacion se comparan caracteristicas objetivas con alternativas conocidas del ecosistema TTS open source, marcando como "no disponible" los datos no documentados:

| Modelo | Idioma | Licencia | Formato | Inferencia CPU | Voces |
|---|---|---|---|---|---|
| pockettts-es-kyutai | es | CC-BY-4.0 | ONNX | Si (RTF 0,202 int8) | 26 |
| Piper (rhasspy) | multi | MIT | ONNX | Si | Multiples por idioma |
| Coqui TTS (XTTS) | multi | CPML / MPL | PyTorch | Limitada | Clonacion de voz |
| Kokoro | multi | Apache-2.0 | ONNX/PyTorch | Si | Multiples |

Los datos de parametros, contexto y rendimiento de los modelos alternativos no estan disponibles en la informacion proporcionada; la comparativa se limita a las caracteristicas documentadas del modelo evaluado.

## Limitaciones y advertencias

- Solo soporta espanol; no hay capacidades multilingues documentadas.
- La entrada de texto se realiza por puntos de codigo Unicode, sin fonemizacion linguistica avanzada; puede afectar a la pronunciacion de numeros, abreviaturas o palabras extranjeras.
- No se documentan sesgos de generacion ni sesgos de voz; las 26 voces tienen nombres que sugieren diversidad, pero no se detalla su origen ni caracteristicas demograficas.
- Riesgo de alucinacion no aplicable en el sentido de LLM, pero si existe riesgo de pronunciacion incorrecta o artefactos acusticos en textos atipicos.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario citar a Kyutai y a los empaquetadores (Phoonnx, KevinAHM) segun corresponda.
- El modelo depende de la libreria phoonnx en version preliminar (`--pre`); la estabilidad de la API no esta garantizada.
- No se documentan limitaciones de longitud de texto por sintesis; se recomienda procesar por frases.
- La validacion de calidad se limita a 5 frases de comprobacion con WER; no hay evaluacion subjetiva (MOS) publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/pockettts-es-kyutai
- Modelo original de Kyutai (rama espanol): https://huggingface.co/kyutai/pocket-tts/tree/main/languages/spanish
- Conversion ONNX de KevinAHM: https://huggingface.co/KevinAHM/pocket-tts-onnx/tree/main/onnx/spanish
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Pocket TTS empaquetada para phoonnx: https://huggingface.co/collections/Phoonnx/pocket-tts-6af8ea95fad812f585a5cb91

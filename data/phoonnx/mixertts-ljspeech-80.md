# Phoonnx/mixertts-ljspeech-80

## Resumen

MixerTTS ljspeech-80 es un modelo de sintesis de voz (text-to-speech) en ingles estadounidense, empaquetado en formato ONNX por Phoonnx a partir del trabajo original de nipponjo en el repositorio `mixer-tts-pytorch`. El modelo convierte fonemas espeak (alfabeto IPA) en espectrogramas mel, que posteriormente son transformados en audio por el vocoder `BSC-LT/vocos-mel-22khz` (licencia Apache-2.0). No se trata de un modelo de lenguaje generativo general, sino de un componente acustico especializado dentro de un pipeline TTS.

Su relevancia radica en su integracion con el ecosistema phoonnx y OVOS: permite desplegar sintesis de voz local en Python y en asistentes de voz basados en OpenVoiceOS mediante un plugin (`ovos-tts-plugin-phoonnx`). Al estar distribuido como ONNX, esta pensado para inferencia ligera sin dependencia de frameworks de deep learning pesados en tiempo de ejecucion.

La informacion publicada es muy limitada: el repositorio ocupa 0.0 GB (probablemente por el uso de punteros o ficheros externos), no se declaran parametros totales ni longitud de contexto (no aplica a TTS), y la licencia figura como "other" sin especificar terminos. El modelo fue creado el 14 de noviembre de 2026 y actualizado el 24 de noviembre de 2026, con 181 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixerTTS (modelo acustico TTS, genera espectrograma mel) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin terminos especificados; consultar upstream) |
| Formato de pesos | ONNX |
| Vocoder asociado | BSC-LT/vocos-mel-22khz (Apache-2.0) |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Libreria de despliegue | phoonnx (Python / OVOS) |
| Tamano del repo | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

MixerTTS es una arquitectura de sintesis de voz desarrollada por nipponjo en el repositorio `mixer-tts-pytorch`. El modelo empaquetado aqui toma como entrada fonemas generados por espeak-ng (codificados en IPA) y produce un espectrograma mel, que se convierte en forma de onda mediante el vocoder Vocos de `BSC-LT/vocos-mel-22khz`. El sufijo "80" en el nombre del modelo probablemente hace referencia a la configuracion de bandas mel o a un identificador de checkpoint del autor original, aunque este extremo no se documenta en la model card.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset (mas alla de la referencia a LJSpeech en el nombre), ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste fino perceptual. Tampoco se detallan innovaciones tecnicas especificas del modelo mas alla de su empaquetado para inferencia ONNX. El pipeline completo depende de dos componentes externos: el fonemizador espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`) y el vocoder Vocos.

## Capacidades

- Sintesis de voz en ingles estadounidense a partir de texto plano, previa conversion a fonemas espeak.
- Generacion de espectrogramas mel que se transforman en audio WAV mediante el vocoder Vocos a 22 kHz.
- Integracion nativa con la libreria phoonnx para Python (`TTSModelManager`, `voice.synthesize_wav`).
- Soporte como plugin TTS en OpenVoiceOS (`ovos-tts-plugin-phoonnx`), configurable via `mycroft.conf`.
- Normalizacion y conversion de texto delegadas a la libreria `scriptconv` (incluye `EspeakPhonemizer`).
- Inferencia local en formato ONNX, sin requerir GPU ni frameworks de deep learning completos.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales en OpenVoiceOS: el modelo se integra como plugin TTS y permite sintetizar respuestas del asistente sin conexion a servicios en la nube, usando la configuracion `ovos-tts-plugin-phoonnx` en `mycroft.conf`.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ejecutarse sobre ONNX y sin GPU, puede incorporarse en utilidades de escritorio que conviertan texto a voz para avisos del sistema.
- Generacion de audio para audiolibros o narraciones en ingles: el modelo sintetiza frases en en-US a partir de texto normalizado por `scriptconv`, adecuado para contenido de dominio general en ese idioma.
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla o herramientas de escritorio que requieran un motor TTS local y ligero en ingles.
- Prototipado rapido de pipelines TTS en Python: la API de phoonnx (`TTSModelManager`, `synthesize_wav`) permite evaluar la calidad del modelo en pocas lineas antes de comprometerse con un despliegue mayor.
- Pruebas de integracion en sistemas de domotica o IoT: al ser ONNX y no requerir GPU, puede desplegarse en dispositivos con recursos limitados para respuestas habladas en ingles.
- Evaluacion comparativa de vocoders: al estar el modelo acustico y el vocoder separados, sirve para experimentar con distintos vocoders mel-22kHz sin reentrenar el modelo acustico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (MOS, MCD, WER), latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de TTS, es probable que quepa en CPU, pero no se documenta el consumo exacto.
- GPU recomendadas: no disponibles; el diseno ONNX y la ausencia de requisitos declarados sugieren inferencia en CPU como escenario principal.
- Compatibilidad con GPU consumer: no confirmada; no se especifican requisitos de VRAM ni modelos de GPU soportados.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Dependencias externas: espeak-ng (o el extra `phoonnx[espeak]` con espyak) y el vocoder `BSC-LT/vocos-mel-22khz`, que phoonnx descarga junto con la voz.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Contexto | Notas |
|---|---|---|---|---|---|---|
| Phoonnx/mixertts-ljspeech-80 | TTS (MixerTTS + Vocos) | en-US | ONNX | other | no aplica | Empaquetado para phoonnx/OVOS |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con otros modelos TTS de la misma categoria.

## Limitaciones y advertencias

- Licencia "other" sin terminos especificados: la propia model card advierte que no hay licencia registrada y recomienda consultar la release upstream antes de cualquier uso, especialmente comercial.
- Idioma limitado a ingles estadounidense (en-US); no se declaran otros idiomas.
- Dependencia de espeak-ng: si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Dependencia de un vocoder externo (`BSC-LT/vocos-mel-22khz`) cuya licencia es Apache-2.0, pero cuyo comportamiento y calidad no se documentan en esta ficha.
- No se publican metricas de calidad, sesgos, robustez ante texto anomalo ni tasas de alucinacion (no aplica el concepto de alucinacion de LLM, pero si posibles errores de pronunciacion).
- El repositorio ocupa 0.0 GB, lo que sugiere que los pesos pueden no estar incluidos directamente o se gestionan fuera del repo; verificar la disponibilidad real de los ficheros antes de desplegar.
- Ausencia de soporte para tool calling, agentes o razonamiento multi-paso: el modelo es exclusivamente TTS.
- Sin datos de latencia ni throughput: no se puede garantizar su idoneidad para aplicaciones en tiempo real estricto sin pruebas propias.
- Popularidad muy baja (181 descargas, 0 likes): poca validacion comunitaria y escaso soporte ante problemas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/mixertts-ljspeech-80
- Repositorio upstream de MixerTTS: https://github.com/nipponjo/mixer-tts-pytorch
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion MixerTTS en Hugging Face: https://huggingface.co/collections/Phoonnx/mixertts-6af8ea927256661d4786e3a8
- Vocoder Vocos mel 22kHz: https://huggingface.co/BSC-LT/vocos-mel-22khz

# Phoonnx/glowtts-en_us-cmu_slp

## Resumen

GlowTTS en_us_cmu_slp es un modelo de sintesis de voz (text-to-speech) en ingles estadounidense basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo transforma fonemas IPA generados por gruut en espectrogramas mel, que posteriormente son convertidos en audio por el vocoder hifigan-multi-vctk-small. No es un modelo de lenguaje generativo ni un transformer autoregresivo: es un modelo acustico de sintesis, por lo que sus especificaciones y casos de uso difieren radicalmente de los de un LLM.

El problema que resuelve es la sintesis de voz offline y ligera para asistentes y sistemas embebidos, especialmente en el ecosistema OVOS/Mycroft. Al estar empaquetado en ONNX y ocupar solo 0,1 GB en el repositorio, esta pensado para ejecutarse en CPU sin dependencias pesadas, lo que lo hace idoneo para dispositivos con recursos limitados.

Es relevante ahora por su integracion directa con phoonnx y el plugin ovos-tts-plugin-phoonnx, que permite incorporar una voz en ingles a un asistente de voz local sin servicios en la nube. La licencia figura como "other" y la model card advierte de que no hay licencia registrada, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada por frase; no es un modelo de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el repo ocupa 0,1 GB) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis acustica basado en normalizing flows que aprende una correspondencia monotona entre fonemas y frames de espectrograma mel mediante alineamiento dinamico, sin necesidad de atencion autoregresiva ni de un alineador externo. La entrada no es texto crudo sino fonemas IPA producidos por el fonemizador gruut (GruutPhonemizer de scriptconv). La salida es un espectrograma mel que se convierte en audio mediante el vocoder hifigan-multi-vctk-small, descargado automaticamente por phoonnx junto con la voz.

El modelo procede del release v1.0 de Larynx de Rhasspy (en-us_cmu_slp-glow_tts.tar.gz), un proyecto de sintesis de voz para asistentes locales. No se dispone en la informacion proporcionada de datos sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino preferencial (no aplicables a un modelo TTS de este tipo). La innovacion practica del empaquetado de Phoonnx es la conversion a ONNX y la integracion del front-end de texto y del vocoder en un flujo unico gestionado por la libreria.

## Capacidades

- Sintesis de voz en ingles estadounidense a partir de texto, con salida en fichero WAV mediante `voice.synthesize_wav`.
- Conversion de texto a fonemas IPA mediante gruut, con normalizacion de texto previa a cargo de scriptconv.
- Generacion de espectrogramas mel y sintesis de audio final mediante el vocoder HiFi-GAN integrado.
- Ejecucion local y offline en CPU gracias al formato ONNX y al tamano reducido del repositorio (0,1 GB).
- Integracion como plugin de TTS en OVOS/Mycroft mediante `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo thinking: es exclusivamente un modelo de sintesis.

## Casos de uso

- Asistente de voz local en OVOS/Mycroft: se selecciona la voz `larynx/en-us-cmu_slp-glow_tts` en la configuracion del plugin y el asistente sintetiza respuestas en ingles sin conexion a internet.
- Lectura de notificaciones y alertas en dispositivos embebidos (Raspberry Pi y similares): el modelo en ONNX se ejecuta en CPU y cabe en almacenamiento reducido, por lo que sirve para anuncios de sistema.
- Generacion de audiolibros o locuciones por lotes en ingles: se puede invocar `synthesize_wav` sobre cada frase de un texto y concatenar los WAV resultantes en un pipeline de postproduccion.
- Accesibilidad para interfaces de escritorio o web: sintesis de texto de pantalla a voz en aplicaciones que necesiten una voz inglesa local sin depender de APIs externas.
- Pruebas y desarrollo de sistemas de dialogo: generar respuestas habladas sinteticas para evaluar pipelines de reconocimiento de voz y turnos de conversacion en ingles.
- Prototipado de productos de voz sin coste de API: al ser un modelo pequeno y offline, permite iterar en demos y pruebas de concepto antes de contratar un servicio TTS comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX de 0,1 GB, es viable su ejecucion en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime puede acelerar la inferencia, pero no es un requisito.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna, aunque la informacion no aporta cifras de VRAM.
- Opciones de despliegue: libreria phoonnx (Python) y plugin ovos-tts-plugin-phoonnx para OVOS/Mycroft; no se documentan otros runtimes (vLLM, llama.cpp, TGI no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlowTTS en_us_cmu_slp (este) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Hugging Face, via phoonnx |
| Otras voces Larynx de Rhasspy | Glow-TTS / variantes | varios | ONNX/tar | segun release upstream | GitHub rhasspy/larynx |
| Coleccion Glow-TTS de Phoonnx | Glow-TTS | varios | ONNX | segun cada modelo | Hugging Face (coleccion Phoonnx) |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- La licencia figura como "other" y la model card indica que no hay licencia registrada: es imprescindible verificar la licencia del release upstream de Larynx antes de cualquier uso comercial.
- Al ser un modelo acustico, puede producir pronunciaciones incorrectas en palabras fuera de vocabulario, siglas o nombres propios, ya que depende del fonemizador gruut.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones conversacionales; cualquier expectativa de ese tipo es un error de uso.
- Requiere el vocoder hifigan-multi-vctk-small y la extra `scriptconv[gruut]` para funcionar; sin ellos la sintesis no se completa.
- El modelo tiene muy poca traccion (85 descargas, 0 likes) y fue creado en 2026, por lo que la comunidad y el soporte son minimos.
- No se han publicado evaluaciones de calidad de voz (MOS) ni de robustez en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-cmu_slp
- Repositorio upstream (Larynx, Rhasspy): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_slp-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3

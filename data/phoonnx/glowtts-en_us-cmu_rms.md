# Phoonnx/glowtts-en_us-cmu_rms

## Resumen

GlowTTS en_us_cmu_rms es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en ingles estadounidense (fonemas gruut en alfabeto IPA) en un espectrograma, que posteriormente es transformado en audio por el vocoder hifigan-multi-vctk-small. Resuelve el problema de la sintesis de voz local y ligera, sin dependencia de servicios en la nube.

El modelo esta pensado para entornos de asistencia por voz de bajo consumo, como OVOS (Open Voice OS), donde se integra mediante el plugin ovos-tts-plugin-phoonnx. Su tamano de repositorio de 0,1 GB y su empaquetado ONNX lo hacen adecuado para despliegues en dispositivos con recursos limitados.

Se trata de un modelo especializado y no de un LLM: no genera texto ni razona, sino que sintetiza audio a partir de texto. Su relevancia actual radica en la disponibilidad de un pipeline TTS completo (fonemizador, modelo acustico y vocoder) distribuido como artefactos ONNX reutilizables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar el release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que mapea secuencias de fonemas a espectrogramas mel, empleando alineamiento monotono sin necesidad de un modelo de atencion autoregresivo explicito. Esta arquitectura permite una sintesis rapida y paralelizable en comparacion con modelos autoregresivos como Tacotron. El modelo aqui empaquetado corresponde al checkpoint en-us_cmu_rms del release v1.0 de Larynx, entrenado por Rhasspy sobre el corpus de voz CMU RMS.

El pipeline completo consta de tres etapas: normalizacion y fonemizacion del texto mediante scriptconv con el fonemizador GruutPhonemizer, generacion del espectrograma por el modelo Glow-TTS, y conversion a forma de onda por el vocoder HiFi-GAN multi-VCTK small. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning preferencial, ya que la model card no los detalla.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Conversion de texto a fonemas IPA mediante el fonemizador gruut de scriptconv.
- Generacion de espectrogramas mel y sintesis de audio WAV mediante el vocoder HiFi-GAN.
- Integracion con OVOS como plugin de TTS (ovos-tts-plugin-phoonnx).
- Ejecucion local mediante ONNX Runtime, sin dependencia de servicios externos.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales: el modelo sintetiza respuestas habladas en ingles dentro de OVOS, permitiendo un asistente completamente offline en dispositivos de bajos recursos gracias a su empaquetado ONNX de 0,1 GB.
- Lectura de notificaciones y alertas: integrado en sistemas domoticos, convierte mensajes de texto en audio para avisos por voz sin enviar datos a la nube.
- Accesibilidad: narracion de contenido textual para personas con discapacidad visual en aplicaciones de escritorio o moviles que ejecuten ONNX Runtime.
- Pruebas de integracion continua de pipelines TTS: al ser un artefacto ONNX determinista y ligero, sirve para validar cadenas de fonemizacion y sintesis en tests automatizados.
- Prototipado de interfaces conversacionales: permite generar rapidamente muestras de voz en ingles para demos de asistentes o chatbots antes de invertir en voces comerciales.
- Educacion y aprendizaje de idiomas: genera pronunciaciones de frases en ingles a partir de su transcripcion fonetica, util en herramientas de practica de pronunciacion.
- Sistemas embebidos y edge computing: su reducido tamano y el uso de ONNX Runtime lo hacen viable en Raspberry Pi y dispositivos similares para tareas de anuncio por voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB, por lo que la inferencia cabe holgadamente en CPU y en GPU de gama baja.
- GPU recomendadas: no se especifican; cualquier GPU compatible con ONNX Runtime (CUDA o CPU) es suficiente. Una RTX 4090 o A100 no aportan ventaja significativa para este modelo.
- Cabe en GPU de consumo: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), OVOS mediante ovos-tts-plugin-phoonnx, ONNX Runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlowTTS en_us_cmu_rms (este) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Hugging Face (Phoonnx) |
| Piper (rhasspy) | VITS | Multiples | ONNX | MIT (segun proyecto) | Hugging Face / GitHub |
| Coqui TTS (XTTS) | VITS/autoregresivo | Multiples | PyTorch | MPL 2.0 / Coqui CPML | GitHub |
| Glow-TTS original (Rhasspy Larynx) | Glow-TTS + HiFi-GAN | Multiples | Tar/ONNX | other | GitHub releases |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- No hay licencia registrada para este modelo; es imprescindible revisar el release upstream de Larynx antes de cualquier uso comercial.
- Al ser un modelo TTS, no genera texto ni razona; no debe evaluarse con benchmarks de LLM.
- Posibles artefactos o errores de pronunciacion en palabras fuera del vocabulario o con fonetizacion ambigua.
- La calidad de sintesis depende del vocoder hifigan-multi-vctk-small, que puede introducir ruido o limitaciones en la naturalidad.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus concreto (CMU RMS) puede reflejar las caracteristicas de esa voz y acento.
- Requiere el fonemizador gruut y la libreria scriptconv para el preprocesado del texto; sin ellos el modelo no funciona correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-cmu_rms
- Upstream Larynx (release v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_rms-glow_tts.tar.gz
- Vocoder: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- phoonnx (repositorio): https://github.com/TigreGotico/phoonnx
- scriptconv (repositorio): https://github.com/TigreGotico/scriptconv

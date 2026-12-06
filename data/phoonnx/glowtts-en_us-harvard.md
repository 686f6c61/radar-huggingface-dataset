# Phoonnx/glowtts-en_us-harvard

## Resumen

GlowTTS en_US Harvard es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado posteriormente por Phoonnx para su libreria ONNX de TTS. El modelo convierte texto en ingles estadounidense, previamente normalizado y fonemizado con gruut (alfabeto IPA), en un espectrograma que despues es convertido a audio por el vocoder HiFi-GAN multi-VCTK small.

El modelo resuelve el problema de la sintesis de voz local y ligera: al estar exportado a ONNX y empaquetado para phoonnx, puede ejecutarse sin dependencias de frameworks de deep learning pesados, lo que lo hace adecuado para asistentes de voz embebidos, sistemas domoticos y entornos OVOS/Mycroft. Su tamano de repositorio (0,1 GB) y su naturaleza no autorregresiva lo situan en la categoria de TTS de baja latencia para CPU.

Es relevante ahora porque forma parte del ecosistema phoonnx, que estandariza voces TTS de distintos origenes bajo una misma interfaz Python y plugin OVOS, facilitando el despliegue de sintesis de voz en ingles sin depender de servicios en la nube. No obstante, la licencia no esta registrada y la informacion tecnica publicada es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flow-based, no autorregresiva) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase; no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar el release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que modela directamente la alineacion entre texto y espectrograma sin necesidad de un aligner externo ni de atencion autorregresiva. La arquitectura consta de un encoder de texto, un decoder basado en flujos invertibles y un mecanismo de alineacion monotona (Monotonic Alignment Search) que aprende la correspondencia entre fonemas y frames de audio durante el entrenamiento. La salida es un espectrograma mel que se convierte en onda mediante el vocoder HiFi-GAN.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino. El modelo original procede del release v1.0 de Larynx (Rhasspy), entrenado sobre el corpus Harvard de frases en ingles estadounidense. El empaquetado de Phoonnx consiste en la conversion a ONNX y la integracion con el front-end de texto scriptconv mediante el fonemizador gruut.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Generacion de espectrogramas mel y conversion a audio WAV mediante vocoder HiFi-GAN.
- Fonemizacion y normalizacion de texto mediante scriptconv con el fonemizador gruut (IPA).
- Ejecucion en CPU mediante ONNX, sin necesidad de GPU.
- Integracion como plugin de OVOS (`ovos-tts-plugin-phoonnx`) para asistentes de voz.
- Interfaz Python a traves de `TTSModelManager` para carga y sintesis por frase.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz embebidos en OVOS/Mycroft: el modelo se selecciona como modulo TTS en `mycroft.conf` y sintetiza las respuestas del asistente en local, sin enviar texto a servicios externos, gracias a su formato ONNX y su bajo peso (0,1 GB).
- Domotica y dispositivos de bajo consumo: al ejecutarse en CPU via ONNX, puede desplegarse en Raspberry Pi o mini-PC para anuncios por voz (avisos de sensores, estados de dispositivos) sin GPU.
- Lectura de textos en ingles en aplicaciones de accesibilidad: sintesis por frase con `synthesize_wav` para convertir articulos o notificaciones en audio para usuarios con discapacidad visual.
- Generacion de avisos pregrabados en pipelines de CI: integracion en scripts Python que producen ficheros WAV de mensajes estandarizados (alertas, confirmaciones) de forma reproducible.
- Prototipado de interfaces conversacionales: uso de la voz `larynx/en-us-harvard-glow_tts` para validar flujos de dialogo en ingles antes de invertir en voces comerciales o modelos mayores.
- Investigacion en TTS ligero: servir como linea base Glow-TTS + HiFi-GAN para comparar latencia y calidad frente a modelos mas recientes en entornos sin GPU.
- Juguetes y dispositivos interactivos: sintesis local de frases cortas en ingles con latencia baja y sin conexion a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta exportado a ONNX y disenado para inferencia en CPU.
- GPU recomendadas: no aplica; en caso de usarse GPU, cualquier GPU compatible con ONNX Runtime sirve, pero no aporta ventajas significativas por el tamano del modelo.
- Cabe en GPU de consumo: si, pero su destino natural es CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; ONNX Runtime como motor subyacente. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: no disponibles en la informacion proporcionada; por la arquitectura no autorregresiva de Glow-TTS y el tamano reducido, se espera latencia baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GlowTTS en_US Harvard (este) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | Empaquetado para phoonnx, 0,1 GB |
| Otras voces Larynx Glow-TTS | Glow-TTS + HiFi-GAN | varios | ONNX | otras | Misma familia, distintos corpus e idiomas |
| Piper (Rhasspy) | VITS | varios | ONNX | MIT (segun proyecto) | Sucesor practico de Larynx para TTS local |
| Coqui TTS (modelos VITS/Tacotron) | VITS/Tacotron | varios | varios | varias (MPL en el framework) | Framework mas amplio, mayor peso |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles estadounidense (en-US); no es multilingue.
- La licencia figura como "other" y no hay licencia registrada; es imprescindible revisar el release upstream de Larynx antes de cualquier uso comercial.
- La model card advierte explicitamente de que no se registra licencia y recomienda comprobar el release original.
- Al ser un modelo TTS, puede producir pronunciaciones incorrectas en nombres propios, siglas o palabras fuera del vocabulario del corpus Harvard.
- No hay informacion publicada sobre sesgos acusticos (genero, acento, edad) de la voz resultante.
- No dispone de benchmarks publicados que permitan estimar su calidad objetiva (MOS, WER) frente a alternativas.
- Requiere el front-end gruut/scriptconv para la fonemizacion; un fallo en la normalizacion de texto degrada la sintesis.
- La entrada debe ser texto normalizado en ingles; no acepta SSML avanzado ni control prosodico fino segun la informacion disponible.
- Modelo de baja difusion (86 descargas, 0 likes) y actualizado en 2026; no hay garantia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-harvard
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Release upstream Larynx v1.0 (en-us_harvard-glow_tts): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_harvard-glow_tts.tar.gz

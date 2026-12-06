# Phoonnx/glowtts-de_de-hokuspokus

## Resumen

GlowTTS de_de-hokuspokus es un modelo de sintesis de voz (text-to-speech) en aleman, empaquetado en formato ONNX por el proyecto Phoonnx a partir del modelo original publicado por Rhasspy dentro de la coleccion Larynx v1.0. El modelo no es un transformer de gran tamano, sino un sistema acustico Glow-TTS que transforma fonemas IPA generados por el fonemizador gruut en un espectrograma, que posteriormente es convertido a audio por el vocoder HiFi-GAN multi-VCTK small. Su relevancia actual radica en que permite sintesis de voz offline, ligera y ejecutable en CPU, integrable en asistentes de voz locales como OVOS/Mycroft.

El modelo esta pensado para el ecosistema de asistentes de voz de codigo abierto: se distribuye como un paquete de 0,1 GB con pesos ONNX, se carga mediante la libreria phoonnx y se selecciona como voz `larynx/de-de-hokuspokus-glow_tts`. Su interes practico es servir como componente TTS de bajo coste en despliegues embebidos, sin dependencia de servicios en la nube ni de GPU.

La ficha se basa en la model card publicada en Hugging Face y en los metadatos del repositorio. No se dispone de informacion sobre arquitectura interna detallada mas alla de la referencia a Glow-TTS, ni de resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (modelo acustico normalizing flow) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por frase; sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el repo no documenta variantes cuantizadas) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | other (sin licencia registrada; consultar el release upstream de Rhasspy/Larynx) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Vocoder | hifigan-multi-vctk-small (descargado automaticamente por phoonnx) |
| Libreria de ejecucion | phoonnx (Python / OVOS) |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis acustica basado en normalizing flows que aprende una correspondencia monotona entre fonemas y frames de espectrograma mediante alineamiento monotono y decodificacion paralela, lo que evita el uso de atencion autorregresiva y permite sintesis rapida. La salida del modelo es un espectrograma mel que se convierte en audio mediante el vocoder HiFi-GAN multi-VCTK small, un generador convolucional entrenado sobre el corpus multi-hablante VCTK.

El modelo original procede del proyecto Larynx de Rhasspy (release v1.0), un conjunto de voces TTS offline para asistentes de voz. La voz `de-de_hokuspokus` corresponde a una voz alemana concreta de esa coleccion. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente a TTS). Phoonnx se limita a empaquetar los pesos en ONNX y a integrar el front-end de texto mediante scriptconv y el fonemizador gruut.

## Capacidades

- Sintesis de voz en aleman (de-DE) a partir de texto plano, con salida en fichero WAV.
- Conversion texto a fonemas IPA mediante el fonemizador gruut, integrado en scriptconv.
- Normalizacion y conversion de texto de entrada a traves de scriptconv antes de la sintesis.
- Generacion de espectrograma mel y conversion a audio mediante vocoder HiFi-GAN.
- Ejecucion offline en CPU mediante ONNX Runtime, sin dependencia de servicios externos.
- Integracion como plugin TTS en OVOS (`ovos-tts-plugin-phoonnx`) y configuracion mediante `mycroft.conf`.
- Seleccion de voz por identificador (`larynx/de-de-hokuspokus-glow_tts`) dentro del gestor de voces de phoonnx.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales en OVOS/Mycroft: el modelo se instala como plugin `ovos-tts-plugin-phoonnx` y se selecciona como voz en `mycroft.conf`, permitiendo respuestas habladas en aleman sin conexion a internet y en hardware modesto.
- Lectura de notificaciones y alertas en aplicaciones de escritorio o domotica: se sintetiza cada mensaje a un WAV mediante `voice.synthesize_wav` y se reproduce en el dispositivo, aprovechando el bajo tamano del paquete (0,1 GB).
- Generacion de audiolibros o contenido de audio en lote: al ser un modelo de decodificacion paralela (Glow-TTS), permite procesar grandes volumenes de frases en CPU de forma secuencial con coste predecible.
- Sistemas de respuesta interactiva por voz (IVR) en aleman: se integra en un pipeline de telefonia que convierte texto dinamico en audio, con el vocoder descargado automaticamente por phoonnx.
- Accesibilidad: lectura en voz alta de contenido textual para usuarios con discapacidad visual en entornos de escritorio Linux, mediante la API de Python de phoonnx.
- Prototipado e investigacion en TTS: sirve como referencia de un pipeline completo Glow-TTS + HiFi-GAN en ONNX para comparar con modelos neuronales mas recientes o para experimentar con fonemizacion gruut.
- Pruebas de integracion en CI: el modelo puede cargarse en tests automatizados para verificar que el pipeline de sintesis produce audio valido, dado su reducido tamano y su ejecucion en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la practica; el modelo esta empaquetado en ONNX y pensado para ejecucion en CPU. El repositorio ocupa 0,1 GB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se documentan; al ser un modelo pequeno de TTS, no requiere GPU. Cualquier GPU compatible con ONNX Runtime (por ejemplo, RTX 4090, A100, H100) podria acelerar la inferencia, pero no es un requisito.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: phoonnx (Python) con ONNX Runtime; plugin `ovos-tts-plugin-phoonnx` para OVOS/Mycroft. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| glowtts-de_de-hokuspokus (este modelo) | Glow-TTS + HiFi-GAN | de-DE | no disponible | other (sin registrar) | ONNX | Hugging Face (Phoonnx) |
| Otras voces Larynx v1.0 (Rhasspy) | Glow-TTS + HiFi-GAN | multiples idiomas | no disponible | segun release upstream | tar.gz / ONNX empaquetado | GitHub Rhasspy/Larynx |
| Piper (Rhasspy) | VITS | multiples idiomas | no disponible | MIT (segun proyecto) | ONNX | GitHub Rhasspy/Piper |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a aspectos de arquitectura, licencia y formato; los datos de licencia de los proyectos alternativos deben verificarse en sus repositorios oficiales.

## Limitaciones y advertencias

- La licencia figura como "other" y la model card indica explicitamente que no hay licencia registrada para este modelo; es imprescindible consultar el release upstream de Rhasspy/Larynx antes de cualquier uso, especialmente comercial.
- El modelo solo soporta aleman (de-DE); no es multilingue.
- Es un modelo TTS, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La entrada debe pasar por el fonemizador gruut; un texto mal normalizado o con caracteres no soportados puede producir una sintesis incorrecta o fallida.
- No se documentan sesgos especificos, pero al derivar de un corpus concreto (voz hokuspokus de Larynx) puede presentar limitaciones de prosodia, cobertura fonetica y naturalidad fuera del dominio de entrenamiento.
- No se dispone de informacion sobre calidad objetiva (MOS) ni sobre tasas de error en la sintesis.
- El vocoder se descarga por separado a traves de phoonnx; en entornos sin red hay que preinstalarlo.
- El paquete depende de la version preliminar de phoonnx (`pip install --pre phoonnx`), lo que implica posibles cambios de API.
- No se han publicado resultados de benchmarks que permitan validar el rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-de_de-hokuspokus
- Modelo upstream (Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/de-de_hokuspokus-glow_tts.tar.gz
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv

# Phoonnx/mixertts-en_us-ljspeech-128

## Resumen

MixerTTS en_US LJSpeech 128 es un modelo de sintesis de voz (text-to-speech) empaquetado por Phoonnx a partir del trabajo original de nipponjo en el repositorio mixer-tts-pytorch. El modelo convierte texto en ingles estadounidense a audio mediante una arquitectura MixerTTS que genera un espectrograma mel, el cual es transformado en forma de onda por el vocoder Vocos de 22 kHz. Su publicacion responde a la necesidad de disponer de voces TTS ligeras y ejecutables en ONNX dentro del ecosistema phoonnx y del asistente de voz OVOS.

El modelo esta entrenado sobre el corpus LJSpeech, un conjunto de voz unica en ingles con aproximadamente 24 horas de audio de una locutora femenina. La entrada de texto no es texto plano directo, sino fonemas en alfabeto IPA generados mediante espeak-ng, lo que condiciona tanto la integracion como la calidad de la sintesis. El identificador incluye el sufijo 128, que en la coleccion MixerTTS de Phoonnx suele asociar el modelo a una configuracion concreta de dimension o checkpoint.

Es relevante para desarrolladores que necesitan un motor TTS local, sin dependencias de servicios en la nube, integrable en Python y en el stack OVOS. No obstante, la ausencia de licencia registrada y el reducido numero de descargas (147) aconsejan precaucion antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixerTTS (generador de espectrograma mel) + vocoder Vocos mel 22 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS por turnos) |
| Tipos de cuantizacion | no disponible; el modelo se distribuye en formato ONNX |
| Idiomas soportados | en (ingles estadounidense, en-US) |
| Licencia | other (sin licencia registrada; consultar la release upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas espeak-ng en alfabeto IPA |
| Vocoder | BSC-LT/vocos-mel-22khz (Apache-2.0) |
| Frecuencia de muestreo de salida | 22 kHz (segun vocoder) |
| Autor original | nipponjo |
| Empaquetado | Phoonnx |
| Libreria | phoonnx |
| Tamano del repositorio | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

MixerTTS es una arquitectura de sintesis neuronal que produce espectrogramas mel a partir de secuencias de fonemas. El modelo aqui publicado actua como generador acustico: recibe fonemas IPA y emite una representacion mel que posteriormente es convertida a audio por el vocoder Vocos mel de 22 kHz, distribuido bajo licencia Apache-2.0 por BSC-LT. La combinacion de un generador mel ligero con un vocoder neuronal es un esquema habitual en TTS moderno y permite separar el modelado acustico de la generacion de forma de onda.

El entrenamiento se realizo sobre LJSpeech, un corpus publico de una unica locutora en ingles con alrededor de 24 horas de audio y transcripciones alineadas. Esto implica que la voz resultante esta limitada a esa locutora y a ese dominio de grabacion. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO, algo por otra parte poco habitual en TTS. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El front-end de texto se delega en la libreria scriptconv, que normaliza el texto y lo convierte a fonemas mediante el fonemizador de espeak.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US), con salida en formato WAV a 22 kHz.
- Generacion de espectrograma mel mediante MixerTTS y conversion a audio con el vocoder Vocos.
- Entrada basada en fonemas IPA generados por espeak-ng, lo que permite un control fonetico preciso si se construye la secuencia manualmente.
- Integracion con la libreria phoonnx en Python mediante TTSModelManager.
- Integracion con OVOS a traves del plugin ovos-tts-plugin-phoonnx, configurable en mycroft.conf.
- Ejecucion local en formato ONNX, sin dependencia de servicios en la nube.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni vision.
- No dispone de modo thinking ni de capacidades de audio de entrada.
- Capacidad multilingue limitada exclusivamente al ingles.

## Casos de uso

- Asistente de voz local en OVOS: el modelo se integra mediante el plugin ovos-tts-plugin-phoonnx y se selecciona en mycroft.conf, permitiendo respuestas habladas sin conexion a Internet en un asistente domestico.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ejecutarse en ONNX y en local, puede sintetizar mensajes cortos con baja latencia y sin coste por peticion.
- Generacion de audiolibros o contenido narrado en ingles: la voz unica de LJSpeech es adecuada para narracion monologa de textos largos, aunque requiere segmentar el texto en frases.
- Pruebas de regresion en pipelines de TTS: al estar empaquetado en phoonnx, sirve como voz de referencia para validar el front-end de fonemas y el vocoder en entornos de CI.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan una voz inglesa rapida para demos de asistentes o chatbots pueden cargarla con TTSModelManager en pocas lineas.
- Accesibilidad: lectura en voz alta de contenido en ingles para usuarios con discapacidad visual en aplicaciones de escritorio o web autoalojadas.
- Investigacion en sintesis de voz: como punto de partida para comparar arquitecturas MixerTTS frente a otros generadores mel o para experimentar con distintos vocoders.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de un modelo TTS ligero en ONNX, es previsible que quepa en GPUs de gama baja e incluso en CPU, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. Por el tipo de modelo (generador mel + vocoder), una GPU consumer como una RTX 3060 o superior deberia ser suficiente, pero no hay datos oficiales.
- Compatibilidad con GPU consumer: no confirmada; el formato ONNX permite ejecucion en CPU y en GPU mediante ONNX Runtime.
- Opciones de despliegue: libreria phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, y ONNX Runtime como backend subyacente.
- Latencia y throughput: no disponibles.
- Dependencias del sistema: espeak-ng instalado (por ejemplo, apt install espeak-ng) o el extra phoonnx[espeak] con el port espyak.
- Almacenamiento: el repositorio ocupa 0.0 GB segun Hugging Face, lo que sugiere un tamano muy reducido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phoonnx/mixertts-en_us-ljspeech-128 | no disponible | no aplica | other (sin registrar) | ONNX | Voz unica en-US, entrada por fonemas espeak |
| Piper (voces en_US) | no disponible | no aplica | MIT (segun proyecto) | ONNX | TTS local ligero, integracion amplia en asistentes |
| Coqui TTS (modelos LJSpeech) | no disponible | no aplica | MPL-2.0 / otras | PyTorch, ONNX | Ecosistema mas amplio, mayor coste de recursos |
| Kokoro TTS | no disponible | no aplica | Apache-2.0 (segun proyecto) | ONNX/PyTorch | Voces multiples, mayor calidad percibida |

Los datos de los modelos alternativos se basan en conocimiento general de la categoria y no en la informacion proporcionada en esta busqueda; deben verificarse en sus respectivas fuentes antes de tomar decisiones.

## Limitaciones y advertencias

- Licencia no registrada: la model card indica explicitamente que no hay licencia registrada y recomienda consultar la release upstream antes de cualquier uso. Esto bloquea de facto el uso comercial sin aclaracion legal.
- Voz unica y dominio restringido: entrenado sobre LJSpeech, una sola locutora femenina en ingles; no permite cambio de voz ni de estilo.
- Idioma limitado: solo ingles estadounidense; no soporta castellano ni otros idiomas.
- Dependencia de espeak-ng: la calidad depende del fonemizador; con el port espyak algunas palabras pueden pronunciarse incorrectamente.
- Riesgo de errores de pronunciacion en nombres propios, siglas y palabras fuera del vocabulario de LJSpeech.
- Posible alucinacion acustica: como todo modelo generativo de audio, puede producir artefactos, ruidos o prosodia incorrecta en frases largas o mal segmentadas.
- Numero de descargas muy bajo (147) y ausencia de likes, lo que sugiere poca validacion por parte de la comunidad.
- Sin datos publicados de benchmarks ni de latencia, lo que dificulta evaluar su idoneidad en produccion.
- El empaquetado depende de phoonnx en version preliminar (pip install --pre phoonnx), lo que implica posibles cambios de API.
- No apto para clonacion de voz ni para síntesis expresiva controlable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/mixertts-en_us-ljspeech-128
- Repositorio original de MixerTTS en PyTorch: https://github.com/nipponjo/mixer-tts-pytorch
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Vocoder Vocos mel 22 kHz: https://huggingface.co/BSC-LT/vocos-mel-22khz
- Coleccion MixerTTS de Phoonnx: https://huggingface.co/collections/Phoonnx/mixertts-6af8ea927256661d4786e3a8

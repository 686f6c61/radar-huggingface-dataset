# unileon-robotics/neutts-mini-1

## Resumen

NeuTTS Mini 1 es un modelo de sintesis de voz (text-to-speech) de tamano reducido desarrollado por Neuphonic y distribuido en Hugging Face a traves del mirror publico `unileon-robotics/neutts-mini-1`, que replica sin modificaciones la revision `0d00c58515ae2063ef41a9781a64005a0bab6ed0` del repositorio original `neuphonic/neutts-mini-1`. El modelo convierte texto en audio mono a 24 kHz con streaming, marcas de tiempo por palabra y clonacion de voz a partir de unos pocos segundos de grabacion, todo ejecutandose en CPU sin GPU ni PyTorch (y con opcion de usar el Neural Engine en dispositivos Apple).

Su relevancia actual radica en la combinacion de tamano minimo (descarga de unos 80 MB para los dos ficheros GGUF obligatorios, 128,6 MB con el codificador de voz) y latencia muy baja: segun la model card, obtiene el primer puesto en el Open TTS Leaderboard el 22 de diciembre de 2026 en sus nueve idiomas, con voces integradas (2,36 % de tasa de error media) y con clonacion de voz (1,94 %), ademas del primer puesto en ingles con voces integradas (1,07 %).

El modelo cubre nueve idiomas (ingles, frances, aleman, espanol, portugues, italiano, coreano, chino y japones), normaliza texto plano (numeros, fechas, horas y precios se leen completos segun las reglas de cada idioma) y se distribuye bajo la NeuTTS Open License 1.1, que incluye un umbral de uso comercial que debe revisarse antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card solo indica un modelo de voz de ~37M parametros y un decodificador de audio de ~10,7M; no se especifica la topologia) |
| Parametros totales | 37.043.409 (metadatos del Hub; la model card detalla ~37M en el modelo de voz y ~10,7M en el decodificador, ademas de ~10M de codificador de voz) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF q8_0 (todos los ficheros publicados: backbone, decoder y voice encoder) |
| Idiomas soportados | Ingles (en), frances (fr), aleman (de), espanol (es), portugues (pt), italiano (it), coreano (ko), chino (zh), japones (ja) |
| Licencia | NeuTTS Open License 1.1; codificador de voz Apache 2.0; diccionario japones BSD 3-Clause |
| Formato de pesos | GGUF (q8_0) y Core ML (`*.mlmodelc`, para Neural Engine en iPhone y Mac) |

Otros datos de la model card:

| Parametro | Valor |
|---|---|
| Salida de audio | Mono, 24 kHz |
| Voces | 22 voces integradas o clonadas desde una grabacion |
| Streaming | Si |
| Marcas de tiempo por palabra | Si |
| Plataformas de ejecucion | CPU (AVX2 en Intel/AMD; ARM64 en Linux); Neural Engine en Apple |
| SDKs | Python, Swift (iPhone y Mac), Android y C |

## Arquitectura y entrenamiento

La model card no describe la topologia interna ni los datos de entrenamiento. Los unicos datos tecnicos disponibles son el desglose de componentes: un modelo de voz de aproximadamente 37 millones de parametros (`neutts-backbone-q8_0.gguf`, 54,1 MB), un decodificador de audio de aproximadamente 10,7 millones de parametros (`neutts-decoder-q8_0.gguf`, 24,5 MB) y un codificador de voz de aproximadamente 10 millones de parametros (`neutts-voice-encoder-q8_0.gguf`, 49,2 MB) que solo es necesario para crear voces nuevas mediante clonacion. No se informa del numero de tokens, de la composicion del dataset ni de si se emplearon tecnicas de RLHF o DPO.

Las innovaciones tecnicas destacadas en la model card son operativas mas que arquitectonicas: inferencia solo en CPU sin GPU ni PyTorch (instalacion Python reducida con `numpy`, `soundfile` y `huggingface_hub`, unos 130 MB en Linux), generacion de audio en streaming mientras se completa la frase, marcas de tiempo por palabra para subtitulos o resaltado, normalizacion de texto plano en los nueve idiomas y soporte opcional del Neural Engine de Apple mediante los nueve paquetes `.mlmodelc` (122,1 MB). El diccionario de Open JTalk para japones ocupa 107,3 MB adicionales y es necesario solo para el procesado de texto japones.

## Capacidades

- Sintesis de voz en nueve idiomas: ingles, frances, aleman, espanol, portugues, italiano, coreano, chino y japones.
- Streaming de audio: el modelo empieza a emitir audio antes de terminar de generar la frase completa.
- Marcas de tiempo por palabra, utiles para subtitulado sincronizado y resaltado de texto.
- Clonacion de voz en el propio dispositivo a partir de unos pocos segundos de grabacion, mediante el codificador de voz.
- 22 voces integradas listas para usar sin grabacion previa.
- Normalizacion de texto plano: numeros, fechas, horas y precios se leen de forma completa segun las convenciones de cada idioma.
- Ejecucion sin GPU y sin PyTorch en CPU; uso opcional del Neural Engine en Apple para iPhone y Mac.
- Integracion mediante SDKs en Python, Swift (iPhone y Mac), Android y C.
- No se mencionan capacidades de tool calling, razonamiento multi-paso, agentes, vision ni audio de entrada; el modelo es exclusivamente texto a voz.

## Casos de uso

- Lectura por voz en aplicaciones moviles: el modelo funciona en CPU y en el Neural Engine de Apple, con un tiempo hasta la primera muestra de audio de 47 ms de mediana sobre 43 telefonos Android, lo que lo hace adecuado para interfaces conversacionales donde la inmediacion importa mas que la calidad maxima de estudio.
- Subtitulado y transcripcion sincronizada: las marcas de tiempo por palabra permiten generar subtitulos alineados con el audio y resaltar el texto a medida que se pronuncia, sin necesidad de un alineador externo.
- Clonacion de voz personal en el dispositivo: con unos segundos de grabacion y el codificador de voz de 49,2 MB, la aplicacion puede crear una voz nueva localmente sin enviar muestras a un servidor, lo que reduce la exposicion de datos biometricos.
- Asistentes de voz en moviles de gama media: con un factor de tiempo real de 0,095 (unas 10 veces mas rapido que el tiempo real) y un pico de memoria de 206 MB, el modelo cabe en telefonos con recursos limitados donde Kokoro-82M consume 673 MB y un factor de tiempo real de 1,081.
- Accesibilidad y lectura de contenidos: la normalizacion de numeros, fechas, horas y precios en nueve idiomas permite leer en voz alta articulos, notificaciones o paginas sin preprocesar el texto, y el streaming reduce la espera en lecturas largas.
- Sistemas empotrados y kioscos: los SDKs en C y Android permiten integrar sintesis de voz sin GPU en pantallas interactivas, termometros, puntos de atencion o dispositivos industriales con CPU x86-64 con AVX2 o ARM64.
- Generacion de voz para localizacion multilingue: un mismo pipeline puede producir audios en espanol, frances, aleman, italiano, portugues, coreano, chino y japones cambiando solo el idioma, lo que simplifica el doblaje de contenidos cortos.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval ni GSM8K, al tratarse de un modelo de sintesis de voz. En su lugar, presenta dos conjuntos de datos de rendimiento.

Resultados en el Open TTS Leaderboard (22 de diciembre de 2026, segun la model card):

| Metrica | Resultado |
|---|---|
| Tasa de error media con voces integradas (9 idiomas) | 2,36 % (primer puesto) |
| Tasa de error media con clonacion de voz (9 idiomas) | 1,94 % (primer puesto) |
| Tasa de error en ingles con voces integradas | 1,07 % (primer puesto) |

Comparativa en Android (medianas sobre 43 telefonos Android, diciembre de 2026; cinco frases cortas en ingles por modelo):

| Metrica | NeuTTS Mini 1 | Phonon 40M | Kokoro-82M |
|---|---:|---:|---:|
| Tiempo hasta la primera muestra de voz escuchada | 47 ms | 209 ms | 2.752 ms |
| Factor de tiempo real | 0,095 | 0,193 | 1,081 |
| Pico de memoria | 206 MB | 262 MB | 673 MB |

Notas de la medicion: NeuTTS Mini 1 se ejecuto con su numero de hilos por defecto, Phonon 40M con dos hilos (configuracion recomendada por su creador) y Kokoro-82M con dos hilos. Las cifras se obtuvieron con una version anterior del decodificador de audio de 16M; la version publicada, de 10M, es mas pequena y se midio igual o mas rapida.

## Requisitos de hardware

- Inferencia en CPU: es el escenario principal del modelo. En Intel y AMD requiere AVX2; en Linux ARM64 tambien tiene soporte. No necesita GPU ni PyTorch.
- Memoria: pico de 206 MB mediana en telefonos Android segun la model card, frente a 262 MB de Phonon 40M y 673 MB de Kokoro-82M.
- Almacenamiento forzoso para inferencia: 54,1 MB (`neutts-backbone-q8_0.gguf`) mas 24,5 MB (`neutts-decoder-q8_0.gguf`). La clonacion de voz anade 49,2 MB (`neutts-voice-encoder-q8_0.gguf`). El japones anade 107,3 MB de diccionario.
- Neural Engine: nueve carpetas `*.mlmodelc` que suman 122,1 MB para iPhone y Mac; opcionales.
- Instalacion Python: `pip install neutts`, con tres dependencias (`numpy`, `soundfile`, `huggingface_hub`) y unos 130 MB en Linux.
- Sistemas operativos soportados: macOS 13+ en Apple silicon, Linux x86-64 y ARM64, Windows de 64 bits.
- GPU dedicadas (A100, H100, RTX 4090): no son necesarias ni la model card las menciona; el modelo esta disenado para ejecutarse en el procesador.
- Opciones de despliegue: paquete PyPI `neutts`, repositorio GitHub `neuphonic/neutts` con SDKs en Python, Swift, Android y C, y ficheros GGUF q8_0 que pueden cargarse con runtimes compatibles con GGUF. No se mencionan vLLM, Ollama ni TGI, que no aplican a un modelo de voz de este tipo.
- Latencia y rendimiento: 47 ms hasta la primera muestra de audio y factor de tiempo real de 0,095 (aproximadamente 10 veces mas rapido que el tiempo real) en las medianas medidas sobre 43 telefonos Android.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en Android (primer audio / RTF / pico de memoria) |
|---|---|---|---|---|---|
| NeuTTS Mini 1 | ~37M (voz) + ~10,7M (decoder) + ~10M (voice encoder) | No disponible | NeuTTS Open License 1.1 (umbral comercial) | Hugging Face (repo original y mirror), PyPI, GitHub | 47 ms / 0,095 / 206 MB |
| Phonon 40M | 40M | No disponible | No disponible | No disponible | 209 ms / 0,193 / 262 MB |
| Kokoro-82M | 82M | No disponible | No disponible | No disponible | 2.752 ms / 1,081 / 673 MB |

Los datos de Phonon 40M y Kokoro-82M proceden exclusivamente de la comparativa publicada en la model card de NeuTTS Mini 1; no se dispone de informacion adicional de esos modelos en la busqueda. En idiomas y licencia no hay datos comparativos disponibles.

## Limitaciones y advertencias

- Licencia restrictiva: NeuTTS Open License 1.1 incluye un umbral de uso comercial (commercial-use threshold) que debe revisarse antes de cualquier despliegue comercial. El codificador de voz queda bajo Apache 2.0 y el diccionario japones bajo BSD 3-Clause, con atribuciones de terceros en `THIRD_PARTY_NOTICES.md` y en el directorio `licenses/`.
- Acceso condicionado: en el repositorio original el modelo requiere aceptar los terminos y autenticarse con `hf auth login` o mediante un token `HF_TOKEN` con permiso de lectura.
- Mirror no oficial: `unileon-robotics/neutts-mini-1` es un mirror mantenido por terceros. Conviene verificar la revision contra el repositorio original `neuphonic/neutts-mini-1` y comprobar `SHA256SUMS` antes de usarlo en produccion.
- Suplantacion y clonacion de voz: el modelo puede clonar una voz a partir de unos segundos de audio en el propio dispositivo, lo que abre riesgos de deepfakes y de uso indebido de la identidad vocal. No se documentan salvaguardas en la model card.
- Calidad de sintesis medida como tasa de error: las cifras del leaderboard (1,94 % a 2,36 %) no equivalen a una evaluacion perceptual completa y no se detalla la metodologia en la informacion disponible.
- No se publican sesgos conocidos, comportamiento en textos fuera de dominio, ni limites de longitud de entrada; la longitud de contexto es no disponible.
- Limitacion de plataforma: en Intel y AMD se requiere AVX2, lo que deja fuera CPUs antiguas; el soporte de ARM Linux se describe parcialmente en la model card disponible.
- Advertencia del autor: la model card senala que su unico sitio web oficial es neuphonic.com y que dominios como neutts.com no pertenecen a Neuphonic.
- Riesgo de fraude con copias del modelo: al existir mirrors y redistribuciones, conviene descargar siempre desde el repositorio original o verificar sumas de control.

## Enlaces

- Modelo en Hugging Face (mirror): https://huggingface.co/unileon-robotics/neutts-mini-1
- Modelo original: https://huggingface.co/neuphonic/neutts-mini-1
- Demo en Spaces: https://huggingface.co/spaces/neuphonic/neutts-mini-1
- Repositorio GitHub: https://github.com/neuphonic/neutts
- Paquete PyPI: https://pypi.org/project/neutts/
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard?model=neuphonic/neutts-mini-1
- Sitio del desarrollador: https://neuphonic.com
- Grafica de benchmark en Android (tema claro): https://raw.githubusercontent.com/neuphonic/neutts/main/assets/phone-benchmark-android-light.svg
- Grafica de benchmark en Android (tema oscuro): https://raw.githubusercontent.com/neuphonic/neutts/main/assets/phone-benchmark-android-dark.svg
- Token de Hugging Face: https://huggingface.co/settings/tokens

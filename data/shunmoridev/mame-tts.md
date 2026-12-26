# shunmoridev/mame-tts

## Resumen

mame-tts es un motor de síntesis de voz (text-to-speech) extremadamente pequeño, orientado a navegador y Node.js, desarrollado por shunmoridev. El repositorio de Hugging Face contiene únicamente los archivos de pesos en un formato propietario; la lógica de carga e inferencia vive en el código JavaScript del repositorio GitHub. No es cargable desde bibliotecas estándar como Transformers.

El sistema combina tres módulos: `mame-yomi` (0,63 M de parámetros) para determinar la lectura y el acento del japonés, `chibi-tts-looped-cnn` (0,38 M) para la generación acústica y `english` (0,31 M) para la pronunciación inglesa y las lecturas en katakana de palabras inglesas. En conjunto ocupan unos 562 KB de pesos (unos 634 KB con el código), lo que lo sitúa entre los sistemas de TTS más compactos disponibles, con una frecuencia de muestreo de 24 kHz y cuatro voces (`yamato`, `mio`, `heart`, `michael`).

Su relevancia radica en la posibilidad de ejecutar síntesis de voz en el cliente (navegador) sin servidor ni GPU, con una huella de menos de 1 MB. El modelo acústico es un derivado no oficial de `simulacra-inc/chibi-tts` y no está afiliado ni respaldado por sus autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modulo acustico se denomina `looped-cnn`; no se detalla la arquitectura completa en la informacion proporcionada) |
| Parametros totales | 1,32 M (0,63 M mame-yomi + 0,38 M chibi-tts-looped-cnn + 0,31 M english) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato propietario `.bin`) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` propietario (`mame-yomi.bin`, `chibi-tts-looped-cnn.bin`, `english.bin`) |

## Arquitectura y entrenamiento

El sistema se descompone en tres modelos independientes en formato propietario. `mame-yomi` (0,63 M de parametros mas diccionario de excepciones, 252.762 bytes) resuelve la lectura y el acento del japones. `chibi-tts-looped-cnn` (0,38 M, 201.735 bytes) genera la senal acustica a 24 kHz. `english` (0,31 M mas diccionario de excepciones, 107.459 bytes) resuelve la pronunciacion inglesa y la lectura en katakana de palabras inglesas. Todo el sistema usa el codigo JavaScript de GitHub para carga e inferencia; los archivos no funcionan por si solos.

El entrenamiento de `mame-yomi` se realizo etiquetando con Haqumei 0.12.4 textos procedentes de Aozora Bunko (1.614.720 frases), MDN japones (unas 16,3万 frases), JGLUE (unas 18,1万 frases), WikipediaAnnotatedCorpus (unas 1,0万) y UD_Japanese-GSD (unas 0,8万), ademas de 592.216 palabras de Open JTalk naist-jdic, UniDic y wordfreq. El modelo acustico `chibi-tts-looped-cnn` es un derivado no oficial de `chibi-tts-small 0.1.0` (usado como profesor): primero se entrenó con 14.000 frases en ingles generadas por Kokoro-82M (Apache-2.0) y despues se entrenó desde cero una red de estructura distinta. Las frases usadas son los 17.011 guiones japoneses de chibi-tts y las 53.060 frases inglesas de Common Voice (CC0 1.0). `english` se entrenó con unas 125.000 palabras de CMUdict y 8.829 lecturas en katakana de chibi-yomi (Apache-2.0). No se usan grabaciones reales de voz directamente; se emplean salidas de otros sistemas TTS y de lectura como referencia.

## Capacidades

- Sintesis de voz en japones e ingles a 24 kHz.
- Cuatro voces disponibles: `yamato`, `mio`, `heart` y `michael`.
- Resolucion de lectura y acento del japones mediante `mame-yomi`.
- Pronunciacion inglesa y lectura en katakana de palabras inglesas mediante `english`.
- Ejecucion en navegador (por ejemplo, en GitHub Pages) y en Node.js 20.12 o superior.
- Generacion de audio en formato WAV mediante la funcion `wav(audio, sampleRate)`.
- Reproduccion en streaming por fragmentos (segun el README de GitHub).
- No dispone de tool calling, function calling, razonamiento multi-paso, vision ni modo think.

## Casos de uso

- Demos interactivas en navegador: al ejecutarse sin servidor, permite integrar TTS en paginas estaticas con menos de 1 MB de pesos.
- Extensiones de navegador: el modelo puede leer articulos o avisos en local usando la API JavaScript, sin enviar texto a un servidor.
- Asistentes offline en Node.js: un CLI o bot que redacta respuestas en japones o ingles y las convierte en WAV con la cuota de menos de 1 MB.
- Prototipos de accesibilidad: lectura de pantalla en aplicaciones web con los cuatro tonos de voz disponibles.
- Sistemas empotrados y clientes ligeros: los tres archivos suman 562 KB, lo que facilita el despliegue en dispositivos con recursos reducidos.
- Evaluacion y desarrollo de voces: permite experimentar con `yamato`, `mio`, `heart` y `michael` como voces alternativas sin infraestructura de GPU.
- Pipelines de generacion de contenido en lote: un script Node.js puede generar WAV de guiones japoneses o ingleses usando el modelo base y el repositorio como dependencia.

## Benchmarks y rendimiento

La evaluacion publicada en el model card se refiere solo a `mame-yomi` en el corpus JSUT (1.000 frases, japones), medida junto con el codigo de GitHub:

| Modelo | Lectura | Tipo de acento | Tamano |
|---|---:|---:|---:|
| mame-yomi | 79,6 % | 81,2 % | 0,25 MB |
| chibi-yomi (valor publicado) | 83,5 % | 85,6 % | 6,8 MB |
| Haqumei (profesor) | 85,3 % | 85,8 % | diccionario de unos 104 MB |

La metrica de lectura es el porcentaje de frases completas cuya lectura coincide con la referencia. La de tipo de acento mide el porcentaje de moras cuya altura coincide, sobre 3.845 frases en las que mame-yomi y Haqumei aciertan la lectura y coinciden en la segmentacion de frases; el valor publicado de chibi-yomi usa frases y segmentos distintos. Sin la regla del codigo para "飲み会" (una frase del test), la lectura baja al 79,5 %. No se han publicado resultados de benchmarks acusticos (MOS, WER, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el sistema puede ejecutarse en CPU al estar disenado para navegador y Node.js.
- GPU recomendadas: no aplica; no se especifican GPU para inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: paquete npm `mame-tts` (instalacion via `npm install github:shunmoridev/mame-tts`) y demo en navegador en GitHub Pages. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no disponibles.
- Requisito de entorno: Node.js 20.12 o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en lectura/acento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mame-tts | 1,32 M en 3 modulos | no disponible | 79,6 % / 81,2 % (JSUT) | Apache 2.0 | Hugging Face y GitHub, formatos propietarios |
| chibi-tts (simulacra-inc) | no disponible en la informacion | no disponible | no disponible | no disponible | https://github.com/simulacra-inc/chibi-tts |
| Kokoro-82M | 82 M | no disponible | no disponible | Apache 2.0 | https://huggingface.co/hexgrad/Kokoro-82M |
| Irodori-TTS v4.1-Small | no disponible en la informacion | no disponible | no disponible | MIT | https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small |

## Limitaciones y advertencias

- `mame-yomi` tiene mas errores de lectura que `chibi-yomi`; el propio autor recomienda `chibi-tts` si la precision de lectura es prioritaria.
- Errores en palabras con varias lecturas, palabras poco frecuentes y nombres propios; en ingles falla con palabras poco frecuentes y nombres propios.
- No distingue palabras cuya pronunciacion depende del contexto, como `read` o `live`.
- No lee alfabetos fuera de japones e ingles (hangul, cirilico, etc.); caracteres como `é` o `ü` pueden leerse incorrectamente.
- `heart` y `michael` no se entrenaron con voz japonesa; pueden hablar japones pero no estan entrenados para ello.
- El modelo acustico es un derivado no oficial de chibi-tts; no cuenta con la aprobacion de sus autores.
- Las voces japonesas de chibi-tts se entrenaron con audio sintetico de Irodori-TTS v4.1-Small; el model card de Irodori no publica la composicion de sus datos de audio (comprobado el 25 de diciembre de 2026). Conviene considerar este punto antes de un uso comercial.
- Los pesos de `mame-yomi` se entrenaron parcialmente con textos y palabras CC BY-SA (MDN, JGLUE, WikipediaAnnotatedCorpus, UD_Japanese-GSD, wordfreq), lo que debe tenerse en cuenta para la atribucion y redistribucion.
- El modelo pide evitar la imitacion de voces reales sin consentimiento, deepfakes enganosos y desinformacion con voz sintetica; son recomendaciones eticas, no condiciones adicionales de la licencia.
- La salida puede parecerse accidentalmente a voces reales; el usuario es responsable del cumplimiento legal.
- Los archivos de este repositorio no funcionan por si solos: se requieren el codigo JavaScript y las dependencias de GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shunmoridev/mame-tts
- Repositorio GitHub: https://github.com/shunmoridev/mame-tts
- Demo en navegador: https://shunmoridev.github.io/mame-tts/demo/
- Instrucciones de uso: https://github.com/shunmoridev/mame-tts#usage
- Evaluacion JSUT: https://github.com/shunmoridev/mame-tts/tree/main/eval/jsut
- Documentacion de datos: https://github.com/shunmoridev/mame-tts/blob/main/docs/DATA.md
- Commit de los pesos: https://github.com/shunmoridev/mame-tts/tree/df103c0
- chibi-tts: https://github.com/simulacra-inc/chibi-tts
- chibi-yomi: https://huggingface.co/simulacra-inc/chibi-yomi
- Haqumei: https://github.com/o24s/haqumei
- Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Irodori-TTS v4.1-Small: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- MDN translated-content: https://github.com/mdn/translated-content
- JGLUE: https://github.com/yahoojapan/JGLUE
- WikipediaAnnotatedCorpus: https://github.com/ku-nlp/WikipediaAnnotatedCorpus
- UD Japanese-GSD: https://github.com/UniversalDependencies/UD_Japanese-GSD
- wordfreq: https://github.com/rspeer/wordfreq
- CMUdict: https://github.com/cmusphinx/cmudict

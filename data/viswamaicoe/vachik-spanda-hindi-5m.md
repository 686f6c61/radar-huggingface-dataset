# viswamaicoe/vachik-spanda-hindi-5M

## Resumen

Vachik Spanda Hindi 5M es un modelo de sintesis de voz (text-to-speech) en hindi desarrollado por el autor viswamaicoe dentro de la serie Vachik. Se trata de un modelo extremadamente compacto: 5,27 millones de parametros en formato ONNX int8 que ocupa 5,4 MB en disco, lo que lo situa entre los sistemas TTS mas ligeros disponibles para una lengua india. Su proposito es ofrecer sintesis de voz en tiempo real sobre CPU, sin dependencia de PyTorch, unicamente con numpy y onnxruntime.

La arquitectura, denominada Spanda (pulso en sanscrito), combina un decodificador de streaming con un vocoder de tipo source-filter basado en FARGAN (procedente de Opus) y el runtime PiVo. El modelo genera audio a 16 kHz y comienza a emitir sonido en pocos milisegundos, con un factor de tiempo real de aproximadamente 0,04 en un solo hilo de CPU. La voz de origen es `hf_alpha` de Kokoro-82M (hexgrad, Apache-2.0), de la que este modelo es una destilacion compacta.

Su relevancia actual radica en la combinacion de tamano minimo, latencia muy baja y licencia permisiva CC-BY-4.0, lo que lo hace adecuado para despliegues en dispositivos con recursos limitados, entornos de telefonia y sistemas de atencion al cliente en hindi donde no hay GPU disponible. El modelo declara un CER del 0,26 % y un MOS predicho de 3,93 sobre 30 frases no vistas de call-centre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de streaming + vocoder source-filter (FARGAN, de Opus); runtime PiVo |
| Parametros totales | 5,27 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | hindi (hi) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Frecuencia de muestreo | 16 kHz |
| Tamano en disco | 5,4 MB |
| Dependencias | numpy y onnxruntime (sin PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Spanda, que combina un decodificador de streaming con un vocoder de tipo source-filter derivado de FARGAN (el vocoder de Opus). El vocoder construye la senal de voz pulso de tono a pulso de tono, lo que explica el nombre Spanda (pulso). El runtime se apoya en PiVo (Apache-2.0) y el modelo se distribuye como grafo ONNX cuantizado a int8. La voz de origen es `hf_alpha` de Kokoro-82M (hexgrad, Apache-2.0), utilizada como fuente de habla; el modelo de 5M es una version destilada y compacta de esa voz.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El texto de las frases de prueba y de entrenamiento proviene de SYSPIN (IISc Bengaluru / ARTPARK, CC-BY-4.0), segun indica la model card. El front-end de texto es determinista y rechaza entradas que no puede pronunciar (digitos, letras latinas) en lugar de adivinar.

## Capacidades

- Sintesis de voz en hindi a partir de texto en escritura nativa con puntuacion normal.
- Generacion de audio a 16 kHz en formato float32 numpy.
- Streaming de audio por frames de 10 ms, con el primer frame disponible en pocos milisegundos.
- Inferencia sobre CPU en un solo hilo, sin GPU ni PyTorch.
- Ejecucion mediante la libreria `vachik` (Python) o por linea de comandos.
- No incluye control de emocion, enfasis ni estilo; una sola voz y un solo estilo de habla.
- No soporta normalizacion de numeros ni code-mixing (mezcla de idiomas).

## Casos de uso

- Atencion al cliente telefonica en hindi: el modelo puede sintetizar respuestas en tiempo real sobre CPU en sistemas IVR, con un RTF de 0,04 que permite generar audio mucho mas rapido que el tiempo real en hardware modesto.
- Sistemas de respuesta de voz interactiva (IVR) en call-centres: las frases de prueba del modelo son precisamente de call-centre (bienvenida, reembolsos, numeros de incidencia), lo que indica un ajuste al dominio.
- Lectura de notificaciones y alertas en hindi: el modelo cabe en 5,4 MB, por lo que puede embeberse en dispositivos con almacenamiento limitado para leer mensajes en voz alta.
- Asistentes de voz en dispositivos edge: al requerir solo numpy y onnxruntime y ejecutarse en un hilo de CPU, es viable en dispositivos de bajo consumo sin acelerador.
- Accesibilidad: conversion de texto a voz para usuarios con discapacidad visual en aplicaciones en hindi, con latencia de pocos milisegundos.
- Prototipado rapido de interfaces de voz: la instalacion via `pip install vachik` y la carga desde Hugging Face permiten integrar TTS en demos sin infraestructura GPU.
- Generacion de avisos automatizados en telefonia: la salida a 16 kHz es adecuada para canales telefonicos, aunque no para produccion de audio de calidad de estudio.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 30 frases no vistas de call-centre en hindi (CER con IndicConformer-600M, MOS predicho con UTMOS22):

| Modelo | En disco | CER hindi % | MOS hindi (UTMOS22) | RTF CPU | Licencia |
|---|---|---|---|---|---|
| Vachik Bhava Indic 82M | 42 MB | 1,37 | 3,66 | 0,36 | CC-BY-SA-4.0 |
| **Vachik Spanda Hindi 5M** | 5,4 MB | **0,26** | **3,93** | **0,04 (1 hilo)** | CC-BY-4.0 |
| Vachik Spanda Hindi 1M | 1,0 MB | 0,77 | 3,76 | 0,02 (1 hilo) | CC-BY-4.0 |
| indic-tiny-tts | 90 MB | 1,10 | 3,47 | 0,05 | CC-BY-4.0 |
| MMS-TTS | 145 MB | 2,11 | 3,71 | 0,25 | CC-BY-NC-4.0 |
| Kokoro-82M (stock, hindi) | 327 MB | 0,64 | 4,35 | 0,38 | Apache-2.0 |
| SYSPIN VITS | 333 MB | 1,62 | 3,87 | 0,33 | CC-BY-4.0 |
| IndicF5 | 1,4 GB | 1,02 | 3,81 | 34 (GPU 2,9) | MIT |
| Indic Parler-TTS | 3,8 GB | 0,97 | 3,59 | 21 (GPU 7,4) | Apache-2.0 |
| Veena | 7,6 GB | 1,17 | 3,38 | solo GPU (9,9) | Apache-2.0 |
| Svara-TTS v1 | 13,3 GB | 0,53 | 4,08 | solo GPU (8,9) | Apache-2.0 (base Llama-3.2) |

Notas del autor: el CER se calcula sobre transcripciones de IndicConformer-600M ignorando espacios, puntuacion y nukta; el MOS es una prediccion de UTMOS22 (entrenado en ingles, solo orientativo para lenguas indias), no una prueba de escucha humana. Las cifras de GPU se tomaron con otro trabajo compartiendo la GPU. Medicion del 29 de noviembre de 2026. Resultados completos en el repositorio `viswamaicoe/vachik-tts-sample`.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU y no requiere GPU.
- RAM estimada: muy baja, coherente con un modelo de 5,4 MB en int8 (no se especifica cifra exacta).
- GPU: no necesaria; el autor reporta mediciones en una CPU NVIDIA GB10 (aarch64). Cualquier CPU moderna deberia ser suficiente.
- GPU de consumo: irrelevante para este modelo, ya que la inferencia es en CPU.
- Despliegue: libreria `vachik` (Python, con numpy y onnxruntime), o CLI `vachik -m viswamaicoe/vachik-spanda-hindi-5M ... -o out.wav`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia: primer audio en 6-25 ms en un hilo de CPU (NVIDIA GB10 aarch64).
- Throughput: RTF aproximado de 0,04 en un hilo, es decir, unas 25 veces mas rapido que el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idioma | CER hindi % | MOS | RTF CPU | Licencia |
|---|---|---|---|---|---|---|
| Vachik Spanda Hindi 5M | 5,27 M / 5,4 MB | hindi | 0,26 | 3,93 | 0,04 | CC-BY-4.0 |
| Vachik Spanda Hindi 1M | no disponible / 1,0 MB | hindi | 0,77 | 3,76 | 0,02 | CC-BY-4.0 |
| Kokoro-82M (stock, hindi) | 82 M / 327 MB | hindi | 0,64 | 4,35 | 0,38 | Apache-2.0 |
| indic-tiny-tts | no disponible / 90 MB | hindi | 1,10 | 3,47 | 0,05 | CC-BY-4.0 |
| MMS-TTS | no disponible / 145 MB | hindi | 2,11 | 3,71 | 0,25 | CC-BY-NC-4.0 |

Frente a Kokoro-82M, del que deriva su voz, el modelo de 5M es aproximadamente 60 veces mas pequeno en disco y unas 9,5 veces mas rapido en CPU, con un CER mejor (0,26 frente a 0,64) pero un MOS predicho inferior (3,93 frente a 4,35). Frente a indic-tiny-tts, es mas pequeno, mas rapido y con mejor CER y MOS. MMS-TTS presenta peor CER y MOS y una licencia no comercial (CC-BY-NC-4.0).

## Limitaciones y advertencias

- Una sola voz y un solo estilo de habla; no hay control de emocion ni de enfasis.
- Salida a 16 kHz: adecuada para telefonia, no para calidad de estudio.
- Sin normalizacion de numeros: los numeros, fechas e importes deben escribirse como palabras.
- Sin soporte de code-mixing (mezcla de hindi con otros idiomas).
- El front-end rechaza digitos y letras latinas en lugar de intentar pronunciarlos.
- El MOS reportado es una prediccion de UTMOS22, entrenado en ingles y solo orientativo para lenguas indias; no sustituye una prueba de escucha humana.
- El CER se mide con transcripciones de IndicConformer-600M, lo que introduce la dependencia de ese modelo como referencia.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario atribuir a Kokoro-82M (hexgrad, Apache-2.0) y a SYSPIN (IISc Bengaluru / ARTPARK, CC-BY-4.0) por el texto de las frases.
- El codigo de runtime sigue PiVo (Apache-2.0) y el vocoder FARGAN procede de Opus (BSD-3-Clause); las licencias estan en `LICENSES/`.
- Las cifras de rendimiento en GPU del benchmark se tomaron con otro trabajo compartiendo la GPU, por lo que pueden estar afectadas.
- Riesgo de alucinacion no aplicable en el sentido de generacion de texto; el riesgo principal es una pronunciacion incorrecta en entradas fuera del dominio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-5M
- Version de 1M parametros: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-1M
- Modelo multilingue de la serie: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
- Resultados de benchmark y frases de prueba: https://huggingface.co/viswamaicoe/vachik-tts-sample
- Muestras de audio: https://huggingface.co/viswamaicoe/vachik-tts-sample/resolve/main/vachik-spanda-hindi-5M/0.mp3
- Voz de origen Kokoro-82M (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio de codigo de la libreria `vachik`: no disponible (la model card indica `<code-repo-url>` sin URL concreta)

# viswamaicoe/vachik-spanda-telugu-callcentre-5M

## Resumen

Vachik Spanda Telugu call-centre 5M es un modelo de síntesis de voz (text-to-speech) en telugu desarrollado por viswamaicoe dentro de la serie Vachik TTS. Su particularidad es el tamano: 5,27 millones de parametros en formato ONNX int8 que ocupan 5,4 MB en disco, lo que permite ejecutarlo en un solo hilo de CPU sin necesidad de PyTorch, unicamente con numpy y onnxruntime. Genera audio a 16 kHz y comienza a emitir sonido en pocos milisegundos, con un factor de tiempo real (RTF) de aproximadamente 0,04.

El modelo implementa la arquitectura que el autor denomina Spanda (pulso): un decodificador en streaming que alimenta un vocoder de tipo source-filter (FARGAN, procedente de Opus) y construye el habla pulso a pulso. La voz es una persona sintetica de call-centre (femenina, tono calmado y profesional) disenada a partir de una descripcion textual con Indic Parler-TTS y locutada por IndicF5, ambos de AI4Bharat; no corresponde a ninguna persona real.

Es relevante para escenarios de telefonia y atencion al cliente en telugu donde el coste computacional y la latencia importan: ofrece un CER del 0,25 % y un MOS predicho de 3,60 en frases no vistas, compitiendo con modelos hasta 250 veces mas grandes en calidad de pronunciacion, aunque con limitaciones claras de expresividad y normalizacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador en streaming (Spanda) + vocoder source-filter FARGAN |
| Parametros totales | 5,27 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase; sin ventana de contexto declarada) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | telugu (te) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Frecuencia de muestreo | 16 kHz |
| Tamano en disco | 5,4 MB |
| Dependencias de runtime | numpy, onnxruntime (sin PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Spanda descrita por el autor: un decodificador en streaming que genera la senal de voz de forma incremental y alimenta un vocoder source-filter basado en FARGAN (el vocoder de Opus, licencia BSD-3-Clause). El codigo de runtime sigue el diseno PiVo (Apache-2.0). El resultado es un pipeline que produce tramas de 10 ms y puede empezar a sonar en 6-25 ms, lo que lo hace apto para reproduccion en tiempo real sobre CPU.

La voz se construyo de forma sintetica: se definio mediante una descripcion textual con Indic Parler-TTS (AI4Bharat, Apache-2.0) y se sintetizo con IndicF5 (AI4Bharat, MIT). El autor no detalla el volumen de datos de entrenamiento ni la composicion del corpus, aunque menciona que el conjunto de texto de referencia contiene 177 000 frases y que las frases de evaluacion se comprobaron contra ese corpus para descartar solapamientos (incluidos solapamientos de seis palabras). No se documenta el uso de RLHF ni de DPO; se trata de un modelo TTS, no de un modelo de lenguaje.

## Capacidades

- Sintesis de voz en telugu a partir de texto en escritura nativa con puntuacion normal.
- Generacion de audio a 16 kHz en formato float32 (numpy) o WAV.
- Streaming de audio por tramas de 10 ms con baja latencia inicial (6-25 ms).
- Ejecucion en CPU de un solo hilo, sin GPU ni PyTorch.
- Interfaz de linea de comandos (`vachik -m ... "texto" -o out.wav`).
- Voz unica sintetica de persona de call-centre (femenina, calmada y profesional).
- Front-end deterministico que rechaza entradas que no puede pronunciar (digitos, letras latinas) en lugar de adivinar.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento (no aplica a un modelo TTS).

## Casos de uso

- Atencion al cliente telefonica automatizada: el modelo puede leer respuestas y menus IVR en telugu con latencia de milisegundos sobre CPU, lo que permite desplegarlo en centralitas o PBX sin infraestructura GPU.
- Avisos y notificaciones transaccionales: lectura de confirmaciones de reembolso, numeros de incidencia o estados de pedido, con la salvedad de que los numeros deben escribirse como palabras.
- Sistemas de respuesta de voz interactiva (IVR) en streaming: la generacion por tramas de 10 ms permite empezar a hablar antes de tener la frase completa, reduciendo la percepcion de espera.
- Kioscos y dispositivos embebidos de bajo consumo: los 5,4 MB y la dependencia solo de numpy/onnxruntime permiten integrarlo en hardware limitado o en el borde.
- Prototipado rapido de asistentes en telugu: instalacion con `pip install vachik` y carga directa desde Hugging Face para validar flujos conversacionales.
- Generacion de audios de formacion o demostracion para call-centres: la voz profesional y estable sirve para producir material de ejemplo reproducible sin locutor humano.
- Pruebas de regresion de pipelines de voz: su determinismo y bajo coste lo hacen util como referencia en tests automatizados de ASR o de sistemas de dialogo.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card), sobre 30 frases de call-centre en telugu no vistas durante el entrenamiento:

| Metrica | Valor |
|---|---|
| CER % (IndicConformer-600M) | 0,25 |
| MOS predicho (UTMOS22, escala 1-5) | 3,60 |
| RTF en CPU (1 hilo, NVIDIA GB10 aarch64) | ~0,04 |
| Latencia hasta el primer audio | 6-25 ms |

Comparativa publicada por el autor con otros modelos TTS para telugu:

| Modelo | Tamano en disco | CER % telugu | MOS (UTMOS22) | RTF CPU | Licencia |
|---|---|---|---|---|---|
| Vachik Bhava Indic 82M | 42 MB | 0,49 | 3,59 | 0,36 | CC-BY-SA-4.0 |
| **Vachik Spanda Telugu call-centre 5M** | 5,4 MB | 0,25 | 3,60 | 0,04 (1 hilo) | CC-BY-4.0 |
| Vachik Spanda Telugu call-centre 1M | 1,0 MB | 0,31 | 3,34 | 0,02 (1 hilo) | CC-BY-4.0 |
| indic-tiny-tts | 90 MB | 0,61 | 2,71 | 0,05 | CC-BY-4.0 |
| MMS-TTS | 145 MB | 3,39 | 3,50 | 0,25 | CC-BY-NC-4.0 |
| SYSPIN VITS | 333 MB | 1,75 | 3,52 | 0,33 | CC-BY-4.0 |
| IndicF5 | 1,4 GB | 0,25 | 4,03 | 34 (GPU 2,9) | MIT |
| Indic Parler-TTS | 3,8 GB | 0,98 | 3,28 | 21 (GPU 7,4) | Apache-2.0 |
| Svara-TTS v1 | 13,3 GB | 2,63 | 3,47 | solo GPU (8,9) | Apache-2.0 (base Llama-3.2) |

Notas metodologicas del autor: el CER se calcula sobre transcripciones de IndicConformer-600M ignorando espacios, puntuacion y nukta; el MOS es una prediccion de UTMOS22 (entrenado en ingles, orientativo para lenguas indias) sobre audio normalizado a -23 LUFS, no una prueba de escucha humana; las cifras de GPU se tomaron con otro trabajo compartiendo la GPU. Medicion del 29 de noviembre de 2026.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU con numpy y onnxruntime.
- Memoria RAM estimada: muy baja, coherente con un modelo de 5,4 MB (no se publica cifra exacta).
- GPU recomendadas: no necesarias. El autor reporta RTF 0,04 en un solo hilo de CPU (NVIDIA GB10 aarch64).
- Cabe en cualquier GPU de consumo, e incluso en dispositivos sin GPU; tambien en hardware embebido por el reducido tamano.
- Opciones de despliegue: libreria `vachik` (pip), onnxruntime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: primer audio en 6-25 ms; RTF aproximado de 0,04 en CPU de un hilo, es decir, unas 25 veces mas rapido que el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idioma | CER % | MOS | Licencia | Ejecucion |
|---|---|---|---|---|---|---|
| Vachik Spanda 5M | 5,27 M / 5,4 MB | telugu | 0,25 | 3,60 | CC-BY-4.0 | CPU 1 hilo, RTF 0,04 |
| Vachik Spanda 1M | 1 M / 1,0 MB | telugu | 0,31 | 3,34 | CC-BY-4.0 | CPU 1 hilo, RTF 0,02 |
| IndicF5 | 1,4 GB | indias | 0,25 | 4,03 | MIT | CPU RTF 34 / GPU 2,9 |
| Indic Parler-TTS | 3,8 GB | indias | 0,98 | 3,28 | Apache-2.0 | CPU RTF 21 / GPU 7,4 |
| MMS-TTS | 145 MB | multiples | 3,39 | 3,50 | CC-BY-NC-4.0 | CPU RTF 0,25 |

El modelo de 5M iguala en CER a IndicF5 (0,25) con un tamano unas 260 veces menor y un coste de inferencia muy inferior, pero queda por debajo en naturalidad percibida (3,60 frente a 4,03) y no ofrece control expresivo ni clonacion de voz. Frente a MMS-TTS mejora claramente la pronunciacion en telugu y ademas permite uso comercial (CC-BY-4.0 frente a CC-BY-NC-4.0).

## Limitaciones y advertencias

- Una sola voz y un solo estilo: no hay control de emocion, enfasis ni prosodia.
- Salida a 16 kHz, adecuada para telefonia pero no para calidad de estudio.
- Sin normalizacion de numeros: fechas, cifras y cantidades deben escribirse como palabras; el front-end rechaza digitos y letras latinas.
- Sin soporte de code-mixing (mezcla de telugu con ingles u otros idiomas).
- El MOS es una prediccion de UTMOS22, entrenado en ingles, por lo que es solo orientativo para lenguas indias; no sustituye a una prueba de escucha humana.
- Riesgo de artefactos o pronunciacion incorrecta en palabras fuera del dominio de call-centre; el CER de 0,25 % se midio sobre un conjunto reducido de 30 frases.
- La licencia CC-BY-4.0 permite uso comercial, pero exige atribucion a Indic Parler-TTS (Apache-2.0) e IndicF5 (MIT) de AI4Bharat, a SYSPIN por el texto de las frases y a PiVo (Apache-2.0) y FARGAN/Opus (BSD-3-Clause) por el codigo y el vocoder.
- El repositorio contiene solo los ficheros del modelo; el codigo se distribuye aparte en la libreria `vachik`.
- No se documentan sesgos demograficos mas alla de que la voz es sintetica y no corresponde a ninguna persona real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/vachik-spanda-telugu-callcentre-5M
- Version de 1M: https://huggingface.co/viswamaicoe/vachik-spanda-telugu-callcentre-1M
- Modelo multilingue de la serie (7 lenguas indias e ingles indio): https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
- Resultados completos y frases de test: https://huggingface.co/viswamaicoe/vachik-tts-sample
- Repositorio de codigo: enlace no disponible (la model card indica `<code-repo-url>` sin URL resuelta)
- Indic Parler-TTS (AI4Bharat): no disponible en la informacion proporcionada
- IndicF5 (AI4Bharat): no disponible en la informacion proporcionada

# viswamaicoe/vachik-spanda-telugu-callcentre-1M

## Resumen

Vachik Spanda Telugu call-centre 1M es un modelo de sintesis de voz (text-to-speech) en telugu, desarrollado por el usuario viswamaicoe dentro de la serie Vachik TTS. Se trata de un sistema extremadamente compacto: 0,87 millones de parametros en formato ONNX int8 que ocupa 0,97 MB en disco. Su proposito es generar voz sintetica de una persona ficticia de atencion al cliente (femenina, tono calmado y profesional) directamente en CPU, sin necesidad de GPU ni de PyTorch, empleando unicamente numpy y onnxruntime.

La arquitectura combina un decodificador en streaming con un vocoder de tipo source-filter (FARGAN, procedente de Opus) que construye el habla pulso a pulso de tono. El modelo produce audio a 16 kHz y es capaz de empezar a hablar en 3-4 ms, con un factor de tiempo real de aproximadamente 0,02 en un solo hilo de CPU. Esto lo hace idoneo para entornos de telefonia y sistemas embebidos donde los recursos son minimos.

El modelo esta pensado especificamente para el dominio de centros de llamadas en telugu: frases de atencion al cliente, numeros de incidencia y confirmaciones de reembolso. Su licencia CC-BY-4.0 permite uso comercial con atribucion. La version de 5M parametros del mismo autor ofrece mejor calidad (CER 0,25 % y MOS 3,60) a cambio de un mayor tamano (5,4 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador en streaming con vocoder source-filter FARGAN (basada en PiVo) |
| Parametros totales | 0,87 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS, sin contexto de texto definido) |
| Tipos de cuantizacion | int8 ONNX |
| Idiomas soportados | telugu (te) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (int8) |
| Frecuencia de muestreo | 16 kHz |
| Tamano en disco | 0,97 MB |
| Dependencias | numpy, onnxruntime (sin PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Spanda de la serie Vachik: un decodificador en streaming que alimenta un vocoder de tipo source-filter (FARGAN, derivado del codec Opus) y que genera la senal de voz pulso a pulso de tono. El runtime se basa en PiVo (Apache-2.0) y el vocoder FARGAN procede de Opus (BSD-3-Clause). El modelo se distribuye como un grafo ONNX cuantizado a int8, lo que permite inferencia en CPU con un solo hilo.

La voz se diseno a partir de una descripcion textual con Indic Parler-TTS (AI4Bharat, Apache-2.0) y fue locutada por IndicF5 (AI4Bharat, MIT); no corresponde a ninguna persona real. Los textos de las frases de entrenamiento provienen de SYSPIN (IISc Bengaluru / ARTPARK, CC-BY-4.0). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles.

La innovacion principal es la eficiencia extrema: 0,87 M de parametros y menos de 1 MB en disco, con capacidad de streaming en tiempo real en CPU y latencia de primer audio de 3-4 ms.

## Capacidades

- Sintesis de voz (text-to-speech) en telugu a partir de texto en escritura nativa con puntuacion normal.
- Generacion de audio a 16 kHz en formato float32 numpy.
- Streaming de audio en tramas de 10 ms, con el primer frame disponible a los pocos milisegundos.
- Inferencia en CPU con un solo hilo, sin GPU ni PyTorch.
- Voz femenina sintetica de estilo profesional y calmado, orientada a atencion al cliente.
- Interfaz de linea de comandos y API Python mediante la libreria `vachik`.
- Front-end deterministico que rechaza entradas que no puede pronunciar (digitos, letras latinas) en lugar de adivinar.
- No soporta control de emocion, enfasis, normalizacion de numeros ni code-mixing.

## Casos de uso

- Atencion al cliente telefonica automatizada: el modelo genera respuestas habladas en telugu para flujos IVR y agentes de voz, con latencia de primer audio de 3-4 ms y RTF de 0,02 en CPU, lo que permite operar en servidores sin GPU.
- Confirmacion de reembolsos y tramites: frases como la confirmacion de abono en cinco dias laborables se sintetizan con calidad telefonica suficiente (16 kHz) para su reproduccion en llamadas.
- Lectura de numeros de incidencia y referencias: el modelo pronuncia secuencias de digitos escritas como palabras, util para comunicar identificadores de ticket en un centro de llamadas.
- Sistemas embebidos y dispositivos de bajo consumo: al requerir solo numpy y onnxruntime y ocupar menos de 1 MB, puede desplegarse en hardware con recursos muy limitados, incluidos entornos aarch64.
- Prototipado rapido de asistentes de voz en telugu: la instalacion via `pip install vachik` y la carga desde Hugging Face permiten integrar TTS en pocos minutos sin infraestructura de GPU.
- Generacion de avisos y notificaciones pregrabadas: sintesis por lotes de mensajes de atencion al cliente para su uso en campanas telefonicas o mensajeria de voz.
- Pruebas de integracion en pipelines de telefonia: el streaming en tramas de 10 ms facilita la conexion con sistemas de telefonia en tiempo real (SIP, RTP) que requieren baja latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (30 frases de centro de llamadas en telugu no vistas en entrenamiento):

| Modelo | Tamano en disco | CER telugu % | MOS telugu (UTMOS22) | RTF CPU | Licencia |
|---|---|---|---|---|---|
| Vachik Bhava Indic 82M | 42 MB | 0,49 | 3,59 | 0,36 | CC-BY-SA-4.0 |
| Vachik Spanda Telugu call-centre 5M | 5,4 MB | 0,25 | 3,60 | 0,04 (1 hilo) | CC-BY-4.0 |
| **Vachik Spanda Telugu call-centre 1M** | **1,0 MB** | **0,31** | **3,34** | **0,02 (1 hilo)** | **CC-BY-4.0** |
| indic-tiny-tts | 90 MB | 0,61 | 2,71 | 0,05 | CC-BY-4.0 |
| MMS-TTS | 145 MB | 3,39 | 3,50 | 0,25 | CC-BY-NC-4.0 |
| SYSPIN VITS | 333 MB | 1,75 | 3,52 | 0,33 | CC-BY-4.0 |
| IndicF5 | 1,4 GB | 0,25 | 4,03 | 34 (GPU 2,9) | MIT |
| Indic Parler-TTS | 3,8 GB | 0,98 | 3,28 | 21 (GPU 7,4) | Apache-2.0 |
| Svara-TTS v1 | 13,3 GB | 2,63 | 3,47 | solo GPU (8,9) | Apache-2.0 (base Llama-3.2) |

Notas metodologicas del autor: 30 frases en hindi y 30 en telugu de centro de llamadas ausentes del texto de entrenamiento (verificado contra 177k frases, incluidas coincidencias de 6 palabras). Mismas frases para todos los modelos, una voz femenina por modelo, ajustes segun cada model card. CER calculado sobre transcripciones de AI4Bharat IndicConformer-600M, ignorando espacios, puntuacion y nukta. MOS predicho por UTMOS22 sobre audio a 16 kHz igualado en sonoridad (-23 LUFS); es una prediccion del modelo, no una prueba de escucha humana, y UTMOS22 esta entrenado en ingles, por lo que es solo una guia aproximada para lenguas indias. Velocidad medida en CPU NVIDIA GB10 (aarch64); las cifras de GPU se tomaron con otro trabajo compartiendo la GPU. Medicion del 29 de noviembre de 2026.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (inferencia en CPU, sin GPU).
- GPU recomendadas: no necesarias; el modelo esta disenado para CPU.
- Cabe en cualquier CPU consumer: requiere un solo hilo y menos de 1 MB de pesos.
- Opciones de despliegue: libreria `vachik` sobre onnxruntime (Python), o CLI `vachik -m ...`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia: primer audio en 3-4 ms; RTF aproximado de 0,02 en un hilo de CPU (NVIDIA GB10 aarch64).
- Throughput: no disponible mas alla del RTF indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER telugu % | MOS (UTMOS22) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vachik Spanda Telugu call-centre 1M | 0,87 M | no disponible | 0,31 | 3,34 | CC-BY-4.0 | Hugging Face |
| Vachik Spanda Telugu call-centre 5M | no disponible (5,4 MB) | no disponible | 0,25 | 3,60 | CC-BY-4.0 | Hugging Face |
| indic-tiny-tts | no disponible (90 MB) | no disponible | 0,61 | 2,71 | CC-BY-4.0 | Hugging Face |
| IndicF5 | no disponible (1,4 GB) | no disponible | 0,25 | 4,03 | MIT | Hugging Face |

Frente a indic-tiny-tts, el modelo de 1M ofrece mejor CER (0,31 frente a 0,61) y mejor MOS (3,34 frente a 2,71) con un tamano mucho menor (1,0 MB frente a 90 MB). Frente a IndicF5, la calidad es inferior (CER 0,31 frente a 0,25; MOS 3,34 frente a 4,03) pero el coste computacional es drasticamente menor: RTF 0,02 en CPU frente a 34 en CPU y 2,9 en GPU. La version de 5M del mismo autor mejora ambos metricas a cambio de 5,4 MB.

## Limitaciones y advertencias

- Una sola voz y un solo estilo de habla; no hay control de emocion ni de enfasis.
- Salida a 16 kHz, adecuada para telefonia pero no para calidad de estudio.
- Sin normalizacion de numeros ni soporte de code-mixing: los digitos y letras latinas deben escribirse como palabras; el front-end rechaza lo que no puede pronunciar.
- El MOS es una prediccion de UTMOS22 (entrenado en ingles), no una prueba de escucha humana; la calidad percibida en telugu puede diferir.
- El CER se calcula con transcripciones automaticas de IndicConformer-600M, no con transcripcion humana.
- Riesgo de alucinacion acustica o pronunciacion incorrecta en palabras fuera del dominio de centro de llamadas, dado el entrenamiento especifico.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es obligatorio atribuir a Indic Parler-TTS (Apache-2.0) e IndicF5 (MIT) de AI4Bharat y a SYSPIN (IISc Bengaluru / ARTPARK, CC-BY-4.0) por el texto de las frases.
- El repositorio solo contiene los ficheros del modelo; el codigo reside en la libreria `vachik`, cuya URL aparece como marcador `<code-repo-url>` en la model card.
- No se detallan sesgos especificos ni el volumen de datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/vachik-spanda-telugu-callcentre-1M
- Version de 5M parametros: https://huggingface.co/viswamaicoe/vachik-spanda-telugu-callcentre-5M
- Modelo Bhava Indic 82M: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
- Resultados y frases de prueba: https://huggingface.co/viswamaicoe/vachik-tts-sample
- Muestras de audio: https://huggingface.co/viswamaicoe/vachik-tts-sample/resolve/main/vachik-spanda-telugu-callcentre-1M/0.mp3
- Repositorio de codigo de la libreria `vachik`: no disponible (la model card lo referencia como `<code-repo-url>`)
- Indic Parler-TTS (AI4Bharat): no disponible en la informacion proporcionada
- IndicF5 (AI4Bharat): no disponible en la informacion proporcionada

# viswamaicoe/vachik-spanda-hindi-1M

## Resumen

Vachik Spanda Hindi 1M es un modelo de síntesis de voz (text-to-speech) en hindi desarrollado por viswamaicoe dentro de la serie Vachik TTS. Su rasgo distintivo es el tamano: 0,87 millones de parametros en formato ONNX int8 que ocupan 0,97 MB en disco, lo que permite generar audio a 16 kHz en un solo hilo de CPU con un factor de tiempo real (RTF) de aproximadamente 0,02. El nombre "Spanda" (स्पन्द, pulso) hace referencia a la arquitectura de decodificador en streaming que alimenta un vocoder source-filter y construye el habla pulso de tono a pulso de tono.

El modelo resuelve un problema muy concreto: sintesis de voz en hindi con latencia minima y sin dependencias pesadas. Solo requiere numpy y onnxruntime, sin PyTorch, y empieza a emitir audio en 3-4 milisegundos, lo que lo hace adecuado para telefonia, sistemas de respuesta vocal interactiva y despliegues en dispositivos con recursos limitados. La voz de origen es `hf_alpha` de Kokoro-82M (hexgrad, Apache-2.0).

Es relevante ahora porque demuestra que un TTS inteligible en hindi cabe en menos de 1 MB y se ejecuta en CPU commodity, algo que hasta hace poco requeria modelos de decenas o cientos de megabytes. El autor publica una version mayor, vachik-spanda-hindi-5M, con mejor calidad (CER 0,26 % y MOS 3,93) a cambio de 5,4 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador en streaming + vocoder source-filter (FARGAN, derivado de Opus) |
| Parametros totales | 0,87 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, sin ventana de contexto textual) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | hindi (hi) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la serie Spanda: un decodificador en streaming que genera la senal de excitacion y un vocoder source-filter basado en FARGAN (procedente de Opus, BSD-3-Clause) que sintetiza el habla pulso a pulso. El runtime sigue el diseno PiVo (Apache-2.0). La salida es audio de 16 kHz en float32. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el autor indica que la voz se toma de Kokoro-82M (`hf_alpha`) y que el texto de las frases de prueba proviene de SYSPIN (IISc Bengaluru / ARTPARK).

El front end es determinista y rechaza entradas que no puede pronunciar (digitos, letras latinas) en lugar de adivinar, lo que implica que no hay normalizacion de numeros ni soporte de code-mixing. El modelo se distribuye como ONNX int8 y se ejecuta con onnxruntime, sin necesidad de PyTorch.

## Capacidades

- Sintesis de voz en hindi a partir de texto en escritura nativa con puntuacion normal.
- Generacion de audio a 16 kHz en float32.
- Streaming: emite tramas de 10 ms y la primera trama aparece a los pocos milisegundos.
- Inferencia en CPU con un solo hilo, sin GPU.
- Dependencias minimas: numpy y onnxruntime.
- Interfaz de linea de comandos (`vachik -m ...`) y API Python (`vachik.from_pretrained`, `tts(...)`, `tts.stream(...)`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No soporta vision ni audio de entrada; solo texto a audio.
- Una sola voz y un solo estilo de habla; sin control de emocion ni enfasis.

## Casos de uso

- Atencion al cliente telefonica automatizada: el modelo puede leer respuestas y menus en hindi con latencia de milisegundos y RTF 0,02 en CPU, lo que permite atender llamadas concurrentes en un servidor sin GPU.
- Sistemas de respuesta vocal interactiva (IVR): la emision en streaming de tramas de 10 ms encaja con pipelines de telefonia que necesitan audio continuo de baja latencia.
- Lectura de confirmaciones y numeros de incidencia: las frases de ejemplo de la model card (numeros de resena, plazos de reembolso) muestran su uso para locuciones cortas y repetitivas en centros de llamadas.
- Despliegue en dispositivos embebidos o de bajo consumo: al ocupar menos de 1 MB y requerir solo onnxruntime, cabe en entornos con restricciones de memoria y sin acelerador.
- Pruebas y prototipado rapido de interfaces de voz en hindi: el arranque en 3-4 ms y la instalacion via `pip install vachik` permiten iterar sin infraestructura pesada.
- Generacion de avisos y notificaciones pregrabadas en hindi para aplicaciones moviles o sistemas de megafonia, donde la calidad de telefonia (16 kHz) es suficiente.
- Como base de comparacion o ablation en investigacion de TTS ultraligero: sirve de referencia de tamano minimo frente a modelos de 5M, 82M o 327 MB.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 30 frases de call-centre en hindi no vistas en entrenamiento (CER con IndicConformer-600M; MOS predicho con UTMOS22, escala 1-5; RTF en CPU NVIDIA GB10 aarch64, un hilo):

| Modelo | Tamano en disco | CER hindi % | MOS hindi (UTMOS22) | RTF CPU | Licencia |
|---|---|---|---|---|---|
| Vachik Bhava Indic 82M | 42 MB | 1,37 | 3,66 | 0,36 | CC-BY-SA-4.0 |
| Vachik Spanda Hindi 5M | 5,4 MB | 0,26 | 3,93 | 0,04 (1 hilo) | CC-BY-4.0 |
| **Vachik Spanda Hindi 1M** | **1,0 MB** | **0,77** | **3,76** | **0,02 (1 hilo)** | **CC-BY-4.0** |
| indic-tiny-tts | 90 MB | 1,10 | 3,47 | 0,05 | CC-BY-4.0 |
| MMS-TTS | 145 MB | 2,11 | 3,71 | 0,25 | CC-BY-NC-4.0 |
| Kokoro-82M (stock, hindi) | 327 MB | 0,64 | 4,35 | 0,38 | Apache-2.0 |
| SYSPIN VITS | 333 MB | 1,62 | 3,87 | 0,33 | CC-BY-4.0 |
| IndicF5 | 1,4 GB | 1,02 | 3,81 | 34 (GPU 2,9) | MIT |
| Indic Parler-TTS | 3,8 GB | 0,97 | 3,59 | 21 (GPU 7,4) | Apache-2.0 |
| Veena | 7,6 GB | 1,17 | 3,38 | solo GPU (9,9) | Apache-2.0 |
| Svara-TTS v1 | 13,3 GB | 0,53 | 4,08 | solo GPU (8,9) | Apache-2.0 (base Llama-3.2) |

El autor advierte que el MOS es una prediccion de modelo (UTMOS22, entrenado en ingles) y no una prueba de escucha humana, y que las cifras de GPU se tomaron con otro trabajo compartiendo la GPU. Medicion del 29 de noviembre de 2026.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU con onnxruntime.
- Memoria RAM: el modelo pesa 0,97 MB en disco; el consumo en memoria es minimo (orden de decenas de MB incluyendo el runtime).
- GPU recomendadas: no necesarias. Funciona en cualquier CPU x86 o aarch64.
- GPU consumer: irrelevante, ya que no requiere GPU; puede ejecutarse en paralelo a cargas de GPU sin competir por VRAM.
- Despliegue: libreria `vachik` (pip) sobre onnxruntime; tambien via CLI `vachik -m ...`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS ONNX de este tipo).
- Latencia y throughput: primera muestra de audio en 3-4 ms; RTF aproximado de 0,02 en un hilo de CPU NVIDIA GB10 aarch64, es decir, unas 50 veces mas rapido que el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | CER hindi % | MOS (UTMOS22) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vachik Spanda Hindi 1M | 0,87 M / 1,0 MB | no aplica | 0,77 | 3,76 | CC-BY-4.0 | Hugging Face |
| Vachik Spanda Hindi 5M | no disponible / 5,4 MB | no aplica | 0,26 | 3,93 | CC-BY-4.0 | Hugging Face |
| Kokoro-82M (hindi) | 82 M / 327 MB | no aplica | 0,64 | 4,35 | Apache-2.0 | Hugging Face |
| IndicF5 | no disponible / 1,4 GB | no aplica | 1,02 | 3,81 | MIT | Hugging Face |

Frente a Kokoro-82M, el modelo de viswamaicoe pierde calidad (MOS 3,76 frente a 4,35) pero reduce el tamano en mas de dos ordenes de magnitud y el RTF en CPU de 0,38 a 0,02. Frente a IndicF5, gana en latencia y tamano a costa de una ligera perdida de CER y MOS. Su hermano de 5M ofrece mejor calidad con solo 4,4 MB adicionales.

## Limitaciones y advertencias

- Una sola voz y un solo estilo de habla; no hay control de emocion ni de enfasis.
- Salida a 16 kHz, adecuada para telefonia pero no para calidad de estudio.
- Sin normalizacion de numeros ni soporte de code-mixing: hay que escribir cifras, fechas y cantidades como palabras.
- El front end rechaza digitos y letras latinas en lugar de intentar pronunciarlos.
- El MOS es una prediccion de UTMOS22 (entrenado en ingles) y no una prueba de escucha humana; debe interpretarse como orientativo para hindi.
- Riesgo de alucinacion acustica o pronunciacion incorrecta en palabras fuera del dominio de entrenamiento; el CER de 0,77 % se midio sobre frases de call-centre.
- Licencia CC-BY-4.0: permite uso comercial con atribucion. Es necesario atribuir a Kokoro-82M (hexgrad, Apache-2.0) y a SYSPIN (IISc Bengaluru / ARTPARK, CC-BY-4.0) por el texto de las frases; el codigo de runtime sigue PiVo (Apache-2.0) y el vocoder FARGAN procede de Opus (BSD-3-Clause).
- Solo soporta hindi; no hay version multilingue en este modelo (la serie Bhava Indic 82M cubre siete lenguas indias e ingles indio).
- El repositorio contiene solo los ficheros del modelo; el codigo vive en la libreria `vachik` y el enlace al repositorio de codigo aparece como marcador sin resolver en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-1M
- Version mayor (5M): https://huggingface.co/viswamaicoe/vachik-spanda-hindi-5M
- Modelo multilingue de la serie: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
- Resultados completos y frases de prueba: https://huggingface.co/viswamaicoe/vachik-tts-sample
- Muestras de audio: https://huggingface.co/viswamaicoe/vachik-tts-sample/resolve/main/vachik-spanda-hindi-1M/0.mp3 (y 1.mp3, 2.mp3)
- Kokoro-82M (voz de origen): https://huggingface.co/hexgrad/Kokoro-82M
- SYSPIN (texto de las frases): no disponible
- Repositorio de codigo de la libreria `vachik`: no disponible (marcador sin resolver en la model card)

# viswamaicoe/vachik-spanda-hindi-callcentre-5M

## Resumen

Vachik Spanda Hindi call-centre 5M es un modelo de síntesis de voz (text-to-speech) en hindi, desarrollado por el usuario viswamaicoe dentro de la serie Vachik TTS. Se trata de un modelo extremadamente compacto: 5,27 millones de parámetros en formato ONNX int8 que ocupa 5,4 MB en disco. Su objetivo es ofrecer una voz sintética de atención al cliente (persona femenina, tono calmado y profesional) que pueda ejecutarse en streaming sobre una sola hebra de CPU, sin necesidad de PyTorch ni de GPU.

La arquitectura, denominada Spanda (स्पन्द, "pulso"), combina un decodificador en streaming con un vocoder de tipo source-filter (FARGAN) que construye el habla pulso a pulso. El modelo genera audio a 16 kHz y depende únicamente de numpy y onnxruntime, lo que simplifica enormemente el despliegue en entornos de telefonía o sistemas embebidos. La voz es sintética y se creó a partir de una descripción textual con Indic Parler-TTS y se locutó con IndicF5, ambos de AI4Bharat; no corresponde a ninguna persona real.

Su relevancia radica en la relación entre calidad y coste computacional: con un factor de tiempo real de aproximadamente 0,04 sobre una hebra de CPU, permite síntesis en tiempo real en hardware muy modesto. Está pensado específicamente para el dominio de atención al cliente en hindi, con una ventana de evaluación de 30 frases no vistas de ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador en streaming con vocoder source-filter FARGAN (familia Spanda) |
| Parametros totales | 5,27 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Hindi (hi) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (int8) |
| Tamano en disco | 5,4 MB |
| Frecuencia de muestreo de salida | 16 kHz |
| Dependencias de runtime | numpy, onnxruntime (sin PyTorch) |

## Arquitectura y entrenamiento

La arquitectura Spanda se articula en dos componentes: un decodificador en streaming que genera la representación acústica de forma incremental y un vocoder de tipo source-filter basado en FARGAN (procedente de Opus, licencia BSD-3-Clause) que sintetiza la señal construyendo el habla un pulso de tono cada vez. El runtime sigue el diseño de PiVo (Apache-2.0). El resultado es un modelo de 5,27 M de parámetros exportado a ONNX en int8, con un front-end de texto determinista que rechaza entradas que no puede pronunciar (dígitos, letras latinas) en lugar de adivinar.

No se han publicado en la información disponible detalles sobre el volumen de datos de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en TTS). La voz se diseñó a partir de una descripción textual con Indic Parler-TTS (AI4Bharat, Apache-2.0) y se locutó con IndicF5 (AI4Bharat, MIT). El texto de las frases de evaluación procede de SYSPIN (IISc Bengaluru / ARTPARK, CC-BY-4.0). La innovación principal es la capacidad de streaming con latencia de primera muestra de audio de 6 a 25 ms sobre una sola hebra de CPU.

## Capacidades

- Síntesis de voz en hindi a partir de texto en escritura nativa con puntuación normal.
- Generación de audio a 16 kHz en formato float32 numpy.
- Streaming de audio en tramas de 10 ms, con la primera trama disponible en pocos milisegundos.
- Ejecución en CPU de una sola hebra, sin GPU ni PyTorch.
- Interfaz de línea de comandos y API Python mediante la librería `vachik`.
- Front-end determinista que rechaza entradas no pronunciables (dígitos, letras latinas) en lugar de aproximarlas.
- No soporta tool calling, agentes, visión, audio de entrada ni modo de razonamiento (es un modelo TTS puro).
- No soporta normalización de números, fechas ni cantidades: deben escribirse como palabras.
- No soporta code-mixing (mezcla de hindi con inglés u otros idiomas).

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo puede sintetizar respuestas en hindi en tiempo real sobre CPU, integrándose en un IVR o en un agente conversacional que necesite locución inmediata sin infraestructura GPU.
- Sistemas de respuesta de voz interactiva (IVR) en entornos con recursos limitados: su tamaño de 5,4 MB y su dependencia exclusiva de numpy y onnxruntime permiten desplegarlo en servidores modestos o dispositivos edge.
- Anuncios y avisos automatizados en hindi: lectura de confirmaciones, números de incidencia o estados de pedido, siempre que los números se escriban como palabras en el texto de entrada.
- Pruebas de integración continua de pipelines de voz: su bajo coste computacional y su latencia mínima lo hacen adecuado para tests automatizados de sistemas TTS en CI/CD.
- Prototipado rápido de asistentes de voz en hindi: la instalación mediante `pip install vachik` y la carga desde Hugging Face permiten tener audio en pocos minutos.
- Generación de audio para maquetas y demos de productos dirigidos al mercado hindi, donde no se requiere calidad de estudio sino una voz inteligible y consistente.
- Síntesis en streaming para aplicaciones de lectura de texto en hindi en dispositivos de bajos recursos, gracias a su factor de tiempo real de 0,04 en una hebra de CPU.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre 30 frases de atención al cliente en hindi no vistas durante el entrenamiento:

| Metrica | Valor | Notas |
|---|---|---|
| CER % (IndicConformer-600M) | 0,50 | No verificado |
| MOS predicho (UTMOS22) | 3,01 | No verificado; escala 1-5 |

Comparativa publicada por el autor (mismas 30 frases, una voz femenina por modelo):

| Modelo | Tamano en disco | CER % hindi | MOS (UTMOS22) | RTF CPU | Licencia |
|---|---|---|---|---|---|
| Vachik Bhava Indic 82M | 42 MB | 1,37 | 3,66 | 0,36 | CC-BY-SA-4.0 |
| Vachik Spanda Hindi call-centre 5M | 5,4 MB | 0,50 | 3,01 | 0,04 (1 hebra) | CC-BY-4.0 |
| Vachik Spanda Hindi call-centre 1M | 1,0 MB | 1,17 | 2,81 | 0,02 (1 hebra) | CC-BY-4.0 |
| indic-tiny-tts | 90 MB | 1,10 | 3,47 | 0,05 | CC-BY-4.0 |
| MMS-TTS | 145 MB | 2,11 | 3,71 | 0,25 | CC-BY-NC-4.0 |
| Kokoro-82M (stock, hindi) | 327 MB | 0,64 | 4,35 | 0,38 | Apache-2.0 |
| SYSPIN VITS | 333 MB | 1,62 | 3,87 | 0,33 | CC-BY-4.0 |
| IndicF5 | 1,4 GB | 1,02 | 3,81 | 34 (GPU 2,9) | MIT |
| Indic Parler-TTS | 3,8 GB | 0,97 | 3,59 | 21 (GPU 7,4) | Apache-2.0 |
| Veena | 7,6 GB | 1,17 | 3,38 | Solo GPU (9,9) | Apache-2.0 |
| Svara-TTS v1 | 13,3 GB | 0,53 | 4,08 | Solo GPU (8,9) | Apache-2.0 (base Llama-3.2) |

El autor advierte de que el MOS es una predicción de modelo (UTMOS22, entrenado en inglés) y no una prueba de escucha humana, por lo que es solo una guía aproximada para lenguas indias. Las mediciones se realizaron el 29 de noviembre de 2026 sobre una CPU NVIDIA GB10 (aarch64); las cifras de GPU se tomaron con otro trabajo compartiendo la GPU. Los resultados completos y las frases de prueba están en el repositorio viswamaicoe/vachik-tts-sample.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no necesarias. El modelo se ejecuta en CPU de una sola hebra; no se han publicado requisitos de GPU porque no los precisa.
- Cabe en cualquier CPU consumer: 5,4 MB en disco y 5,27 M de parámetros int8, con dependencias mínimas (numpy y onnxruntime).
- Opciones de despliegue: librería `vachik` (Python), interfaz de línea de comandos `vachik`, y runtime ONNX mediante onnxruntime. No requiere vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia: primera muestra de audio en 6-25 ms sobre una hebra de CPU (NVIDIA GB10 aarch64).
- Throughput: factor de tiempo real aproximado de 0,04 sobre una hebra de CPU, es decir, unas 25 veces más rápido que el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | CER % hindi | MOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vachik Spanda Hindi call-centre 5M | 5,27 M / 5,4 MB | No aplica | 0,50 | 3,01 | CC-BY-4.0 | Hugging Face |
| Vachik Spanda Hindi call-centre 1M | 1 M / 1,0 MB | No aplica | 1,17 | 2,81 | CC-BY-4.0 | Hugging Face |
| indic-tiny-tts | No disponible / 90 MB | No aplica | 1,10 | 3,47 | CC-BY-4.0 | No disponible |
| Kokoro-82M (stock, hindi) | 82 M / 327 MB | No aplica | 0,64 | 4,35 | Apache-2.0 | No disponible |
| MMS-TTS | No disponible / 145 MB | No aplica | 2,11 | 3,71 | CC-BY-NC-4.0 | No disponible |

Frente a alternativas más grandes, el modelo de 5M sacrifica MOS (3,01 frente a 4,35 de Kokoro-82M) a cambio de un tamaño 60 veces menor y un RTF 10 veces inferior en CPU. La licencia CC-BY-4.0 permite uso comercial con atribución, mientras que MMS-TTS es no comercial. El modelo de 1M de la misma serie es aún más ligero pero con peor CER y MOS.

## Limitaciones y advertencias

- Una sola voz y un solo estilo de habla: no hay control de emoción ni de énfasis.
- Salida a 16 kHz, adecuada para telefonía pero no para calidad de estudio.
- Sin normalización de números ni de fechas: los dígitos y cantidades deben escribirse como palabras; el front-end rechaza entradas que no puede pronunciar.
- Sin soporte de code-mixing (mezcla de hindi con inglés u otros idiomas).
- El MOS de 3,01 es una predicción de UTMOS22, un modelo entrenado en inglés, no una prueba de escucha humana; puede no reflejar fielmente la naturalidad percibida en hindi.
- Los resultados de benchmarks están declarados por el autor y no han sido verificados de forma independiente.
- El modelo está especializado en el dominio de atención al cliente; su comportamiento fuera de ese registro no está documentado.
- Licencia CC-BY-4.0: permite uso comercial con atribución a Indic Parler-TTS (Apache-2.0), IndicF5 (MIT) y SYSPIN (IISc Bengaluru / ARTPARK, CC-BY-4.0). Las licencias del runtime (PiVo, Apache-2.0) y del vocoder FARGAN (Opus, BSD-3-Clause) están en el directorio `LICENSES/` del repositorio.
- El repositorio contiene solo los archivos del modelo; el código debe obtenerse de la librería `vachik`, cuyo repositorio de código no está especificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-callcentre-5M
- Versión de 1M parámetros: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-callcentre-1M
- Modelo hermano Vachik Bhava Indic 82M: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
- Resultados completos y frases de prueba: https://huggingface.co/viswamaicoe/vachik-tts-sample
- Muestras de audio: https://huggingface.co/viswamaicoe/vachik-tts-sample/resolve/main/vachik-spanda-hindi-callcentre-5M/0.mp3
- Indic Parler-TTS (AI4Bharat): no disponible en la información proporcionada
- IndicF5 (AI4Bharat): no disponible en la información proporcionada
- Repositorio de código de la librería `vachik`: no disponible en la información proporcionada

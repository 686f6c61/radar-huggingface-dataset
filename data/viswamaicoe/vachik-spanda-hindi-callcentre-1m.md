# viswamaicoe/vachik-spanda-hindi-callcentre-1M

## Resumen

Vachik Spanda Hindi call-centre 1M es un modelo de síntesis de voz (text-to-speech) en hindi, desarrollado por viswamaicoe dentro de la serie Vachik. Su particularidad es el tamaño extremo: 0,87 millones de parámetros en formato ONNX int8 que ocupan 0,97 MB en disco y se ejecutan en un solo hilo de CPU sin necesidad de PyTorch, únicamente con numpy y onnxruntime. Genera audio a 16 kHz y comienza a emitir sonido en 3-4 ms, con un factor de tiempo real de aproximadamente 0,02.

El modelo emplea una arquitectura denominada Spanda (pulso), en la que un decodificador en streaming alimenta un vocoder de tipo fuente-filtro (FARGAN, procedente de Opus) que construye el habla pulso a pulso. Está especializado en un único registro: una voz sintética femenina, calmada y profesional, diseñada para atención al cliente telefónica en hindi. La voz se generó a partir de una descripción textual con Indic Parler-TTS y se locutó con IndicF5, ambos de AI4Bharat, por lo que no corresponde a ninguna persona real.

Su relevancia radica en la combinación de latencia mínima, huella de memoria inferior a 1 MB y despliegue en hardware muy modesto, lo que lo hace apto para entornos de telefonía o sistemas embebidos donde otros modelos de TTS en hindi (de cientos de MB a varios GB) resultan inviables. A cambio, la calidad de naturalidad es limitada (MOS predicho de 2,81 sobre 5) y el modelo no admite control de emoción ni normalización de números.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spanda: decodificador en streaming + vocoder fuente-filtro FARGAN (derivado de Opus) |
| Parametros totales | 0,87 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto sin ventana declarada) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | hindi (hi), escritura nativa |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (int8) |
| Frecuencia de muestreo | 16 kHz |
| Tamano en disco | 0,97 MB |
| Dependencias de inferencia | numpy, onnxruntime |
| Velocidad | primer audio en 3-4 ms; RTF ~0,02 en 1 hilo de CPU |

## Arquitectura y entrenamiento

La arquitectura Spanda combina un decodificador autorregresivo en streaming con un vocoder de tipo fuente-filtro basado en FARGAN (el vocoder neuronal de Opus, BSD-3-Clause). El decodificador produce la señal de excitación y los parámetros del filtro, y el vocoder sintetiza el habla un pulso de tono cada vez, lo que permite emitir audio en tramas de 10 ms con una latencia inicial de pocos milisegundos. El runtime sigue el diseño de PiVo (Apache-2.0). El modelo se distribuye como grafo ONNX cuantizado a int8, de modo que la inferencia no requiere PyTorch ni GPU.

La model card no detalla el volumen de datos de entrenamiento ni la composición del corpus, más allá de indicar que el benchmark se validó contra 177 000 frases de entrenamiento para descartar solapamientos. La voz se construyó en dos fases: primero se generó una descripción de hablante con Indic Parler-TTS (AI4Bharat, Apache-2.0) y después se sintetizó el audio con IndicF5 (AI4Bharat, MIT). El texto de las frases de evaluación proviene de SYSPIN (IISc Bengaluru / ARTPARK, CC-BY-4.0). No se documenta el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Síntesis de voz en hindi a partir de texto en escritura nativa con puntuación estándar.
- Generación de audio a 16 kHz en formato float32 (numpy) o WAV.
- Inferencia en streaming: tramas de 10 ms con el primer audio disponible en 3-4 ms.
- Ejecución en CPU de un solo hilo, sin GPU ni PyTorch.
- Voz sintética única: femenina, calmada, orientada a atención al cliente.
- Interfaz de línea de comandos (`vachik -m ... -o out.wav`) y API Python.
- Front-end determinista que rechaza entradas no pronunciables (dígitos, letras latinas) en lugar de adivinar.
- No soporta tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es exclusivamente TTS.

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo puede leer respuestas de un IVR o de un agente conversacional en hindi con latencia de milisegundos, lo que evita silencios perceptibles en una llamada en tiempo real.
- Sistemas embebidos y dispositivos de bajo consumo: con menos de 1 MB y solo numpy/onnxruntime, cabe en routers, terminales de punto de venta o hardware ARM sin acelerador, donde un TTS de 100 MB o más no es viable.
- Avisos y notificaciones automatizadas: lectura de confirmaciones, recordatorios o números de incidencia en hindi, siempre que los números se escriban como palabras por la ausencia de normalización.
- Pruebas y prototipado de pipelines de voz: al arrancar en pocos milisegundos y no requerir GPU, sirve para validar la integración de TTS en un flujo antes de invertir en un modelo mayor de la misma serie (por ejemplo, la variante de 5M).
- Despliegue en contenedores ligeros o funciones serverless: el tamaño reducido y la ausencia de dependencias pesadas simplifican el empaquetado y reducen el tiempo de arranque en frío.
- Generación masiva de audios de bajo coste: para locuciones repetitivas de call centre donde la naturalidad no es crítica, el RTF de 0,02 permite sintetizar aproximadamente 50 segundos de audio por segundo de CPU.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 30 frases de call centre en hindi no vistas durante el entrenamiento (CER con transcripción de IndicConformer-600M; MOS predicho con UTMOS22, escala 1-5; RTF en CPU NVIDIA GB10 aarch64):

| Modelo | Tamano en disco | CER hindi % | MOS hindi (UTMOS22) | RTF CPU | Licencia |
|---|---|---|---|---|---|
| Vachik Bhava Indic 82M | 42 MB | 1,37 | 3,66 | 0,36 | CC-BY-SA-4.0 |
| Vachik Spanda Hindi call-centre 5M | 5,4 MB | 0,50 | 3,01 | 0,04 (1 hilo) | CC-BY-4.0 |
| **Vachik Spanda Hindi call-centre 1M** | **1,0 MB** | **1,17** | **2,81** | **0,02 (1 hilo)** | **CC-BY-4.0** |
| indic-tiny-tts | 90 MB | 1,10 | 3,47 | 0,05 | CC-BY-4.0 |
| MMS-TTS | 145 MB | 2,11 | 3,71 | 0,25 | CC-BY-NC-4.0 |
| Kokoro-82M (stock, hindi) | 327 MB | 0,64 | 4,35 | 0,38 | Apache-2.0 |
| SYSPIN VITS | 333 MB | 1,62 | 3,87 | 0,33 | CC-BY-4.0 |
| IndicF5 | 1,4 GB | 1,02 | 3,81 | 34 (GPU 2,9) | MIT |
| Indic Parler-TTS | 3,8 GB | 0,97 | 3,59 | 21 (GPU 7,4) | Apache-2.0 |
| Veena | 7,6 GB | 1,17 | 3,38 | solo GPU (9,9) | Apache-2.0 |
| Svara-TTS v1 | 13,3 GB | 0,53 | 4,08 | solo GPU (8,9) | Apache-2.0 (base Llama-3.2) |

El MOS es una predicción automática, no una prueba de escucha humana, y UTMOS22 está entrenado en inglés, por lo que su valor para lenguas indias es aproximado. Las cifras de GPU se tomaron con otro trabajo compartiendo la GPU. Medición del 29 de noviembre de 2026.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es exclusivamente en CPU.
- Memoria RAM: por debajo de 100 MB en la práctica (modelo de 0,97 MB más el runtime de onnxruntime y numpy).
- CPU: funciona en un solo hilo; el autor reporta RTF ~0,02 en un NVIDIA GB10 aarch64, es decir, unas 50 veces más rápido que tiempo real.
- GPU: no necesaria ni aprovechada; el modelo no está pensado para CUDA.
- Cabe en cualquier GPU de consumo, pero no aporta ventaja usarla.
- Despliegue: librería `vachik` (pip install vachik) sobre onnxruntime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: primer audio en 3-4 ms; tramas de streaming de 10 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CER hindi % | MOS predicho | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vachik Spanda 1M | 0,87 M | texto hindi | 1,17 | 2,81 | CC-BY-4.0 | Hugging Face |
| Vachik Spanda 5M | no disponible | texto hindi | 0,50 | 3,01 | CC-BY-4.0 | Hugging Face |
| indic-tiny-tts | no disponible (90 MB) | texto hindi | 1,10 | 3,47 | CC-BY-4.0 | no disponible |
| Kokoro-82M | 82 M | texto hindi | 0,64 | 4,35 | Apache-2.0 | no disponible |
| IndicF5 | no disponible (1,4 GB) | texto hindi | 1,02 | 3,81 | MIT | no disponible |

Frente a alternativas de mayor tamano, el Spanda 1M pierde en naturalidad (MOS 2,81 frente a 3,47 de indic-tiny-tts o 4,35 de Kokoro-82M) pero gana en huella (1 MB frente a 90-327 MB) y en velocidad en CPU (RTF 0,02 frente a 0,05-0,38). La variante de 5M de la misma serie mejora el CER a 0,50 y el MOS a 3,01 con solo 5,4 MB, por lo que es la opción natural si el presupuesto de memoria lo permite.

## Limitaciones y advertencias

- Una sola hablante y un solo estilo: no hay control de emoción, énfasis ni prosodia.
- Calidad de naturalidad limitada: MOS predicho de 2,81 sobre 5, el más bajo de la comparativa del autor.
- Audio a 16 kHz, adecuado para telefonía pero no para producción de estudio.
- Sin normalización de números: hay que escribir cifras, fechas e importes como palabras.
- Sin code-mixing: no admite mezcla con inglés ni otras lenguas; el front-end rechaza dígitos y letras latinas.
- Solo hindi; no se declaran otros idiomas.
- Riesgo de pronunciación incorrecta en palabras fuera del dominio de call centre, dado el entrenamiento acotado.
- Licencia CC-BY-4.0: permite uso comercial con atribución a Indic Parler-TTS, IndicF5, SYSPIN y los componentes PiVo y FARGAN.
- El MOS es una predicción automática (UTMOS22, entrenado en inglés), no una validación con oyentes nativos; conviene hacer una escucha real antes de producción.
- Voz sintética: debe declararse como tal en aplicaciones de atención al cliente para evitar confusión con una persona real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/vachik-spanda-hindi-callcentre-1M
- Variante de mayor calidad (5M): https://huggingface.co/viswamaicoe/vachik-spanda-hindi-callcentre-5M
- Modelo hermano Vachik Bhava Indic 82M: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
- Resultados completos y frases de test: https://huggingface.co/viswamaicoe/vachik-tts-sample
- Repositorio del código (librería vachik): no disponible (la model card lo deja como `<code-repo-url>`)
- Indic Parler-TTS (AI4Bharat): no disponible en la informacion proporcionada
- IndicF5 (AI4Bharat): no disponible en la informacion proporcionada
- SYSPIN (IISc Bengaluru / ARTPARK): no disponible en la informacion proporcionada

# viswamaicoe/vachik-spanda-english-1M

## Resumen

Vachik Spanda English 1M es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario viswamaicoe dentro de la serie Vachik TTS. Se trata de un modelo extremadamente compacto: 0,87 millones de parámetros en formato ONNX int8 que ocupa 0,97 MB en disco, lo que lo sitúa entre los sistemas TTS más ligeros publicados en Hugging Face. Su nombre proviene del sánscrito *spanda* (pulso), en referencia a su arquitectura de decodificador en streaming que alimenta un vocoder de tipo fuente-filtro y construye el habla pulso a pulso.

El modelo resuelve el problema de la síntesis de voz de baja latencia en entornos sin GPU. Funciona únicamente con numpy y onnxruntime, sin necesidad de PyTorch, produce audio a 16 kHz y comienza a emitir sonido en 3-4 ms en un solo hilo de CPU, con un factor de tiempo real de aproximadamente 0,02. Está pensado para despliegues embebidos, atención telefónica automatizada y aplicaciones donde el coste computacional y el tamaño del binario son críticos.

La voz utilizada como fuente es `af_heart` del modelo Kokoro-82M (hexgrad, Apache-2.0). El modelo está publicado bajo licencia Apache-2.0 y solo soporta inglés. Existe una versión mayor de mayor calidad, vachik-spanda-english-5M, con mejores puntuaciones de MOS pero peor WER en el conjunto de evaluación declarado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador en streaming con vocoder fuente-filtro (FARGAN, derivado de Opus) |
| Parámetros totales | 0,87 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantización | int8 (ONNX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8) |
| Tamaño del repositorio | 0,97 MB |
| Frecuencia de muestreo de salida | 16 kHz |
| Dependencias de runtime | numpy, onnxruntime (misaki para texto inglés, espeak-ng para palabras desconocidas) |

## Arquitectura y entrenamiento

La arquitectura combina un decodificador en streaming que genera parámetros acústicos de forma incremental con un vocoder de tipo fuente-filtro basado en FARGAN, el vocoder del códec Opus (licencia BSD-3-Clause). El decodificador produce la señal pulso a pulso, lo que permite emitir tramas de audio de 10 ms con una latencia inicial de apenas unos milisegundos. El runtime sigue el diseño de PiVo (Apache-2.0) y está implementado para ejecutarse exclusivamente sobre numpy y onnxruntime, sin dependencia de frameworks de deep learning pesados.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que la voz de referencia es `af_heart` de Kokoro-82M, usada como fuente de habla, y que la evaluación se realizó sobre 50 frases retenidas de inglés indio procedentes de texto de IndicTTS. La innovación técnica principal es la arquitectura de streaming con vocoder fuente-filtro que permite síntesis de voz en tiempo real en un solo hilo de CPU con un footprint de menos de 1 MB.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida de audio float32 a 16 kHz.
- Generación en streaming: emite tramas de 10 ms con la primera trama disponible en 3-4 ms.
- Inferencia en CPU sin GPU, con un solo hilo y un factor de tiempo real de aproximadamente 0,02.
- Ejecución con dependencias mínimas (numpy y onnxruntime), sin PyTorch.
- Interfaz de línea de comandos y API Python mediante la librería `vachik`.
- Normalización de texto limitada: soporta texto inglés estándar y recurre a espeak-ng para palabras desconocidas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM).
- No soporta emoción, énfasis ni control de estilo; una sola voz y un solo estilo de habla.
- No soporta mezcla de idiomas (code-mixing) ni normalización de números.

## Casos de uso

- Atención al cliente telefónica automatizada: el modelo puede generar respuestas de voz en tiempo real con latencia de milisegundos en servidores sin GPU, adecuado para sistemas IVR y contestadores que necesitan sintetizar frases cortas como números de ticket o confirmaciones de reembolso.
- Sistemas embebidos y dispositivos IoT: con menos de 1 MB de pesos y solo numpy/onnxruntime como dependencias, puede desplegarse en dispositivos con recursos muy limitados para anuncios hablados o interfaces de voz locales.
- Lectura de notificaciones y alertas: integración en aplicaciones de escritorio o móviles para convertir notificaciones de texto en audio sin enviar datos a la nube, gracias a su ejecución local en CPU.
- Pruebas automatizadas de pipelines de voz: su bajo coste computacional y su naturaleza determinista lo hacen útil para generar audio sintético en tests de sistemas de reconocimiento de voz o de telefonía.
- Asistentes de voz de bajo consumo: en combinación con un modelo de reconocimiento de voz, puede formar parte de un pipeline de asistente local que funcione en hardware modesto.
- Generación de audio para prototipos y demos: al ocupar menos de 1 MB y arrancar en milisegundos, permite iterar rápidamente en demos de productos de voz sin infraestructura de GPU.
- Accesibilidad: lectura en voz alta de contenido textual en aplicaciones de accesibilidad que requieran latencia mínima y funcionamiento offline.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | WER (%) | MOS (UTMOS22) |
|---|---|---|
| vachik-spanda-english-5M | 2,8 | 4,21 |
| vachik-spanda-english-1M | 2,4 | 4,05 |

Evaluación sobre 50 frases retenidas de inglés indio (texto de IndicTTS), con WER medido mediante Whisper large-v3 y MOS predicho con UTMOS22 (escala 1-5).

Datos de velocidad declarados por el autor (1 hilo, CPU NVIDIA GB10 aarch64):

| Métrica | Valor |
|---|---|
| Primer audio | 3-4 ms |
| Factor de tiempo real (RTF) | ~0,02 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU moderna.
- Cabe en GPU consumer: sí, aunque no es necesario; el modelo ocupa menos de 1 MB en memoria.
- Opciones de despliegue: onnxruntime (CPU), librería `vachik` (Python), interfaz de línea de comandos `vachik`.
- Latencia y throughput estimados: primer audio en 3-4 ms y RTF de ~0,02 en un solo hilo de CPU (datos del autor en NVIDIA GB10 aarch64).
- Memoria RAM: no disponible de forma explícita, pero el footprint del modelo (<1 MB) sugiere requisitos mínimos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER / MOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vachik-spanda-english-1M | 0,87 M | No aplica | 2,4 % / 4,05 | Apache-2.0 | Hugging Face, ONNX |
| vachik-spanda-english-5M | No disponible | No aplica | 2,8 % / 4,21 | Apache-2.0 | Hugging Face |
| Kokoro-82M | 82 M | No aplica | No disponible | Apache-2.0 | Hugging Face |
| vachik-bhava-indic-82M | 82 M | No aplica | No disponible | No disponible | Hugging Face (42 MB, 7 idiomas indios + inglés indio) |

La comparativa se limita a los modelos de la misma serie y a Kokoro-82M, citado como fuente de la voz. No se dispone de datos de benchmarks comparables con otros sistemas TTS de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Una sola voz y un solo estilo de habla; no hay control de emoción ni de énfasis.
- Salida a 16 kHz, adecuada para telefonía pero no para calidad de estudio.
- Sin normalización de números ni soporte de mezcla de idiomas (code-mixing).
- Solo soporta inglés; no hay capacidades multilingües.
- El WER y el MOS declarados no están verificados de forma independiente y proceden de un conjunto de evaluación pequeño (50 frases de inglés indio).
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero la síntesis puede producir pronunciaciones incorrectas en palabras desconocidas o fuera de dominio.
- La licencia Apache-2.0 permite uso comercial, pero se requiere atribución a Kokoro-82M (hexgrad); el vocoder FARGAN es BSD-3-Clause y el runtime sigue PiVo (Apache-2.0), cuyos textos de licencia están incluidos en el repositorio.
- El repositorio solo contiene los archivos del modelo; el código de inferencia reside en la librería `vachik`, lo que añade una dependencia externa para su uso.
- El tamaño del repositorio indicado es 0,0 GB en los metadatos de Hugging Face, aunque la model card especifica 0,97 MB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/vachik-spanda-english-1M
- Versión mayor (5M): https://huggingface.co/viswamaicoe/vachik-spanda-english-5M
- Modelo multilingüe indio: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
- Muestras de audio: https://huggingface.co/viswamaicoe/vachik-tts-sample
- Kokoro-82M (fuente de la voz): https://huggingface.co/hexgrad/Kokoro-82M

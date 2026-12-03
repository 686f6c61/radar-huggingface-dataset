# viswamaicoe/vachik-spanda-english-5M

## Resumen

Vachik Spanda English 5M es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario viswamaicoe dentro de la serie Vachik TTS. Se trata de un modelo extremadamente compacto: 5,27 millones de parámetros en formato ONNX int8 que ocupa 5,4 MB en disco. Su objetivo es ofrecer síntesis de voz en streaming sobre una única hebra de CPU, sin necesidad de PyTorch ni de GPU, empleando únicamente numpy y onnxruntime como dependencias de inferencia.

La arquitectura, denominada Spanda (स्पन्द, pulso), combina un decodificador en streaming con un vocoder de tipo source-filter que construye el habla pulso a pulso de tono. La voz fuente es `af_heart` de Kokoro-82M (hexgrad, Apache-2.0). El modelo genera audio a 16 kHz y, según el autor, comienza a emitir sonido en pocos milisegundos, con un factor de tiempo real de aproximadamente 0,04 en una CPU aarch64 (NVIDIA GB10).

Es relevante para escenarios de despliegue en el borde (edge), telefonía y asistentes embebidos donde el coste computacional y el tamaño del binario son críticos. El modelo está publicado con licencia Apache-2.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Spanda: decodificador en streaming + vocoder source-filter (FARGAN, derivado de Opus); runtime basado en PiVo |
| Parametros totales | 5,27 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | int8 ONNX |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Spanda descrita por el autor: un decodificador en streaming que alimenta un vocoder de tipo source-filter, el cual sintetiza el habla pulso a pulso de tono. El vocoder FARGAN procede de Opus (licencia BSD-3-Clause) y el código de ejecución sigue el proyecto PiVo (Apache-2.0). La inferencia se realiza exclusivamente con numpy y onnxruntime, sin PyTorch, lo que reduce drásticamente el peso del stack de despliegue.

La voz fuente es `af_heart` de Kokoro-82M (hexgrad, Apache-2.0), utilizada como fuente de habla. El modelo se distribuye cuantizado a int8 en un único fichero ONNX de 5,4 MB. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El procesamiento de texto en inglés emplea la librería misaki, con espeak-ng como respaldo para palabras desconocidas. Existe una versión menor, `vachik-spanda-english-1M`, con 1 M de parámetros.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a 16 kHz.
- Generación en streaming: emite frames de 10 ms y el primer audio aparece en pocos milisegundos.
- Inferencia en CPU sobre una sola hebra, sin GPU ni PyTorch.
- Salida en arrays numpy float32 a 16 kHz, con guardado a WAV.
- Uso desde línea de comandos (`vachik -m ... "texto" -o out.wav`).
- Una única voz y un único estilo de habla (voz `af_heart` de Kokoro-82M).
- No soporta control de emoción, énfasis, normalización de números ni code-mixing.
- No dispone de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Atención al cliente telefónica: el modelo sintetiza respuestas en inglés a 16 kHz, adecuado para telefonía, con latencia de primer audio de 6–25 ms que permite respuestas conversacionales fluidas en sistemas IVR.
- Asistentes de voz embebidos: al ocupar 5,4 MB y requerir solo numpy y onnxruntime, puede desplegarse en dispositivos con recursos limitados (Raspberry Pi, routers, wearables) sin GPU.
- Lectura de notificaciones y alertas: la generación en streaming con frames de 10 ms permite empezar a reproducir mientras se sintetiza el resto del texto, útil en sistemas de megafonía o avisos.
- Pruebas automatizadas de pipelines de voz: su reducido coste permite generar grandes volúmenes de audio sintético para validar sistemas ASR o de diálogo sin incurrir en costes de GPU.
- Prototipado rápido de interfaces de voz: la instalación vía `pip install "vachik[english]"` y la carga desde Hugging Face facilitan integrar TTS en demos y MVPs en minutos.
- Sistemas de accesibilidad: conversión de texto a voz en aplicaciones de lectura para personas con discapacidad visual, donde el bajo consumo de CPU y la ausencia de GPU son determinantes.
- Kioscos y terminales de autoservicio: respuestas habladas en inglés con latencia mínima en hardware de bajo coste.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre 50 frases reservadas de inglés indio (texto de IndicTTS English):

| Modelo | WER % (Whisper large-v3) | MOS predicho (UTMOS22, 1–5) |
|---|---|---|
| vachik-spanda-english-5M | 2,8 | 4,21 |
| vachik-spanda-english-1M | 2,4 | 4,05 |

Rendimiento declarado: primer audio en 6–25 ms y factor de tiempo real de aproximadamente 0,04 con una hebra en CPU aarch64 (NVIDIA GB10).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo pesa 5,4 MB en int8 y se ejecuta en CPU.
- GPU recomendadas: no aplica; el autor lo valida en CPU aarch64 (NVIDIA GB10).
- Cabe en cualquier CPU consumer; no necesita GPU dedicada.
- Despliegue: librería `vachik` (pip), onnxruntime, numpy, misaki y espeak-ng; no requiere PyTorch, vLLM, llama.cpp ni Ollama.
- Latencia: primer audio en 6–25 ms; RTF aproximado de 0,04 en una hebra.
- Memoria RAM estimada: no disponible, pero coherente con un binario de 5,4 MB más el runtime de onnxruntime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/idioma | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vachik-spanda-english-5M | 5,27 M | inglés, TTS 16 kHz | WER 2,8 %, MOS 4,21 (autor) | Apache-2.0 | Hugging Face, ONNX |
| vachik-spanda-english-1M | 1 M (aprox.) | inglés, TTS | WER 2,4 %, MOS 4,05 (autor) | Apache-2.0 | Hugging Face |
| Kokoro-82M | 82 M | inglés y otros, TTS | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| vachik-bhava-indic-82M | 82 M (42 MB) | siete lenguas indias e inglés indio | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Una sola voz y un solo estilo de habla; sin control de emoción ni énfasis.
- Salida a 16 kHz: adecuada para telefonía, no para calidad de estudio.
- Sin normalización de números ni soporte de code-mixing.
- Solo inglés; no cubre otros idiomas.
- Riesgo de alucinación o pronunciación incorrecta en palabras fuera del vocabulario, mitigado parcialmente con espeak-ng.
- Los benchmarks (WER y MOS) están declarados por el autor y marcados como no verificados; deben tomarse con cautela.
- El repositorio contiene solo los ficheros del modelo; el código vive en la librería `vachik`, por lo que la reproducibilidad depende de esa dependencia externa.
- Licencia Apache-2.0 permite uso comercial, pero exige atribución a Kokoro-82M (hexgrad) y el cumplimiento de las licencias de PiVo (Apache-2.0) y FARGAN/Opus (BSD-3-Clause).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/viswamaicoe/vachik-spanda-english-5M
- Versión menor: https://huggingface.co/viswamaicoe/vachik-spanda-english-1M
- Modelo multilingüe de la serie: https://huggingface.co/viswamaicoe/vachik-bhava-indic-82M
- Muestras de audio: https://huggingface.co/viswamaicoe/vachik-tts-sample
- Kokoro-82M (voz fuente): https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio del código `vachik`: no disponible (la model card referencia un marcador `<code-repo-url>` sin URL resuelta)

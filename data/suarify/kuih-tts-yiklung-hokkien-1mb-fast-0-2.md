# Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.2

## Resumen

kuih-tts-yiklung-hokkien-1mb-fast-0.2 es un modelo de sintesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, especializado exclusivamente en hokkien (minnan), una lengua sin clasificador ISO 639-3 estandar en el campo `language` de la model card (aparece como `nan`). El modelo sintetiza voz masculina monolingue a 24 kHz en mono dentro de un unico archivo ONNX de 992 KB, lo que lo convierte en una solucion extremadamente ligera para inferencia en CPU.

La version "Fast 0.2" emplea los mismos pesos y voz que la version 1 MB v0.2, pero aproximadamente el doble de rapida en un solo hilo de CPU (64x tiempo real frente a 27x). La entrada es texto en caracteres chinos, tanto tradicionales como simplificados, y la salida es audio WAV a 24 kHz. La arquitectura combina una parte de sintesis acustica y un frontend G2P para hokkien, con pesos empaquetados en 8 bits (parte de audio) y mayoritariamente 4 bits (parte de texto).

Su relevancia actual radica en que ofrece TTS para una lengua de bajos recursos con un modelo de menos de 1 MB, ejecutable en hardware muy limitado (una sola hebra de CPU), con licencia Apache-2.0 y sin necesidad de token ni acceso restringido en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS con modulo acustico y modulo de texto (basado en Kokoro v1.1 para el vocabulario de entrada); detalles internos no disponibles |
| Parametros totales | 1.09M pesos aproximadamente (0.57M en la parte de sonido + 0.52M en la parte de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje; entrada por frase) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (parte de sonido) y mayoritariamente 4 bits (parte de texto), desempaquetados al cargar el archivo |
| Idiomas soportados | Hokkien (minnan) unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo unico de 992 KB) |

## Arquitectura y entrenamiento

El modelo se compone de dos submodulos. La parte de sonido (0.57M pesos) parte de Yiklun 1 MB y se traslado a esta voz con unas 600 lineas leidas por el modelo de 9 MB (kuih-tts-yiklung-hokkien-9mb-v0.1). La parte de texto (0.52M pesos) aprendio el timing, el tono y las caracteristicas del modelo de 9 MB a partir de 6.000 lineas. Los pesos se empaquetan a 8 bits (sonido) y mayoritariamente 4 bits (texto), y se desempaquetan una sola vez al cargar el archivo.

La version "Fast" optimiza el calculo acustico reduciendo la aritmetica: emplea una formula cerrada en lugar de 96 ondas sinusoidales y una transformada de Fourier en dos pasos. El frontend de conversacion grafema-a-fonema (G2P) para hokkien se toma de `paradee_hokkien/hokkien_g2p.py` (Apache-2.0, proyecto sivasub987/paradee-hokkien-tts), con lexico del diccionario de minnan de Taiwan del Ministerio de Educacion via g0v/moedict-data-twblg (CC BY-SA 4.0). El audio profesor proviene de MERaLiON-OmniVoice-Hokkien-TTS (basado en OmniVoice) y el verificador es MERaLiON-3-3B-ASR. No se indica el uso de RLHF ni DPO.

## Capacidades

- Sintesis de voz masculina en hokkien a 24 kHz, mono.
- Entrada de texto en caracteres chinos tradicionales o simplificados (la conversion al inventario fonetico de hokkien se realiza mediante el frontend G2P).
- Control de velocidad de habla mediante el parametro `speed` (1 = normal, >1 mas rapido).
- Control de tono mediante el parametro `pitch` (en semitonos, hacia arriba o abajo; por defecto 0).
- Control de rango melodico mediante el parametro `range` (1 = normal, 0.5 mas plano, 1.5 mas vivo).
- Entrada `input_ids` (int64 [1,T]) con los identificadores de vocabulario de Kokoro v1.1 generados por `frontend/`.
- No soporta otros idiomas, tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Sintesis de voz embebida en dispositivos con recursos minimos: el modelo de 992 KB cabe en memoria y se ejecuta en una sola hebra de CPU a 64x tiempo real (Ryzen 7 7730U), lo que permite generar avisos o prompts de voz en dispositivos IoT, kioscos o terminales sin GPU.
- Aplicaciones educativas para el aprendizaje del hokkien: un modelo veloz permite generar frases de ejemplo a partir de texto en chino con ajuste de `speed` y `pitch` para practicar pronunciacion y tonos, integrándose en ejercicios interactivos.
- Accesibilidad y preservacion linguistica: lectura automatica de textos breves en hokkien para personas con discapacidad visual o para proyectos de documentacion de la lengua, dado que la licencia Apache-2.0 permite uso y redistribucion.
- Generacion de audio para contenidos multimedia de bajo coste: narracion de clips, menus de voz o locuciones de apoyo sin GPU, gracias a la velocidad de sintesis y a los controles de tono y rango.
- Pruebas y prototipado de chatbots de voz en hokkien: en pipelines de investigacion donde se necesita un TTS rapido y ligero para evaluar fidelidad y naturalidad antes de adoptar modelos mas grandes (como la version de 9 MB).
- Servicios telefonicos o contestadores automaticos en regiones donde se habla hokkien: frases cortas (como "我咧等你，紧来喔！") se sintetizan en milisegundos con baja carga de CPU.
- Integracion en frontend web o aplicaciones de escritorio mediante ONNX Runtime: el archivo unico se carga sin dependencias pesadas (`onnxruntime`, `soundfile`, `numpy`, `opencc-python-reimplemented`) para avisos de voz en aplicaciones locales.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 125 lineas de hokkien no usadas en entrenamiento:

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1.51 | 1.51 | 1.61 |
| Coincidencia de voz con el 9 MB (1 = igual) | 0.95 | 0.95 | 1 |
| Lineas entendidas por MERaLiON-3-3B-ASR (tasa de error por caracter <=35%) | 25 de 42 | no ejecutado | 26 de 42 |
| Error medio por caracter en esas lineas | 54% | no ejecutado | 45% |
| Velocidad, 1 hebra de CPU (Ryzen 7 7730U) | 64x tiempo real | 27x | 19x |
| Tamano de archivo | 992 KB | 985 KB | 9.3 MB |

La model card advierte de que el reconocedor confunde habitualmente el hokkien con otro idioma y que la prueba es pequena, por lo que las columnas deben considerarse aproximadamente equivalentes. UTMOS mide calidad de sonido, no acento ni tonos. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; modelo de 992 KB que cabe en memoria de CPU. La model card no publica cifras de RAM necesarias, solo el uso en una hebra de CPU.
- GPU recomendadas: no aplica; no se describe despliegue en GPU. En CPU, la medicion de referencia es un Ryzen 7 7730U (1 hebra, 64x tiempo real).
- Cabe en cualquier GPU consumer (RTX, etc.) por el tamano, aunque no se publican datos de rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime, con dependencias `onnxruntime`, `soundfile`, `numpy`, `opencc-python-reimplemented`; invocacion mediante `python synth.py "<texto>" out.wav`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 64x tiempo real en 1 hebra de CPU (Ryzen 7 7730U). El rendimiento en navegador no se ha medido.
- Formato de salida: audio WAV mono a 24 kHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad/velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yiklung-hokkien-1mb-fast-0.2 | ~1.09M | No aplica (TTS) | UTMOS 1.51; 64x tiempo real (1 hilo CPU) | Apache-2.0 | Hugging Face, publico |
| kuih-tts-yiklung-hokkien-1mb-v0.2 | ~1.09M | No aplica (TTS) | UTMOS 1.51; 27x tiempo real | Apache-2.0 | Hugging Face, publico |
| kuih-tts-yiklung-hokkien-9mb-v0.1 | No disponible (9.3 MB en disco) | No aplica (TTS) | UTMOS 1.61; 19x tiempo real | No disponible en la informacion | Hugging Face, publico |
| MERaLiON-OmniVoice-Hokkien-TTS | No disponible | No aplica (TTS) | No disponible | Uso de licencia confirmado por el propietario (2026-12-23) | Usado como fuente de audio profesor |

## Limitaciones y advertencias

- Solo habla hokkien; no soporta otros idiomas ni mezcla de lenguas.
- Las frases cortas y las palabras poco frecuentes pueden resultar poco claras.
- No ha sido comprobado por un hablante nativo de hokkien.
- UTMOS bajo (1.51) incluso en la version de 9 MB (1.61); la naturalidad del audio es limitada.
- La evaluacion con ASR tiene un error medio por caracter del 54% y el reconocedor confunde hokkien con otros idiomas; las cifras comparativas son aproximadas.
- Depende de un frontend G2P (paradee_hokkien) con lexico bajo CC BY-SA 4.0 (moedict-data-twblg); conviene revisar las obligaciones de atribucion y comparticion que implica esa fuente.
- La licencia Apache-2.0 se aplica a pesos y codigo, salvo donde se declare una licencia upstream distinta en el frontmatter de la model card.
- Sin garantia: el modelo y sus salidas se ofrecen AS IS, sin responsabilidad para Suarify.
- El rendimiento en navegador no se ha medido; solo hay datos de una hebra de CPU en Ryzen 7 7730U.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.2
- Version 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-v0.2
- Modelo Yiklun 1 MB (origen de la parte de sonido): https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.2
- Version 9 MB: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Frontend G2P hokkien (sivasub987/paradee-hokkien-tts): https://github.com/sivasub987/paradee-hokkien-tts
- Lexico moedict-data-twblg: https://github.com/g0v/moedict-data-twblg
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.2/resolve/main/samples/01.wav (y 02.wav a 10.wav en la misma ruta)

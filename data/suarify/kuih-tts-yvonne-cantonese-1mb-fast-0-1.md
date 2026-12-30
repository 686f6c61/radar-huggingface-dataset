# Suarify/kuih-tts-yvonne-cantonese-1mb-fast-0.1

## Resumen

Kuih TTS Yvonne Cantonese 1 MB Fast 0.1 es un modelo text-to-speech (TTS) en cantones (yue) desarrollado por Suarify, distribuido como un unico archivo ONNX de 992 KB y licenciado bajo CC-BY-4.0. Convierte texto en caracteres chinos (tradicionales o simplificados) en voz femenina de 24 kHz mono, con control de velocidad, tono y rango tonal. Es la variante optimizada de la version 1 MB v0.1, con los mismos pesos pero aproximadamente el doble de rapida en un solo hilo de CPU.

El modelo pertenece a la familia Kuih TTS y esta pensado para sintesis de voz cantonesa de muy baja huella: 992 KB de pesos, lo que permite ejecutarlo en CPU sin GPU y con un consumo minimo de memoria. La motivacion principal es la velocidad: alcanza 69x tiempo real en un hilo de CPU en un Ryzen 7 7730U, frente a los 32x de la version 1 MB v0.1, manteniendo una calidad de voz practicamente identica (UTMOS22 de 3,12 frente a 3,14).

Para desarrolladores e investigadores es relevante porque demuestra que un TTS de un idioma de nicho como el canton puede comprimirse a menos de 1 MB con calidad util, lo que abre la puerta a despliegues en navegador, dispositivos embebidos o sistemas sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis acustica (detalle interno no disponible) con modulos de texto y sonido, pesos empaquetados en 8 bits (sonido) y mayoritariamente 4 bits (texto) |
| Parametros totales | 1,09 M (0,57 M en la parte de sonido y 0,52 M en la de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Empaquetado en 8 bits (sonido) y 4 bits (texto) segun la model card |
| Idiomas soportados | yue (canton) |
| Licencia | CC-BY-4.0 (codigo de runtime: Apache-2.0) |
| Formato de pesos | ONNX (un unico archivo de 992 KB) |
| Frecuencia de muestreo | 24 kHz mono |
| Entrada | `input_ids` int64 [1,T] con IDs del vocabulario Kokoro v1.1, mas parametros `speed`, `pitch` y `range` float32 |
| Salida | Audio WAV a 24 kHz mono |

## Arquitectura y entrenamiento

La model card describe un diseno dividido en dos partes. La parte de sonido (0,57 M de pesos) parte de Yvonne 1 MB y se adapto a esta voz con unas 600 lineas leidas usando la variante de 9 MB como referencia. La parte de texto (0,52 M de pesos) aprendio despues del modelo de 9 MB el timing, la altura tonal y las caracteristicas acusticas a partir de 6.000 lineas. Los pesos se empaquetan en 8 bits para la parte de sonido y mayoritariamente en 4 bits para la de texto, y se desempaquetan una sola vez al cargar el archivo.

La optimizacion "Fast" se basa en reducir aritmetica en la parte de sonido: sustituye 64 ondas sinusoidales por una unica formula cerrada y emplea una transformada de Fourier en dos pasos. La entrada se tokeniza con el vocabulario de Kokoro v1.1 desde el directorio `frontend/`, requiriendo conversion de caracteres con OpenCC y romanizacion a jyutping con ToJyutping. El audio de profesor procede de OmniVoice (`k2-fsa/OmniVoice`) y la comprobacion de calidad con SenseVoiceSmall (FunAudioLLM); el texto de entrenamiento es el corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0).

## Capacidades

- Sintesis de voz en canton (yue) a partir de texto en caracteres chinos, tanto tradicionales como simplificados.
- Voz femenina ("Yvonne") en un unico archivo ONNX de 992 KB.
- Control de velocidad mediante el parametro `speed` (1 = normal, mayor = mas rapido).
- Control de tono mediante `pitch` (semitonos arriba o abajo; por defecto 0).
- Control de rango tonal mediante `range` (1 = normal, 0,5 = mas plano, 1,5 = mas vivo).
- Ejecucion en CPU sin GPU, con inferencia en un solo hilo.
- No incluye tool calling, agentes, vision, audio de entrada ni razonamiento multimodal.

## Casos de uso

- Generacion de locuciones para contenido en canton: sintetizar narraciones o guiones a 24 kHz mono con velocidad ajustable, adecuado porque el modelo ocupa menos de 1 MB y corre en CPU.
- Sistemas de atencion al cliente en canton: producir respuestas habladas de agente virtual sobre frases de uso frecuente, aprovechando la velocidad de 69x tiempo real en un hilo de CPU.
- Anuncios y avisos en transporte publico o comercios: generar mensajes pregrabados en canton con variaciones de tono y rango tonal, util por el tamano reducido para despliegue en dispositivos sin GPU.
- Prototipado de interfaces de voz en navegador o aplicaciones web: el peso de 992 KB facilita cargar el ONNX en clientes ligeros, aunque la velocidad en navegador no se ha medido.
- Doblaje y accesibilidad para contenido en canton: convertir subtitulos o guiones en pistas de voz femenina de 24 kHz mono, con control de velocidad para sincronizar con video.
- Integracion en pipelines en servidor: instalar `onnxruntime soundfile numpy opencc-python-reimplemented ToJyutping` y ejecutar `synth.py` como script de linea de comandos para procesar lotes de frases previamente cacheables.
- Investigacion en TTS de bajo recursos para idiomas minoritarios: servir de base para fine-tuning o comparativa de tecnicas de empaquetado de pesos a 4 y 8 bits.

## Benchmarks y rendimiento

Resultados de calidad y velocidad publicados en la model card, sobre 125 lineas de canton no usadas en entrenamiento:

| Metrica | 1 MB Fast 0.1 | 1 MB v0.1 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,12 | 3,14 | 3,19 |
| Coincidencia de voz con el 9 MB (1 = misma) | 0,93 | 0,93 | 1 |
| Lineas entendidas por SenseVoice (error de caracteres <= 35 %) | 118 de 125 | no ejecutado | 110 de 125 |
| Error medio de caracteres en las mismas lineas | 13 % | no ejecutado | 19 % |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 69x tiempo real | 32x | 22x |
| Tamano de archivo | 992 KB | 985 KB | 9,3 MB |

Las puntuaciones UTMOS dependen de las lineas de prueba, por lo que solo son comparables dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo corre en CPU con 992 KB de pesos; el consumo de memoria del runtime ONNX no esta cuantificado en la informacion disponible.
- GPU recomendadas: no disponible; no se requiere GPU.
- Consumer GPU: no aplica, el modelo esta disenado para ejecutarse en CPU.
- CPU de referencia: Ryzen 7 7730U, 1 hilo, alcanzando 69x tiempo real.
- Opciones de despliegue: ONNX Runtime (libreria `onnxruntime`), con script `synth.py` del autor; dependencias `onnxruntime soundfile numpy opencc-python-reimplemented ToJyutping`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: 69x tiempo real en 1 hilo de CPU (Ryzen 7 7730U); latencia absoluta no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS Yvonne Cantonese 1 MB Fast 0.1 | 1,09 M | no disponible | UTMOS22 3,12; 69x tiempo real en 1 hilo de CPU | CC-BY-4.0 | Hugging Face (ONNX, 992 KB) |
| Kuih TTS Yvonne Cantonese 1 MB v0.1 | no disponible (mismos pesos) | no disponible | UTMOS22 3,14; 32x tiempo real | no disponible en la informacion | Hugging Face |
| Kuih TTS Yvonne Cantonese 9 MB v0.1 | no disponible | no disponible | UTMOS22 3,19; 22x tiempo real; 110 de 125 lineas entendidas | no disponible en la informacion | Hugging Face |
| OmniVoice (`k2-fsa/OmniVoice`) | no disponible | no disponible | no disponible (usado como profesor) | no disponible | GitHub / Hugging Face |

La comparativa se limita a la propia familia Kuih TTS; no se dispone de datos de otros modelos TTS en canton en la informacion proporcionada.

## Limitaciones y advertencias

- Solo habla canton (yue); no soporta otros idiomas.
- Las frases cortas y las palabras poco frecuentes pueden salir poco claras.
- Las puntuaciones de calidad provienen de evaluacion automatica (UTMOS22 y SenseVoice), no de una prueba de escucha humana.
- UTMOS mide calidad de sonido, no acento ni tonos.
- La velocidad en navegador no se ha medido.
- La licencia CC-BY-4.0 obliga a mantener la atribucion al usar o compartir el modelo; el codigo de runtime es Apache-2.0.
- El modelo es una instantanea con 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no se documenta soporte de la comunidad.
- No se dispone de datos sobre sesgos de la voz ni sobre robustez frente a entradas fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-1mb-fast-0.1
- Modelo 1 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-1mb-v0.1
- Modelo 9 MB: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-9mb-v0.1
- Modelo relacionado (Singlish 1 MB): https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Corpus de entrenamiento: `leeduckgo/cantonese-life-scenarios-corpus`
- Reproductor de muestras: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-1mb-fast-0.1/resolve/main/samples/01.wav (y siguientes hasta 10.wav)

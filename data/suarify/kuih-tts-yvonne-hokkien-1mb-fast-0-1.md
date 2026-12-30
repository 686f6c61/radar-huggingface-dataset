# Suarify/kuih-tts-yvonne-hokkien-1mb-fast-0.1

## Resumen

Kuih TTS Yvonne Hokkien 1 MB Fast 0.1 es un modelo de sintesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify. Sintetiza una voz femenina en hokkien a partir de texto en caracteres chinos, tanto tradicionales como simplificados, a 24 kHz en mono. El modelo completo cabe en un unico fichero ONNX de 992 KB y esta disenado para ejecutarse en CPU.

Es la variante "Fast" de la serie Yvonne 1 MB: comparte pesos con la version 1 MB v0.1, pero reimplementa el calculo de la parte de sintesis acustica con menos operaciones aritmeticas, lo que la hace aproximadamente el doble de rapida en un solo hilo de CPU (67x tiempo real frente a 30x). Su relevancia radica en que permite desplegar TTS de una lengua de bajos recursos como el hokkien en dispositivos con recursos muy limitados, sin GPU y con menos de 1 MB de disco.

La arquitectura combina dos modulos pequenos de pesos: una parte de texto (0,52 M de parametros, mayoritariamente cuantizada a 4 bits) y una parte de audio (0,57 M de parametros, cuantizada a 8 bits). El modelo consume tokens del vocabulario Kokoro v1.1 y produce onda de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS neural en dos modulos (texto y audio), pesos empaquetados en 8/4 bits y desempaquetados al cargar |
| Parametros totales | 1,09 M (0,52 M en el modulo de texto y 0,57 M en el modulo de audio) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (modulo de audio, mayoritariamente 4 bits en el modulo de texto), empaquetado a nivel de fichero ONNX |
| Idiomas soportados | hokkien (etiqueta de idioma `nan`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero unico de 992 KB) |

## Arquitectura y entrenamiento

El modelo se construye por destilacion en dos partes. La parte de audio (0,57 M de pesos) partio de la voz Yvonne 1 MB de la variante Singlish y se adapto a esta voz con unas 600 lineas leidas del modelo Hokkien 9 MB. La parte de texto (0,52 M de pesos) aprendio de 6.000 lineas el ritmo, el tono (pitch) y las caracteristicas acusticas del modelo 9 MB. Las entradas son `input_ids` (int64, longitudes [1,T], IDs del vocabulario Kokoro v1.1), `speed` (float32 [1]), `pitch` (float32 [1], en semitonos) y `range` (float32 [1], control de movimiento tonal).

La innovacion principal de la variante "Fast" es aritmetica: sustituye 64 ondas seno por una formula cerrada y emplea una transformada de Fourier en dos pasos, manteniendo los mismos pesos. El frontend de texto incluye un G2P de hokkien (`paradee_hokkien`, Apache-2.0) y un lexico basado en el diccionario Minnan taiwanes del Ministerio de Educacion de Taiwan (CC BY-SA 4.0).

## Capacidades

- Sintesis de voz femenina en hokkien a 24 kHz, mono.
- Entrada directa en caracteres chinos tradicionales o simplificados convertibles a hokkien.
- Control de velocidad (1 = normal, >1 mas rapido), de tono (`pitch` en semitonos) y de rango tonal (`range`, 1 normal, 0,5 mas plano, 1,5 mas vivo).
- Ejecucion en CPU sin GPU mediante `onnxruntime`.
- Dependencias minimas: `onnxruntime`, `soundfile`, `numpy`, `opencc-python-reimplemented`.
- Sin soporte de vision, audio de entrada, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Aplicaciones de audio embebido en dispositivos con recursos escasos: la sintesis portatil de frases en hokkien ocupa menos de 1 MB de disco y funciona con un hilo de CPU, util en paneles, juguetes o interfaces de informacion turistica.
- Lectura de textos historicos o culturales en hokkien: el modelo acepta caracteres chinos tradicionales y simplificados mediante `opencc`, lo que facilita narrar documentos divulgativos.
- Automatizacion de mensajes de megafonia o avisos en entornos donde se habla hokkien, con la velocidad ajustable para encajar en la duracion disponible.
- Prototipado de aplicaciones de preservacion linguistica: estandarizar la pronunciacion de hokkien para diccionarios o materiales didacticos.
- Pruebas de accesibilidad para interfaces de lectura de texto en comunidades hokkien, con control de tono y rango para adaptar el habla.
- Uso como base para experimentacion en destilacion TTS: al ser un modelo de 1 MB, sirve como referencia de despliegue en inferencia de bajo coste.

## Benchmarks y rendimiento

Resultados reportados en la model card, evaluados sobre 125 lineas de hokkien no vistas en entrenamiento (la prueba de reconocimiento se realizo solo en la variante Fast; el fichero estandar tiene los mismos pesos):

| Metrica | 1 MB Fast 0.1 | 1 MB v0.1 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 2,91 | 2,92 | 2,98 |
| Correspondencia de voz con el 9 MB (1 = misma) | 0,94 | 0,94 | 1 |
| Lineas comprendidas por MERaLiON-3-3B-ASR (error de caracteres <= 35%) | 28 de 42 | no ejecutado | 21 de 42 |
| Error medio de caracteres en esas lineas | 50 % | no ejecutado | 47 % |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 67x tiempo real | 30x | 23x |
| Tamano de fichero | 992 KB | 985 KB | 9,3 MB |

La propia model card advierte de que el reconocedor confunde a menudo el hokkien con otros idiomas y que la prueba es pequena, por lo que las columnas de reconocimiento deben considerarse aproximadamente equivalentes. UTMOS mide calidad del sonido, no acento ni tonos. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- Inferencia en CPU: el modelo completo ocupa 992 KB, por lo que cabe en cualquier equipo; con un hilo de CPU (Ryzen 7 7730U) alcanza 67x tiempo real.
- VRAM necesaria: no requiere GPU; no se ha medido uso de memoria ni latencia absoluta.
- GPU recomendadas: no disponible; el despliegue previsto es en CPU via `onnxruntime`.
- Encaje en GPU de consumo: irrelevante, al ser un modelo de ~1 MB ejecutable en CPU.
- Opciones de despliegue: `onnxruntime` (Python), integracion manual mediante el fichero ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Throughput: 67x tiempo real en un hilo de CPU segun la propia model card; latencia por frase no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (UTMOS22) | Velocidad (1 hilo CPU) | Licencia | Tamano |
|---|---|---|---|---|---|---|
| Kuih TTS Yvonne Hokkien 1 MB Fast 0.1 | 1,09 M | no disponible | 2,91 | 67x tiempo real | Apache-2.0 | 992 KB |
| Kuih TTS Yvonne Hokkien 1 MB v0.1 | 1,09 M | no disponible | 2,92 | 30x tiempo real | Apache-2.0 | 985 KB |
| Kuih TTS Yvonne Hokkien 9 MB | no disponible | no disponible | 2,98 | 23x tiempo real | no disponible | 9,3 MB |
| MERaLiON-OmniVoice-Hokkien-TTS (profesor) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo habla hokkien; no soporta otros idiomas.
- Las frases cortas y las palabras poco frecuentes pueden salir poco claras.
- El modelo aun no ha sido validado por un hablante nativo de hokkien.
- El reconocimiento automatico empleado para evaluar la inteligibilidad confunde hokkien con otros idiomas y la muestra de prueba es pequena (42 lineas), por lo que los resultados comparativos deben tomarse con cautela.
- UTMOS mide calidad de sonido, no acento ni tonos; las puntuaciones dependen de las lineas de prueba y solo son comparables dentro de la tabla de la model card.
- Riesgo de alucinacion: no aplica en el sentido de texto generado, pero la pronunciacion puede degradarse en entradas fuera del dominio de entrenamiento (6.000 lineas de texto y unas 600 de voz).
- Restricciones de licencia: el modelo y el codigo de ejecucion son Apache-2.0; el G2P proviene de `sivasub987/paradee-hokkien-tts` (Apache-2.0) y el lexico del diccionario taiwanes de Minnan (CC BY-SA 4.0), cuyas condiciones de atribucion deben respetarse.
- La velocidad en navegador no se ha medido; el rendimiento en entornos embebidos distintos al probado (Ryzen 7 7730U) no esta cuantificado.
- No dispone de soporte de tool calling, agentes ni otras capacidades del estilo de un LLM; es unicamente un sintetizador de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-1mb-fast-0.1
- Version 1 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-1mb-v0.1
- Version 9 MB: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-9mb-v0.1
- Voz Singlish de origen: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Frontend G2P de hokkien: https://github.com/sivasub987/paradee-hokkien-tts
- Lexico Minnan: https://github.com/g0v/moedict-data-twblg
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-1mb-fast-0.1/resolve/main/samples/01.wav (y del 02.wav al 10.wav en la misma ruta)

# Suarify/kuih-tts-yvonne-hokkien-1mb-v0.1

## Resumen
Kuih TTS Yvonne Hokkien 1 MB v0.1 es un modelo de sintesis de voz (text-to-speech) en formato ONNX, desarrollado por Suarify, que genera voz femenina en hokkien (minnan) a partir de caracteres chinos, tanto tradicionales como simplificados. El modelo se distribuye en un unico archivo ONNX de 985 KB y produce audio mono a 24 kHz; su objetivo es ofrecer TTS funcional para una lengua con pocos recursos, ejecutable en CPU sin GPU ni servicios externos.

El modelo publica sus pesos comprimidos a 8 bits en la parte acustica y mayoritariamente a 4 bits en la parte textual, y se descomprimen una sola vez al cargar el archivo. Los parametros totales suman aproximadamente 1,09 millones (0,57 millones para el subsistema de sonido y 0,52 millones para el subsistema de texto), lo que explica su funcionalidad en una huella de menos de 1 MB. Esta version estandar equilibra velocidad y calidad: en la medicion del autor rinde a 30 veces tiempo real en un hilo de CPU, frente a las 67 veces de la variante Fast.

Reemplaza funcionalidades de TTS generico con un modelo entrenado especificamente para hokkien, y su relevancia ahora reside en que demuestra un pipeline de destilacion completo (voz maestra de 9 MB, reduccion a 1 MB con 8/4 bits) para lenguas de bajos recursos con licencia Apache-2.0 sin tokens de acceso especial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sintesis sub-neural de dos partes (subsistema acustico de 0,57M y subsistema textual de 0,52M); detalles de arquitectura no disponibles |
| Parametros totales | Aproximadamente 1,09M (0,57M sonido + 0,52M texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada = ids de vocabulario Kokoro v1.1, longitud variable T) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (parte de sonido) y mayoritariamente a 4 bits (parte textual); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Hokkien / minnan (`nan`) unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo unico de 985 KB) |

## Arquitectura y entrenamiento
El modelo esta compuesto por dos subsistemas: un subsistema de sonido con 0,57M de pesos y un subsistema de texto con 0,52M de pesos. El subsistema de sonido arranca del modelo Yvonne 1 MB (Singlish) y se adapta a esta voz mediante unas 600 lineas leidas por el modelo maestro de 9 MB (kuih-tts-yvonne-hokkien-9mb-v0.1). A continuacion, el subsistema textual aprende de 6.000 lineas la temporizacion, el tono (pitch) y los rasgos del modelo de 9 MB. Los pesos se empaquetan a 8 bits (sonido) y mayoritariamente a 4 bits (texto), descomprimiendose una sola vez al cargar el archivo.

La entrada es una secuencia de ids `int64` con forma `[1, T]` generados desde el frontend a partir del vocabulario Kokoro v1.1; la salida son cuatro parametros `float32` (`speed`, `pitch`, `range` salvo la velocidad), donde `pitch` mueve semitonos arriba/abajo (por defecto 0) y `range` controla la complexion (1 normal, 0,5 plano, 1,5 mas vivo). El frontend incluye un G2P de hokkien (paradee_hokkien, Apache-2.0) con lexico del Dictionary of Frequently-Used Taiwan Minnan (CC BY-SA 4.0 via g0v/moedict-data-twblg). No hay informacion sobre RLHF, DPO ni datos de entrenamiento mas alla de las 6.000 lineas de destilacion.

## Capacidades
- Sintesis de voz femenina en hokkien a 24 kHz, mono, con control de velocidad (>1 mas rapido), tono (semitonos) y rango de variacion tonal.
- Entrada en caracteres chinos tradicionales o simplificados; el frontend convierte a los ids del vocabulario Kokoro v1.1.
- Ejecucion completamente en CPU con `onnxruntime`, `soundfile`, `numpy` y `opencc-python-reimplemented`.
- No soporta multiples voces, no es un modelo generativo de texto y no dispone de tool calling, razonamiento ni vision; no es un modelo tipo LLM.
- No dispone de modo "thinking" ni capacidades multilingues: solo hokkien.
- Incluye diez muestras de audio en el repositorio con el mismo locutor.

## Casos de uso
- Narracion de contenidos culturales en hokkien: frases y parrafos leidos por una voz femenina deterministico, ejecutable en un unico hilo, por ejemplo para audioguias o podcast con guion en caracteres chinos.
- Aplicaciones de aprendizaje de lengua minnan: reproducir transcripciones y locuciones de lecciones en dispositivos modestos (portatil, Raspberry Pi) con `onnxruntime` y el frontend G2P del repositorio.
- Automatizacion en movil o navegador sin GPU: el archivo de 985 KB cabe en memoria y se carga una vez, lo que facilita usarlo en pantallas de voz para personas mayores o interfaces con pocos recursos.
- Evaluacion de calidad y comparacion de variantes: el autor publica UTMOS22, coincidencia de voz con el modelo de 9 MB y velocidad en un hilo de Ryzen 7 7730U, permitiendo reproducir el pipeline de medias y decidir entre Fast y estandar.
- Integracion en pipelines de datos (investigacion fonetica o extraccion de caracteristicas ASR): generar audios sinteticos de referencia para hokkien con diferentes parametros de `pitch` y `range` y anadir variabilidad controlada.
- Prototipado de interfaces de voz para comunidades de habla minnan: p. ej. anuncios de transporte, avisos interiores o productos con texto en chino simplificado/tradicional y lecturas consistentes en CPU.

## Benchmarks y rendimiento
Datos publicados por el autor sobre 125 lineas de hokkien no usadas en entrenamiento (la comprobacion de habla se ejecuto sobre la variante Fast; el archivo estandar contiene los mismos pesos):

| Metrica | 1 MB Fast 0.1 | 1 MB v0.1 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 2,91 | 2,92 | 2,98 |
| Coincidencia de voz con el 9 MB (1 = igual) | 0,94 | 0,94 | 1 |
| Lineas entendidas por MERaLiON-3-3B-ASR (CEP <= 35 %) | 28 de 42 | no ejecutado | 21 de 42 |
| Error medio de caracteres, mismas lineas | 50 % | no ejecutado | 47 % |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 67x tiempo real | 30x | 23x |
| Tamano del archivo | 992 KB | 985 KB | 9,3 MB |

El autor advierte que el reconocedor confunde a menudo hokkien con otra lengua y la comprobacion es pequeña, por lo que las columnas de confusion deben considerarse aproximadamente iguales. UTMOS mide calidad sonora, no acento ni tonos; la velocidad en navegador no se ha medido.

## Requisitos de hardware
- VRAM estimada: inferior a 10 MB de pesos ONNX (985 KB) mas buffers de inferencia; no necesita GPU.
- GPU recomendadas: ninguna en particular; funciona en CPU. GPU, si se dispone, no reportada.
- Consumer: si, en cualquier CPU moderna con `onnxruntime`, incluida una Raspberry Pi; el autor mide 30x tiempo real en un hilo de Ryzen 7 7730U para la version estandar y 67x para la Fast.
- Despliegue: Python con `onnxruntime`, `soundfile`, `numpy` y `opencc-python-reimplemented`; el modelo es un unico archivo ONNX, por lo que puede servirse en entornos embebidos, funciones lambda, contenedores minimos o WebAssembly (la velocidad en navegador no ha sido medida).
- Latencia y throughput: 30 veces tiempo real en 1 hilo de CPU para la v0.1; 67x en la Fast; 23x en el maestro de 9 MB (Ryzen 7 7730U). No hay datos de latencia absoluta.

## Comparativa con modelos similares

| Modelo | Tamano | Idioma | Calidad (UTMOS22) | Velocidad (1 hilo CPU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kuih-tts-yvonne-hokkien-1mb-v0.1 | 985 KB | Hokkien | 2,92 | 30x tiempo real | Apache-2.0 | Publico en HF |
| kuih-tts-yvonne-hokkien-1mb-fast-0.1 | 992 KB | Hokkien | 2,91 | 67x tiempo real | No disponible | Publico en HF |
| kuih-tts-yvonne-hokkien-9mb-v0.1 | 9,3 MB | Hokkien | 2,98 | 23x tiempo real | No disponible | Publico en HF |
| MERaLiON-OmniVoice-Hokkien-TTS | No disponible | Hokkien | No disponible | No disponible | No disponible (segun uso confirmado) | Ficha en HF; no se indica uso comercial |

## Limitaciones y advertencias
- Solo habla hokkien; no soporta otros idiomas ni mezcla con otros idiomas.
- Las frases cortas y las palabras raras pueden salir poco claras.
- No ha sido revisado aun por una persona hablante nativa de hokkien; el autor lo declara expresamente.
- UTMOS mide naturalidad del sonido, no acento ni tonos; la comprobacion con ASR es pequeña y el reconocedor confunde a menudo hokkien con otra lengua.
- No se ha medido la velocidad en navegador ni el comportamiento en GPU.
- La licencia del modelo es Apache-2.0, pero el lexico del frontend G2P es CC BY-SA 4.0 (g0v/moedict-data-twblg) y la voz maestra procede de MERaLiON-OmniVoice-Hokkien-TTS; hay que revisar `LICENSE` y `NOTICE` en el repositorio de GitHub antes de uso comercial.
- La parte de texto esta cuantizada mayoritariamente a 4 bits y el modelo se disena para leer en CPU, por lo que puede mostrar errores foneticos en vocabulario no visto; no hay garantia de consistencia tonal mas alla de la evaluacion publicada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-1mb-v0.1
- Variante Fast 0.1: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-1mb-fast-0.1
- Modelo maestro de 9 MB: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-9mb-v0.1
- Base Singlish 1 MB: https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- G2P hokkien (frontend): https://github.com/sivasub987/paradee-hokkien-tts
- Lexico Taiwan MoE Dictionary / g0v: https://github.com/g0v/moedict-data-twblg

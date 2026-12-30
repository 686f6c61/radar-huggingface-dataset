# Suarify/kuih-tts-yiklung-hokkien-1mb-v0.2

## Resumen

kuih-tts-yiklung-hokkien-1mb-v0.2 es un modelo de sintesis de voz (text-to-speech) en dialecto hokkien, desarrollado por Suarify y publicado en Hugging Face bajo licencia Apache-2.0. Convierte texto en caracteres chinos, tanto tradicionales como simplificados, en audio de voz masculina a 24 kHz en formato mono. Su rasgo principal es el tamano: todo el modelo cabe en un unico fichero ONNX de 985 KB, lo que permite ejecutarlo en CPU sin GPU.

El modelo pertenece a la familia Kuih TTS y se ha construido destilando dos componentes (uno de audio y otro de texto) a partir de voces y modelos docentes de mayor tamano, empaquetando los pesos a 8 y 4 bits. Se disena para sintetizar hokkien en entornos con recursos muy limitados, como navegador, dispositivos embebidos o servidores sin acelerador, donde el tamano del binario y la velocidad en CPU son criticos.

Es relevante ahora porque demuestra que es posible sintetizar una lengua de bajos recursos como el hokkien con un footprint inferior a 1 MB y velocidad de 27x en tiempo real sobre un solo hilo de CPU, lo que abre la puerta a aplicaciones de accesibilidad linguistica y conservacion de lenguas en dispositivos modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neurológica de sintesis de voz (no especificada en detalle; componentes de audio y texto empaquetados a baja precision) |
| Parametros totales | 1,09 M (0,57 M en parte de audio + 0,52 M en parte de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-speech, entrada es secuencia de ids de vocabulario) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (audio) y predominantemente 4 bits (texto), desempaquetados al cargar |
| Idiomas soportados | Hokkien (codigo `nan`) unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero unico de 985 KB) |

## Arquitectura y entrenamiento

El modelo se compone de dos submodulos: una parte de audio con 0,57 M de pesos, que partio de la voz de Yiklun 1 MB (kuih-tts-yiklun-rojak-1mb-v0.2) y se adapto a esta voz con unas 600 lineas leidas por el modelo docente de 9 MB (kuih-tts-yiklung-hokkien-9mb-v0.1); y una parte de texto con 0,52 M de pesos que aprendio el timing, la entonacion y las caracteristicas del modelo de 9 MB a partir de 6.000 lineas. Ambos componentes se empaquetan en 8 bits (audio) y mayoritariamente 4 bits (texto) y se desempaquetan una sola vez al cargar el fichero ONNX.

La entrada es `input_ids` de tipo int64 con forma [1,T], generados con el vocabulario Kokoro v1.1 a traves del frontend incluido. El modelo acepta ademas tres parametros de control: `speed` (float32, 1 normal, >1 mas rapido), `pitch` (semitones arriba o abajo, por defecto 0) y `range` (movimiento de tono: 1 normal, 0,5 mas plano, 1,5 mas vivo). La conversion de grafema a fonema (G2P) para hokkien utiliza `hokkien_g2p.py` de paradee hokkien (Apache-2.0) y el lexicon Taiwan MoE Dictionary of Frequently-Used Taiwan Minnan (CC BY-SA 4.0). El audio docente proviene de MERaLiON-OmniVoice-Hokkien-TTS y la verificacion de calidad se realizo con MERaLiON-3-3B-ASR.

## Capacidades

- Sintesis de voz masculina en hokkien a 24 kHz mono a partir de texto en caracteres chinos tradicionales o simplificados.
- Control de velocidad de habla mediante el parametro `speed`.
- Control de tono (pitch en semitonos) y de rango de entonacion (`range`).
- Ejecucion en CPU sin GPU, con un unico fichero ONNX de 985 KB.
- Conversor G2P de caracteres chinos a hokkien incluido en el frontend.
- No soporta otros idiomas, vision, audio de entrada, tool calling ni razonamiento multi-paso.

## Casos de uso

- Accesibilidad linguistica en dispositivos modestos: el modelo se ejecuta en CPU con 985 KB de disco, lo que permite anadir lectura en voz alta en hokkien a terminales, kioscos o dispositivos sin GPU.
- Aplicaciones web sin backend pesado: al ser un ONNX de menos de 1 MB, puede cargarse en el navegador o en un servicio ligero para leer frases cortas en hokkien bajo demanda (la velocidad en navegador no esta medida).
- Conservacion de lenguas: permite generar muestras de audio hokkien para diccionarios, fichas de vocabulario o contenidos educativos en una lengua de bajos recursos, con control de tono y velocidad.
- Avisos y anuncios en audio: integracion en sistemas de megafonia o avisos para generar frases en hokkien con la velocidad ajustable (27x en tiempo real sobre un hilo de CPU Ryzen 7 7730U).
- Prototipado de interfaces de voz: ideal para investigadores que necesiten un TTS hokkien ligero para pruebas rapidas, con pesos y codigo bajo Apache-2.0 para uso comercial y no comercial.
- Datos sinteticos de audio: generacion de corpus de audio hokkien para entrenar o evaluar sistemas de reconocimiento de voz o modelos de idioma low-resource, siempre considerando la calidad limitada indicada por UTMOS 1,51.

## Benchmarks y rendimiento

| | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,51 | 1,51 | 1,61 |
| Similitud de voz con el 9 MB (1 = igual) | 0,95 | 0,95 | 1 |
| Lineas entendidas por MERaLiON-3-3B-ASR (error de caracter <= 35%) | 25 de 42 | no ejecutado | 26 de 42 |
| Error medio de caracter, mismas lineas | 54% | no ejecutado | 45% |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 64x tiempo real | 27x | 19x |
| Tamano de fichero | 992 KB | 985 KB | 9,3 MB |

La prueba de habla se ejecuto sobre Fast; el fichero estandar contiene los mismos pesos. UTMOS mide calidad de sonido, no acento ni tonos. El reconocedor confunde a menudo el hokkien con otro idioma y la muestra es pequena, por lo que las columnas se consideran aproximadamente equivalentes. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo corre en CPU sin GPU, con un fichero ONNX de 985 KB y pesos empaquetados a 8/4 bits.
- GPU recomendadas: no requiere GPU; puede ejecutarse tambien en GPU mediante onnxruntime, aunque no hay datos de rendimiento.
- Encaje en GPU de consumo: si, es innecesaria; en CPU es donde se ha medido.
- Opciones de despliegue: onnxruntime (pipeline `onnx`), con `soundfile`, `numpy` y `opencc-python-reimplemented` para la entrada de texto; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a TTS ONNX).
- Latencia y throughput: 27x tiempo real en un solo hilo de CPU Ryzen 7 7730U; 64x en la variante Fast 0.2; 19x en el modelo docente de 9 MB. Velocidad en navegador no medida.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yiklung-hokkien-1mb-v0.2 | 1,09 M / 985 KB | no aplica | UTMOS 1,51; CER 54% (no ejecutado en esta variante) | Apache-2.0 | ONNX en HF |
| kuih-tts-yiklung-hokkien-1mb-fast-0.2 | ~1 M / 992 KB | no aplica | UTMOS 1,51; CER 54%; 64x tiempo real | Apache-2.0 | ONNX en HF |
| kuih-tts-yiklung-hokkien-9mb-v0.1 | ~9 MB | no aplica | UTMOS 1,61; CER 45%; 19x tiempo real | no disponible | modelo docente en HF |
| MERaLiON-OmniVoice-Hokkien-TTS | no disponible | no disponible | no disponible | uso confirmado por el propietario (2026-12-23) | usado como audio docente |

## Limitaciones y advertencias

- Solo habla hokkien; no admite otros idiomas.
- Frases cortas y palabras poco frecuentes pueden salir poco claras.
- No ha sido verificado por un hablante nativo de hokkien.
- UTMOS 1,51: la calidad subjetiva es baja (el modelo docente de 9 MB obtiene 1,61).
- El reconocedor MERaLiON-3-3B-ASR confunde a menudo el hokkien con otro idioma y la muestra de evaluacion es pequena (42 lineas).
- Las puntuaciones de UTMOS y CER dependen de las lineas de prueba y solo son comparables dentro de la tabla publicada.
- El reconocimiento automatico no se ejecuto sobre esta variante (columna "not run").
- Riesgo de alucinacion no aplica como tal, pero si de pronunciacion incorrecta en textos ambiguos o fuera de dominio.
- Licencia Apache-2.0 libre para uso comercial, salvo terminos de licencias upstream; el lexicon subyacente es CC BY-SA 4.0, lo que puede imponer condiciones de atribucion y compartir-igual en derivados.
- La velocidad en navegador no ha sido medida; el modelo solo se ha probado en CPU de escritorio.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-v0.2
- Variante Fast 0.2: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.2
- Modelo docente de 9 MB: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-9mb-v0.1
- Voz origen Yiklun: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Frontend G2P de paradee hokkien (sivasub987/paradee-hokkien-tts): https://github.com/sivasub987/paradee-hokkien-tts
- Lexicon Taiwan MoE via g0v: https://github.com/g0v/moedict-data-twblg
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-v0.2/tree/main/samples

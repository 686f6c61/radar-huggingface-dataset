# Suarify/kuih-tts-yvonne-hokkien-1mb-v0.1

## Resumen

Kuih TTS Yvonne Hokkien 1 MB v0.1 es un modelo de sintesis de voz (text-to-speech) en hokkien (min nan) desarrollado por Suarify. Se distribuye como un unico archivo ONNX de 985 KB (el repositorio ocupa practicamente 0 GB) que genera audio mono a 24 kHz y puede ejecutarse en CPU. La entrada son caracteres chinos, tanto tradicionales como simplificados, que se convierten a fonemas mediante un frontend G2P especifico de hokkien incluido en el repositorio.

El modelo combina una parte acustica de 0,57 M de parametros, iniciada desde la voz Yvonne 1 MB de Singlish y adaptada a esta voz con unas 600 lineas leidas por el modelo de 9 MB, y una parte de texto de 0,52 M de parametros que aprendio el timing, el tono y las caracteristicas del modelo de 9 MB a partir de 6.000 lineas. Los pesos se empaquetan en 8 bits (parte acustica) y mayoritariamente en 4 bits (parte de texto), y se desempaquetan una sola vez al cargar el archivo.

Su relevancia radica en que ofrece sintesis de hokkien muy ligera (menos de 1 MB) con una velocidad de 30 veces el tiempo real en un solo hilo de CPU, lo que permite integrarla en dispositivos con recursos muy limitados. Es una version temprana (v0.1) y no ha sido validada por hablantes nativos de hokkien.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explicita; se describe como un modelo ONNX con dos partes: acustica (0,57 M de parametros) y de texto (0,52 M de parametros), con vocabulario Kokoro v1.1 |
| Parametros totales | Aproximadamente 1,09 M (0,57 M de la parte acustica + 0,52 M de la parte de texto) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Empaquetado interno a 8 bits en la parte acustica y mayoritariamente a 4 bits en la parte de texto; se desempaqueta al cargar el archivo (no se documentan formatos GGUF u otros) |
| Idiomas soportados | Hokkien (codigo `nan`) unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un unico archivo de 985 KB) |

## Arquitectura y entrenamiento

El modelo se construye en dos etapas. La parte acustica (0,57 M de pesos) parte de la voz Yvonne 1 MB de Singlish y se traslada a esta voz mediante unas 600 lineas leidas por el modelo de 9 MB. La parte de texto (0,52 M de pesos) aprende a continuación el timing, el tono y las caracteristicas del modelo de 9 MB a partir de 6.000 lineas. Los pesos se almacenan empaquetados a 8 bits (parte acustica) y mayoritariamente a 4 bits (parte de texto), y se desempaquetan una sola vez al cargar el archivo.

La entrada al modelo es `input_ids` (int64, forma [1, T]) con los IDs del vocabulario de Kokoro v1.1 generados por el frontend incluido en el repositorio. El frontend convierte los caracteres chinos en fonemas mediante un G2P de hokkien (`frontend/vendor/paradee_hokkien/hokkien_g2p.py`, licencia Apache-2.0) y un lexico basado en el Taiwan MoE Dictionary of Frequently-Used Taiwan Minnan distribuido por g0v (CC BY-SA 4.0). El modelo recibe tambien los parametros `speed` (1 = normal, >1 = mas rapido), `pitch` (semitonos arriba o abajo, por defecto 0) y `range` (movimiento de tono: 1 normal, 0,5 mas plano, 1,5 mas vivo). No se documentan procesos de RLHF ni DPO.

## Capacidades

- Sintesis de voz femenina en hokkien a 24 kHz, en mono.
- Entrada en caracteres chinos tradicionales o simplificados, convertidos a fonemas por el frontend G2P.
- Control de velocidad mediante el parametro `speed`.
- Control fino de tono y expresividad mediante los parametros `pitch` (en semitonos) y `range`.
- Ejecucion en CPU sin GPU; en el modelo Fast alcanza 67 veces el tiempo real en un solo hilo, y en este archivo 30 veces.
- Integracion directa con `onnxruntime`, `soundfile`, `numpy` y `opencc-python-reimplemented`, sin necesidad de token ni acceso privado a Hugging Face.
- No soporta tool calling, agentes, vision, audio a la inversa (ASR) ni otras modalidades.

## Casos de uso

- Sintetizacion de voz en dispositivos embebidos: el archivo de 985 KB y la ejecucion en CPU permiten integrar la voz en microcontroladores o sistemas con poca memoria, generando avisos y respuestas habladas en hokkien.
- Aplicaciones educativas para el aprendizaje del hokkien: un lexico de min nan y una voz sintetica ligera permiten construir ejercicios de pronunciacion y lectura en colegios o aplicaciones moviles sin depender de servicios en la nube.
- Accesibilidad para personas con discapacidad visual que hablan hokkien: el modelo convierte texto en audio a 24 kHz con control de velocidad, adecuado para lectores de pantalla ligeros.
- Prototipos y pruebas de interfaces conversacionales: al ser un archivo ONNX unico y Apache-2.0, se puede usar en pruebas de concepto de asistentes de voz en hokkien sin costes de infraestructura GPU.
- Investigacion en sintesis de lenguas minoritarias: el modelo sirve como referencia base para experimentos de adaptacion de voces y evaluacion de TTS en min nan, con un tamaño reducido que facilita la reproduccion.
- Generacion de contenido audiovisual localizado: doblaje o narracion de videos cortos en hokkien con control de tono y velocidad, siempre que el texto se haya validado por un hablante nativo.
- Sistemas de megafonia o informacion publica en zonas donde se habla hokkien: el modelo puede generar mensajes pregrabados con bajo consumo de CPU en un servidor modesto.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes. El modelo de comparacion "1 MB Fast 0.1" ejecuta los mismos pesos pero con una velocidad mayor; la evaluacion de ASR solo se ejecuto sobre el modelo Fast, y el 1 MB v0.1 no fue evaluado. La tabla procede de 125 lineas de hokkien no usadas en entrenamiento, de las que 42 se pasaron por el verificador ASR.

| Metrica | 1 MB Fast 0.1 | 1 MB v0.1 | 9 MB |
|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 2,91 | 2,92 | 2,98 |
| Coincidencia de voz con el modelo de 9 MB (1 = igual) | 0,94 | 0,94 | 1 |
| Lineas entendidas por MERaLiON-3-3B-ASR (error de caracter 35 % o menor) | 28 de 42 | no ejecutado | 21 de 42 |
| Error medio de caracter, mismas lineas | 50 % | no ejecutado | 47 % |
| Velocidad en 1 hilo de CPU (Ryzen 7 7730U) | 67x tiempo real | 30x | 23x |
| Tamano del archivo | 992 KB | 985 KB | 9,3 MB |

El autor advierte que el reconocedor confunde a menudo el hokkien con otro idioma, que el conjunto de prueba es pequeno y que UTMOS mide calidad de sonido, no acento ni tonos. No se ha medido la velocidad en navegador. No hay otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de texto generativo.

## Requisitos de hardware

- VRAM: no requiere GPU. El archivo mide 985 KB y se ejecuta en CPU; el consumo de RAM no esta documentado, pero es minimo al empaquetar los pesos en 8 y 4 bits.
- GPU: no se requieren ni se mencionan GPU recomendadas. El modelo no aprovecha aceleracion por GPU de forma documentada.
- Cabida en GPU consumer: irrelevante, ya que el caso de uso es CPU (incluso en sistemas embebidos).
- Opciones de despliegue: `onnxruntime` (la libreria declarada en la model card), junto con `soundfile`, `numpy` y `opencc-python-reimplemented`. El repositorio GitHub `suarify/kuih-tts` contiene el codigo de inferencia (`synth.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ONNX de TTS.
- Latencia y throughput: 30 veces el tiempo real en un solo hilo de CPU de un Ryzen 7 7730U (el modelo Fast alcanza 67 veces con los mismos pesos). La velocidad en navegador no se ha medido.

## Comparativa con modelos similares

Dentro del ecosistema Kuih TTS Yvonne Hokkien, el autor ofrece dos modelos comparables directamente.

| Modelo | Parametros | Contexto | Calidad UTMOS22 | Coincidencia de voz | Velocidad (1 hilo CPU) | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| 1 MB v0.1 (este modelo) | ~1,09 M | No disponible | 2,92 | 0,94 | 30x tiempo real | 985 KB | Apache-2.0 | Publico en Hugging Face |
| 1 MB Fast 0.1 | No disponible | No disponible | 2,91 | 0,94 | 67x tiempo real | 992 KB | Apache-2.0 | Publico en Hugging Face |
| 9 MB v0.1 | No disponible | No disponible | 2,98 | 1 | 23x tiempo real | 9,3 MB | Apache-2.0 | Publico en Hugging Face |

No se dispone de datos de otros modelos de TTS en hokkien con los que comparar parametros, contexto, rendimiento y licencia; se indica "no disponible" para esas dimensiones externas.

## Limitaciones y advertencias

- Solo habla hokkien; no soporta otros idiomas.
- Las frases cortas y las palabras poco frecuentes pueden salir poco claras.
- No ha sido revisado por un hablante nativo de hokkien.
- La evaluacion de inteligibilidad se ejecuto solo sobre el modelo Fast, no sobre este archivo; el reconocedor ASR confunde con frecuencia hokkien con otros idiomas y el conjunto de prueba es pequeno (42 lineas).
- UTMOS mide calidad de sonido, no acento ni tonos; las puntuaciones dependen de las lineas de prueba y solo son comparables dentro de la propia tabla del autor.
- No se ha medido la velocidad en navegador.
- Riesgo de artefactos en la pronunciacion por el uso de pesos mayoritariamente a 4 bits y por el entrenamiento con solo unas 600 lineas para la parte acustica.
- Licencia Apache-2.0 para los pesos y el codigo, con la excepcion de las licencias upstream declaradas: el lexico de Taiwan MoE Dictionary of Frequently-Used Taiwan Minnan (CC BY-SA 4.0 via g0v/moedict-data-twblg) y el G2P de hokkien de sivasub987/paradee-hokkien-tts (Apache-2.0); deben respetarse las atribuciones y condiciones de esas fuentes.
- El modelo se entrega "AS IS", sin garantia de ningun tipo ni responsabilidad de Suarify sobre cualquier uso.
- Es una version temprana (v0.1) publicada el 30 de diciembre de 2026; la model card no documenta contexto maximo ni longitud maxima de texto de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-1mb-v0.1
- Modelo comparable 1 MB Fast 0.1: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-1mb-fast-0.1
- Modelo comparable 9 MB: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-9mb-v0.1
- Modelo base de la voz Yvonne 1 MB (Singlish): https://huggingface.co/Suarify/kuih-tts-yvonne-singlish-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yvonne-hokkien-1mb-v0.1/resolve/main/samples/01.wav (y sucesivos hasta 10.wav)
- Verificador ASR citado: MERaLiON-3-3B-ASR (no disponible enlace directo en la informacion proporcionada)
- G2P de hokkien citado: sivasub987/paradee-hokkien-tts (no disponible enlace directo en la informacion proporcionada)
- Lexico citado: g0v/moedict-data-twblg (no disponible enlace directo en la informacion proporcionada)

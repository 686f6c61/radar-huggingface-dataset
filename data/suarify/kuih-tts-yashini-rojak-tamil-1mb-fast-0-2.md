# Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.2

## Resumen

Kuih TTS Yashini Rojak Tamil 1 MB Fast 0.2 es un modelo de síntesis de voz (text-to-speech) publicado por Suarify en diciembre de 2026. Se trata de una variante optimizada del modelo Yashini 1 MB v0.2, con la misma voz y los mismos pesos, pero aproximadamente el doble de rápida en un solo hilo de CPU. La voz es femenina de Malasia y cubre el fenómeno conocido como "rojak": mezclas de inglés local, malayo, mandarín y, de forma experimental, tamil.

El modelo está empaquetado como un único fichero ONNX de 992 KB, con salida de audio mono a 24 kHz, y está diseñado para síntesis de texto a voz en entornos con recursos muy limitados, sin GPU. Su relevancia radica en su tamaño extremadamente reducido (menos de 1 MB), su velocidad declarada de 50x tiempo real por hilo de CPU y su licencia Apache-2.0, que permite uso comercial sin restricciones. La principal innovación es la simplificación de los cálculos de síntesis de audio, que permite duplicar la velocidad sin reentrenar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para síntesis de voz en dos partes: módulo de texto (0,52 M de pesos) y módulo de sonido (0,57 M de pesos), exportada a ONNX |
| Parametros totales | Aproximadamente 1,09 M de pesos (0,52 M de texto + 0,57 M de sonido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (sonido) y mayoritariamente 4 bits (texto), desempaquetados al cargar el fichero |
| Idiomas soportados | Inglés local de Malasia, malayo, mandarín y tamil (experimental); admite mezclas entre ellos |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un único fichero de 992 KB) |
| Frecuencia de muestreo | 24 kHz, mono |
| Vocabulario de entrada | Identificadores del vocabulario Kokoro v1.1 generados por `frontend/` |
| Tamaño del repositorio | 0.0 GB (según la ficha de Hugging Face) |

## Arquitectura y entrenamiento

El modelo se compone de dos módulos diferenciados. El módulo de sonido (0,57 M de pesos) proviene de Yamini 1 MB v0.2, una voz estrechamente relacionada, y se mantuvo sin cambios. El módulo de texto (0,52 M de pesos) se entrenó específicamente para Yashini sobre 1.200 líneas que incluían tamil, con el objetivo de replicar el timing, el tono y las características del modelo Yashini de 9 MB. Los pesos están empaquetados a 8 bits en el módulo de sonido y mayoritariamente a 4 bits en el de texto, y se desempaquetan una sola vez al cargar el fichero.

La variante "Fast 0.2" no implica reentrenamiento: utiliza exactamente los mismos pesos que la versión v0.2 y ejecuta los mismos cálculos de sonido con menos operaciones aritméticas, sustituyendo 64 ondas sinusoidales por una fórmula cerrada y empleando una transformada de Fourier de dos pasos. Respecto a datos de entrenamiento adicionales (número de tokens, composición exacta del conjunto o uso de RLHF/DPO), no se ha publicado información en la model card.

## Capacidades

- Síntesis de voz femenina en inglés local de Malasia, malayo, mandarín y tamil experimental.
- Soporte de mezclas de idiomas en una misma frase (fenómeno "rojak"), con ejemplos como "Tolong check email dulu, I need the report by petang ni".
- Control de velocidad mediante el parámetro `speed` (1 es normal, valores mayores aceleran).
- Control de tono mediante el parámetro `pitch`, en semitonos arriba o abajo (0 por defecto).
- Control del rango de movimiento tonal mediante el parámetro `range` (1 normal, 0,5 más plano, 1,5 más vivo).
- Salida de audio mono a 24 kHz.
- Ejecución en CPU sin GPU, con aproximadamente 50x tiempo real en un solo hilo de CPU Ryzen 7 7730U.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada: es exclusivamente un modelo de texto a voz.

## Casos de uso

- **Atención al cliente en Malasia y Singapur**: el modelo sintetiza respuestas mezclando inglés local, malayo y mandarín, lo que encaja con la forma real en que los usuarios de la región se comunican. Al ejecutarse en CPU a 50x tiempo real, puede integrarse en servicios de voz sin infraestructura GPU.
- **Anuncios y avisos en comercios locales**: frases cortas como "Saya akan sampai dalam lima belas minit, tunggu sekejap ya" pueden generarse y reproducirse en dispositivos empotrados o de bajo coste gracias al fichero ONNX de 992 KB.
- **Integración en aplicaciones web o de escritorio**: el modelo ONNX puede cargarse con `onnxruntime` en Python junto con `soundfile`, `numpy`, `misaki`, `jieba` y `pypinyin`, lo que permite incluirlo en herramientas internas de locución sin dependencias pesadas.
- **Prototipado rápido de interfaces de voz**: el control de `speed`, `pitch` y `range` permite ajustar la locución sin reentrenar, útil para generar borradores de locuciones y validar el tono antes de contratar grabaciones humanas.
- **Sistemas de accesibilidad de bajo consumo**: al ejecutarse en CPU con un único hilo y menos de 1 MB de pesos, puede embeberse en aplicaciones de lectura de texto para usuarios con discapacidad visual en dispositivos con memoria limitada.
- **Pruebas de calidad y comparación de voces**: la tabla comparativa de la model card (UTMOS22, error de reconocimiento) permite usar este modelo como referencia rápida frente a variantes como Yashini 9 MB o Yamini 1 MB en evaluaciones internas.
- **Síntesis de audio para contenidos multilingües cortos**: anuncios, avisos o mensajes de voz en malayo, inglés local o mandarín generados de forma programática, sin coste de licencia por el uso comercial.

## Benchmarks y rendimiento

Los datos publicados por el autor, evaluados sobre 36 líneas no usadas en entrenamiento (10 de inglés local, 3 de malayo, 7 de mandarín, 6 mixtas y 10 de tamil o mezclas con tamil), se recogen en la siguiente tabla:

| Métrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,09 | 3,10 | 2,96 | 2,07 |
| UTMOS22, 10 líneas de tamil | 2,85 | 2,83 | 2,81 | 1,89 |
| Error de carácter del reconocedor (sin tamil), media | 15,2 % | 18,7 % | 17,5 % | 20,4 % |
| Error de carácter del reconocedor (líneas tamil), media | 63 % | 61 % | 52 % | 59 % |
| Tamaño de fichero | 992 KB | 985 KB | 9,3 MB | 986 KB |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U, con otros programas en marcha) | 50x tiempo real | 24x | 17x | 26x |

El autor advierte que la muestra de 36 líneas es pequeña y que las diferencias pequeñas deben tratarse como ruido, y que las puntuaciones solo son comparables dentro de esta tabla. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), que no aplican a un modelo de texto a voz.

## Requisitos de hardware

- **VRAM**: no requiere GPU; el fichero de pesos ocupa 992 KB y la inferencia se ejecuta en CPU.
- **GPU recomendadas**: no aplica; el modelo está pensado para CPU.
- **GPU de consumo**: no es necesario. Cualquier CPU moderna sirve; el autor midió una velocidad de 50x tiempo real en un Ryzen 7 7730U con un solo hilo y otros programas en ejecución.
- **Opciones de despliegue**: `onnxruntime` en Python, con dependencias `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`. El script de referencia es `synth.py` del repositorio del modelo.
- **Latencia y throughput estimados**: 50x tiempo real por hilo de CPU según medición del autor. La velocidad en navegador no ha sido medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Idiomas | Naturalidad (UTMOS22) | Velocidad (1 hilo CPU) | Licencia |
|---|---|---|---|---|---|---|
| Kuih TTS Yashini 1 MB Fast 0.2 | ~1,09 M | 992 KB | en (local MY), ms, zh, ta (experimental) | 3,09 | 50x tiempo real | Apache-2.0 |
| Kuih TTS Yashini 1 MB v0.2 | ~1,09 M | 985 KB | en (local MY), ms, zh, ta | 3,10 | 24x tiempo real | Apache-2.0 |
| Kuih TTS Yashini 9 MB v0.1 | no disponible | 9,3 MB | en (local MY), ms, zh, ta | 2,96 | 17x tiempo real | Apache-2.0 |
| Kuih TTS Yamini 1 MB v0.2 | ~1,09 M | no disponible | en (local MY), ms, zh | no disponible | 24x tiempo real | Apache-2.0 |

Los cuatro modelos pertenecen al mismo autor y familia (Kuih TTS). No se han identificado en la información disponible otros modelos comparables de tamaño similar y enfoque rojak malayo.

## Limitaciones y advertencias

- **Tamil experimental**: el texto en tamil se romaniza primero y se pronuncia con sonidos al estilo malayo. El error de carácter del reconocedor en líneas tamil es del 63 %, frente al 52 % del modelo de 9 MB. El autor recomienda revisar con un hablante nativo o usar el modelo de 9 MB para tamil.
- **Voz compartida con Yamini**: el módulo de sonido proviene de Yamini 1 MB v0.2, por lo que ambas voces pueden sonar parecidas.
- **Palabras poco claras en mandarín y mezclas**: la model card advierte de que las líneas en mandarín y mixtas pueden presentar palabras poco inteligibles.
- **Jerga**: algunas expresiones coloquiales pueden pronunciarse de forma incorrecta.
- **Muestra de evaluación pequeña**: solo 36 líneas de prueba; las diferencias de rendimiento frente a otras variantes deben interpretarse con cautela.
- **Reconocedor poco fiable en tamil**: la fila de tamil de la tabla de benchmarks es solo indicativa, según el propio autor.
- **Sin garantía**: el modelo y sus salidas se proporcionan "AS IS", sin garantía de ningún tipo ni responsabilidad por parte de Suarify.
- **Licencia**: Apache-2.0, salvo donde la model card declare una licencia upstream en el frontmatter. El uso comercial está permitido.
- **Velocidad en navegador**: no medida; no se puede asumir el rendimiento de 50x tiempo real en ese entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.2
- Modelo base Yashini 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.2
- Modelo Yamini 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.2
- Modelo Yashini 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-9mb-v0.1
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.2/tree/main/samples

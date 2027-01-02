# Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.2

## Resumen

kuih-tts-yeeling-rojak-1mb-fast-0.2 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify. Se trata de una voz femenina de 992 KB empaquetada en un único archivo ONNX que sintetiza audio mono a 24 kHz, diseñada específicamente para el «rojak» malasio, es decir, para mezclas de inglés local, malayo y mandarín dentro de una misma frase, lo que lo hace adecuado para el habla coloquial de Malasia. Esta versión «fast 0.2» mantiene la misma voz y los mismos pesos que kuih-tts-yeeling-rojak-1mb-v0.2, pero ejecuta la parte de sonido con menos operaciones aritméticas —una fórmula cerrada en lugar de 64 ondas seno y una transformada de Fourier de dos pasos—, lo que la hace aproximadamente el doble de rápida en un solo hilo de CPU.

Su relevancia práctica radica en la combinación de un tamaño extremadamente reducido, una velocidad declarada de 64 veces el tiempo real en un solo hilo de CPU (Ryzen 7 7730U) y una licencia Apache-2.0 permisiva para uso comercial y no comercial. Es un modelo de la serie Kuih TTS orientado a recursos muy limitados: inferencia en CPU, navegadores y dispositivos embebidos, con una arquitectura de dos partes (una parte de sonido de 0,57 M de pesos y una parte de texto de 0,52 M de pesos) y sin ventana de contexto propia, ya que el texto de entrada se procesa mediante identificadores de vocabulario de Kokoro v1.1 generados por un frontend externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal en formato ONNX de dos partes: parte de sonido (0,57 M de pesos) y parte de texto (0,52 M de pesos); vocabulario de entrada Kokoro v1.1 |
| Parametros totales | Aproximadamente 1,09 M de pesos (0,57 M de sonido + 0,52 M de texto); el archivo pesa 992 KB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo TTS; la entrada es una secuencia `input_ids` de tamaño [1, T] sin contexto conversacional) |
| Tipos de cuantizacion | Empaquetado a 8 bits en la parte de sonido y mayoritariamente a 4 bits en la parte de texto; se desempaqueta una sola vez al cargar el archivo |
| Idiomas soportados | Inglés local (malasio), malayo y mandarín, incluidas mezclas (rojak) entre ellos; sin tamil |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un único archivo de 992 KB) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos componentes. La parte de sonido (0,57 M de pesos) partió del modelo Yamini 1 MB y se adaptó a esta voz con unas 600 líneas leídas por el modelo yeeling-rojak-9mb-v0.3. La parte de texto (0,52 M de pesos) aprendió después la temporización, el tono y las características del modelo de 9 MB a partir de 1.700 líneas. Los pesos se empaquetan a 8 bits (sonido) y mayoritariamente a 4 bits (texto) y se desempaquetan una única vez en el momento de carga.

La innovación de la variante «fast» está en la parte acústica: sustituye 64 ondas seno por una fórmula cerrada y emplea una transformada de Fourier de dos pasos para hacer las mismas operaciones de sonido con menos aritmética. La salida es audio mono a 24 kHz. La entrada es una secuencia de identificadores de vocabulario de Kokoro v1.1, producida por el frontend incluido en el repositorio, junto con tres controles de inferencia: `speed` (1 = normal, mayor = más rápido), `pitch` en semitonos (por defecto 0) y `range` para la variación de tono (1 = normal, 0,5 = más plano, 1,5 = más vivo). No se informa de uso de RLHF o DPO en la documentación disponible.

## Capacidades

- Generación de voz (text-to-speech) femenina a 24 kHz en mono a partir de texto en inglés local, malayo y mandarín.
- Manejo de código conmutado (rojak): mezclas de inglés, malayo y mandarín dentro de la misma frase, como «Tolong check email dulu, I need the report by petang ni».
- Control de ritmo de habla mediante el parámetro `speed`.
- Control del tono en semitonos mediante `pitch` y de la variación entonativa mediante `range`.
- Ejecución en CPU con onnxruntime, sin GPU, y velocidad declarada de 64 veces el tiempo real en un solo hilo (Ryzen 7 7730U).
- No dispone de soporte de tool calling ni de razonamiento multi-paso: es un modelo de síntesis de voz, no un modelo de lenguaje generativo.
- No dispone de capacidades de visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz para atención al cliente en Malasia: el modelo puede leer respuestas generadas por un LLM en frases mezcladas de inglés, malayo y mandarín, lo que se ajusta al habla cotidiana de un cliente multilingüe malasio; su licencia Apache-2.0 permite integrarlo en servicios comerciales.
- Anuncios y avisos en comercios y transporte: con 992 KB y 64 veces el tiempo real en una CPU, se puede sintetizar un anuncio en unos milisegundos en un dispositivo de punto de venta o un panel informativo, sin GPU ni conexión a la nube.
- Locuciones para contenidos en audio de redes sociales: permite generar voces en rojak malasio para vídeos cortos y podcasts de forma local, con control de ritmo y tono para ajustar la duración.
- Prototipado de interfaz de voz en navegador: al ser un único ONNX y funcionar con onnxruntime, se puede desplegar en un cliente web para pruebas de accesibilidad o de interfaz antes de pasar a una voz de mayor tamaño (el modelo de 9 MB).
- Aplicaciones de lectura en voz alta en dispositivos embebidos y de bajo consumo: el peso inferior a 1 MB y la inferencia en CPU permiten integrar la synthesis en dispositivos con memoria muy limitada, por ejemplo marcos digitales o terminales de información turística en Malasia.
- Generación de conjuntos de datos de audio sintético para pruebas de ASR o de diálogo multilingüe: la velocidad de 64 veces el tiempo real y la capacidad de mezclar idiomas permiten crear rápidamente clips de entrenamiento y validación con código conmutado.

## Benchmarks y rendimiento

Los resultados publicados en la model card, medidos sobre 90 líneas no utilizadas en el entrenamiento (20 de inglés local, 20 de malayo, 20 de mandarín, 15 de inglés + malayo y 15 de mandarín + inglés), comparan esta versión con otras de la misma serie:

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.3 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,48 | 1,48 | 1,51 | 1,37 |
| Error de caracteres ASR, media | 9,7 % | 9,0 % | 8,9 % | 12,6 % |
| Solo líneas de mandarín, error de caracteres | 18,6 % | 15,0 % | 12,4 % | 23,2 % |
| Solo líneas de inglés local, error de caracteres | 9,5 % | 9,2 % | 8,4 % | 11,5 % |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 64x tiempo real | 31x | 21x | no ejecutado |
| Tamaño de archivo | 992 KB | 985 KB | 9,3 MB | 986 KB |

UTMOS mide la calidad del sonido, no el acento ni los tonos. Las puntuaciones dependen de las líneas de prueba y solo deben compararse dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM para inferencia: no requiere GPU; el archivo ONNX de 992 KB se puede cargar en RAM y en caché de CPU.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU mediante onnxruntime.
- Cabe en cualquier GPU de consumo (RTX 4090, etc.) por su tamaño, pero su diseño está orientado a CPU y no se aportan datos de rendimiento en GPU.
- Opciones de despliegue: onnxruntime (con `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`) según las instrucciones de la model card; el repositorio de GitHub suarify/kuih-tts incluye el código de ejecución. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 64 veces el tiempo real en un solo hilo de CPU (Ryzen 7 7730U); la velocidad en navegador no se ha medido.

## Comparativa con modelos similares

Comparación con las otras versiones de la misma serie publicadas por el autor:

| Modelo | Parametros / tamaño | Idiomas | UTMOS22 | Error de caracteres medio | Velocidad (1 hilo CPU) | Licencia |
|---|---|---|---|---|---|---|
| 1 MB Fast 0.2 | ~1,09 M / 992 KB | en local, ms, zh | 1,48 | 9,7 % | 64x | Apache-2.0 |
| 1 MB v0.2 | ~1 M / 985 KB | en local, ms, zh | 1,48 | 9,0 % | 31x | Apache-2.0 |
| 9 MB v0.3 | No disponible / 9,3 MB | en local, ms, zh | 1,51 | 8,9 % | 21x | Apache-2.0 |
| 1 MB v0.1 | ~1 M / 986 KB | en local, ms, zh | 1,37 | 12,6 % | no ejecutado | Apache-2.0 |

No se dispone de comparación con modelos TTS de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Las líneas de mandarín y de inglés local son ligeramente menos claras que en el modelo de 9 MB (18,6 % frente a 12,4 % en mandarín; 9,5 % frente a 8,4 % en inglés local).
- La naturalidad medida por UTMOS22 es baja (1,48 sobre 5) también en la versión de 9 MB, por lo que la calidad del sonido es limitada.
- No admite tamil, lo que restringe su uso en un contexto malasio donde el tamil es una de las lenguas habituales.
- Ciertas expresiones coloquiales (slang) pueden pronunciarse incorrectamente.
- El modelo está entrenado con un conjunto muy pequeño de líneas (600 para adaptar la voz y 1.700 para la parte de texto), lo que limita su cobertura y capacidad de generalización.
- La licencia Apache-2.0 permite uso comercial y no comercial, pero el autor declara que el modelo y sus salidas se ofrecen «AS IS» sin garantía de ningún tipo y sin responsabilidad.
- Los datos de velocidad solo se han medido en un único entorno de CPU (Ryzen 7 7730U, un hilo); la velocidad en navegador no se ha medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.2
- Repositorio en GitHub: https://github.com/suarify/kuih-tts
- Versión 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.2
- Versión 9 MB v0.3: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-9mb-v0.3
- Modelo base de la parte de sonido: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.2
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.2/resolve/main/samples/01.wav (y restantes 02.wav a 10.wav en la misma ruta)

# Suarify/kuih-tts-yiklun-rojak-1mb-v0.2

## Resumen

Kuih TTS Yiklun 1 MB v0.2 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, distribuido como un único fichero ONNX de 985 KB que se ejecuta íntegramente en CPU. Genera voz masculina en audio mono a 24 kHz y está orientado al fenómeno lingüístico del "rojak" malasio: mezclas naturales de inglés local, malayo y mandarín dentro de una misma frase, tal como ocurre en la conversación cotidiana de Malasia. Es relevante ahora porque demuestra que se puede empaquetar un sistema TTS multilingüe con mezcla de idiomas en menos de un megabyte, sin GPU y con una dependencia mínima (ONNX Runtime), lo que abre la puerta a despliegues embebidos y en navegador.

Técnicamente es un modelo de dos partes: un componente acústico de 0,57 M de pesos y un componente de texto de 0,52 M de pesos, ambos destilados a partir de versiones mayores (9 MB) del mismo autor. Los pesos se empaquetan en 8 bits (parte acústica) y mayoritariamente en 4 bits (parte de texto), y se descomprimen una sola vez al cargar el fichero. La entrada es una secuencia de identificadores del vocabulario Kokoro v1.1 junto con tres parámetros escalares de control: velocidad, tono y rango de variación tonal.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS de dos partes: componente acústico (0,57 M de pesos) + componente de texto (0,52 M de pesos); vocabulario Kokoro v1.1 |
| Parámetros totales | Aproximadamente 1,09 M de pesos (0,57 M + 0,52 M) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos empaquetados a 8 bits (parte acústica) y mayoritariamente a 4 bits (parte de texto), con descompresión al cargar |
| Idiomas soportados | Inglés local malasio, malayo, mandarín y mezclas entre ellos (rojak) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fichero único de 985 KB) |
| Frecuencia de muestreo | 24 kHz mono |
| Entradas | `input_ids` (int64 [1,T]), `speed` (float32 [1]), `pitch` (float32 [1], semitonos), `range` (float32 [1]) |
| Librería | onnxruntime |
| Tamaño del repositorio | 0,0 GB (informado por Hugging Face) |

## Arquitectura y entrenamiento

El modelo se construye en dos etapas de destilación. La parte acústica, con 0,57 M de pesos, parte del modelo Yogesh 1 MB y se adapta a esta voz con aproximadamente 600 líneas leídas por la versión de 9 MB (`kuih-tts-yiklun-rojak-9mb-v0.1`). Después, la parte de texto, con 0,52 M de pesos, aprende de la versión de 9 MB el timing, el tono y las características acústicas a partir de 5.000 líneas de entrenamiento. El resultado es un modelo compacto que replica en gran medida el comportamiento de la variante de 9 MB con un fichero casi diez veces menor.

La inferencia trabaja sobre identificadores de vocabulario Kokoro v1.1 generados por el frontend incluido en el repositorio (`frontend/`), que depende de `misaki==0.9.4`, `jieba` y `pypinyin` para el preprocesado, en especial para la segmentación y fonetización del mandarín. Los parámetros `pitch` y `range` permiten ajustar el tono en semitonos y la amplitud del movimiento tonal (0,5 más plano, 1,5 más vivo), lo que da control expresivo sin reentrenar. No se documenta el uso de RLHF ni DPO, ni la composición detallada del conjunto de datos de entrenamiento.

## Capacidades

- Síntesis de voz masculina en audio mono a 24 kHz.
- Soporte de mezcla de idiomas "rojak": inglés local, malayo y mandarín combinados en una misma frase (por ejemplo, "Tolong check email dulu, I need the report by petang ni").
- Control de velocidad de habla mediante el parámetro `speed` (1 normal, mayor que 1 más rápido).
- Control de tono mediante el parámetro `pitch` (semitonos arriba o abajo, por defecto 0).
- Control de expresividad mediante el parámetro `range` (1 normal, 0,5 más plano, 1,5 más vivo).
- Ejecución en CPU sin GPU, dentro de un único fichero ONNX de 985 KB.
- Rendimiento de 27 veces tiempo real en un solo hilo de CPU (Ryzen 7 7730U).
- No incluye capacidad de clonación de voz, tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- **Atención al cliente automatizada en Malasia:** el modelo está diseñado para frases mixtas malayo-inglés-mandarín, precisamente el registro que usan los clientes locales. Puede generar respuestas de voz en un centro de llamadas o en un chatbot telefónico sin necesidad de GPU, con 27 veces tiempo real en un hilo de CPU.
- **Avisos y notificaciones en aplicaciones móviles:** al ocupar 985 KB y ejecutarse con ONNX Runtime, cabe en el paquete de una aplicación móvil o en un dispositivo IoT. Sirve para leer recordatorios, estados de pedidos o alertas de entrega en el idioma o mezcla que elija el usuario.
- **Locución de contenidos para comercio local:** comercios que atienden a público multilingüe pueden generar anuncios o mensajes de megafonía mezclando malayo, inglés y mandarín, como en los ejemplos del modelo ("这个周末我们一起去吃海南鸡饭吧").
- **Síntesis en el navegador:** al ser un fichero ONNX pequeño, se puede cargar en un entorno web mediante ONNX Runtime Web para leer en voz alta texto de una página o asistente web, sin enviar datos a un servidor. La velocidad en navegador no ha sido medida por el autor.
- **Prototipado de interfaces de voz para desarrolladores:** la instalación se reduce a `pip install onnxruntime soundfile numpy misaki==0.9.4 jieba pypinyin` y una llamada a `synth.py`; es adecuada para probar ideas de UX conversacional sin infraestructura de GPU.
- **Accesibilidad y lectura de texto en kioscos o terminales:** locales públicos con atención en malayo, inglés y mandarín pueden incorporar lectura de avisos o instrucciones en un dispositivo de bajo coste, ya que la inferencia es solo CPU y de 985 KB.
- **Generación de material de formación lingüística:** el control de velocidad y de rango tonal permite producir audios a distintas velocidades y con entonación más plana o más viva para ejercicios de comprensión o de pronunciación.

## Benchmarks y rendimiento

El autor publica resultados sobre 90 líneas no usadas en entrenamiento (20 de inglés local, 20 de malayo, 20 de mandarín, 15 de inglés + malayo y 15 de mandarín + inglés):

| Métrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 1,46 | 1,46 | 1,64 | 1,40 |
| Error de carácter por reconocimiento de voz, media | 7,9 % | 8,7 % | 6,5 % | 9,3 % |
| Solo líneas en mandarín, error de carácter | 16,3 % | 17,5 % | 12,2 % | 19,3 % |
| Solo líneas de inglés local, error de carácter | 6,2 % | 6,6 % | 5,4 % | 7,7 % |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 76x tiempo real | 27x | 20x | no ejecutado |
| Tamaño de fichero | 992 KB | 985 KB | 9,3 MB | 986 KB |

El propio autor advierte que UTMOS mide calidad de sonido, no acento ni tonos, y que las puntuaciones dependen de las líneas de prueba, por lo que solo deben compararse dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- **VRAM:** no requiere GPU; la inferencia se ejecuta en CPU con ONNX Runtime.
- **CPU:** cualquier CPU moderna es suficiente; el autor reporta 27 veces tiempo real en un solo hilo de un Ryzen 7 7730U.
- **GPU recomendadas:** no aplica; el modelo está pensado para CPU. No se documenta despliegue en GPU.
- **Cabe en GPU de consumo:** no es relevante, ya que no necesita GPU; el modelo completo ocupa 985 KB en disco.
- **Opciones de despliegue:** ONNX Runtime (Python, y potencialmente ONNX Runtime Web para navegador, aunque la velocidad en navegador no está medida). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS ONNX de este tipo.
- **Latencia y throughput:** 27x tiempo real en un hilo de CPU; la variante "1 MB Fast 0.2" del mismo autor alcanza 76x tiempo real en el mismo entorno.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Idiomas | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| Kuih TTS Yiklun 1 MB v0.2 (este) | ~1,09 M | 985 KB | Inglés local, malayo, mandarín y mezclas | Apache-2.0 | UTMOS 1,46; error de carácter medio 8,7 %; 27x tiempo real en 1 hilo CPU |
| Kuih TTS Yiklun 1 MB Fast 0.2 | ~1,09 M (misma familia) | 992 KB | Inglés local, malayo, mandarín y mezclas | Apache-2.0 | UTMOS 1,46; error de carácter medio 7,9 %; 76x tiempo real en 1 hilo CPU |
| Kuih TTS Yiklun 9 MB v0.1 | No disponible (aproximadamente 9x el tamaño de la variante de 1 MB) | 9,3 MB | Inglés local, malayo, mandarín y mezclas | Apache-2.0 | UTMOS 1,64; error de carácter medio 6,5 %; 20x tiempo real en 1 hilo CPU |
| Kuih TTS Yiklun 1 MB v0.1 | ~1,09 M (misma familia) | 986 KB | Inglés local, malayo, mandarín y mezclas | Apache-2.0 | UTMOS 1,40; error de carácter medio 9,3 %; velocidad no ejecutada |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Las líneas en mandarín son menos claras que en la versión de 9 MB: 17,5 % de error de carácter frente a 12,2 %.
- La naturalidad medida por UTMOS es baja (1,46 sobre 5), incluso en la versión de 9 MB (1,64); el modelo prioriza tamaño y velocidad sobre calidad de sonido.
- No soporta tamil, pese a ser una lengua relevante en el contexto malasio.
- Algunas expresiones de jerga pueden pronunciarse de forma incorrecta.
- UTMOS no evalúa acento ni tonos, por lo que la naturalidad percibida en mandarín puede ser peor de lo que sugiere la métrica.
- La velocidad en navegador no ha sido medida; no hay garantía de rendimiento en ese entorno.
- Licencia Apache-2.0: uso comercial y no comercial permitido, salvo donde se declare una licencia upstream en el frontmatter de la model card; los términos completos y créditos están en el repositorio de GitHub (`LICENSE` y `NOTICE`).
- El modelo tiene 0 descargas y 0 "likes" en el momento de la consulta, y el repositorio se creó y actualizó el 2026-12-30; no hay evidencia de uso en producción ni validación independiente.
- Depende de versiones concretas de librerías de preprocesado (`misaki==0.9.4`, `jieba`, `pypinyin`); cambios de versión pueden afectar a la tokenización del mandarín.
- Es un modelo exclusivamente TTS: no realiza comprensión de texto, razonamiento ni generación de código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.2
- Variante Fast 0.2: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-fast-0.2
- Variante de 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-9mb-v0.1
- Modelo base Yogesh 1 MB: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.2/resolve/main/samples/01.wav (y del 02.wav al 10.wav en la misma ruta)

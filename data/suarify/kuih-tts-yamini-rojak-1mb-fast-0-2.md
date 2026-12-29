# Suarify/kuih-tts-yamini-rojak-1mb-fast-0.2

## Resumen

kuih-tts-yamini-rojak-1mb-fast-0.2 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, diseñado para generar voz femenina en un registro de "rojak" malasio, es decir, mezclando inglés local, malayo y mandarín dentro de una misma frase. El modelo ocupa un único archivo ONNX de 992 KB y produce audio mono a 24 kHz, lo que lo sitúa en la categoría de TTS ultraligero orientado a ejecución en CPU.

La versión "Fast 0.2" reutiliza exactamente los mismos pesos que kuih-tts-yamini-rojak-1mb-v0.2, pero sustituye parte del cálculo de sonido por una fórmula cerrada y una transformada de Fourier de dos pasos, sin reentrenamiento. Según el autor, esto duplica la velocidad en un solo hilo de CPU (72x tiempo real frente a 34x en un Ryzen 7 7730U) manteniendo la calidad medida casi idéntica.

Su relevancia radica en la combinación de tamaño mínimo, licencia Apache-2.0 y soporte de code-switching entre tres idiomas, lo que permite desplegar TTS multilingüe en entornos con recursos muy limitados o sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz en dos partes (componente de sonido de 0,57 M de pesos y componente de texto de 0,52 M de pesos), exportada a ONNX; vocabulario Kokoro v1.1 |
| Parametros totales | Aproximadamente 1,09 M de pesos (0,57 M de sonido + 0,52 M de texto) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo TTS; no se especifica longitud máxima de texto de entrada) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (componente de sonido) y mayoritariamente a 4 bits (componente de texto), desempaquetados al cargar el archivo |
| Idiomas soportados | Inglés (local malasio), malayo y mandarín, incluyendo mezclas entre ellos |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo único de 992 KB) |

## Arquitectura y entrenamiento

El modelo se compone de dos subredes pequeñas: una parte de sonido de 0,57 M de pesos y una parte de texto de 0,52 M de pesos. La parte de sonido se entrenó primero con pérdidas espectrales y después con una etapa adversarial, a partir de audio generado por el modelo Yamini de 9 MB, que leyó unas 12.400 líneas con velocidad y tono variados para proporcionar tiempos y alturas de tono conocidos con exactitud. La parte de texto se entrenó posteriormente para reproducir los mismos tiempos, tono y características que el modelo de 9 MB.

Los pesos se empaquetan a 8 bits en el componente de sonido y mayoritariamente a 4 bits en el de texto, y se desempaquetan una sola vez al cargar el archivo. La variante "Fast" no implica reentrenamiento: realiza las mismas operaciones de sonido con menos aritmética, sustituyendo 64 ondas senoidales por una fórmula cerrada y empleando una transformada de Fourier de dos pasos.

La entrada del modelo ONNX incluye `input_ids` (int64, forma [1,T], identificadores del vocabulario Kokoro v1.1 generados por el frontend), `speed` (float32, 1 = normal, >1 más rápido), `pitch` (float32, semitonos arriba o abajo, por defecto 0) y `range` (float32, movimiento de tono: 1 normal, 0,5 más plano, 1,5 más vivo).

## Capacidades

- Síntesis de voz femenina en inglés local malasio, malayo y mandarín, con soporte de mezcla de idiomas dentro de una misma frase (code-switching).
- Control de velocidad mediante el parámetro `speed`.
- Control de tono mediante los parámetros `pitch` (en semitonos) y `range` (amplitud del movimiento de tono).
- Salida de audio mono a 24 kHz.
- Ejecución en CPU con ONNX Runtime, sin necesidad de GPU.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente; es un modelo exclusivamente de texto a voz.
- No incluye modo de pensamiento ni capacidades de visión o audio de entrada.

## Casos de uso

- Atención al cliente automatizada en Malasia y Singapur: el modelo puede leer respuestas generadas por un LLM en malayo, inglés o mandarín, incluyendo frases mixtas habituales en la conversación real ("Tolong check email dulu, I need the report by petang ni"), con una huella de memoria inferior a 1 MB.
- Sistemas de megafonía y avisos en comercios: anuncios en los tres idiomas con control de velocidad para adaptar la locución a mensajes cortos o largos, ejecutándose en hardware embebido sin GPU.
- Integración en asistentes de voz para aplicaciones móviles o web: al ser un archivo ONNX de 992 KB y Apache-2.0, puede empaquetarse dentro de la aplicación y sintetizar en el dispositivo sin depender de servicios en la nube.
- Generación de audio para contenidos educativos multilingües: locución de materiales en malayo, inglés y mandarín con un mismo timbre de voz, útil para cursos de idiomas o formación corporativa en la región.
- Prototipado rápido de interfaces conversacionales: con 72x tiempo real en un solo hilo de CPU, permite iterar sobre guiones y voces en desarrollo sin infraestructura dedicada.
- Accesibilidad y lectura de texto en pantalla: lectura en voz alta de notificaciones, correos o mensajes en los tres idiomas soportados en dispositivos de bajos recursos.
- Doblaje de demostraciones y vídeos internos: generación de pistas de voz para vídeos corporativos con mezcla de inglés y malayo, ajustando el tono con `pitch` y `range` para adaptar la expresividad.

## Benchmarks y rendimiento

Evaluación sobre 90 líneas no vistas en entrenamiento (20 inglés local, 20 malayo, 20 mandarín, 15 inglés + malayo, 15 mandarín + inglés):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,20 | 3,19 | 3,14 | 2,25 |
| Error de caracteres en reconocimiento de voz, media | 7,7% | 7,7% | 7,5% | 13,3% |
| Error de caracteres solo en líneas mandarín + inglés | 12,9% | 13,3% | 10,3% | 28,1% |
| Tamaño de archivo | 992 KB | 985 KB | 9,3 MB | 986 KB |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 72x tiempo real | 34x | 23x | 32x |
| Velocidad, 4 hilos de CPU | 79x tiempo real | 51x | 37x | 47x |

Comprobación adicional sobre 28 líneas no vistas más, con error de caracteres medio: mandarín + malayo (14 líneas) 10,2% para Fast 0.2 frente a 12,9% para el modelo de 9 MB; tres idiomas en una misma línea (14 líneas) 16,1% frente a 17,0%.

El autor advierte que UTMOS mide calidad de sonido, no acento, que la ligera mejora sobre el modelo de 9 MB no implica que suene mejor, que el modelo de 9 MB se midió sin su filtro de tono opcional y que las puntuaciones dependen de las líneas de prueba, por lo que solo deben compararse dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo ONNX ocupa 992 KB y los pesos se desempaquetan en memoria RAM al cargar.
- GPU recomendadas: no aplica; el modelo está orientado a CPU con ONNX Runtime.
- Cabe en cualquier CPU moderna, incluidos procesadores de bajo consumo y dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime en Python (`pip install onnxruntime soundfile numpy misaki==0.9.4 jieba pypinyin`), con el script `synth.py` incluido en el repositorio; también puede integrarse en aplicaciones mediante el runtime ONNX de otros lenguajes.
- Latencia y throughput: 72x tiempo real en un hilo de CPU y 79x en cuatro hilos sobre un Ryzen 7 7730U; la velocidad en navegador no está medida.

## Comparativa con modelos similares

| Modelo | Parametros | Tamaño | Idiomas | Licencia | Rendimiento destacado |
|---|---|---|---|---|---|
| kuih-tts-yamini-rojak-1mb-fast-0.2 | ~1,09 M | 992 KB | en, ms, zh (con mezclas) | Apache-2.0 | 72x tiempo real en 1 hilo de CPU; UTMOS22 3,20 |
| kuih-tts-yamini-rojak-1mb-v0.2 | ~1,09 M | 985 KB | en, ms, zh | Apache-2.0 | 34x tiempo real en 1 hilo; UTMOS22 3,19 |
| kuih-tts-yamini-rojak-9mb-v0.1 | No disponible | 9,3 MB | en, ms, zh | Apache-2.0 | 23x tiempo real en 1 hilo; UTMOS22 3,14; mejor error en mandarín + inglés (10,3%) |
| kuih-tts-yamini-rojak-1mb-v0.1 | ~1,09 M | 986 KB | en, ms, zh | Apache-2.0 | 32x tiempo real en 1 hilo; UTMOS22 2,25; error de caracteres 13,3% |

No se dispone de comparación con modelos TTS de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Las líneas que mezclan mandarín e inglés presentan más errores de reconocimiento que el modelo de 9 MB (12,9% frente a 10,3%).
- Una palabra suelta en malayo dentro de una frase en mandarín puede resultar poco clara.
- No soporta tamil.
- Algunas expresiones de jerga pueden pronunciarse de forma incorrecta.
- UTMOS mide calidad de sonido y no acento; las puntuaciones dependen de las líneas de prueba y solo son comparables dentro de la tabla publicada.
- La velocidad en navegador no se ha medido, por lo que no hay datos de rendimiento en ese entorno.
- El modelo es de un único timbre (voz femenina malasia); no ofrece selección de voces.
- La licencia Apache-2.0 permite uso comercial y no comercial, salvo donde se declare una licencia upstream en el frontmatter de la model card; los términos completos y créditos están en el repositorio de GitHub del proyecto (`LICENSE` y `NOTICE`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-fast-0.2
- Modelo base con los mismos pesos: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.2
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-fast-0.2/resolve/main/samples/01.wav (y sucesivas hasta 10.wav)

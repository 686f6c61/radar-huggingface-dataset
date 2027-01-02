# Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.2

## Resumen

kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.2 es un modelo de síntesis de voz (text-to-speech) de Suarify, publicado en formato ONNX con un único fichero de pesos de 992 KB y salida de audio mono a 24 kHz. Está diseñado para el habla "rojak" de Malasia: inglés local, malayo, mandarín y mezclas entre ellos (code-switching), con tamil en estado experimental.

Deriva del modelo Yogesh 1 MB: conserva su parte acústica (0,57 M de pesos) y reentrena la parte de texto (0,52 M de pesos) para replicar el timing, el tono y las características del modelo de 9 MB a partir de 1.700 líneas de entrenamiento. La variante "Fast" aplica la misma matemática acústica con menos operaciones: una fórmula cerrada en lugar de 96 ondas sinusoidales y una transformada de Fourier de dos pasos.

Su relevancia práctica es la eficiencia: cabe en un solo hilo de CPU a unas 59 veces el tiempo real (Ryzen 7 7730U) con menos de 1 MB en disco, lo que lo hace viable para entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (descodificador neuronal de audio en ONNX; no se especifica si es transformer, convolucional u otra) |
| Parametros totales | 1,09 M (0,57 M en la parte acústica + 0,52 M en la parte de texto) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrada por `input_ids` int64 [1,T], sin longitud máxima declarada) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (parte acústica) y mayoritariamente 4 bits (parte de texto), desempaquetados al cargar el fichero |
| Idiomas soportados | Inglés, malayo, mandarín y tamil (experimental) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un único fichero de 992 KB) |

## Arquitectura y entrenamiento

El modelo se compone de dos bloques: una parte de texto de 0,52 M de pesos y una parte de audio de 0,57 M de pesos. La parte de audio proviene sin cambios del modelo Yogesh 1 MB; la parte de texto se entrenó para imitar timing, tono y características del modelo de 9 MB usando 1.700 líneas. Los pesos se almacenan cuantizados (8 bits en audio, mayoritariamente 4 bits en texto) y se desempaquetan una sola vez al cargar el fichero.

La entrada es un tensor `input_ids` (int64, forma [1, T]) con identificadores del vocabulario Kokoro v1.1 generados por el frontend incluido en el repo, más tres controles escalares: `speed` (1 = normal, mayor = más rápido), `pitch` (semitonos, 0 por defecto) y `range` (movimiento de tono: 1 normal, 0,5 más plano, 1,5 más vivo). La optimización "Fast" sustituye el cálculo de 96 ondas sinusoidales por una fórmula cerrada y emplea una transformada de Fourier de dos pasos.

## Capacidades

- Generación de voz a partir de texto en inglés local de Malasia, malayo, mandarín y tamil (este último experimental).
- Soporte de code-switching "rojak": mezclas de inglés, malayo y mandarín dentro de una misma frase.
- Control de velocidad de habla mediante el parámetro `speed`.
- Control de tono en semitonos (`pitch`) y de rango de entonación (`range`).
- Salida de audio mono a 24 kHz.
- Inferencia por línea de comandos y mediante la API ONNX (`onnxruntime`).
- No es un modelo generativo de texto: no escribe texto, no conversa y no tiene modo razonamiento.

## Casos de uso

- Atención al cliente en Malasia: síntesis de respuestas con mezcla de inglés, malayo y mandarín, el registro real que usan los usuarios en chats y llamadas, con control de velocidad para adaptar el ritmo.
- Comunicaciones automáticas de e-commerce y logística: mensajes del tipo "el paquete ya llegó", datos de entrega y confirmaciones, aprovechando el tamaño sub-megabyte para desplegar en servidores o dispositivos sin GPU.
- Anuncios y avisos por megafonía en tiendas y transporte: generación en tiempo real con un hilo de CPU y latencia baja, sin infraestructura de IA dedicada.
- Accesibilidad y lectores de pantalla: lectura de contenido en inglés local, malayo y mandarín con ajuste de tono y velocidad por usuario, empotrable en aplicaciones de escritorio o móvil por su tamaño.
- Integración en pipelines de voz para agentes conversacionales: el modelo actúa como capa TTS de un asistente que ya genera texto, con soporte de mezcla de idiomas en la respuesta.
- Prototipado de personajes y demos de audio: generación de voces masculinas con parámetros de entonación para pruebas rápidas de interfaz o doblaje de contenido corto.
- Evaluación de calidad de voz en entornos sin GPU: distribución y experimentación con un solo fichero ONNX, sin requisitos de acceso privado ni login.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 83 líneas no usadas en entrenamiento (60 con tamil, 23 sin tamil):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,28 | 3,29 | 3,26 | 2,39 |
| Error de caracteres ASR sin tamil (media) | 6,1 % | 5,6 % | 5,8 % | 8,3 % |
| Error de caracteres ASR con tamil (media) | 35,2 % | 34,1 % | 35,9 % | 39,9 % |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 59x tiempo real | 27x | 20x | no medido |
| Tamano de fichero | 992 KB | 985 KB | 9,3 MB | 986 KB |

El propio autor advierte de que el reconocedor de voz no es fiable para tamil, por lo que esa fila es solo orientativa; UTMOS mide calidad del sonido, no acento ni tonos; las puntuaciones dependen de las líneas de prueba y solo son comparables dentro de esta tabla; la velocidad en navegador no se ha medido.

## Requisitos de hardware

- Inferencia en CPU: un solo hilo sobre Ryzen 7 7730U alcanza 59x tiempo real; el modelo está pensado para ejecutarse sin GPU.
- Memoria: el fichero de pesos ocupa 992 KB en disco; el consumo en memoria es muy bajo (no se publica cifra exacta).
- GPU: no se especifican GPU recomendadas; el modelo no necesita ninguna.
- Cabe en cualquier GPU de consumo y en dispositivos sin GPU (CPU, navegador vía ONNX, aunque la velocidad en navegador no se ha medido).
- Opciones de despliegue: ONNX Runtime (`onnxruntime`), con el script `synth.py` incluido; dependencias: `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`.
- Latencia y throughput: 59x tiempo real en 1 hilo de CPU (citado por el autor); no se publican datos de latencia ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Speed 1 hilo CPU | UTMOS22 | Licencia | Idiomas |
|---|---|---|---|---|---|---|
| kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.2 | 1,09 M | 992 KB | 59x | 3,28 | Apache-2.0 | en, ms, zh, ta (experimental) |
| kuih-tts-yogeshan-rojak-tamil-1mb-v0.2 | No disponible | 985 KB | 27x | 3,29 | Apache-2.0 (según repo Suarify) | en, ms, zh, ta |
| kuih-tts-yogeshan-rojak-tamil-9mb-v0.1 | No disponible | 9,3 MB | 20x | 3,26 | Apache-2.0 (según repo Suarify) | en, ms, zh, ta |
| kuih-tts-yogesh-rojak-1mb-v0.2 | No disponible | No disponible | No disponible | No disponible | Apache-2.0 (según repo Suarify) | No disponible |

No hay datos de benchmarks frente a modelos TTS de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Tamil es experimental: el autor recomienda que un hablante nativo revise las líneas o usar la variante de 9 MB.
- La parte acústica es compartida con la voz Yogesh, por lo que ambas voces pueden sonar parecidas.
- Algunos términos de jerga pueden pronunciarse de forma incorrecta.
- El reconocedor de voz usado para medir el error no es fiable para tamil; esa métrica es solo orientativa.
- UTMOS mide calidad del sonido, no acento ni tonos.
- Las puntuaciones dependen de las líneas de prueba y solo son comparables dentro de la tabla del autor.
- La velocidad en navegador no se ha medido.
- Licencia Apache-2.0: uso comercial y no comercial permitido, con la salvedad de que puedan existir licencias upstream declaradas en el frontmatter de la model card; los términos y créditos completos están en `LICENSE` y `NOTICE` del repositorio GitHub.
- Sin garantía: el modelo y sus salidas se ofrecen "AS IS", sin garantía de ningún tipo ni responsabilidad por parte de Suarify.
- Repositorio sin descargas registradas y con tamaño de repo declarado de 0,0 GB, por lo que puede haber ficheros no reflejados en el contador; conviene verificar el contenido antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.2
- Variante 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-v0.2
- Variante 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-9mb-v0.1
- Modelo base de voz Yogesh 1 MB: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2
- Repositorio GitHub (código y licencias): https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.2/tree/main/samples

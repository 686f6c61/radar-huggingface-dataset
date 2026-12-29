# Suarify/kuih-tts-yamini-rojak-1mb-v0.2

## Resumen

Kuih TTS Yamini Rojak 1 MB v0.2 es un modelo de sintesis de voz (text-to-speech) en un unico fichero ONNX de 985 KB, desarrollado por Suarify. Genera voz femenina en lo que el autor denomina "malaysian rojak": ingles local, malayo, mandarin y mezclas de los tres idiomas dentro de una misma frase, el patron habitual de habla en Malasia. El modelo es una destilacion del Yamini de 9 MB, con el que iguala en calidad objetiva (UTMOS22 de 3,19 frente a 3,14) usando aproximadamente una decima parte del tamano.

La relevancia practica esta en su huella: 985 KB de pesos, inferencia a 24 kHz mono en CPU (34x tiempo real en un hilo de Ryzen 7 7730U y 51x en cuatro hilos) y licencia Apache-2.0 sin restricciones de acceso. Esto lo hace viable en dispositivos embebidos, navegador o entornos sin GPU, y para aplicaciones de voz multilingue en el sudeste asiatico donde la mayoria de TTS comerciales no cubren el code-switching malayo-ingles-mandarin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; red neuronal de sintesis de voz con un modulo de sonido (0,57 M pesos) y un modulo de texto (0,52 M pesos), entrenados por separado y empaquetados en un unico ONNX |
| Parametros totales | Aproximadamente 1,09 M pesos (0,57 M + 0,52 M), empaquetados a 8 bits (sonido) y mayoritariamente 4 bits (texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el modelo recibe secuencias de tokens de texto (`input_ids`) de longitud variable, sin ventana de contexto declarada |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (modulo de sonido) y mayoritariamente 4 bits (modulo de texto), desempaquetados al cargar el fichero; no se documentan otras variantes de cuantizacion |
| Idiomas soportados | Ingles (ingles local malasio), malayo (ms) y mandarin (zh), incluyendo mezclas dentro de una misma frase |
| Licencia | Apache-2.0 (uso comercial y no comercial), salvo licencias upstream declaradas en el frontmatter |
| Formato de pesos | ONNX (un unico fichero de 985 KB); vocabulario Kokoro v1.1 para los `input_ids` |

## Arquitectura y entrenamiento

El modelo se compone de dos modulos entrenados en secuencia. Primero, el Yamini de 9 MB genero aproximadamente 12.400 lineas de audio con velocidad y tono variados y con marcas de tiempo y pitch exactas. Sobre ese audio se entreno el modulo de sonido (0,57 M pesos), inicialmente con perdidas espectrales y despues con una etapa adversaria. A continuacion se entreno el modulo de texto (0,52 M pesos) para reproducir la misma temporizacion, tono y caracteristicas que el modelo de 9 MB. Los pesos se empaquetan a 8 bits en el modulo de sonido y mayoritariamente a 4 bits en el de texto, y se desempaquetan una sola vez al cargar el fichero.

La entrada del modelo son `input_ids` (int64, forma [1,T]) generados por el frontend incluido en el repositorio con el vocabulario de Kokoro v1.1, mas tres controles escalares: `speed` (1 normal, mayor que 1 mas rapido), `pitch` (semitones arriba o abajo, por defecto 0) y `range` (movimiento tonal: 1 normal, 0,5 mas plano, 1,5 mas vivo). El autor indica que esta version es un modelo nuevo, no un repaqueteado del v0.1. No se documentan detalles de arquitectura interna (tipo de red, atencion, etc.) ni datos de RLHF o DPO.

## Capacidades

- Sintesis de voz femenina a 24 kHz mono en un unico fichero ONNX de 985 KB.
- Ejecucion en CPU sin GPU, con inferencia a 34x tiempo real en un hilo y 51x en cuatro hilos (Ryzen 7 7730U).
- Soporte de code-switching: frases que mezclan ingles local, malayo y mandarin, incluidos los ejemplos del autor como "Tolong check email dulu, I need the report by petang ni".
- Control de velocidad (`speed`), tono (`pitch` en semitonos) y rango tonal (`range`) por inferencia.
- Frontend de texto incluido en el repositorio (`frontend/`) que produce los `input_ids` con el vocabulario Kokoro v1.1; depende de `misaki==0.9.4`, `jieba` y `pypinyin` para el procesamiento del mandarin.
- No es un modelo de lenguaje: no tiene tool calling, ni razonamiento multi-paso, ni capacidades de vision o audio de entrada. Su unica funcion es texto a voz.

## Casos de uso

- Atencion al cliente en Malasia y Singapur: el modelo puede leer respuestas de un chatbot o IVR en malayo, ingles local o mandarin, y cambiar de idioma dentro de la misma frase, que es el registro real de los clientes. Su tamano permite desplegarlo en el propio servidor de telefonia sin GPU.
- Anuncios y avisos de voz en comercios y transporte: generar avisos pregrabados en los tres idiomas con un unico modelo de menos de 1 MB, con control de velocidad para adaptar la locucion al tiempo disponible.
- Aplicaciones moviles y de escritorio con sintesis offline: al caber en menos de 1 MB y ejecutarse en CPU, puede integrarse en apps Android, iOS o de escritorio sin depender de servicios en la nube ni de conectividad.
- Sistemas embebidos y dispositivos IoT: altavoces, paneles o terminales con recursos muy limitados pueden generar voz a 24 kHz en tiempo real en un solo hilo de CPU.
- Accesibilidad y lectura de pantalla: leer notificaciones, mensajes o documentos que mezclan ingles, malayo y mandarin, un caso frecuente en entornos laborales malasios.
- Prototipado rapido de asistentes de voz: el modelo permite iterar sobre guiones y voces en local con `pip install onnxruntime soundfile numpy misaki==0.9.4 jieba pypinyin` y un script (`synth.py`), sin infraestructura de GPU.
- Generacion de voces para contenido educativo y e-learning: locucion de material trilingue con control de tono y velocidad para adaptar el ritmo al publico.

## Benchmarks y rendimiento

Datos publicados por el autor sobre 90 lineas no usadas en entrenamiento (20 ingles local, 20 malayo, 20 mandarin, 15 ingles + malayo, 15 mandarin + ingles):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,20 | 3,19 | 3,14 | 2,25 |
| Error de caracteres ASR, media | 7,7 % | 7,7 % | 7,5 % | 13,3 % |
| Error de caracteres, solo lineas mandarin + ingles | 12,9 % | 13,3 % | 10,3 % | 28,1 % |
| Tamano de fichero | 992 KB | 985 KB | 9,3 MB | 986 KB |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 72x tiempo real | 34x | 23x | 32x |
| Velocidad, 4 hilos de CPU | 79x tiempo real | 51x | 37x | 47x |

Comprobacion adicional sobre 28 lineas no vistas: error de caracteres medio de 10,2 % para 1 MB Fast 0.2 y 12,9 % para el 9 MB en 14 lineas mandarin + malayo; 16,1 % y 17,0 % respectivamente en 14 lineas con los tres idiomas en una misma frase.

El autor advierte que UTMOS mide calidad de sonido, no acento, y que la ligera mejora sobre el 9 MB no implica que suene mejor. El 9 MB se midio sin su filtro tonal opcional. Las puntuaciones dependen de las lineas de prueba, por lo que solo son comparables dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM: no requiere GPU; el fichero ONNX ocupa 985 KB y la inferencia es en CPU.
- GPU recomendadas: no aplica; el autor no documenta ejecucion en GPU. Cualquier CPU moderna es suficiente.
- Cabe en cualquier dispositivo consumer, incluidos moviles y embebidos, por el tamano inferior a 1 MB.
- Despliegue: `onnxruntime` con el frontend del repositorio (`pip install onnxruntime soundfile numpy misaki==0.9.4 jieba pypinyin`); el script `synth.py` del repositorio genera un WAV a partir de texto. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo TTS.
- Latencia y throughput: 34x tiempo real en un hilo de CPU (Ryzen 7 7730U) y 51x en cuatro hilos para la version 1 MB v0.2; la variante 1 MB Fast 0.2 alcanza 72x y 79x respectivamente. La velocidad en navegador no esta medida.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Kuih TTS Yamini Rojak 1 MB v0.2 (este) | ~1,09 M pesos, 985 KB ONNX | en (local), ms, zh con mezclas | Apache-2.0 | 34x tiempo real en 1 hilo de CPU; UTMOS22 3,19 |
| Kuih TTS Yamini Rojak 9 MB v0.1 | 9,3 MB ONNX | en, ms, zh con mezclas | Apache-2.0 (segun el autor) | 23x tiempo real en 1 hilo; UTMOS22 3,14; mejor error en mandarin + ingles (10,3 %) |
| Kuih TTS Yamini Rojak 1 MB Fast 0.2 | 992 KB ONNX | en, ms, zh con mezclas | Apache-2.0 (segun el autor) | 72x tiempo real en 1 hilo; UTMOS22 3,20; misma calidad que v0.2 |
| Kuih TTS Yamini Rojak 1 MB v0.1 | 986 KB ONNX | en, ms, zh con mezclas | Apache-2.0 (segun el autor) | Version anterior; UTMOS22 2,25 y error de caracteres 13,3 %, claramente inferior |

No se dispone de datos de benchmarks frente a otros sistemas TTS (por ejemplo, modelos comerciales o de codigo abierto de mayor tamano) en la informacion proporcionada; las unicas comparaciones publicadas son internas a la familia Kuih TTS.

## Limitaciones y advertencias

- Las lineas que mezclan mandarin e ingles tienen mas errores de reconocimiento que el modelo de 9 MB (13,3 % frente a 10,3 % en el conjunto de prueba del autor).
- Una palabra suelta en malayo dentro de una frase en mandarin puede resultar poco clara.
- No soporta tamil.
- Algunas expresiones de jerga pueden pronunciarse de forma incorrecta.
- UTMOS mide calidad de sonido, no acento; la ligera mejora sobre el 9 MB no es una afirmacion de que suene mejor.
- Las puntuaciones dependen de las lineas de prueba y solo son comparables dentro de la tabla del autor.
- La velocidad en navegador no se ha medido.
- El modelo solo genera voz femenina; no se documentan otras voces.
- Licencia Apache-2.0 para pesos y codigo, salvo licencias upstream declaradas en el frontmatter de la model card; conviene revisar `LICENSE` y `NOTICE` del repositorio de GitHub antes de un uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.2
- Modelo base de 9 MB: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-9mb-v0.1
- Variante rapida 1 MB Fast 0.2: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-fast-0.2
- Repositorio GitHub (codigo, `LICENSE` y `NOTICE`): https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.2/resolve/main/samples/01.wav (y `02.wav` a `10.wav` en la misma ruta)

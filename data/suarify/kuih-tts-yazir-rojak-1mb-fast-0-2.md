# Suarify/kuih-tts-yazir-rojak-1mb-fast-0.2

## Resumen

kuih-tts-yazir-rojak-1mb-fast-0.2 es un modelo de sintesis de voz (text-to-speech) desarrollado por Suarify, publicado en Hugging Face en diciembre de 2026, que empaqueta una voz masculina hiperligera en un unico archivo ONNX de 992 KB a 24 kHz en mono. Forma parte de la familia Kuih TTS, orientada a "rojak", es decir, el hablar mezclado de Malasia que combina ingles local, malayo y mandarin, incluyendo frases que alternan idiomas dentro de la misma oracion.

El modelo es una version acelerada del 1 MB v0.2: usa los mismos pesos y la misma voz, pero ejecuta aproximadamente el doble de rapido en un solo hilo de CPU (68x tiempo real frente a 27x en un Ryzen 7 7730U), gracias a sustituir 96 senoides por una formula cerrada y aplicar una transformada de Fourier en dos pasos en la parte de audio.

Su relevancia radica en el despliegue en entornos muy restringidos: 992 KB permiten incrustar sintesis de voz multilingue en moviles, navegadores, dispositivos embebidos o aplicaciones de escritorio sin GPU, con licencia Apache-2.0 que permite uso comercial. La contrapartida es una calidad acustica moderada (UTMOS22 de 2,52 sobre 5), inferior a la variante de 9 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline neuronal de dos partes: modulo de texto (0,52 M parametros) y modulo de sonido/vocoder (0,57 M parametros); no disponible la arquitectura exacta de cada componente |
| Parametros totales | 1,09 M (0,52 M texto + 0,57 M sonido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS; procesa la secuencia de fonemas de una frase) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits en el modulo de sonido y mayoritariamente a 4 bits en el modulo de texto, desempaquetados al cargar; no se ofrecen variantes GGUF/INT8/FP16 alternativas |
| Idiomas soportados | Ingles (ingles local de Malasia), malayo (ms) y mandarin (zh), incluyendo mezclas tipo rojak entre ellos |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo unico de 992 KB) |
| Frecuencia de muestreo | 24 kHz, mono |
| Vocabulario de entrada | IDs del vocabulario Kokoro v1.1, generados por el frontend incluido (`frontend/`) |
| Entradas de inferencia | `input_ids` (int64 [1,T]), `speed` (float32 [1]), `pitch` (float32 [1], semitonos, por defecto 0), `range` (float32 [1], movimiento de tono, 1 por defecto) |
| Dependencias | onnxruntime, soundfile, numpy, misaki==0.9.4, jieba, pypinyin |
| Tamano del repositorio | 0,0 GB (inferior a 0,05 GB) |

## Arquitectura y entrenamiento

El modelo separa la sintesis en dos modulos pequenos: un modulo de texto de 0,52 M de parametros que convierte los IDs de entrada en caracteristicas linguisticas, y un modulo de sonido de 0,57 M de parametros que genera la onda de audio a 24 kHz. No se especifica si el backbone es un transformer, una red convolucional o un modelo hibrido; la informacion disponible solo indica el reparto de parametros y que el frontend sigue el esquema de vocabulario de Kokoro v1.1, con `misaki`, `jieba` y `pypinyin` como tokenizadores para ingles, malayo y mandarin respectivamente.

El entrenamiento es una adaptacion en cadena sobre modelos previos. El modulo de sonido parte de Yogesh 1 MB (Suarify/kuih-tts-yogesh-rojak-1mb-v0.2) y se adapta a esta voz con unas 600 lineas leidas por el modelo de 9 MB (kuih-tts-yazir-rojak-9mb-v0.1), seguido de una etapa adversarial corta para afinar el resultado. Despues, el modulo de texto aprende la temporizacion, el tono y las caracteristicas del modelo de 9 MB usando 5.000 lineas. La innovacion principal es la eficiencia: el modulo de sonido sustituye 96 senoides por una formula cerrada (una oscilacion cosenoidal cerrada) y usa una transformada de Fourier en dos pasos, lo que reduce las operaciones aritmeticas sin cambiar los pesos. Ademas, los pesos se empaquetan a 8/4 bits y se desempaquetan una sola vez en la carga, manteniendo el archivo por debajo de 1 MB.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles local de Malasia, malayo y mandarin.
- Generacion de voz rojak: frases que mezclan ingles, malayo y mandarin dentro de la misma locucion, como se ve en los ejemplos del repositorio ("Tolong check email dulu, I need the report by petang ni").
- Control de velocidad mediante la entrada `speed` (1 = normal, mayor que 1 = mas rapido).
- Control de tono mediante `pitch` en semitonos (por defecto 0) y de variacion tonal mediante `range` (1 normal, 0,5 mas plano, 1,5 mas vivo).
- Una unica voz masculina (Yazir); no hay selector de hablante.
- Inferencia puramente CPU con ONNX Runtime; no requiere GPU.
- No es un modelo de lenguaje: no hace tool calling, razonamiento, agentes, vision ni comprension de texto; solo convierte texto a audio.
- No soporta tamil ni otras lenguas distintas de en, ms y zh.

## Casos de uso

- Anuncios y avisos de telepeaje o transporte en Malasia: aplicar el modelo en altavoces de estaciones o vehiculos para leer avisos en malayo, ingles o mezclas locales, ya que el archivo de 992 KB cabe en memoria de un microcontrolador con ONNX Runtime y funciona sin conexion.
- Respuestas de voz en aplicaciones de mensajeria locales: integrar el TTS en un cliente de chat para leer en voz alta mensajes multiidioma generados por el usuario, aprovechando que el modelo reconoce el cambio de ingles a malayo o mandarin en la misma frase.
- Atendimiento al cliente telefonico o IVR de bajo coste: sintetizar frases plantilla de saludo, confirmacion e indicaciones a 68x tiempo real en un solo hilo de CPU, lo que permite escalar a muchos flujos concurrentes en servidores sin GPU.
- Accesibilidad en el navegador: empaquetar el ONNX junto a `onnxruntime-web` para leer en voz alta contenido web o notificaciones en ingles, malayo y mandarin sin descargar un modelo de decenas o cientos de megas (nota: la velocidad en navegador no se ha medido).
- Locuciones de bajo coste para juegos o mods con acento malasio: generar lineas de voz de un personaje masculino en frases cortas con control de tono y velocidad, a coste casi nulo de almacenamiento.
- Prototipado y pruebas A/B de voces en sistemas de asistente: usar la version Fast 0.2 como primera opcion para iterar rapido en pipelines de datos, y cambiar al modelo de 9 MB solo cuando la calidad acustica sea critica.
- Terminales de atencion en tiendas o puntos de venta: leer mensajes de estado o confirmacion en un dispositivo embebido con CPU de gama baja, dado que la inferencia es de un solo hilo y no necesita red.

## Benchmarks y rendimiento

La model card aporta resultados sobre 90 lineas no usadas en entrenamiento (20 ingles local, 20 malayo, 20 mandarin, 15 ingles + malayo, 15 mandarin + ingles). El error se mide con reconocimiento automatico del habla.

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 2,52 | 2,52 | 2,96 | 2,15 |
| Error de caracteres ASR, media | 6,4 % | 7,1 % | 7,5 % | 11,8 % |
| Error de caracteres, solo lineas en mandarin | 15,0 % | 16,2 % | 14,9 % | 24,5 % |
| Error de caracteres, solo ingles local | 3,4 % | 3,8 % | 5,6 % | 6,8 % |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 68x tiempo real | 27x | 20x | no ejecutado |
| Tamano de archivo | 992 KB | 985 KB | 9,3 MB | 986 KB |

El autor advierte de que UTMOS mide calidad del sonido, no acento ni tonos, y que las puntuaciones dependen de las lineas de prueba, por lo que solo son comparables dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo se ejecuta en CPU con ONNX Runtime. El archivo ONNX ocupa 992 KB en disco y los pesos desempaquetados son de 1,09 M de parametros, por lo que la memoria de trabajo es de unos pocos megas.
- GPU recomendadas: no aplica; no se documenta ejecucion en GPU. Cualquier CPU es suficiente.
- Cabe en cualquier dispositivo consumer, desde un movil hasta una Raspberry Pi, siempre que haya ONNX Runtime disponible para su arquitectura.
- Despliegue: ONNX Runtime en Python (dependencias `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba`, `pypinyin`), con el script `synth.py` del repositorio; tambien `onnxruntime-web` para navegadores. No se ofrecen recetas para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: 68x tiempo real en un hilo de CPU con un Ryzen 7 7730U, lo que equivale a generar audio unas 68 veces mas rapido que su duracion; por ejemplo, una locucion de 10 segundos se sintetizaria en unos 0,15 segundos. En navegador no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Naturalidad (UTMOS22) | Error de caracteres ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kuih-tts-yazir-rojak-1mb-fast-0.2 | 992 KB | en local, ms, zh | 2,52 | 6,4 % (media) | Apache-2.0 | Hugging Face, ONNX |
| kuih-tts-yazir-rojak-1mb-v0.2 | 985 KB | en local, ms, zh | 2,52 | 7,1 % (media) | Apache-2.0 (según familia Suarify, no verificado en esta ficha) | Hugging Face, ONNX |
| kuih-tts-yazir-rojak-9mb-v0.1 | 9,3 MB | en local, ms, zh | 2,96 | 7,5 % (media) | Apache-2.0 (según familia Suarify, no verificado en esta ficha) | Hugging Face |
| kuih-tts-yogesh-rojak-1mb-v0.2 | no disponible en la informacion | en local, ms, zh (según la familia) | no disponible | no disponible | Apache-2.0 (según familia Suarify, no verificado en esta ficha) | Hugging Face |

La comparativa se limita a la propia familia Kuih TTS, de la que hay datos en la model card. No se dispone de informacion sobre otros modelos TTS comparables en la informacion proporcionada, por lo que no se incluyen.

## Limitaciones y advertencias

- Calidad acustica menor que la variante de 9 MB: aunque la claridad de las palabras es comparable, el sonido es menos limpio (UTMOS22 de 2,52 frente a 2,96). Para la mejor calidad hay que usar kuih-tts-yazir-rojak-9mb-v0.1.
- Sin soporte de tamil, pese a ser una lengua comun en el contexto malasio; tampoco se documentan otras lenguas distintas de en, ms y zh.
- Algunas expresiones coloquiales (slang) pueden pronunciarse mal.
- El error de caracteres en mandarin (15,0 %) es notablemente mayor que en ingles local (3,4 %); las frases en chino requieren revision o pruebas de calidad si se usan en produccion.
- No hay medicion de rendimiento en navegador ni de inferencia en GPU; los numeros de velocidad solo valen para el escenario documentado (un hilo de CPU en Ryzen 7 7730U).
- Es una unica voz masculina fija; no es posible cambiar de hablante ni clonar voces.
- El modelo no introduce conocimiento ni razonamiento: como todo TTS, puede generar pronunciaciones incorrectas de palabras fuera del dominio de entrenamiento o de siglas, y no se garantiza inteligibilidad con texto ambiguo.
- Licencia Apache-2.0, salvo donde el frontmatter declare una licencia upstream; el autor remite a los archivos LICENSE y NOTICE del repositorio suarify/kuih-tts para los terminos completos.
- El modelo se distribuye tal cual, sin garantia de ningun tipo ni responsabilidad por parte de Suarify.
- El repositorio tiene 0 descargas y 1 "like" en el momento de la consulta, lo que indica adopcion practicamente nula y escasa validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-fast-0.2
- Version 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-v0.2
- Version 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-9mb-v0.1
- Version base Yogesh 1 MB: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yazir-rojak-1mb-fast-0.2/resolve/main/samples/01.wav (muestras 01 a 10 en la misma carpeta `samples/`)

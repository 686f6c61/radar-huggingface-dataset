# Suarify/kuih-tts-yogesh-rojak-1mb-fast-0.2

## Resumen

kuih-tts-yogesh-rojak-1mb-fast-0.2 es un modelo de sintesis de voz (text-to-speech) en formato ONNX, desarrollado por el usuario Suarify dentro del proyecto Kuih TTS. Implementa una voz masculina malaya de estilo "rojak" (mezcla natural de ingles local, malayo y mandarin) en un unico archivo de 992 KB, con salida de audio mono a 24 kHz.

El modelo es una version optimizada en velocidad del Kuih TTS Yogesh 1 MB v0.2: mantiene exactamente los mismos pesos y calidad, pero ejecuta la sintesis aproximadamente dos veces mas rapido en un solo hilo de CPU (35x tiempo real frente a 15x en una Ryzen 7 7730U). La optimizacion es puramente aritmetica: sustituye 96 ondas sinusoidales por una formula cerrada y usa una transformada de Fourier de dos pasos, sin reentrenamiento.

Su relevancia radica en la combinacion de tamano minimo (menos de 1 MB), velocidad en CPU y soporte multilingue con mezcla de idiomas dentro de una misma frase, una capacidad poco comun en modelos TTS de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para TTS con parte de sonido (0,57 M pesos) y parte de texto (0,52 M pesos); no se detalla la topologia interna |
| Parametros totales | Aproximadamente 1,09 M de pesos (0,57 M de sonido + 0,52 M de texto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | Pesos empaquetados a 8 bits (parte de sonido) y mayoritariamente 4 bits (parte de texto), desempaquetados al cargar el archivo |
| Idiomas soportados | Ingles local, malayo y mandarin (incluye mezclas); sin tamil |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un unico archivo de 992 KB) |

## Arquitectura y entrenamiento

El modelo se construyo en dos fases. Primero, el modelo Yogesh de 9 MB genero unas 12.400 lineas de audio con tiempos y tonos exactamente conocidos. Sobre ese audio se entreno una parte de sonido pequena (0,57 M de pesos) con perdidas espectrales seguidas de una etapa adversaria. Despues se entreno una parte de texto (0,52 M de pesos) para reproducir los tiempos, el tono y las caracteristicas del modelo de 9 MB.

Los pesos se empaquetan a 8 bits en la parte de sonido y mayoritariamente a 4 bits en la parte de texto, y se desempaquetan una sola vez al cargar. La version Fast utiliza los mismos pesos que la 1 MB v0.2, pero reduce la carga aritmetica: una formula cerrada en lugar de 96 ondas sinusoidales y una transformada de Fourier de dos pasos.

## Capacidades

- Sintesis de voz masculina malaya de estilo rojak a 24 kHz mono.
- Generacion de habla en ingles local, malayo y mandarin.
- Mezcla de idiomas dentro de una misma frase (ingles + malayo, mandarin + ingles, las tres lenguas).
- Control de velocidad mediante la entrada `speed` (1 normal, valores mayores mas rapido).
- Control de tono mediante la entrada `pitch` (en semitonos, por defecto 0).
- Control de excursion tonal mediante la entrada `range` (1 normal, 0,5 mas plano, 1,5 mas vivo).
- Inferencia en CPU mediante ONNX Runtime, sin GPU.
- No dispone de tool calling, razonamiento ni capacidades de agente (no es un modelo de lenguaje).

## Casos de uso

- Asistentes de voz para atencion al cliente en Malasia: el modelo genera respuestas en ingles local, malayo o mandarin segun el idioma del cliente, con mezcla natural de los tres, adecuado para servicios de atencion en una region multilingue.
- Sistemas de anuncios en comercio local: con menos de 1 MB y 35x tiempo real en una sola CPU, puede integrarse en terminales de bajo coste para locutar promociones en malayo, ingles o mandarin.
- Aplicaciones moviles sin conexion: el archivo ONNX de 992 KB cabe en cualquier dispositivo y se ejecuta en CPU, lo que permite generar audio offline en apps de transporte, salud o comercio.
- Generacion de avisos en transporte publico: frases del tipo "el paquete llego o no" o "llegare en quince minutos" en varios idiomas desde un unico modelo, util en estaciones de autobuses, trenes y aeropuertos en Malasia.
- Prototipado rapido de interfaces de voz: el entorno de ejecucion (onnxruntime, soundfile, misaki 0.9.4, jieba y pypinyin) permite integrar el modelo en un script de lineas y audios de prueba para evaluar UX de voz antes de desplegar.
- Generacion de audio para contenidos multimedia multilingues: voces en off para videos o podcast en malayo y mandarin con mezcla de ingles, sin depender de servicios en la nube.
- Herramientas de accesibilidad: lectura de textos en pantalla con voz masculina local en aplicaciones para personas con discapacidad visual, con control de velocidad y tono para adaptarse a preferencias del usuario.
- Pruebas de localizacion: generar muestras de audio en distintos idiomas para validar guiones de atencion telefonica antes de grabaciones humanas.

## Benchmarks y rendimiento

Evaluacion sobre 90 lineas no usadas en entrenamiento (20 ingles local, 20 malayo, 20 mandarin, 15 ingles + malayo, 15 mandarin + ingles):

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,31 | 3,31 | 3,33 | 2,60 |
| Error de caracteres por reconocimiento de voz (media) | 6,9% | 7,2% | 6,9% | 9,1% |
| Solo lineas en mandarin (error de caracteres) | 16,5% | 17,5% | 12,9% | 15,6% |
| Solo lineas mandarin + ingles (error de caracteres) | 7,3% | 7,3% | 12,1% | 16,3% |
| Tamano de archivo | 992 KB | 985 KB | 9,3 MB | 986 KB |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U) | 35x tiempo real | 15x | 12x | 16x |

Prueba adicional sobre 28 lineas no vistas (error medio de caracteres):

| Conjunto | 1 MB Fast 0.2 | 9 MB |
|---|---|---|
| Mandarin + malayo (14 lineas) | 14,6% | 13,4% |
| Tres idiomas en una linea (14 lineas) | 16,6% | 12,5% |

Notas de la model card: UTMOS mide calidad de sonido, no acento; el 9 MB se midio sin su filtro tonal opcional; las puntuaciones dependen de las lineas de prueba, por lo que solo deben compararse dentro de esta tabla. La velocidad en navegador no se ha medido. Las mediciones de velocidad se hicieron con otros programas en ejecucion, por lo que en un equipo en reposo se espera mayor rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no necesita GPU; el archivo ONNX de 992 KB cabe en memoria CPU sin problemas.
- GPU recomendadas: no aplica (el modelo esta disenado para CPU via ONNX Runtime).
- Compatibilidad con GPU de consumo: no aplica; no hay datos de aceleracion por GPU.
- Opciones de despliegue: ONNX Runtime (libreria oficial del modelo, con `onnxruntime`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Dependencias: `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`.
- Latencia y throughput: 35x tiempo real en un solo hilo de CPU en una Ryzen 7 7730U. No se han publicado datos de latencia en navegador ni en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Velocidad (1 hilo CPU) | Calidad (UTMOS22) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kuih-tts-yogesh-rojak-1mb-fast-0.2 | ~1,09 M | TTS 24 kHz mono | 35x tiempo real | 3,31 | Apache-2.0 | Hugging Face, publico |
| kuih-tts-yogesh-rojak-1mb-v0.2 | ~1,09 M | TTS 24 kHz mono | 15x tiempo real | 3,31 | Apache-2.0 | Hugging Face, publico |
| kuih-tts-yogesh-rojak-9mb-v0.1 | No disponible | TTS 24 kHz mono | 12x tiempo real | 3,33 | Apache-2.0 | Hugging Face, publico |
| kuih-tts-yogesh-rojak-1mb-v0.1 | ~1,09 M | TTS 24 kHz mono | 16x tiempo real | 2,60 | Apache-2.0 | Hugging Face, publico |

## Limitaciones y advertencias

- Las lineas exclusivamente en mandarin presentan mas errores de reconocimiento que el modelo de 9 MB (16,5% frente a 12,9%).
- Una palabra suelta en malayo dentro de una frase en mandarin puede resultar poco clara.
- No soporta tamil.
- Algunas expresiones de jerga pueden sintetizarse de forma incorrecta.
- UTMOS valora calidad de sonido, no fidelidad del acento.
- Las puntuaciones de error dependen del conjunto de lineas de prueba; solo son comparables dentro de las tablas publicadas por el autor.
- La velocidad en navegador no se ha medido.
- Licencia Apache-2.0, salvo donde se declare una licencia previa en el frontmatter; los terminos completos y creditos estan en el repositorio de GitHub suarify/kuih-tts (`LICENSE` y `NOTICE`).
- Es un modelo de sintesis de voz: no genera texto, codigo ni dispone de razonamiento o tool calling.
- El repositorio se creo y actualizo el 29 de diciembre de 2026 y cuenta con 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-fast-0.2
- Modelo base (1 MB v0.2): https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-fast-0.2/resolve/main/samples/01.wav (y 02.wav a 10.wav en la misma ruta)
- Paper: no disponible
- Demo: no disponible

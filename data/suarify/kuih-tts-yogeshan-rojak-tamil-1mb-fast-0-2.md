# Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.2

## Resumen

kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.2 es un modelo de sintesis de voz (text-to-speech) desarrollado por Suarify, un proyecto centrado en voces de malasio coloquial ("rojak", es decir, mezcla de ingles local, malayo, mandarin y tamil). El modelo genera audio mono a 24 kHz con una voz masculina a partir de un unico archivo ONNX de 992 KB, lo que permite ejecutarlo en CPU sin necesidad de GPU.

Es la variante "Fast" de la version 1 MB v0.2: mantiene los mismos pesos y timbre (deriva de la voz Yogesh 1 MB) pero reduce el coste aritmetico del sintetizador de audio, sintetizando aproximadamente al doble de velocidad en un solo hilo de CPU (59x tiempo real frente a 27x en la version base). El modelo esta pensado para aplicaciones ligeras y locales que necesitan TTS multilingue en contextos de malayo coloquial e ingles de Malasia, con soporte experimental de tamil.

Su relevancia radica en que compite en la categoria de TTS ultra-ligero (menos de 1 MB) ejecutable en navegador o dispositivos con recursos muy limitados, algo poco comun en modelos de voz multilingues, aunque el tamil presenta degradacion notable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS neural con frontend de texto tipo Kokoro v1.1 y sintetizador de audio compacto (formula cerrada + transformada de Fourier de dos pasos); detalles de la arquitectura interna no disponibles |
| Parametros totales | ~1,09M (0,57M en la parte de audio + 0,52M en la parte de texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | pesos empaquetados a 8 bits (audio) y mayoritariamente 4 bits (texto), desempaquetados al cargar el archivo |
| Idiomas soportados | en, ms, zh, ta (tamil experimental) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo unico de 992 KB) |
| Frecuencia de salida | 24 kHz mono |
| Entradas | input_ids (int64 [1,T]), speed (float32), pitch (float32, semitonos), range (float32) |
| Tamano del archivo | 992 KB |
| Libreria | onnxruntime |

## Arquitectura y entrenamiento

El modelo se compone de dos bloques. La parte de sintesis de audio (0,57M parametros) proviene de la voz Yogesh 1 MB (variante v0.2), un timbre estrechamente relacionado, y se mantiene sin cambios. La parte de texto (0,52M parametros) se entreno para aprender el timing, el tono y las caracteristicas de la variante 9 MB a partir de 1.700 lineas. El frontend de texto utiliza el vocabulario de Kokoro v1.1, con IDs generados por el directorio `frontend/` del repositorio.

La innovacion principal de la variante "Fast" es un rediseno de la sintesis de audio: sustituye el calculo de 96 ondas sinusoidales por una formula cerrada y emplea una transformada de Fourier de dos pasos, consiguiendo las mismas matematicas de audio con menos aritmetica. Los pesos se empaquetan en 8 bits (audio) y mayoritariamente 4 bits (texto) y se desempaquetan una sola vez al cargar el archivo, lo que explica el tamano inferior a 1 MB. No se dispone de informacion detallada sobre la composicion de los datos de entrenamiento, el regimen de entrenamiento ni el uso de tecnicas como RLHF o DPO, que no aplican de forma estandar a modelos TTS.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles de Malasia, malayo, mandarin y tamil experimental.
- Manejo de codigo mezclado ("rojak"): frases en las que se alternan ingles local, malayo y mandarin en una misma linea.
- Control de velocidad mediante el parametro `speed` (1 = normal, >1 mas rapido).
- Control de tono mediante `pitch` (semitonos arriba o abajo, 0 por defecto).
- Control de variacion melodica mediante `range` (1 = normal, 0,5 = mas plano, 1,5 = mas vivaz).
- Generacion de audio mono a 24 kHz en formato WAV.
- Ejecucion en CPU sin GPU, con aproximadamente 59x tiempo real en un solo hilo.
- Entrada basada en IDs de vocabulario de Kokoro v1.1, lo que permite reutilizar frontends de texto compatibles.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-step (no aplica a un modelo TTS).

## Casos de uso

- Sistemas de atencion al cliente en malayo coloquial: el modelo sintetiza respuestas en malayo, ingles de Malasia y mandarin, adecuado para chat vocacional donde los clientes alternan idiomas en una misma frase ("Eh boss, the parcel already reach or not ah?").
- Avisos y notificaciones de voz en aplicaciones moviles locales: con 992 KB y 59x tiempo real en CPU, puede incrustarse en apps ligeras para leer recordatorios o confirmaciones sin depender de la nube.
- Asistentes de voz embebidos o de bajo consumo: al no requerir GPU y pesar menos de 1 MB, es viable en dispositivos con RAM y almacenamiento limitados, como routers, wearables o dispositivos IoT con altavoz.
- Prototipado rapido de interfaces de voz multilingues: los parametros `speed`, `pitch` y `range` permiten ajustar el estilo de locucion en pruebas de UX antes de pasar a un modelo mayor (por ejemplo, la variante 9 MB).
- Generacion de prototipos de audiolibros o anuncios breves en malasio/rojak: la ventana de contexto no aplica y el modelo sintetiza lineas sueltas a alta velocidad, util para iterar guiones de voz.
- Integracion en pipelines de datos sinteticos para entrenamiento de ASR: permite generar rapidamente gran volumen de audio en malayo, ingles local y mandarin para aumentar datasets de reconocimiento de voz (con la cautela de que el tamil no es fiable).
- Demos en navegador de TTS multilingue: al ser un unico archivo ONNX, puede cargarse en el cliente; no obstante, la velocidad en navegador no ha sido medida por el autor.

## Benchmarks y rendimiento

Evaluacion sobre 83 lineas no usadas en entrenamiento (60 con tamil, 23 sin tamil), segun datos del autor:

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,28 | 3,29 | 3,26 | 2,39 |
| Error de caracteres ASR sin tamil (media) | 6,1% | 5,6% | 5,8% | 8,3% |
| Error de caracteres ASR con tamil (media) | 35,2% | 34,1% | 35,9% | 39,9% |
| Velocidad, 1 hilo CPU (Ryzen 7 7730U) | 59x tiempo real | 27x | 20x | no ejecutado |
| Tamano de archivo | 992 KB | 985 KB | 9,3 MB | 986 KB |

El autor advierte que el reconocedor de voz usado no es fiable para el tamil, por lo que la fila de tamil es solo indicativa; que UTMOS mide calidad del sonido y no acento ni tonos; y que las puntuaciones dependen de las lineas de test, por lo que solo deben compararse dentro de esta tabla. La velocidad en navegador no ha sido medida.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para ejecucion en CPU con onnxruntime.
- GPU recomendadas: no aplica; cualquier GPU puede ejecutarlo pero no aporta ventaja significativa frente a CPU.
- Cabe en cualquier hardware consumer: el archivo pesa 992 KB y la huella en memoria es minima, apta para CPUs modestas y dispositivos embebidos.
- Despliegue: ONNX Runtime (requerido), con dependencias `soundfile`, `numpy`, `misaki==0.9.4`, `jieba` y `pypinyin`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: 59x tiempo real en un solo hilo de CPU Ryzen 7 7730U (aproximadamente 1 segundo de audio generado en ~17 ms de computo); latencia de carga desconocida mas alla del desempaquetado inicial de pesos a 8/4 bits.
- Ejecucion en navegador: teoricamente viable por formato ONNX, aunque no medida por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (UTMOS22) | Velocidad CPU | Tamano | Licencia |
|---|---|---|---|---|---|---|
| kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.2 | ~1,09M | no aplica | 3,28 | 59x tiempo real | 992 KB | Apache-2.0 |
| kuih-tts-yogeshan-rojak-tamil-1mb-v0.2 | ~1,09M | no aplica | 3,29 | 27x tiempo real | 985 KB | Apache-2.0 |
| kuih-tts-yogeshan-rojak-tamil-9mb-v0.1 | no disponible | no aplica | 3,26 | 20x tiempo real | 9,3 MB | Apache-2.0 (segun repositorio del autor) |
| kuih-tts-yogeshan-rojak-tamil-1mb-v0.1 | ~1M (estimado) | no aplica | 2,39 | no ejecutado | 986 KB | Apache-2.0 (segun repositorio del autor) |

No se dispone de comparacion con modelos TTS de otros proyectos en la informacion proporcionada.

## Limitaciones y advertencias

- El tamil es experimental: el error de caracteres ASR es del 35,2% en lineas con tamil, muy superior al 6,1% en lineas sin tamil. El autor recomienda que un hablante nativo revise las lineas o usar la variante 9 MB.
- La parte de audio es compartida con la voz Yogesh, por lo que ambas voces pueden sonar parecidas.
- Algunas expresiones coloquiales ("slang") pueden pronunciarse de forma incorrecta.
- El reconocedor ASR utilizado para medir la calidad no es fiable en tamil, por lo que las metricas de tamil son orientativas.
- UTMOS mide calidad acustica, no acierto de acento ni de tonos; no hay evaluacion perceptual humana documentada.
- No hay datos sobre sesgos, comportamiento fuera de dominio ni robustez ante texto largo.
- La licencia Apache-2.0 permite uso comercial y no comercial, salvo donde una licencia upstream declarada en el frontmatter del model card imponga restricciones; los terminos completos estan en `LICENSE` y `NOTICE` del repositorio GitHub suarify/kuih-tts.
- La velocidad en navegador no ha sido medida, por lo que no se garantiza su rendimiento en ese entorno.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en la fecha de consulta, lo que indica ausencia de validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.2
- Variante 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-v0.2
- Variante 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-9mb-v0.1
- Voz Yogesh 1 MB (origen de la parte de audio): https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-1mb-v0.2
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-1mb-fast-0.2/resolve/main/samples/

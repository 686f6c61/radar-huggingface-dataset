# Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.2

## Resumen
Kuih TTS Yashini rojak tamil 1 MB v0.2 es un modelo de sintesis de voz (text-to-speech) en un unico archivo ONNX de 985 KB, desarrollado por Suarify y distribuido en Hugging Face bajo licencia Apache-2.0. Ofrece una voz femenina de Malasia con pronunciacion local e ingles, malayo, mandarin, mezclas de los tres idiomas y tamil experimental, con salida de audio mono a 24 kHz pensada para ejecutarse en CPU.

El problema que resuelve es el de disponer de una voz multilingue de tamano extremadamente reducido (menos de 1 MB) para entornos sin GPU, aplicaciones embebidas o despliegues ligeros en produccion. La arquitectura se apoya en el vocabulario de Kokoro v1.1 para los identificadores de entrada y en un frontend propio que genera los `input_ids`, con un modulo de sonido de 0,57 M de pesos (heredado de Yamini 1 MB v0.2) y un modulo de texto de 0,52 M de pesos entrenado especificamente para esta voz con 1.200 lineas, incluido tamil.

Es relevante porque demuestra que un modelo TTS sustancialmente menor que 1 MB puede alcanzar calidad percibida comparable a un modelo de 9 MB (UTMOS22 de 3,10 frente a 2,96) y saltar de 17 a 24 veces tiempo real en un solo hilo de CPU, aunque con mayor error de reconocimiento y tamil aun experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS por etapas con entradas del vocabulario de Kokoro v1.1 y modulo de sonido y de texto empaquetados en ONNX |
| Parametros totales | 1,09 M aproximados (0,57 M del modulo de sonido y 0,52 M del modulo de texto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (texto transformado a `input_ids` int64 [1,T] por el frontend) |
| Tipos de cuantizacion | pesos empaquetados a 8 bits en el modulo de sonido y mayoritariamente a 4 bits en el de texto, desempaquetados al cargar el archivo |
| Idiomas soportados | ingles (local de Malasia), malayo, mandarin, tamil (experimental) y mezclas rojak |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (archivo unico de 985 KB) |

Entradas de inferencia: `input_ids` (int64, forma [1,T]), `speed` (float32, [1]), `pitch` (float32, [1], semitonos) y `range` (float32, [1], movimiento de tono). Salida: audio mono a 24 kHz.

## Arquitectura y entrenamiento
El modelo se compone de dos bloques acoplados. El bloque de sonido, de 0,57 M de pesos, procede de Yamini 1 MB v0.2 y se mantuvo sin cambios. El bloque de texto, de 0,52 M de pesos, se entreno para Yashini con 1.200 lineas entre las que se incluye tamil, con el objetivo de replicar la temporizacion, el tono y las caracteristicas de la version de 9 MB (Yashini 9 MB v0.1).

Los pesos se empaquetan a 8 bits en la parte de sonido y mayoritariamente a 4 bits en la de texto, y se desempaquetan una unica vez al cargar el archivo. Esta version sustituye al enfoque de v0.1: es un modelo nuevo, no un reempaquetado. La entrada de texto se tokeniza con el vocabulario de Kokoro v1.1 a traves de un frontend que tambien romaniza el tamil y lo lee con sonidos al estilo malayo. No se documenta en la informacion disponible el uso de RLHF, DPO ni datos adicionales de entrenamiento.

## Capacidades
- Sintesis de voz (text-to-speech) femenina a 24 kHz mono en un archivo ONNX de 985 KB, ejecutable en CPU.
- Pronunciacion local de ingles de Malasia, malayo y mandarin, incluidas frases mezcladas tipo rojak.
- Tamil experimental: el texto en escritura tamil se romaniza y se lee con fonetica al estilo malayo.
- Control de velocidad (`speed`), tono en semitonos (`pitch`) y rango o movimiento de tono (`range`).
- Ejecucion con onnxruntime en entornos sin GPU (dependencias: onnxruntime, soundfile, numpy, misaki 0.9.4, jieba y pypinyin).
- No incluye tool calling, capacidades de agente, vision ni razonamiento textual: es exclusivamente un modelo TTS.

## Casos de uso
- Avisos y notificaciones de voz en aplicaciones de mensajeria y e-commerce en Malasia: el modelo puede leerse mensajes mezclados en ingles y malayo con la misma voz y a 24x tiempo real en CPU, lo que permite generar avisos on-the-fly en servidores sin GPU.
- Sistemas de atencion al cliente por voz en entornos de bajo coste: con 985 KB se puede desplegar en dispositivos embebidos o en microservicios con poca memoria para leer respuestas pregeneradas o dinamicas.
- Audiolibros y contenido informativo en malayo y mandarin: el frontend y la calidad UTMOS22 de 3,10 lo hacen util para narraciones largas, siempre revisando manuelamente las lineas con palabras poco comunes.
- Locuciones para videos de redes sociales y publicidad local con frases rojak: permite generar frases como "Eh boss, the parcel already reach or not ah?" de forma sintetica y controlar velocidad y tono con los parametros `speed`, `pitch` y `range`.
- Pruebas de accesibilidad para personas con discapacidad visual en aplicaciones locales: al ejecutarse en un solo hilo de CPU, se puede integrar en clientes de escritorio o moviles sin dependencias pesadas.
- Prototipado rapido de asistentes conversacionales multilingues en investigacion: sirve como baseline ligero de TTS para evaluar la calidad de una voz antes de invertir en modelos mayores como Yashini 9 MB.
- Generacion de voces para entornos sin GPU en produccion (contenedores de 512 MB de RAM): el archivo de 985 KB y el soporte ONNX lo hacen adecuado para despliegues en el borde con CPU.

## Benchmarks y rendimiento
Los resultados disponibles corresponden a 36 lineas no utilizadas en entrenamiento (10 de ingles local, 3 de malayo, 7 de mandarin, 6 de mezcla, 10 de tamil o mezclas). El autor advierte que la muestra es pequena y que las diferencias pequenas deben tratarse como ruido.

| Metrica | 1 MB Fast 0.2 | 1 MB v0.2 | 9 MB v0.1 | 1 MB v0.1 |
|---|---|---|---|---|
| UTMOS22 (naturalidad, 1-5) | 3,09 | 3,10 | 2,96 | 2,07 |
| UTMOS22, 10 lineas en tamil | 2,85 | 2,83 | 2,81 | 1,89 |
| Error de caracteres ASR sin tamil (media) | 15,2% | 18,7% | 17,5% | 20,4% |
| Error de caracteres ASR, lineas en tamil (media) | 63% | 61% | 52% | 59% |
| Tamano de archivo | 992 KB | 985 KB | 9,3 MB | 986 KB |
| Velocidad, 1 hilo de CPU (Ryzen 7 7730U, con otros programas en ejecucion) | 50x tiempo real | 24x | 17x | 26x |

El reconocimiento de voz no es fiable para tamil, por lo que la fila de tamil solo indica de forma orientativa que el tamil es menos claro que en el modelo de 9 MB. UTMOS mide calidad de sonido, no acento ni claridad. Las puntuaciones dependen de las lineas de prueba y solo deben compararse dentro de esta tabla. La velocidad en navegador no se ha medido.

## Requisitos de hardware
- VRAM: no aplica (inferencia en CPU); no disponible el consumo de RAM exacto, aunque el archivo de pesos ocupa 985 KB antes de desempaquetar.
- GPU: no requiere GPU. No se documentan GPU recomendadas.
- CPUs: funciona en CPU con onnxruntime. El autor reporta 24x tiempo real en un solo hilo de Ryzen 7 7730U con otros programas en ejecucion. La variante 1 MB Fast 0.2 alcanza 50x tiempo real en las mismas condiciones.
- Opciones de despliegue: ONNX Runtime (dependencia declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 24x tiempo real en 1 hilo de CPU con Ryzen 7 7730U para 1 MB v0.2; 50x para 1 MB Fast 0.2; 17x para 9 MB v0.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Naturalidad (UTMOS22) | Velocidad CPU | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| 1 MB v0.2 (este) | 1,09 M aprox. | no disponible | 3,10 | 24x tiempo real | 985 KB | Apache-2.0 | Hugging Face |
| 1 MB Fast 0.2 | no disponible | no disponible | 3,09 | 50x tiempo real | 992 KB | Apache-2.0 (segun model card enlazada) | Hugging Face |
| 9 MB v0.1 (Yashini) | no disponible | no disponible | 2,96 | 17x tiempo real | 9,3 MB | Apache-2.0 (segun model card enlazada) | Hugging Face |
| 1 MB v0.1 | no disponible | no disponible | 2,07 | 26x tiempo real | 986 KB | Apache-2.0 (segun model card enlazada) | Hugging Face |

## Limitaciones y advertencias
- El tamil es experimental: el texto se romaniza primero y se lee con sonidos al estilo malayo; se recomienda revision por parte de una persona hablante de tamil o emplear la version Yashini 9 MB.
- El bloque de sonido es compartido con Yamini, por lo que ambas voces pueden sonar parecidas.
- Las lineas en mandarin y las frases mezcladas pueden presentar palabras poco claras.
- Algunas expresiones de jerga o slang pueden pronunciarse de forma incorrecta.
- El error de caracteres ASR es superior al del modelo de 9 MB (18,7% frente a 17,5% sin tamil) y el de tamil es muy alto (61%), aunque el reconocedor no es fiable para tamil.
- La ventana de contexto de texto no se documenta y no hay informacion sobre el maximo de tokens por inferencia.
- La calidad percibida depende de las lineas de prueba y la muestra de evaluacion es muy pequena (36 lineas).
- Licencia Apache-2.0, apta para uso comercial y no comercial, salvo donde exista una licencia upstream declarada en el frontmatter de la model card; las condiciones completas estan en el repositorio suarify/kuih-tts (LICENSE y NOTICE).
- No dispone de benchmarks en cifras comparables a MMLU, HumanEval o GSM8K porque es un modelo TTS, no de lenguaje.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.2
- Variante 1 MB Fast 0.2: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-fast-0.2
- Variante Yamini 1 MB v0.2: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-1mb-v0.2
- Variante Yashini 9 MB v0.1: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-9mb-v0.1
- Repositorio GitHub suarify/kuih-tts: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.2/resolve/main/samples/01.wav (y siguientes hasta 10.wav)

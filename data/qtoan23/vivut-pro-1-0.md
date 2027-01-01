# qtoan23/ViVut-Pro-1.0

## Resumen

ViVút Pro 1.0 es un modelo de texto a voz (TTS) para vietnamita e inglés desarrollado por el usuario qtoan23. Su particularidad es que ejecuta la inferencia íntegramente en CPU, sin necesidad de GPU ni clave de API, con un tamaño de 8,6 millones de parámetros y 15,4 MB de pesos en formato ONNX. El modelo deriva de ViVut-1.0 mediante ajuste fino y añade un lector dedicado capaz de gestionar oraciones con cambio de código (code-switching) entre vietnamita e inglés, uno de los puntos débiles del modelo base.

Ofrece cuatro voces predefinidas (dos femeninas y dos masculinas, con acento del norte y del sur de Vietnam), síntesis a 24 kHz y generación en streaming, lo que permite alimentar el texto palabra a palabra desde un modelo de lenguaje. En la evaluación publicada por el autor, ViVút Pro reduce la tasa de palabras inglesas mal reconocidas por Whisper large-v3 del 12,4 % de ViVut-1.0 al 3,2 % en oraciones mixtas, a cambio de un coste computacional (9,6 ms por segundo de audio en un núcleo de i7-13700F) y una tasa de errores en vietnamita ligeramente superior (3,4 % frente a 2,9 %).

Es relevante por su combinación de licencia Apache 2.0, tamaño mínimo y ejecución en un solo hilo de CPU, que lo hace apto para dispositivos de borde, servidores sin GPU y aplicaciones donde la síntesis de voz en vietnamita con términos en inglés era hasta ahora problemática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de dos módulos ONNX: "lector" de duración, pausas y tono (7,7 M de pesos en 8 bits) y "boca" generadora de audio (0,9 M de pesos en float32) |
| Parametros totales | 8,6 millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de texto a voz; no se documenta ventana de contexto) |
| Tipos de cuantizacion | Int8 para el lector; float32 para el generador de audio |
| Idiomas soportados | Vietnamita (vi) e inglés (en), incluyendo cambio de código dentro de una misma frase |
| Licencia | Apache 2.0 (también para uso comercial) |
| Formato de pesos | ONNX (`reader_encoder.onnx`, `reader_step.onnx`, `mouth.onnx`, `reader.json`, `mouth.json`) |

## Arquitectura y entrenamiento

El modelo se compone de dos redes separadas. La primera, denominada "lector", cuenta con 7,7 millones de pesos cuantizados a 8 bits en tres ficheros ONNX y predice la duración de cada sonido, la posición de las pausas y el tono. La segunda, "boca", tiene 0,9 millones de pesos en float32 y genera la forma de onda a 24 kHz. Los vocabularios están en `vocab.json` (los sonidos del inglés comparten los índices del vietnamita desplazados en +179) y `moods.json` define los parámetros de estilo. Las cuatro voces son vectores de 224 números almacenados en `voices/`, junto con risas, suspiros y respiraciones breves. El preprocesado de texto (números, fechas, abreviaturas, tonos y detección de idioma por palabra) forma parte del paquete `vivut`. Requiere ONNX Runtime 1.20 o superior.

El entrenamiento se basó en una destilación configurada de forma indirecta según la model card: las voces se aprendieron a partir de voz generada con cuatro voces integradas de ZeroTTS 0.1.5 de ZeroWeight AI (licencia MIT, con confirmación de uso comercial de los autores el 6 de noviembre de 2026); el lector solo aprendió de esa fuente. La red generadora de audio partió de los pesos de ViVut-1.0, que a su vez derivan de Chotu-TTS v0.3 (KingNish) y de voz sintética de VieNeu-TTS v3 Turbo (Phạm Nguyễn Ngọc Bảo), ambos Apache 2.0. Las risas, suspiros, respiraciones y tarareos se generaron con VieNeu-TTS v3 Turbo, imitando las cuatro voces, y en algunos casos con ZeroTTS. La model card no detalla número de tokens, composición del dataset ni técnicas de RLHF o DPO; tampoco se documenta un mecanismo de decodificación especulativa.

## Capacidades

- Síntesis de voz en vietnamita, inglés y oraciones que mezclan ambos idiomas (code-switching) en una misma frase.
- Cuatro voces predefinidas: `bao-trang` (femenina, norte), `tien-dat` (masculina, norte), `kim-oanh` (femenina, sur) y `gia-huy` (masculina, sur).
- Salida de audio a 24 kHz y generación en streaming (`tts.stream(...)`), con entrada de texto palabra a palabra desde un modelo de lenguaje.
- Variación estocástica por generación: cada lectura es distinta; la reproducibilidad se controla con `seed`.
- Control de estilo mediante los parámetros `pace` y `liveliness` en un rango de -3 a 3.
- Normalización de texto (números, fechas, abreviaturas) y detección de idioma por palabra dentro del paquete `vivut`.
- Inclusión de eventos no verbales: risas, suspiros, respiraciones y tarareos breves.
- Inferencia en CPU sin GPU ni clave de API, gracias a ONNX Runtime 1.20+.

## Casos de uso

- **Atención al cliente automatizada**: integrado en un sistema de IVR o chatbot telefónico, ViVút Pro sintetiza respuestas en vietnamita que a menudo incluyen términos comerciales en inglés (nombres de producto, siglas), aprovechando el code-switching y su ejecución en CPU, que abarata el despliegue en granjas de servidores sin GPU.
- **Lectura de respuestas de un modelo de lenguaje en tiempo real**: usando `tts.stream(...)`, el texto se recibe palabra a palabra desde un LLM y el audio comienza a reproducirse antes de que la respuesta esté completa, lo que reduce la latencia percibida en asistentes conversacionales.
- **Narración de documentación y contenidos web**: la salida de 24 kHz y el bajo consumo (9,6 ms por segundo de audio en un núcleo de i7-13700F) permiten pre-generar o generar al vuelo locuciones de artículos, manuales o correos en vietnamita con insertos en inglés.
- **Dispositivos de borde sin GPU**: por su tamaño de 15,4 MB y su dependencia exclusiva de ONNX Runtime, cabe en dispositivos embebidos, Raspberry Pi o cajas de TV para lectura de avisos o guías de voz sin conexión.
- **Accesibilidad**: lectura en voz alta de noticias, libros o interfaces para usuarios con discapacidad visual, seleccionando voces norte o sur según la región del usuario.
- **Generación de audiolibros y material formativo**: la variación estocástica y los controles `pace` y `liveliness` permiten crear locuciones con matices diferentes en cada toma, aunque conviene generar offline y revisar el resultado, dado que aproximadamente una de cada mil lecturas resulta extraña.
- **Prototipado de aplicaciones de voz sin costes de API**: el paquete `vivut` descarga los ficheros una sola vez y funciona sin credenciales, lo que facilita entornos de desarrollo y pruebas.

## Benchmarks y rendimiento

Los datos proceden de la medición publicada por el autor el 31 de diciembre de 2026 sobre oraciones no vistas durante el entrenamiento.

| Métrica | ViVút Pro 1.0 | ViVut 1.0 | ZeroTTS 0.1.5 (profesor) |
|---|---|---|---|
| Palabras vietnamitas mal oídas por Whisper large-v3 (240 frases mixtas) | 3,4 % | 2,9 % | 4,1 % |
| Palabras inglesas mal oídas por Whisper large-v3 (240 frases mixtas) | 3,2 % | 12,4 % | 4,8 % |
| Sílabas mal oídas por VietASR (513 frases en cuatro voces) | 2,25 % | 1,98 % | 2,63 % |
| Lecturas fallidas por cada 1.000 clips | 1,0 | 0,5 | 3,9 |
| Tiempo de cómputo por segundo de audio (un hilo i7-13700F) | 9,6 ms | 5,0 ms | no disponible |

Además, la model card recoge comparaciones ciegas con un único oyente vinculado al proyecto: el modelo publicado frente a ViVut 1.0 en el mismo estado de ánimo, 6 a 0; frente a la versión empleada en los tests siguientes, 7 empates y 1 para la anterior. Versiones previas mostraron 7 a 0 frente a ViVut 1.0 (1 empate) y 5 a 1 frente a ZeroTTS (2 empates) en frases mixtas, y 4 a 1 frente a ViVut 1.0 y 2 a 1 frente a ZeroTTS en vietnamita puro. El autor advierte de que los reconocedores empleados en la medición también ayudaron a ordenar los datos de entrenamiento, por lo que los resultados podrían favorecer a ViVút Pro.

## Requisitos de hardware

- **VRAM**: no disponible; el modelo no requiere GPU y ejecuta la inferencia en CPU con ONNX Runtime.
- **GPU recomendadas**: no aplica; funciona en cualquier CPU x86 o ARM con ONNX Runtime 1.20 o superior.
- **Encaje en GPU de consumo**: innecesario; con 15,4 MB de pesos y 8,6 M de parámetros puede ejecutarse en un solo hilo de CPU (medido sobre un núcleo de Intel Core i7-13700F).
- **Opciones de despliegue**: paquete Python `vivut` (instalable vía PyPI), ejecución directa sobre ONNX Runtime, y cualquier entorno capaz de cargar ficheros ONNX (`reader_encoder.onnx`, `reader_step.onnx`, `mouth.onnx`).
- **Latencia y throughput**: 9,6 ms de cómputo por segundo de audio en un hilo de i7-13700F con carga concurrente; el modelo base ViVut 1.0 consume 5,0 ms. No se documentan mediciones de throughput en GPU ni de tiempo de preprocesado de texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Tamaño y formato | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| ViVút Pro 1.0 | 8,6 M | vietnamita e inglés (code-switching) | 15,4 MB, ONNX (int8 y fp32) | Apache 2.0 | 3,4 % / 3,2 % de palabras mal oídas (vi/en) en Whisper; 2,25 % de sílabas en VietASR |
| ViVut 1.0 | no disponible (referencia del 1.0) | vietnamita (y algo de inglés) | no disponible | no disponible en esta ficha | 2,9 % / 12,4 % en Whisper; 1,98 % en VietASR; 5,0 ms por segundo de audio |
| ZeroTTS 0.1.5 | no disponible | vietnamita e inglés | no disponible | MIT | 4,1 % / 4,8 % en Whisper; 2,63 % en VietASR; 3,9 fallos por 1.000 clips |
| VieNeu-TTS v3 Turbo | no disponible | vietnamita | no disponible | Apache 2.0 | no disponible |

La comparativa de calidad se basa únicamente en las métricas del autor de ViVút Pro. El modelo comparte linaje con ViVut 1.0 y ZeroTTS, y solo la model card de este último declara un tamaño y licencia completos en la información disponible.

## Limitaciones y advertencias

- En vietnamita puro, ViVut 1.0 obtiene una claridad ligeramente superior (1,98 % de sílabas mal oídas frente al 2,25 % de ViVút Pro) y consume aproximadamente la mitad de cómputo.
- La generación es estocástica: alrededor de una de cada mil lecturas resulta anómala. Conviene revisar el audio de uso frecuente y conservar el fichero resultante.
- Los estados de ánimo (`moods`) son experimentales: cuando el texto no aporta indicaciones, un oyente no pudo distinguirlos por la voz (1 de 6 aciertos).
- Solo admite vietnamita e inglés; no hay soporte de otras lenguas, canto ni clonación de voces.
- No debe usarse para imitar personas reales ni para engañar; cuando proceda, debe indicarse al oyente que la voz es sintética.
- Los modelos de reconocimiento empleados en la evaluación (Whisper large-v3 y VietASR) también ayudaron a ordenar los datos de entrenamiento, lo que puede sesgar las métricas a favor del modelo.
- La composición exacta del dataset con el que se entrenó ZeroTTS no ha sido publicada por sus creadores; el lector de ViVút Pro solo aprendió de esa fuente.
- Uso comercial autorizado por la licencia Apache 2.0, pero conviene revisar `LICENSE` y `NOTICE` del repositorio, así como las condiciones de Third-party derivadas de Chotu-TTS v0.3, VieNeu-TTS v3 Turbo y ZeroTTS.
- El paquete depende de ONNX Runtime 1.20 o posterior; versiones anteriores no están soportadas.

## Enlaces

- [Repositorio en Hugging Face de ViVút Pro 1.0](https://huggingface.co/qtoan23/ViVut-Pro-1.0)
- [Repositorio en Hugging Face de ViVut-1.0](https://huggingface.co/qtoan23/ViVut-1.0)
- [Documentación de ViVút Pro](https://github.com/toantranct/vivut-tts/blob/main/docs/pro.md)
- [Código fuente en GitHub](https://github.com/toantranct/vivut-tts)
- [Paquete en PyPI](https://pypi.org/project/vivut/)
- [ZeroTTS 0.1.5 en Hugging Face](https://huggingface.co/zeroweight-ai/ZeroTTS)
- [Chotu-TTS v0.3 en Hugging Face](https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [VieNeu-TTS v3 Turbo en Hugging Face](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo)

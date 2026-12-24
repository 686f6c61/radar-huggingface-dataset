# nhatbien99/dibinano

## Resumen

DibiNano es un modelo de texto a voz (TTS) en vietnamita desarrollado por nhatbien99 (DibiVoice), derivado de la arquitectura y los pesos iniciales de Chotu-TTS v0.3 de KingNish. Su rasgo diferencial es el tamano: el artefacto principal de despliegue ocupa 1,01 MB en formato ONNX con cuantizacion int8, con tan solo 804K parametros, y sintetiza audio mono a 24 kHz a partir de un vocabulario de 163 tokens de sonido.

El modelo esta pensado para inferencia en el dispositivo (CPU, navegador mediante onnxruntime-web y streaming incremental) y declara un rendimiento aproximado de 170 veces tiempo real sobre un hilo de CPU de Apple M4 Pro. Incluye dos voces de vietnamita septentrional (Mai Anh, femenina, y Minh Duc, masculina) y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial y redistribucion manteniendo los avisos de licencia.

Es relevante ahora porque demuestra que un TTS inteligible en un idioma de recursos medios puede caber en un megabyte y ejecutarse sin GPU, lo que habilita casos de uso embebidos y web que antes requerian modelos de decenas de megabytes o dictados de red. La contrapartida es una calidad acustica mas aspera que la de modelos mayores, segun declara el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis TTS con vocoder de ruido redisenado; arquitectura base heredada de Chotu-TTS v0.3 (arquitectura interna concreta no detallada en la model card) |
| Parametros totales | 804K |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (TTS; no aplica ventana de contexto de texto, sintetiza por streaming) |
| Tipos de cuantizacion | int8 (artefacto principal y variante int8 con tablas sin comprimir), fp32 sin cuantizar |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (dibinano.onnx, dibinano_int8.onnx, dibinano_fp32.onnx), pesos PyTorch para reentrenamiento (dibinano.pt), runtime JavaScript (dibinano.js) y tablas de audio/estado (mai-anh.bin, minh-duc.bin, config.json) |

## Arquitectura y entrenamiento

DibiNano reutiliza la arquitectura, el exportador y los pesos de partida de Chotu-TTS v0.3 (Apache-2.0). El autor indica que la parte de ruido del vocoder se rediseno para reducir la aspereza del audio resultante. El modelo operativo es un ONNX de 1,01 MB en int8, con una variante int8 de 1,29 MB (tablas embebidas sin comprimir) y una version fp32 de 3,69 MB. Se exporta tambien un runtime JavaScript de 15 KB para ejecucion en navegador.

El entrenamiento se realizo sobre 6,4 horas de voz sintetica generada con las voces predefinidas Mai Anh y Minh Duc de VieNeu-TTS v3 Turbo (Apache-2.0), que actua como modelo profesor. Las frases de entrenamiento provienen de Tatoeba (CC BY) y de Wikipedia en vietnamita (CC BY-SA), y no se redistribuyen. No se documentan en la informacion disponible el numero total de tokens de audio, la composicion exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se describe el detalle de la arquitectura mas alla de la referencia al modelo base.

## Capacidades

- Sintesis de voz en vietnamita con salida mono a 24 kHz y 163 tokens de sonido.
- Dos voces predefinidas: Mai Anh (femenina) y Minh Duc (masculina), ambas con acento septentrional y estilo de lectura de noticias.
- Streaming: el runtime permite emitir audio en fragmentos PCM float32 a medida que se sintetiza el texto.
- Ejecucion en dispositivo sin GPU: un unico hilo de CPU en Apple M4 Pro, con unos 170x tiempo real declarados.
- Ejecucion en navegador mediante onnxruntime-web y runtime JavaScript de 15 KB.
- API de linea de comandos y API de Python (`DibiNano`, metodos `save` y `stream`).
- Reentrenamiento o ajuste fino a partir de los pesos PyTorch incluidos (dibinano.pt).
- Reconoce un conjunto de decenas de palabras inglesas frecuentes mediante transcripcion predefinida.
- No dispone de tool calling, razonamiento multietapa, vision ni audio de entrada; es exclusivamente un modelo de texto a voz.

## Casos de uso

- Lectura de avisos y anuncios en aplicaciones moviles: el modelo cabe en 1 MB y funciona sin conexion en CPU, por lo que puede integrarse en apps que notifican cambios de estado, recordatorios o alertas sin depender de servicios en la nube.
- Accesibilidad web: mediante onnxruntime-web y el runtime JavaScript de 15 KB se puede leer en voz alta contenido dinamico directamente en el navegador, sin enviar texto a un servidor, lo que ayuda en escenarios de baja conectividad y reduce exposicion de datos.
- Sistemas de atencion al cliente con respuestas habladas breves: la sintesis de numeros y frases de confirmacion ("su pedido cuesta 2.500.000đ") es un uso directo, aunque el modelo solo cubre vietnamita.
- Locucion de contenido educativo y articulos en vietnamita: el estilo de lectura de noticias y el streaming permiten convertir articulos de Wikipedia o material didactico en audio progresivo con latencia muy baja.
- Dispositivos embebidos y prototipos con recursos limitados: al ejecutarse en un hilo de CPU y ocupar ~1 MB, es adecuado para terminales de punto de venta, kioscos o cajas de voz en equipos sin GPU.
- Generacion masiva de conjuntos de audio sintetico: la velocidad de 170x tiempo real permite producir grandes volumenes de clips en vietnamita para pruebas de reconocimiento de voz o augmentacion de datos.
- Integracion en pipelines de doblaje interno o prototipado de asistentes de voz donde la inteligibilidad prime sobre el naturalismo.

## Benchmarks y rendimiento

El autor publica una evaluacion de inteligibilidad sobre 120 frases, sintetizadas en un hilo de CPU de Apple M4 Pro y transcritas de vuelta con Whisper large-v3-turbo (23/12/2026). La metrica es CER (tasa de error de caracteres) y porcentaje de silabas correctas.

| Modelo | Tamano | CER | Silabas correctas | Velocidad |
|---|---:|---:|---:|---:|
| DibiNano | 1,0 MB | 1,66 % | 95,0 % | 170x |
| pocket-voices (vi) | 15 MB | 1,48 % | 95,8 % | 154x |
| Kokoro-Vietnamese-Lite | 9 MB + diccionario de 63 MB | 1,51 % | 95,2 % | 62x |
| TiHon | 0,4 MB | 4,99 % | 87,2 % | 130x (PyTorch) |
| VieNeu-TTS v3 Turbo (profesor) | no disponible | 1,89 % | 94,6 % | no disponible |

El propio autor advierte que la unica diferencia estadisticamente clara es frente a TiHon, que 80 de las 120 frases se preseleccionaron como bien leidas por el profesor (lo que favorece ligeramente a DibiNano) y que esta medicion evalua inteligibilidad, no naturalidad. No se han publicado resultados de benchmarks adicionales (MOS, WER, MMLU y similares) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU sin GPU: el autor reporta unos 170x tiempo real en un hilo de Apple M4 Pro; en CPUs menos potentes el margen sera menor, pero el modelo sigue siendo viable en tiempo real.
- VRAM estimada: no requiere GPU; el peso en int8 es de 1,01 MB, la variante int8 sin comprimir 1,29 MB y la fp32 3,69 MB, por lo que cabe sobradamente en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en la memoria de un telefono.
- GPU recomendadas: no se publican recomendaciones especificas; el caso de uso objetivo es CPU y navegador.
- Despliegue: ONNX Runtime (Python y web), onnxruntime-web en navegador, runtime JavaScript propio (dibinano.js), API CLI y Python del paquete `dibinano` instalable desde GitHub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 170x tiempo real en un hilo de CPU M4 Pro, con emision por streaming; el resto de datos de latencia no esta disponible.
- No probado en microcontroladores, segun el autor.

## Comparativa con modelos similares

| Modelo | Tamano | Parametros | CER (120 frases) | Velocidad | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| DibiNano | 1,0 MB | 804K | 1,66 % | 170x | Apache-2.0 | Hugging Face, GitHub, demo web |
| pocket-voices (vi) | 15 MB | no disponible | 1,48 % | 154x | no disponible en la informacion proporcionada | referenciado en la comparativa del autor |
| Kokoro-Vietnamese-Lite | 9 MB + 63 MB de diccionario | no disponible | 1,51 % | 62x | no disponible en la informacion proporcionada | referenciado en la comparativa del autor |
| TiHon | 0,4 MB | no disponible | 4,99 % | 130x (PyTorch) | no disponible en la informacion proporcionada | referenciado en la comparativa del autor |
| VieNeu-TTS v3 Turbo (profesor) | no disponible | no disponible | 1,89 % | no disponible | Apache-2.0 | Hugging Face |

La ventaja de DibiNano es la relacion tamano/inteligibilidad: iguala en CER a modelos de 9-15 MB con un peso 15 veces menor y una velocidad superior a los tres alternativos citados, aunque su naturalidad es inferior segun el autor.

## Limitaciones y advertencias

- Calidad acustica mas aspera que la de modelos mayores; el autor indica que el habla es menos suave.
- Solo procesa silabas vietnamitas; unas decenas de palabras inglesas frecuentes se transcriben premarcadas y el resto se omite.
- Una sola variante de acento y estilo: voz de lectura de noticias de vietnamita septentrional, sin control de emociones.
- No probado en microcontroladores.
- La evaluacion tiene sesgo favorable: 80 de las 120 frases se preseleccionaron como bien leidas por el modelo profesor, y la metrica mide inteligibilidad (CER via Whisper), no naturalidad.
- Riesgo de alucinacion acustica y errores de prosodia en texto fuera de dominio no medido; no hay datos de sesgos.
- Licencia Apache-2.0: el uso comercial esta permitido, pero deben conservarse los archivos `LICENSE` y `NOTICE` al redistribuir, y se heredan las obligaciones de atribucion de Chotu-TTS v0.3 (Apache-2.0) y de los datos de entrenamiento (Tatoeba CC BY, Wikipedia CC BY-SA, no redistribuidos).
- Uso prohibido por el autor para suplantar identidad o enganar a terceros.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y tamano reportado de 0,0 GB (redondeo), lo que sugiere un proyecto muy reciente y con poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhatbien99/dibinano
- Demo en navegador: https://dibivoice.com/dibinano
- Codigo fuente: https://github.com/nhatbien/dibinano
- Modelo base: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Modelo profesor (VieNeu-TTS v3 Turbo): https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Audio de ejemplo, voz Mai Anh: https://huggingface.co/nhatbien99/dibinano/resolve/main/sample-mai-anh-1.wav
- Audio de ejemplo, voz Minh Duc: https://huggingface.co/nhatbien99/dibinano/resolve/main/sample-minh-duc-1.wav

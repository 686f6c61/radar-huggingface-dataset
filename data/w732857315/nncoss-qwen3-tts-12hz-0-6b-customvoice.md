# w732857315/nncoss-Qwen3-TTS-12Hz-0.6B-CustomVoice

## Resumen

nncoss-Qwen3-TTS-12Hz-0.6B-CustomVoice es un paquete de inferencia del modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-CustomVoice de Alibaba Qwen, empaquetado por el desarrollador w732857315 para el motor nncoss. No se trata de un modelo nuevo ni de un fine-tuning: es una conversion del modelo original a un unico fichero `.nncoss` de 1,8 GB, con el talker (28 capas) y el predictor multi-codebook (5 capas) preconvertidos a INT8 (Q8_0 por bloques), mientras que la proyeccion de texto y el vocoder conservan su precision original.

El objetivo del paquete es permitir la sintesis de voz en CPU sin dependencias de Python, integrada en el motor nncoss (escrito en Rust) y utilizable desde sus interfaces de chat para leer respuestas en voz alta. El modelo base resuelve el problema de la generacion de audio hablado a partir de texto con hablantes predefinidos, con salida a 24 kHz mono y una frecuencia de trama de 12 Hz.

La relevancia de esta ficha es practica: documenta una via de despliegue ligera (CPU, sin Python, carga en ~2,7 s) de un TTS de 0,6B parametros, con licencia Apache 2.0 y soporte de chino e ingles. Es una opcion interesante para entornos con recursos limitados o para integraciones embebidas donde no se dispone de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en transformer con talker (28 capas) y predictor multi-codebook (5 capas); vocoder y proyeccion de texto en precision original |
| Parametros totales | 0,6B (segun nombre del modelo base); desglose por componente no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (Q8_0 por bloques) para talker y predictor; resto en precision original |
| Idiomas soportados | zh (chino), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.nncoss` (paquete unico, 1.785.280.832 bytes) |
| Frecuencia de trama | 12 Hz |
| Frecuencia de muestreo de salida | 24 kHz mono |
| SHA-256 del paquete | `0fa38d9e8546f44eb1d2875db9e69243e5438011201e00d1d73dad54416eac19` |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice emplea una arquitectura de sintesis de voz con un componente generativo principal (talker) de 28 capas y un predictor multi-codebook de 5 capas que produce los tokens de audio a 12 Hz. La salida de tokens se decodifica mediante un vocoder que genera la forma de onda final a 24 kHz. El paquete nncoss conserva la proyeccion de texto y el vocoder en su precision original, y solo cuantiza a INT8 el talker y el predictor.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card del paquete no detalla estos aspectos y remite a la model card original de Qwen para las capacidades y limitaciones. La innovacion tecnica destacable del paquete es la conversion determinista: a partir del directorio original se regenera un fichero `.nncoss` byte a byte identico, y la inferencia produce resultados (tokenizacion, forma de onda del vocoder, codigos INT8 y WAV) identicos a los de cargar el directorio original.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en chino e ingles.
- Hablantes predefinidos (custom voice): el paquete incluye los hablantes del modelo base; se pueden listar con `nncoss tts --list`.
- Salida de audio a 24 kHz mono en formato WAV.
- Reproduccion en streaming: `--play` sintetiza y reproduce simultaneamente (afplay en macOS; paplay, pw-play o aplay en Linux).
- Integracion en chat: el modo `nncoss chat --speak` lee en voz alta cada respuesta.
- Ejecucion en CPU sin Python ni GPU.
- No implementa control de tono mediante instrucciones en lenguaje natural (`instruct`).
- No incluye el codificador de voz, por lo que no soporta clonacion de voz con este paquete.
- No soporta WASM ni aceleracion GPU en la version documentada.

## Casos de uso

- Lectura de respuestas en asistentes conversacionales: el modo `nncoss chat --speak` permite que un chatbot local lea sus respuestas en voz alta, adecuado porque el paquete esta pensado para integrarse directamente en las interfaces de chat del motor nncoss.
- Sintesis de voz en entornos sin GPU: al ejecutarse solo en CPU con un pico de memoria de ~1,6 GB, es viable en portatiles y servidores modestos donde no hay acelerador disponible.
- Generacion de avisos y locuciones en ingles o chino: con `nncoss tts --speaker ryan --language english --out hello.wav` se generan ficheros WAV listos para usar en sistemas de megafonia o notificaciones.
- Prototipado rapido de interfaces de voz: la carga en ~2,7 s y la ausencia de dependencias de Python facilitan iterar sobre integraciones de voz en aplicaciones de escritorio.
- Reproduccion en streaming para experiencias de baja latencia: `--play` sintetiza y reproduce a la vez, util para asistentes que deben empezar a hablar antes de terminar la sintesis completa.
- Despliegue en pipelines de automatizacion en Rust: al integrarse en el CLI `nncoss`, se puede invocar desde scripts o servicios escritos en Rust sin capa de Python.
- Generacion de audio para pruebas y demos: la reproducibilidad byte a byte del paquete permite usar el mismo binario en distintos equipos con resultados identicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de rendimiento en CPU (i7-9750H, 12 hilos):

| Metrica | Valor |
|---|---|
| Tiempo de carga desde el paquete | ~2,7 s (frente a ~6 s desde el directorio de Hugging Face) |
| Memoria pico al sintetizar 5 s de audio | ~1,6 GB |
| Frames generados por el talker | ~14,5 fps (12,5 fps necesarios para tiempo real) |
| Factor de tiempo real (RTF) | ~1,3 (tiempo de computo / duracion del audio) |
| Fidelidad respecto al modelo original | Salida byte a byte identica |

## Requisitos de hardware

- Inferencia solo en CPU; no hay soporte GPU ni WASM en la version documentada.
- Memoria RAM estimada: ~1,6 GB de pico al sintetizar 5 s de audio en el equipo de referencia (i7-9750H, 12 hilos).
- Tamano en disco del paquete: 1,8 GB.
- No requiere GPU (A100, H100, RTX 4090 no aplican en esta implementacion).
- Despliegue mediante el CLI `nncoss` (compilado con `cargo build --release -p nncoss-cli`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: RTF ~1,3 en el hardware de referencia, es decir, ligeramente mas lento que tiempo real; el talker genera ~14,5 fps frente a los 12,5 fps necesarios.
- Requiere una version de nncoss del 2026-12-05 o posterior para cargar el formato `.nncoss`.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| nncoss-Qwen3-TTS-12Hz-0.6B-CustomVoice (este) | 0,6B | zh, en | `.nncoss`, CPU, sin Python | Apache 2.0 | INT8 en talker y predictor; solo hablantes predefinidos |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice (base) | 0,6B | zh, en | Directorio Hugging Face, requiere Python | Apache 2.0 | Precision original; carga ~6 s; incluye codificador de voz para clonacion |
| Otros TTS open source de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Solo admite hablantes predefinidos; no implementa control de estilo o tono mediante instrucciones en lenguaje natural (`instruct`).
- No incluye el codificador de voz, por lo que la clonacion de voz no esta disponible con este paquete.
- Solo funciona en CPU; no hay soporte GPU ni WASM.
- Requiere una version de nncoss igual o posterior al 2026-12-05.
- Idiomas limitados a chino e ingles; no se documenta soporte de castellano.
- Al ser una conversion del modelo base, hereda sus sesgos y su riesgo de alucinacion en la prosodia o pronunciacion; no se detallan sesgos concretos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base para condiciones adicionales.
- El rendimiento medido (RTF ~1,3) es ligeramente superior a tiempo real en el hardware de referencia; en equipos menos potentes puede no alcanzar la reproduccion en streaming fluida.
- El paquete no incluye documentacion sobre el dataset de entrenamiento ni sobre evaluaciones de calidad de voz (MOS u otras).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/w732857315/nncoss-Qwen3-TTS-12Hz-0.6B-CustomVoice
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Repositorio del motor nncoss: https://github.com/732857315/nncoss
- Documentacion del formato `.nncoss`: https://github.com/732857315/nncoss/blob/main/docs/format.md

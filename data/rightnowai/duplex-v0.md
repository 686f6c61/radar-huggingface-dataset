# RightNowAI/duplex-v0

## Resumen

RightNow Duplex v0 es un sistema de razonamiento de voz en modo full-duplex desarrollado por RightNow AI y publicado bajo licencia Apache-2.0. No es un modelo entrenado desde cero: es una capa de orquestacion de turnos y razonamiento sobre el modelo de voz abierto Step-Audio R1.1 de StepFun, combinado con el decodificador de audio Step-Audio 2 / Step-Audio-2-mini. El repositorio pesa 0,5 GB y se distribuye como pipeline `audio-to-audio`.

El problema que resuelve es el control de turnos en conversaciones habladas reales: detectar cuando el interlocutor ha terminado de hablar, permitir interrupciones y evitar silencios largos mientras el modelo razona. Para ello utiliza el propio modelo de voz como juez de fin de turno (una pregunta de si/no tras 240 ms de silencio), inicia una respuesta silenciosa que se retira si el usuario sigue hablando, y emite una frase corta de relleno mientras razona antes de dar la respuesta.

Es relevante porque los modelos de razonamiento de voz abiertos suelen funcionar sobre grabaciones cerradas (una pregunta, una respuesta), lo que no sirve para agentes de voz en produccion. Duplex v0 publica el codigo de la capa full-duplex, el servidor WebSocket y las metricas de evaluacion, de modo que una empresa puede desplegarlo en sus propias GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema full-duplex sobre Step-Audio R1.1 (modelo de voz) + decodificador Step-Audio 2 / Step-Audio-2-mini (token2wav) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoints del controlador opcional); pesos base de Step-Audio R1.1 y Step-Audio 2 descargados por separado |

## Arquitectura y entrenamiento

Duplex v0 no entrena un modelo nuevo: orquesta modelos existentes. El motor de razonamiento es Step-Audio R1.1 de StepFun, servido con la imagen vLLM publicada por StepFun; la sintesis de voz usa el decodificador de audio de Step-Audio 2 (o Step-Audio-2-mini) en su parte `token2wav`. Sobre esa pila, RightNow AI construye una capa de control de turnos que incluye: deteccion de fin de turno mediante una pregunta si/no al propio modelo de voz tras 240 ms de silencio (sin modelo adicional ni entrenamiento), inicio de respuesta silenciosa que se retira si el usuario continua hablando, razonamiento textual previo a la locucion (modo `--think-first`), frase de relleno mientras se razona (`--lead-in`, tras 1200 ms de silencio, maximo 300 tokens) e interrupcion tras 240 ms de voz del usuario.

Opcionalmente se puede cargar un controlador pequeno (encoder y controller en safetensors) entrenado para distinguir un "mm-hm" (backchannel) de una interrupcion real. El servidor expone un endpoint WebSocket (`ws://127.0.0.1:8765/ws`) que recibe frames de audio de 80 ms a 16 kHz, 16 bits, mono, y devuelve audio a 24 kHz junto con eventos de transcripcion.

## Capacidades

- Razonamiento sobre audio sin transcripcion intermedia (speech reasoning): el modelo piensa en texto y luego habla.
- Conversacion full-duplex con deteccion automatica de fin de turno (juez si/no tras 240 ms de silencio).
- Interrupcion por parte del usuario: 240 ms de voz detienen la respuesta en curso.
- Frase de relleno ("lead-in") mientras el modelo razona, para evitar silencios largos.
- Controlador opcional de backchannels para no confundir un "mm-hm" con una interrupcion.
- Salida de audio a 24 kHz y eventos de transcripcion por WebSocket.
- Soporte de modo sin razonamiento previo (configuracion por defecto del servidor) y con razonamiento (`--think-first`).
- Idioma: solo ingles.

## Casos de uso

- Agentes de voz en atencion al cliente: el endpoint WebSocket acepta audio en tiempo real y gestiona turnos, interrupciones y silencios, lo que permite conversaciones multi-turno naturales sin pulsar botones.
- Asistentes telefonicos o de call center desplegados en GPU propias: al liberarse bajo Apache-2.0 y ejecutarse sobre vLLM, una empresa puede alojarlo en su infraestructura sin depender de APIs externas.
- Razonamiento hablado sobre preguntas complejas: tareas de logica formal, conteo de objetos o acertijos (los ejemplos de la model card incluyen falacias formales, navegacion, conteo y "web of lies"), donde el modelo piensa antes de responder.
- Sistemas de accesibilidad para personas que necesitan interaccion por voz sin teclado ni pulsacion de botones.
- Evaluacion e investigacion en control de turnos: el repositorio incluye `eval/ws_client.py` y `tests/test_listen_think.py` para reproducir las metricas y probar la logica sin GPU.
- Integracion en asistentes de escritorio o moviles con microfono continuo: la deteccion de fin de turno y la retirada de respuestas ante interrupcion evitan que el asistente hable encima del usuario.
- Prototipado de agentes de voz multi-paso: la combinacion de razonamiento textual previo y locucion permite encadenar pasos de razonamiento antes de emitir la respuesta hablada.

## Benchmarks y rendimiento

Medido el 2026-11-30 sobre 100 preguntas de Big Bench Audio, con cuatro llamantes simultaneos por copia del modelo y una GPU por copia. Los tiempos se cuentan desde el final de la grabacion de la pregunta. La puntuacion usa un parser propio, no el juez del leaderboard, por lo que no es directamente comparable con cifras de leaderboard.

| Metrica | Resultado |
|---|---|
| Respuestas correctas (texto de la respuesta) | 96 de 100 |
| Respuestas correctas (audio transcrito con Whisper large-v3) | 86 de 100 |
| Primer audio tras terminar el llamante | mediana 1,0 s; percentil 90: 1,3 s |
| Respuesta completa tras terminar el llamante | mediana 9,2 s |
| Preguntas con falso inicio audible | 2 de 100 |
| Errores de palabra en la respuesta hablada (Whisper) | 1,4 % de 1.396 palabras |
| Mismo test sin razonamiento previo (puntuacion de texto) | 65 de 100 |

Controlador opcional, sobre dialogos sinteticos no vistos en entrenamiento:

| Metrica | Resultado |
|---|---|
| "Mm-hm" no tratado como interrupcion | 871 de 989 |
| Interrupcion detectada | 507 de 566 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; requiere ejecutar Step-Audio R1.1 en vLLM mas el decodificador Step-Audio 2 / Step-Audio-2-mini, lo que implica al menos una GPU con memoria suficiente para ambos (no se especifica el minimo).
- GPU recomendadas: no disponible; la evaluacion se hizo con una GPU por copia del modelo, sin indicar el modelo concreto.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: imagen vLLM publicada por StepFun (`serving/launch_vllm.sh`), servidor WebSocket propio (`python -m serving.server`) con flags `--reply-prefix`, `--think-first`, `--judge-prompt v1`, `--lead-in`, `--lead-in-after-ms 1200`, `--lead-in-max-tokens 300`, `--step-audio2-dir`, `--token2wav-dir` y `--prompt-wav`.
- Latencia y throughput: primer audio con mediana de 1,0 s y percentil 90 de 1,3 s; respuesta completa con mediana de 9,2 s; cuatro llamantes simultaneos por copia del modelo en la configuracion medida.
- Pruebas sin GPU: `python -m tests.test_listen_think` ejecuta la logica del endpoint contra un modelo falso.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RightNow Duplex v0 | Capa full-duplex sobre Step-Audio R1.1 | no disponible | no disponible | Si | Apache-2.0 | Hugging Face |
| Step-Audio R1.1 (StepFun) | Modelo de voz con razonamiento | no disponible | no disponible | No (una grabacion por turno) | no disponible | Hugging Face / vLLM |
| Step-Audio 2 / Step-Audio-2-mini | Modelo de audio y decodificador | no disponible | no disponible | No | no disponible | Hugging Face |

No se dispone de datos de benchmarks publicados para los modelos comparables en la informacion proporcionada, por lo que no se incluye comparacion numerica.

## Limitaciones y advertencias

- Solo soporta ingles; no hay indicacion de capacidades multilingues.
- La evaluacion usa un parser propio y no el juez del leaderboard, por lo que las cifras no son comparables con las de Big Bench Audio publicadas.
- La respuesta completa tarda una mediana de 9,2 s tras terminar el llamante; el "lead-in" mitiga el silencio pero no lo elimina.
- El controlador de backchannels es opcional y tiene tasas de error no triviales: 118 de 989 "mm-hm" tratados como interrupcion y 59 de 566 interrupciones no detectadas.
- Depende de pesos y de la imagen vLLM de terceros (StepFun); la licencia de esos componentes debe verificarse por separado antes de uso comercial.
- Es una version de vista previa ("v0") publicada por RightNow AI; no hay garantia de estabilidad de API ni de soporte a largo plazo.
- Riesgo de alucinacion en razonamiento hablado: no se han publicado tasas especificas mas alla de las 96/100 respuestas correctas en el conjunto evaluado.
- Los audios de ejemplo de la model card omiten tramos de silencio durante el razonamiento (hasta 4,6 s en uno de los casos), lo que debe tenerse en cuenta al interpretar las demos.

## Enlaces

- Hugging Face: https://huggingface.co/RightNowAI/duplex-v0
- Modelo base de voz: https://huggingface.co/stepfun-ai/Step-Audio-R1.1
- Decodificador de audio: https://huggingface.co/stepfun-ai/Step-Audio2
- Decodificador mini: https://huggingface.co/stepfun-ai/Step-Audio-2-mini
- Resultados detallados: RESULTS.md (en el repositorio de Hugging Face)
- Cliente de evaluacion: eval/ws_client.py (en el repositorio de Hugging Face)
- Prueba sin GPU: tests/test_listen_think.py (en el repositorio de Hugging Face)

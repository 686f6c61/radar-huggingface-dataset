# RightNowAI/duplex-v0

## Resumen

RightNow Duplex v0 es un sistema de razonamiento sobre voz en modo full-duplex publicado por RightNow AI bajo licencia Apache-2.0. No es un modelo entrenado desde cero: es una capa de orquestación y control construida sobre el modelo abierto Step-Audio R1.1 de StepFun, junto con el decodificador de audio Step-Audio 2. Su objetivo es convertir un modelo de razonamiento sobre audio que procesa grabaciones cerradas en un agente de voz conversacional capaz de detectar el final del turno, permitir interrupciones y razonar antes de responder sin dejar silencios largos.

El problema que aborda es concreto: los modelos de razonamiento sobre voz responden a una locución terminada, pero una conversación real exige saber cuándo ha terminado el interlocutor, tolerar que este interrumpa y gestionar la latencia del razonamiento. Duplex v0 resuelve esto con detección de fin de turno basada en el propio modelo de voz (240 ms de silencio y una pregunta de sí/no de un token), una respuesta que arranca en silencio y se retira si el usuario sigue hablando, y una frase de relleno ("lead-in") que cubre el tiempo de razonamiento.

La relevancia actual radica en que es una implementación abierta y autoalojable de voz full-duplex con razonamiento, publicada como preview (v0) con métricas propias sobre Big Bench Audio: 96 de 100 respuestas correctas en texto, 1,0 s de mediana hasta el primer audio tras el fin de la pregunta y una tasa de falsos arranques de 2 sobre 100. El repositorio ocupa 0,5 GB porque contiene el código de servicio y los pesos del controlador opcional, no los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema full-duplex sobre Step-Audio R1.1 (modelo de razonamiento sobre audio de StepFun) con decodificador Step-Audio 2; controlador opcional para backchannels |
| Parametros totales | no disponible (depende de los pesos base Step-Audio R1.1, no publicados en esta ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors para el controlador opcional (encoder.safetensors, controller.safetensors); los pesos del modelo base se obtienen por separado de stepfun-ai/Step-Audio-R1.1 y stepfun-ai/Step-Audio2 |

## Arquitectura y entrenamiento

Duplex v0 no entrena un modelo de voz nuevo, sino que envuelve Step-Audio R1.1 en un endpoint de servicio (WebSocket) que gestiona el ciclo de turno. La detección de fin de turno se delega al propio modelo de voz: tras 240 ms de silencio se le formula una pregunta de sí/no y responde con un único token, sin modelo adicional ni entrenamiento específico. La respuesta se inicia de forma silenciosa y, si el usuario continúa hablando, se retira antes de que llegue a sonar. El razonamiento se produce primero como texto y la locución incorpora ese razonamiento ya resuelto; mientras tanto, el sistema emite una frase corta de relleno (por ejemplo, "Let me check if the argument is valid") para cubrir el tiempo de cómputo. La interrupción se dispara con 240 ms de habla del usuario, y un controlador opcional (encoder y controller en safetensors) distingue un "mm-hm" de una interrupción real. El pipeline de audio trabaja con tramas de 80 ms a 16 kHz mono en la entrada y devuelve audio a 24 kHz junto con eventos de transcripción.

Los datos de entrenamiento del modelo base no se detallan en la información disponible. El controlador opcional sí se evaluó sobre diálogos sintéticos retenidos con voces y escenarios no vistos en entrenamiento, lo que indica que ese componente concreto fue entrenado, aunque no se especifican el volumen ni la composición del dataset. Tampoco se documentan fases de RLHF o DPO en esta ficha.

## Capacidades

- Razonamiento sobre audio sin transcripción intermedia: el modelo razona directamente sobre la señal de voz y mantiene el hilo de la conversación.
- Voz a voz (audio-to-audio) en tiempo real mediante una conexión WebSocket persistente, sin pulsar para hablar.
- Detección de fin de turno basada en el propio modelo de voz tras 240 ms de silencio.
- Interrupción por parte del usuario: 240 ms de habla detienen la respuesta en curso.
- Respuesta con razonamiento previo: primero genera el razonamiento como texto y después lo verbaliza.
- Frases de relleno configurables (lead-in) para cubrir el tiempo de razonamiento, con umbral ajustable (por defecto 1,2 s de silencio).
- Controlador opcional de backchannels que distingue un "mm-hm" de una interrupción real.
- Salida de audio a 24 kHz acompañada de eventos de transcripción.
- Soporte de modo de prueba sin GPU contra un modelo simulado (tests.test_listen_think).

## Casos de uso

- Agentes de voz para atención al cliente: el sistema mantiene una conexión de audio continua, detecta cuándo termina de hablar el cliente y permite que este interrumpa, lo que encaja en conversaciones multi-turno donde el usuario corrige o añade información a mitad de respuesta.
- Asistentes telefónicos autoalojados: al ejecutarse sobre GPUs propias con licencia Apache-2.0, una empresa puede desplegarlo en su infraestructura sin enviar audio de clientes a terceros.
- Razonamiento hablado sobre problemas concretos: preguntas del tipo "¿es válido este argumento?", "¿vuelvo al punto de partida?" o "¿cuántos hay?" se resuelven razonando sobre el audio y verbalizando la conclusión, con una tasa de acierto en texto de 96 sobre 100 en la evaluación del autor.
- Tutoría o asistencia interactiva por voz: la frase de relleno mantiene la sensación de conversación mientras el modelo razona, evitando silencios de varios segundos que rompen la experiencia.
- Sistemas de accesibilidad: interfaces por voz para usuarios que necesitan conversación natural con interrupciones, sin botones de push-to-talk.
- Evaluación e investigación en voz full-duplex: el código de servicio, el cliente WebSocket de evaluación (eval/ws_client.py) y el modo de prueba sin GPU permiten reproducir y auditar el comportamiento de turno sin desplegar los pesos completos.
- Integración en pipelines de agentes de voz existentes: el endpoint expone eventos de transcripción y audio, lo que facilita conectarlo a lógica de negocio o a un orquestador de herramientas externo.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos el 2026-11-30 sobre 100 preguntas de Big Bench Audio, con cuatro llamantes simultáneos por copia del modelo y una GPU por copia. El autor advierte que la puntuación usa su propio parser, no el juez del leaderboard, por lo que no son comparables con cifras de leaderboard.

| Métrica | Resultado |
|---|---|
| Respuestas correctas leídas del texto de la respuesta | 96 de 100 |
| Respuestas correctas transcritas con Whisper large-v3 | 86 de 100 |
| Primer audio tras el fin de la pregunta | mediana 1,0 s; percentil 90 1,3 s |
| Respuesta completa tras el fin de la pregunta | mediana 9,2 s |
| Preguntas con falso arranque audible | 2 de 100 |
| Errores de palabra en la respuesta hablada (Whisper) | 1,4 % de 1.396 palabras |
| Misma prueba sin razonamiento previo (puntuación en texto) | 65 de 100 |

Controlador opcional, sobre diálogos sintéticos retenidos:

| Métrica | Resultado |
|---|---|
| "Mm-hm" no tratado como interrupción | 871 de 989 |
| Interrupción detectada | 507 de 566 |

## Requisitos de hardware

- GPU dedicada obligatoria para el servicio real: el autor indica una GPU por copia del modelo y cuatro llamantes simultáneos por copia en la configuración medida; no se especifica el modelo de GPU empleado.
- Los pesos base necesarios (Step-Audio R1.1 y el decodificador Step-Audio 2 / Step-Audio-2-mini) se descargan por separado y no están incluidos en el repositorio de 0,5 GB.
- Despliegue mediante la imagen vLLM publicada por StepFun, lanzada con el script serving/launch_vllm.sh.
- Endpoint de servicio propio: python -m serving.server con los flags de configuración medidos (--reply-prefix, --think-first, --judge-prompt v1, --lead-in, --lead-in-after-ms 1200, --lead-in-max-tokens 300).
- Cliente de prueba completo en eval/ws_client.py; protocolo WebSocket en ws://127.0.0.1:8765/ws con mensajes session.start y tramas de 80 ms a 16 kHz 16-bit mono.
- Modo sin GPU para validar la lógica del endpoint contra un modelo simulado: python -m tests.test_listen_think.
- VRAM estimada, GPUs consumer compatibles, latencia y throughput fuera de la configuración medida: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Full-duplex | Razonamiento sobre audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RightNow Duplex v0 | Capa de servicio sobre Step-Audio R1.1 | Sí (detección de turno e interrupción) | Sí, razonamiento previo a la locución | Apache-2.0 | Hugging Face, autoalojado |
| Step-Audio R1.1 (StepFun) | Modelo base de razonamiento sobre audio | No por sí solo (responde a grabaciones cerradas) | Sí | no disponible en esta ficha | Pesos publicados en stepfun-ai/Step-Audio-R1.1 |
| Step-Audio 2 / Step-Audio-2-mini (StepFun) | Decodificador de audio | No aplica (componente de decodificación) | No | no disponible en esta ficha | Pesos publicados en stepfun-ai/Step-Audio2 |

No se dispone de datos de benchmarks comparables entre estos sistemas en la información proporcionada, y el propio autor advierte que sus cifras no son equiparables a las de un leaderboard.

## Limitaciones y advertencias

- Es una versión preview (v0); el autor no garantiza estabilidad de API ni de comportamiento entre versiones.
- Solo soporta inglés según la model card; no hay evidencia de capacidades multilingües.
- Las métricas son autoinformadas con un parser propio y no son comparables con las de leaderboards públicos.
- La latencia hasta la respuesta completa es alta: mediana de 9,2 s desde el fin de la pregunta, cubierta con frases de relleno que pueden resultar artificiales en algunos contextos.
- La transcripción de la propia respuesta con Whisper baja el acierto de 96 a 86 sobre 100, lo que indica pérdida de inteligibilidad en la síntesis.
- El controlador de backchannels tiene una tasa de detección de interrupciones de 507 sobre 566, es decir, deja pasar interrupciones reales en aproximadamente un 10 % de los casos.
- Depende de pesos de terceros (Step-Audio R1.1 y Step-Audio 2) cuyas condiciones de licencia deben verificarse por separado antes de un uso comercial, aunque el código de Duplex sea Apache-2.0.
- Requiere GPU dedicada y una imagen vLLM concreta; no se documenta despliegue en CPU ni en GPUs consumer.
- Riesgo de alucinación inherente al modelo base de razonamiento sobre audio; no se han publicado evaluaciones específicas de sesgos.
- Los umbrales de turno (240 ms de silencio, 1,2 s para el lead-in) están fijados por configuración y pueden no adaptarse bien a hablantes con pausas largas o ritmos rápidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RightNowAI/duplex-v0
- Resultados detallados: https://huggingface.co/RightNowAI/duplex-v0/blob/main/RESULTS.md
- Modelo base Step-Audio R1.1: https://huggingface.co/stepfun-ai/Step-Audio-R1.1
- Decodificador Step-Audio 2: https://huggingface.co/stepfun-ai/Step-Audio2
- Decodificador Step-Audio 2 mini: https://huggingface.co/stepfun-ai/Step-Audio-2-mini
- Muestras de audio: https://huggingface.co/RightNowAI/duplex-v0/tree/main/samples
- Imágenes explicativas: https://huggingface.co/RightNowAI/duplex-v0/tree/main/images

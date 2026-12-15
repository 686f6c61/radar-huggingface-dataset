# s4piru/saplex-ja

## Resumen

saplex-ja es un modelo de dialogo hablado en japones con arquitectura full-duplex, desarrollado por el autor independiente s4piru. El modelo permite que un agente mantenga una conversacion oral en tiempo real: escucha al usuario, decide cuando hablar, cuando callar, cuando ceder el turno y cuando tomarlo, sin depender de un sistema externo de deteccion de turno. Tecnicamente se compone de un "thinker" congelado basado en Qwen3-Omni-30B-A3B-Instruct que procesa la entrada de audio y emite un token por cada trama de 80 ms, y un "talker" inicializado desde LLM-jp-Moshi-v1 que vocaliza esos tokens mediante el codec Mimi de Kyutai con tres tramas de retraso.

El modelo se presenta explicitamente como una demo de investigacion y no como un producto. Su relevancia radica en que implementa una aproximacion novedosa al dialogo hablado full-duplex (segun el articulo "An LLM Is All You Need", arXiv:2611.14774) sobre un modelo omni-modal grande, con un oido en streaming destilado del codificador de audio de Qwen3-Omni y un modo "smart" opcional que delega respuestas a una cabeza LoRA separada. El repositorio ocupa 3,0 GB e incluye solo las partes entrenadas; las bases congeladas (Qwen3-Omni, LLM-jp-Moshi-v1 y Mimi) deben descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Thinker basado en Qwen3-Omni-30B-A3B-Instruct (MoE, congelado) + talker inicializado desde LLM-jp-Moshi-v1 + codec Mimi; oido en streaming destilado del codificador de audio de Qwen3-Omni |
| Parametros totales | No disponible (el repo contiene 1,46 GB de thinker y 93 MB de talker; las bases congeladas no se incluyen) |
| Parametros activos | No disponible (la base Qwen3-Omni-30B-A3B indica 30B totales y 3B activos, pero el modelo final no reporta el dato) |
| Longitud de contexto | No disponible; sesiones de audio de hasta 180 s, trama de 80 ms |
| Tipos de cuantizacion | No disponible (pesos en PyTorch pickle y safetensors; no se mencionan GGUF ni cuantizaciones) |
| Idiomas soportados | Japones (ja) unicamente |
| Licencia | Apache-2.0 (con caveats sobre los datos de entrenamiento) |
| Formato de pesos | PyTorch pickle (`model.pt`, `pack.pt`) y safetensors (`model.safetensors` del talker) |

## Arquitectura y entrenamiento

El sistema sigue un esquema thinker-talker. El thinker es un Qwen3-Omni-30B-A3B-Instruct congelado al que se le anaden partes entrenadas: un oido en streaming (estudiante destilado del codificador de audio de Qwen3-Omni, segun arXiv:2610.17124, etapa I), una LoRA, filas de tokens de temporizacion y la proyeccion de los dos canales. El thinker emite un token por cada trama de 80 ms que codifica habla, pausa, cesion o toma de turno. El talker, inicializado desde LLM-jp-Moshi-v1, vocaliza esos tokens con el codec Mimi con tres tramas de retraso. Existe un modo "smart" con una cabeza LoRA D3 que delega respuestas a una cabeza separada (idea inspirada en KAME, arXiv:2510.02327).

El entrenamiento se realizo en etapas secuenciales. Los datos sinteticos propios (textos de Qwen3-Omni-30B-A3B-Instruct y Gemma 4 31B, voz de Qwen3-TTS con una voz de agente disenada y 200 voces de usuario, verificados con Qwen3-ASR y Qwen3-ForcedAligner) entrenaron la LoRA del thinker, las filas de tokens, la proyeccion de canales, la LoRA de la cabeza y el talker (239 h del lado del agente y frases de cobertura). Se usaron ademas Common Voice Japanese 27.0 (CC0), ReazonSpeech medium (CDLA-Sharing-1.0, uso limitado al articulo 30-4 de la ley japonesa de derechos de autor) y J-CHAT (CC BY-NC 4.0, mismo limite legal) para el oido en streaming (400 h de ventanas de destilacion) y para el lado del usuario en varias etapas. El talker se entreno exclusivamente con voz sintetica propia; voces reales nunca entrenaron el talker (decision 0085). Basis Conversations 1500 se probo y descarto (decision 0151) y Emilia nunca se uso.

## Capacidades

- Dialogo hablado full-duplex en japones: el modelo escucha y decide por si mismo cuando hablar, pausar, ceder el turno o tomarlo, emitiendo un token por trama de 80 ms.
- Entrada y salida de audio (pipeline audio-to-audio), mono a 24 kHz, con tramas de 80 ms y sesiones de hasta 180 s.
- Modo "fast" (cabeza desactivada) y modo "smart" (cabeza D3 activada) que delega respuestas a una cabeza LoRA separada.
- Oido en streaming propio, destilado del codificador de audio de Qwen3-Omni, que sustituye al adaptador de codigo Mimi del articulo original.
- Vocalizacion mediante el codec Mimi de Kyutai con tres tramas de latencia.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision ni generacion de codigo en la informacion disponible.

## Casos de uso

- Demostracion de investigacion en dialogo hablado full-duplex: el modelo sirve para reproducir el experimento de "An LLM Is All You Need" con un thinker Qwen3-Omni congelado y un talker Mimi, permitiendo estudiar la toma de turno sin detector externo.
- Prototipado de asistentes de voz en japones: con sesiones de hasta 180 s y tramas de 80 ms, puede integrarse en un bucle de audio en tiempo real para evaluar latencia y naturalidad de la cesion de turno.
- Evaluacion de tecnicas de destilacion de oido en streaming: el oido estudiante destilado del codificador de Qwen3-Omni permite comparar su rendimiento frente al adaptador Mimi original en tareas de comprension de audio.
- Estudio del modo "smart" frente al modo "fast": la cabeza D3 separada permite medir el efecto de delegar respuestas en la calidad y la latencia de la conversacion (por ejemplo, 172/200 frente a 181/200 respuestas en Common Voice sellado).
- Generacion de datos sinteticos de dialogo hablado: el pipeline de voces disenadas con Qwen3-TTS y verificacion con Qwen3-ASR/ForcedAligner puede reutilizarse para crear corpus de dialogo en japones.
- Investigacion sobre politicas de turno en agentes de voz: las decisiones de hablar, pausar, ceder o tomar turno emitidas por el thinker son un objeto de estudio directo para disenar heuristicas de turn-taking.

## Benchmarks y rendimiento

Datos de la Gate 4 de la release (conjuntos sellados leidos una vez; head off = modo fast, head on = modo smart):

| Medida (conjunto) | Head off | Head on |
|---|---|---|
| E11 turnos respondidos, peor turno; p50 de respuesta (voces disenadas selladas) | 0,925; 0,72 s | 0,925; 0,72 s |
| E11 respondidos (Common Voice sellado, con items de medida) | 172/200 (0,860) | 181/200 (0,905) |
| E3 turnos tomados por detras del usuario | No disponible (dato truncado en la informacion) | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que ninguna persona humana escucho las respuestas del modelo: todas las cifras las puntua codigo o un segundo reconocedor (issue #51).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor indica que la ejecucion de referencia usa una H200 en Modal con tres comandos (descargar modelos base, traer estos ficheros y conversar con un WAV).
- GPU recomendadas: H200 (entorno de referencia del autor). No se documentan otras GPU.
- Cabe en GPU consumer: no disponible; el thinker se basa en Qwen3-Omni-30B-A3B-Instruct congelado, por lo que el requisito real depende de la base completa, no solo de los 1,46 GB de partes entrenadas.
- Opciones de despliegue: el codigo de inferencia propio del autor (repositorio GitHub con el submodulo `third_party/awaken`, ambos Apache-2.0); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de respuesta de 0,72 s en el peor turno de E11 con voces disenadas selladas; tres tramas de retraso entre thinker y talker (240 ms a 80 ms por trama). No se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saplex-ja | No disponible (base Qwen3-Omni-30B-A3B + talker Moshi) | Sesiones de hasta 180 s, trama de 80 ms | 0,925 turnos respondidos; p50 0,72 s; 172-181/200 en Common Voice | Apache-2.0 (con caveats de datos) | Hugging Face (0 descargas, 0 likes) |
| Qwen3-Omni-30B-A3B-Instruct | 30B totales, 3B activos | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Hugging Face (Qwen) |
| LLM-jp-Moshi-v1 | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Hugging Face (LLM-jp) |
| Mimi (codec) | No disponible en esta ficha | No aplica (codec de audio) | No disponible en esta ficha | CC BY 4.0 | Repositorio de Kyutai |

No se dispone de datos comparativos de benchmarks entre saplex-ja y alternativas de dialogo hablado full-duplex en japones en la informacion proporcionada.

## Limitaciones y advertencias

- Es una demo de investigacion, no un producto: el autor lo declara explicitamente y advierte que ninguna persona humana escucho las respuestas; todas las metricas son automaticas.
- Solo japones: no hay soporte documentado de otros idiomas.
- Sesiones limitadas a 180 s de audio y tramas de 80 ms; no se documenta contexto de texto largo.
- Riesgo de alucinacion y de errores de reconocimiento no cuantificado en la informacion disponible; la evaluacion se apoya en un segundo reconocedor, no en juicio humano.
- Licencia Apache-2.0 solo "en lo que respecta a los derechos propios de los autores": los datos de entrenamiento incluyen ReazonSpeech (CDLA-Sharing-1.0, uso limitado al articulo 30-4 de la ley japonesa) y J-CHAT (CC BY-NC 4.0, mismo limite), por lo que el uso comercial de los pesos queda bajo responsabilidad del usuario. Los autores no son abogados.
- `model.pt` y `pack.pt` son pickles de PyTorch que pueden ejecutar codigo al cargarse: deben cargarse solo mediante el codigo del repositorio y solo desde el repositorio.
- Las bases congeladas (Qwen3-Omni-30B-A3B-Instruct, LLM-jp-Moshi-v1, Mimi) no estan incluidas y deben obtenerse de sus repositorios originales.
- El talker se entreno solo con voz sintetica disenada; no se ha validado con voces reales.
- Sin descargas ni likes en Hugging Face en el momento de la consulta; ecosistema de soporte muy limitado.
- No se documentan capacidades de tool calling, agentes ni vision en este modelo concreto.

## Enlaces

- Hugging Face: https://huggingface.co/s4piru/saplex-ja
- Codigo: https://github.com/s4piru/saplex-ja (Apache-2.0)
- Submodulo de inferencia: `third_party/awaken` (Apache-2.0)
- Articulo "An LLM Is All You Need": arXiv:2611.14774
- Articulo del oido en streaming: arXiv:2610.17124
- Articulo KAME: arXiv:2510.02327
- Articulo J-CHAT: arXiv:2407.15828
- Modelo base thinker: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Modelo base talker: https://huggingface.co/llm-jp/llm-jp-moshi-v1
- Codec Mimi (Kyutai): no disponible el enlace exacto en la informacion proporcionada

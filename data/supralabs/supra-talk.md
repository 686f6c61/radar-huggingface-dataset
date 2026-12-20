# SupraLabs/Supra-Talk

## Resumen
Supra-Talk es un modelo de voz a voz (speech-to-speech) en tiempo real desarrollado por SupraLabs, disenado para conversacion duplex interrumpible en dispositivos de borde (edge devices). Se distribuye como un ensamblaje de componentes: un encoder de Whisper-small.en para la entrada de audio a 16 kHz, un backbone de lenguaje SmolLM2-360M-Instruct compartido entre dos pasadas de decodificacion, un detector de turno Silero VAD y un sintetizador SupraTTS-1.0-Preview a 24 kHz. El modelo completo ocupa 477.504.982 valores (parametros y buffers), con un peso en disco de aproximadamente 1,8 GB.

Su relevancia radica en que propone una arquitectura duplex real: el microfono permanece activo durante la reproduccion y el controlador detiene la respuesta en curso cuando el usuario vuelve a hablar, con un tiempo de parada de 180 ms en el percentil 95. La version publica utiliza pesos abiertos de terceros (Whisper, SmolLM2, Silero) junto con SupraTTS propio; la version interna de SupraLabs sustituye esos componentes por modelos propietarios.

El proyecto se publica bajo licencia Apache 2.0, con soporte unicamente para ingles y un pipeline de audio-a-audio orientado a asistentes de voz offline en Windows con GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline modular duplex: Silero VAD + encoder Whisper-small.en + proyector de voz + SmolLM2-360M-Instruct compartido (adaptador de escucha y adaptador de respuesta) + SupraTTS-1.0-Preview |
| Parametros totales | 477.504.982 valores (incluye parametros y buffers) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en tokens; memoria conversacional de hasta seis intercambios recientes en RAM, con caducidad tras diez minutos de inactividad |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, ONNX |
| Tamano del repositorio | 1,8 GB |
| Entrada de audio | 16 kHz mono (encoder Whisper-small.en) |
| Salida de audio | 24 kHz mono (SupraTTS-1.0-Preview) |
| Deteccion de turno | Silero VAD, 100 ms de inicio de habla y 400 ms de silencio por defecto |
| Entorno probado | Windows desktop, NVIDIA RTX 3090, PyTorch y CUDA 12.6 |

Desglose de los 477.504.982 valores:

| Componente | Valores |
|---|---:|
| Modelo de lenguaje compartido, encoder de voz, proyector, adaptadores y estado central | 475.176.288 |
| Redes de duracion, acustica y decoder de SupraTTS | 1.031.754 |
| Archivo de respaldo de pronunciacion | 751.552 |
| Constantes del detector Silero | 545.288 |
| Correccion de inclinacion mel | 100 |
| Total | 477.504.982 |

## Arquitectura y entrenamiento
El flujo de inferencia es el siguiente: microfono, Silero VAD, encoder de Whisper, proyector de voz, SmolLM2 con adaptador de escucha, transcripcion mas turnos recientes, SmolLM2 con adaptador de respuesta, SupraTTS y reproduccion. El backbone de lenguaje SmolLM2-360M-Instruct se comparte entre las dos pasadas de decodificacion (escucha y respuesta), lo que reduce el numero de parametros unicos del sistema. El microfono sigue activo durante la reproduccion; al detectar nueva voz, el controlador detiene la respuesta y cancela cualquier respuesta pendiente. La generacion comienza tras el fin del turno del usuario.

El modelo mantiene una transcripcion de texto interna, por lo que un nombre mal reconocido puede propagarse a la siguiente respuesta. SupraLabs indica que el pipeline y las estrategias exactas de entrenamiento se mantienen internos por el momento, aunque podrian publicarse en una version futura. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La model card menciona un pipeline de datos propietario que permitio adaptar los modelos existentes para operar en conjunto y mantener eficacia relativa a su tamano en condiciones no ideales.

## Capacidades
- Conversacion de voz a voz duplex en tiempo real, con interrupcion durante la reproduccion.
- Deteccion de turno mediante Silero VAD con umbrales configurables de inicio de habla (100 ms) y silencio (400 ms).
- Memoria conversacional en RAM de hasta seis intercambios recientes (maximo configurable de diez), con caducidad tras diez minutos de inactividad.
- Generacion de respuestas habladas en ingles a 24 kHz mono.
- Funcionamiento completamente offline una vez instalado el entorno.
- Control de dispositivos de entrada y salida de audio, seleccion de GPU y duracion de sesion mediante opciones de linea de comandos.
- Modo de verificacion de pesos contra un manifiesto (`weights.json`) y modo de comprobacion sin abrir dispositivos de audio.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni otros idiomas distintos del ingles.

## Casos de uso
- Asistente de voz local en escritorio: el modelo gestiona conversaciones multi-turno con interrupciones gracias a su memoria de seis intercambios y a la deteccion de turno por VAD, sin depender de la nube.
- Atencion al cliente en kioscos o terminales: la capacidad duplex permite que el usuario interrumpa una respuesta larga, algo habitual en consultas de informacion.
- Automatizacion de tareas por voz en entornos sin conectividad: al ejecutarse offline tras la instalacion, encaja en entornos industriales o aislados donde no se permite enviar audio a servicios externos.
- Prototipado de interfaces conversacionales: el pipeline modular (Whisper + SmolLM2 + SupraTTS) permite sustituir componentes individuales para experimentar con distintos encoders o sintetizadores.
- Pruebas de investigacion sobre modelos duplex: sirve como referencia reproducible de un sistema interrumpible con pesos abiertos y metricas de parada de reproduccion publicadas (180 ms p95).
- Asistencia por voz en estaciones de trabajo con GPU dedicada: la seleccion de GPU y de dispositivos de audio por linea de comandos facilita el despliegue en maquinas con varias tarjetas.
- Evaluacion de latencia y calidad en condiciones no ideales: el autor declara que el modelo mantiene eficacia relativa a su tamano en entornos no ideales, lo que permite usarlo como banco de pruebas de robustez acustica.

## Benchmarks y rendimiento

| Comprobacion | Resultado | Build |
|---|---:|---|
| Pregunta hablada sintetica hasta respuesta hablada | 1/1 correcta | release |
| Sondas de seguimiento en texto | 30/30 correctas | internal |
| Conversaciones de texto retenidas | 286/288 correctas | internal |
| Seguimientos hablados con interrupciones | 4/6 correctos | internal |
| Tiempo de parada de reproduccion durante interrupciones | 180 ms p95 | internal |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el repositorio pesa 1,8 GB y el modelo tiene 477,5 millones de valores, por lo que la inferencia en BF16 requiere del orden de 1 GB de pesos mas el estado de activaciones y el runtime de audio.
- GPU recomendadas: el autor indica una GPU NVIDIA con soporte BF16, es decir, GeForce RTX 30 series o superior. Entorno probado: NVIDIA RTX 3090.
- Compatibilidad con GPU de consumo: si, segun el requisito de BF16 (RTX 30 series o posterior).
- Requisitos de sistema: Windows 10 u 11 de 64 bits, driver NVIDIA reciente compatible con CUDA 12.6, microfono y, opcionalmente, auriculares para evitar que el asistente se escuche a si mismo.
- Opciones de despliegue: el release incluye scripts `Supra-Talk.cmd` y `Setup.cmd` que instalan Python 3.11 y dependencias en un directorio `.runtime` (unos 2,5 GiB de descargas). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempo de parada de reproduccion de 180 ms p95 durante interrupciones; no se publican cifras de throughput ni de latencia extremo a extremo.
- Opciones de sesion relevantes: `-Gpu N`, `-Seconds` (por defecto 600 s), `-HistoryTurns` (por defecto 6, maximo 10), `-Eager` para omitir CUDA graphs, `-CheckOnly` y `-Verify`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supra-Talk | 477,5 M valores totales (backbone SmolLM2-360M) | Memoria de 6 intercambios | Voz a voz duplex con interrupcion | Apache 2.0 | Hugging Face, release para Windows |
| Whisper-small.en (componente) | 244 M aprox. | No aplica (ASR) | Reconocimiento de voz | MIT (modelo de OpenAI) | Abierto |
| SmolLM2-360M-Instruct (componente) | 360 M | No disponible en esta ficha | Generacion de texto | Apache 2.0 | Abierto |
| Silero VAD (componente) | No disponible | No aplica | Deteccion de actividad de voz | No disponible | Abierto |

No se dispone de datos comparativos de rendimiento frente a otros sistemas duplex de voz a voz en la informacion proporcionada.

## Limitaciones y advertencias
- Solo soporta ingles; el autor declara explicitamente que no funciona eficazmente con otros idiomas.
- Problemas documentados con la audicion y pronunciacion correcta de nombres.
- La transcripcion interna puede propagar errores: un nombre mal reconocido puede arrastrarse a respuestas posteriores.
- Riesgo de alucinacion no cuantificado; las evaluaciones publicadas son de seguimiento de conversacion, no de veracidad factual.
- La memoria conversacional esta limitada a seis intercambios por defecto (maximo diez) y caduca tras diez minutos de inactividad.
- La version publica sustituye los modelos propietarios internos por pesos abiertos de terceros (Whisper, SmolLM2, Silero); el rendimiento puede diferir de la version interna.
- El pipeline y las estrategias de entrenamiento no se han publicado, lo que limita la reproducibilidad.
- Requiere Windows de 64 bits y GPU NVIDIA con BF16; no se documenta soporte para Linux, macOS ni CPU.
- El uso de auriculares se recomienda para evitar que el asistente se escuche a si mismo; sin ellos, la calidad puede degradarse.
- La licencia Apache 2.0 permite uso comercial, pero los componentes de terceros incluidos pueden tener condiciones propias que conviene revisar.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy temprana y poca validacion externa.

## Enlaces
- Hugging Face: https://huggingface.co/SupraLabs/Supra-Talk
- Archivo de audio de ejemplo: preview.wav (referenciado en la model card del repositorio)
- Registro de ejecucion: check.log (referenciado en la model card del repositorio)
- Manifiesto de pesos: weights.json (referenciado en la model card del repositorio)

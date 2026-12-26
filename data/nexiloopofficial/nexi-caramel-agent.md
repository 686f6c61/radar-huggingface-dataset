# nexiloopofficial/NEXI-Caramel-Agent

## Resumen

NEXI-Caramel-Agent es un agente de voz local desarrollado por nexiloopofficial, publicado en Hugging Face el 23 de diciembre de 2026. No es un modelo de pesos unicos, sino un pipeline completo de voz ejecutable en CPU y disenado para Windows x64 (con soporte de Linux y macOS), que encadena microfono, Silero VAD, faster-whisper tiny.en en int8, un LLM Qwen2.5 Instruct cuantizado Q4_K_M y sintesis de voz con Piper. El repositorio ocupa la categoria text-to-speech en el pipeline de Hugging Face, pero su contenido real es un agente conversacional de turnos con interrupcion.

El problema que resuelve es el de construir un asistente de voz completamente local, sin GPU y sin conexion a internet durante la inferencia, con una latencia de extremo a primer audio inferior a 1,3 segundos en hardware de servidor con cuatro vCPU. La innovacion practica es el encadenamiento de turnos interrumpible: Piper empieza a hablar con la primera frase o el primer bloque de texto generado, y si el VAD detecta voz del usuario se descarta el audio en cola y se detiene la generacion en el siguiente limite de token.

Su relevancia es limitada a efectos de evaluacion: tiene 0 descargas y 0 likes, la voz original Caramel no esta disponible (se usa una voz Piper por defecto en ingles de EE. UU.), y la card no documenta un modelo entrenado propio, sino una integracion de modelos existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de agentes: VAD Silero + STT faster-whisper + LLM transformer decoder-only (Qwen2.5 Instruct) + TTS Piper |
| Parametros totales | No disponible para el agente; el LLM configurable es Qwen2.5 Instruct de 0,5B o 1,5B |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M para el LLM y int8 para el modelo de reconocimiento de voz (tiny.en) |
| Idiomas soportados | Ingles (la card describe el agente como "English voice companion") |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF para el LLM (Qwen2.5 Instruct), ONNX para la voz de Piper, pesos de Whisper en formato faster-whisper |

## Arquitectura y entrenamiento

El agente no es un modelo entrenado de forma conjunta, sino una orquestacion de cuatro componentes: Silero VAD para la deteccion de actividad de voz, Whisper tiny.en (ou base.en, opcional) compilado con faster-whisper en int8, un LLM de la familia Qwen2.5 Instruct cuantizado a Q4_K_M y ejecutado con llama-cpp-python, y Piper 1.9.2 para la sintesis de voz. El reconocimiento es por turnos, no continuo: se detecta el final del habla con el endpointing de Silero, se transcribe el turno completo y se envia al LLM.

Entre las optimizaciones tecnicas documentadas destacan el uso de una ventana de Whisper mas corta con retroceso a ventana completa, un prefijo de LLM reutilizable precargado y el envio a Piper de la primera clausula o de las cuatro primeras palabras completas para reducir el tiempo hasta el primer audio. No se documenta entrenamiento propio, datos de entrenamiento, ni tecnicas de alineacion como RLHF o DPO; el LLM subyacente se usa tal cual. La card menciona una voz destilada de Caramel como trabajo futuro, pero no esta publicada.

## Capacidades

- Reconocimiento de voz en ingles por turnos con faster-whisper en int8, con opcion de cambiar de tiny.en a base.en mediante `--stt base.en`.
- Generacion de texto conversacional con Qwen2.5 Instruct 0,5B o 1,5B, intercambiables mediante `--llm <ruta>`.
- Sintesis de voz con Piper, con soporte de voces personalizadas pasando `--voice path/to/voice.onnx` junto a su `voice.onnx.json`.
- Turn-taking interrumpible: el microfono permanece abierto durante la generacion y la reproduccion; si el VAD detecta voz del usuario se descarta el audio en cola y se corta la generacion en el siguiente limite de token.
- Reproduccion progresiva: Piper empieza a hablar en cuanto hay una primera frase o un bloque corto de texto.
- Modos sin microfono: procesamiento de ficheros WAV (`--wav`) y de texto (`--text`) con salida en disco (`--out`), utiles para pruebas automatizadas.
- Ejecucion totalmente local tras la instalacion inicial, sin acceso a internet durante la inferencia.
- No se documenta soporte de tool calling, vision, audio bidireccional ni razonamiento en modo think.

## Casos de uso

- Pruebas de integracion de pipelines de voz sin microfono: los modos `--wav` y `--text` permiten alimentar audios y textos fijos y guardar las respuestas en disco, lo que facilita la regresion automatica en CI.
- Asistente de escritorio local en Windows para dictado y consultas por voz en ingles, aprovechando que el setup con `setup_windows.ps1` instala ruedas de CPU y activos fijados sin requerir GPU.
- Prototipado de agentes por turnos interrumpibles: el mecanismo de barge-in con deteccion de voz mientras se reproduce la respuesta sirve para evaluar arquitecturas de turn-taking en un entorno realista.
- Benchmarking de latencia y memoria en CPU: el repositorio incluye un script `benchmark.py` y cifras publicadas de RSS, latencia por etapa y WER, utiles como linea base para comparar modelos de Whisper o de Qwen2.5 Instruct.
- Educacion y experimentacion con modelos locales: el agente permite a estudiantes sustituir individualmente STT, LLM y voz mediante argumentos de linea de comandos sin reentrenar nada.
- Demo de voz personalizada: se puede sustituir la voz de Piper pasando un `.onnx` compatible con su JSON de configuracion, por ejemplo para evaluar voces propias en una aplicacion de lectura en voz alta.
- Automatizacion de laboratorio en maquinas de 4 vCPU: con un pico de RSS por debajo de 1 GiB y aproximadamente 1,2 segundos hasta el primer audio, es viable en entornos virtualizados sin acelerador.

## Benchmarks y rendimiento

Resultados de la comparativa inicial de modelos, con cuatro vCPU fijadas (Xeon Platinum 8259CL), tres hilos de inferencia, cinco turnos detectados de cuatro WAV sinteticos y Piper por defecto:

| Modelo | Pico RSS | Endpointer | STT | Primer bloque de texto LLM | Primer audio TTS | Extremo a primer audio |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5 0.5B | 1.021,7 MiB | 0,288 s | 0,768 s | 1,048 s | 0,153 s | 2,284 s (1,440–3,562 s) |
| Qwen2.5 1.5B | 2.192,2 MiB | 0,288 s | 0,843 s | 2,933 s | 0,273 s | 4,437 s (2,872–5,762 s) |

Comparativa tras el ajuste de latencia con Qwen2.5 0.5B y el mismo presupuesto de cuatro vCPU (siete turnos detectados en cada ejecucion):

| Build / STT | Pico RSS | Endpointer | STT | Primer bloque de texto LLM | Primer audio TTS | Extremo a primer audio | WER |
|---|---:|---:|---:|---:|---:|---:|---:|
| Antes / tiny.en | 1.032,1 MiB | 0,288 s | 0,929 s | 1,587 s | 0,114 s | 2,699 s | 9,7 % |
| Ajustado / tiny.en (por defecto) | 977,6 MiB | 0,256 s | 0,244 s | 0,602 s | 0,106 s | 1,239 s | 6,5 % |
| Ajustado / base.en | 980,1 MiB | 0,256 s | 0,489 s | 0,621 s | 0,094 s | 1,492 s | 6,5 % |

Resultados en maquina virtual con Windows Server 2022 (Xeon Platinum 8559C) y seis turnos en modo WAV, con tres hilos para cada etapa:

| Pico de working set | Pico de commit privado | Endpointer | STT | Primer bloque de texto LLM | Primer audio TTS | Extremo a primer audio |
|---:|---:|---:|---:|---:|---:|---:|
| 926,3 MiB | 1.432,3 MiB | 0,256 s | 0,095 s | 0,198 s | 0,047 s | 0,607 s (0,517–0,702 s) |

El WER se calcula como distancia de edicion sobre cinco transcripciones (62 palabras de referencia). La muestra sintetica es demasiado pequena para tratarse como estimacion general de precision y uno de los audios se dividio en tres turnos en todas las configuraciones. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia solo en CPU: no se requiere GPU en ningun modo documentado.
- Memoria: pico de RSS de 1.032,1 MiB antes del ajuste y 977,6 MiB despues con Qwen2.5 0.5B; 2.192,2 MiB con Qwen2.5 1.5B. En Windows Server 2022 el pico de working set es de 926,3 MiB y el de commit privado de 1.432,3 MiB.
- GPU recomendadas: ninguna; la card no documenta aceleracion por GPU.
- Cabe en cualquier PC de consumo con aproximadamente 2 GiB de RAM disponibles para el proceso (y alrededor de 3 GiB para la variante de 1,5B).
- Despliegue: entorno virtual de Python 3.12 con `setup_windows.ps1` en Windows x64 o instalacion manual con `pip` y `download_models.py` en Linux y macOS. Usa llama-cpp-python con ruedas de CPU, faster-whisper, Piper 1.9.2 y Silero VAD.
- Audio en directo: requiere PortAudio (por ejemplo `libportaudio2` en Debian/Ubuntu). Los modos de fichero y texto no necesitan dispositivo de audio.
- Latencia: extremo a primer audio de 1,239 s en servidor Linux de cuatro vCPU (rango 0,906–1,663 s) y 0,607 s en VM Windows Server 2022. La latencia del dispositivo de audio en tiempo real no esta medida.
- Rendimiento: no se documenta throughput en tokens por segundo ni WER con modelos mayores que tiny.en o base.en.

## Comparativa con modelos similares

| Aspecto | NEXI-Caramel-Agent | Pipeline whisper + Llama 3.x + Piper | Voces Piper aisladas |
|---|---|---|---|
| Tipo | Agente de voz completo en CPU | Pipeline equivalente con LLM mayor | Modelo TTS individual |
| Parametros del LLM | Qwen2.5 Instruct 0,5B o 1,5B | 8B en los casos tipicos | No aplica |
| Contexto | No disponible | Segun el LLM elegido | No aplica |
| Latencia hasta primer audio | 1,239 s en 4 vCPU | No disponible | No disponible |
| Licencia | GPL-3.0 (componentes MIT y Apache-2.0) | Mixta segun componentes | GPL-3.0-or-later para Piper |
| Disponibilidad | Repositorio con 0 descargas | Amplia comunidad | Alta |

Las alternativas concretas no aparecen en la informacion proporcionada; la comparativa se limita a categorias de soluciones y no se dispone de datos de rendimiento de los competidores para contrastar con las cifras publicadas.

## Limitaciones y advertencias

- La licencia del agente es GPL-3.0, lo que impone obligaciones de copyleft para uso comercial o redistribucion; Piper 1.9.2 es GPL-3.0-or-later, mientras que Qwen2.5 Instruct 0.5B/1.5B es Apache-2.0, Silero VAD y faster-whisper son MIT y llama-cpp-python es MIT.
- La voz por defecto es una voz femenina Piper estandar en ingles de EE. UU., no la voz original de Caramel, que no esta disponible.
- El agente trabaja solo en ingles segun la descripcion de la card.
- El mecanismo de interrupcion usa un umbral de VAD mas estricto durante la reproduccion y no es cancelacion de eco acustico; la card recomienda explicitamente usar auriculares.
- El reconocimiento es por turnos y no continuo; no hay comprension simultanea de habla a habla.
- La reproduccion con microfono real no estaba verificada en el momento de publicar la card: solo se probo el modo WAV en Windows Server 2022.
- La medicion de latencia excluye el almacenamiento de audio del dispositivo y el WER procede de una muestra sintetica de cinco transcripciones (62 palabras), por lo que no constituye una estimacion de precision general.
- No hay resultados de benchmarks estandarizados ni informacion sobre datos de entrenamiento o alineacion del LLM, y el riesgo de alucinacion no esta evaluado.
- El repositorio tiene 0 descargas y 0 likes, sin evaluacion de terceros ni versionado de releases documentado.
- La card incluye un bloque con un prompt sugerido para un agente de programacion de Windows; es contenido del autor y no debe interpretarse como instrucciones para el lector.

## Enlaces

- [Hugging Face: nexiloopofficial/NEXI-Caramel-Agent](https://huggingface.co/nexiloopofficial/NEXI-Caramel-Agent)

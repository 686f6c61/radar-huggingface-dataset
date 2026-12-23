# nexiloopofficial/NEXI-Caramel-Agent

## Resumen

NEXI-Caramel-Agent es un proyecto de agente de voz conversacional en ingles que se ejecuta localmente y solo con CPU, publicado por el usuario nexiloopofficial en Hugging Face. No se distribuye como un modelo de pesos unico, sino como un pipeline completo que encadena deteccion de actividad de voz (Silero VAD), reconocimiento de voz (faster-whisper tiny.en en int8), generacion de texto con Qwen2.5 Instruct cuantizado en Q4_K_M y sintesis de voz con Piper. El agente usa una persona llamada Caramel y responde en ingles con una voz femenina estadounidense de Piper por defecto.

Su relevancia radica en que demuestra un patron de turn-taking interrumpible en hardware sin GPU: el microfono permanece abierto durante la generacion y la reproduccion, y si se detecta habla del usuario se descarta el audio encolado y se detiene la generacion en el siguiente limite de token. El autor publica mediciones de latencia y memoria en un Xeon Platinum 8259CL con cuatro vCPU, donde la configuracion ajustada con Qwen2.5 0.5B alcanza 1,239 s de extremo a primer audio y 977,6 MiB de RSS pico.

El repositorio no incluye una model card convencional con parametros, licencia o idiomas del modelo, sino instrucciones de instalacion para Windows x64, Linux y macOS, benchmarks de CPU y una seccion de licencias de dependencias. La fecha de creacion registrada es 2026-12-23 y el proyecto no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de agente de voz: Silero VAD + faster-whisper tiny.en (int8) + Qwen2.5 Instruct (GGUF Q4_K_M) + Piper 1.9.2 |
| Parametros totales | No disponible para el agente; el LLM por defecto es Qwen2.5 Instruct 0.5B (parametros exactos del conjunto no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | LLM en Q4_K_M; STT en int8 |
| Idiomas soportados | Ingles (voz y reconocimiento en ingles; el LLM subyacente Qwen2.5 soporta multiples idiomas, pero el agente esta disenado para ingles) |
| Licencia | No disponible para el agente; dependencias: Silero VAD, faster-whisper, Whisper tiny.en, sounddevice y PortAudio MIT; Qwen2.5 Instruct 0.5B/1.5B Apache-2.0; llama-cpp-python MIT; Piper 1.9.2 GPL-3.0-or-later |
| Formato de pesos | GGUF para el LLM (Qwen2.5 Instruct Q4_K_M); ONNX para la voz de Piper; pesos de Whisper en formato de faster-whisper |

## Arquitectura y entrenamiento

El agente no es un modelo entrenado de forma conjunta, sino una orquestacion de componentes preentrenados. La cadena de procesamiento es: microfono, deteccion de actividad de voz con Silero VAD, transcripcion con faster-whisper tiny.en en int8, generacion de respuesta con Qwen2.5 Instruct cuantizado en Q4_K_M mediante llama-cpp-python, y sintesis de voz con Piper. Piper comienza a hablar en cuanto se genera la primera frase o un fragmento corto de texto, lo que reduce la latencia percibida.

El mecanismo de interrupcion se basa en mantener el microfono abierto durante la generacion y la reproduccion. Cuando Silero VAD detecta habla del usuario, se descartan el audio encolado y la generacion pendiente, y esta se detiene en el siguiente limite de token. El autor advierte explicitamente que esto es turn-taking interrumpible y no comprension simultanea de voz a voz, y que el umbral mas estricto de VAD durante la reproduccion no constituye cancelacion de eco acustico, por lo que recomienda usar auriculares.

Entre las optimizaciones descritas para reducir latencia figuran una ventana mas corta de Whisper con fallback a ventana completa, un prefijo de LLM caliente y reutilizable, y el envio a Piper de la primera clausula o de cuatro palabras completas. El autor indica que no se cuenta ningun acuse de recibo pregenerado. No se detallan datos de entrenamiento, composicion del dataset ni si hubo RLHF o DPO para el agente, ya que los componentes son modelos preentrenados de terceros.

## Capacidades

- Conversacion de voz en ingles con reconocimiento de turno y respuesta hablada.
- Deteccion de actividad de voz con Silero VAD y transcripcion con faster-whisper tiny.en (int8).
- Generacion de texto con Qwen2.5 Instruct, con opcion de usar 0.5B o 1.5B.
- Interrupcion por habla del usuario: descarta audio encolado y detiene la generacion en el siguiente limite de token.
- Reproduccion de la primera frase o fragmento corto en cuanto esta disponible, sin esperar a la respuesta completa.
- Modos de ejecucion sin microfono: entrada por WAV y entrada por texto, con salida a directorio de respuestas.
- Persona Caramel, aunque la voz destilada de Caramel no esta disponible y se usa una voz femenina estadounidense de Piper por defecto.
- Soporte de voces Piper compatibles mediante el parametro `--voice path/to/voice.onnx` con su `voice.onnx.json`.
- Ejecucion local sin internet tras la instalacion inicial, con ruedas de CPU y activos fijados por version.
- No se mencionan tool calling, function calling, agentes multi-paso, vision, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Asistente de voz local sin GPU: el agente se ejecuta solo con CPU y sin conexion tras la instalacion, lo que lo hace adecuado para equipos de escritorio o portatiles sin acelerador grafico que necesiten un asistente conversacional en ingles.
- Prototipado de turn-taking interrumpible: el mecanismo de VAD con microfono abierto permite experimentar con interrupciones del usuario y medir latencia de extremo a primer audio en un entorno controlado.
- Evaluacion de latencia en hardware modesto: el repositorio incluye `benchmark.py` para comparar modelos GGUF y configuraciones de STT sobre WAVs de entrada, util para decidir entre Qwen2.5 0.5B y 1.5B segun el presupuesto de memoria y latencia.
- Integracion en aplicaciones de escritorio con persona definida: el agente mantiene una persona Caramel y permite sustituir la voz por cualquier voz Piper compatible, lo que facilita adaptar el tono sin cambiar el pipeline.
- Procesamiento por lotes de audio sin microfono: el modo `--wav` y `--out` permite transcribir y responder a grabaciones pregrabadas, util para generar respuestas de voz a partir de ficheros de audio.
- Pruebas automatizadas de endpointing: el comando de unittest con `BARGE_WAV` ejercita el endpointing real de Silero con reproduccion simulada y verifica que una nueva locucion suprime la salida pendiente y encolada.
- Despliegue en Windows x64 o Linux/macOS: el proyecto incluye scripts de instalacion para Windows con Python 3.12 x64 y instrucciones para Linux y macOS con PortAudio, lo que cubre entornos de desarrollo habituales.

## Benchmarks y rendimiento

El autor publica mediciones en un Linux Xeon Platinum 8259CL fijado a cuatro vCPU, con tres hilos de inferencia y margen para la ruta de VAD. La generacion del profesor y la evaluacion de diseno se ejecutaban en paralelo. Se usaron cinco turnos detectados de cuatro WAV sinteticos, con modelos cargados y voz Piper estandar. El RSS pico se muestreo cada 5 ms e incluye la carga de modelos. La latencia se estima desde el ultimo bloque VAD positivo hasta el primer fragmento de audio listo y no incluye el buffering del dispositivo de audio real.

| Modelo | RSS pico | Endpointer | STT | Primer fragmento de texto del LLM | Primer audio TTS | Extremo a primer audio |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5 0.5B | 1.021,7 MiB | 0,288 s | 0,768 s | 1,048 s | 0,153 s | 2,284 s (1,440-3,562 s) |
| Qwen2.5 1.5B | 2.192,2 MiB | 0,288 s | 0,843 s | 2,933 s | 0,273 s | 4,437 s (2,872-5,762 s) |

El agente ajustado para latencia se volvio a medir antes y despues sobre los mismos cinco WAV, con siete turnos detectados en cada ejecucion, Qwen2.5 0.5B y el mismo presupuesto de cuatro vCPU:

| Build / STT | RSS pico | Endpointer | STT | Primer fragmento de texto del LLM | Primer audio TTS | Extremo a primer audio | WER |
|---|---:|---:|---:|---:|---:|---:|---:|
| Antes / tiny.en | 1.032,1 MiB | 0,288 s | 0,929 s | 1,587 s | 0,114 s | 2,699 s | 9,7% |
| Ajustado / tiny.en (por defecto) | 977,6 MiB | 0,256 s | 0,244 s | 0,602 s | 0,106 s | 1,239 s | 6,5% |
| Ajustado / base.en | 980,1 MiB | 0,256 s | 0,489 s | 0,621 s | 0,094 s | 1,492 s | 6,5% |

El WER se calcula como distancia de edicion de palabras sin distinguir mayusculas ni puntuacion sobre las cinco transcripciones (62 palabras de referencia), uniendo segmentos divididos por WAV. El autor advierte que la muestra sintetica es pequena y no constituye una estimacion general de precision, y que un clip se dividio en tres turnos en todas las configuraciones. La configuracion ajustada por defecto cumplio ambos objetivos en esta ejecucion, con un rango de 0,906-1,663 s. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Inferencia solo con CPU; no se requiere GPU.
- RSS pico medido de 977,6 MiB con Qwen2.5 0.5B ajustado y tiny.en, y 2.192,2 MiB con Qwen2.5 1.5B.
- Presupuesto de benchmark: cuatro vCPU, tres hilos de inferencia y margen para la ruta de VAD.
- No se especifican GPU recomendadas porque el diseno es CPU-only.
- Cabe en cualquier equipo con al menos aproximadamente 1 GiB de RAM libre para la configuracion 0.5B y unos 2,2 GiB para la 1.5B, segun las mediciones del autor.
- Opciones de despliegue: llama-cpp-python con ruedas de CPU, faster-whisper, Silero VAD, Piper 1.9.2 y sounddevice/PortAudio para audio en vivo.
- Latencia estimada: 1,239 s de extremo a primer audio con la configuracion ajustada y Qwen2.5 0.5B; 1,492 s con base.en; 4,437 s con Qwen2.5 1.5B en la comparativa inicial.
- Throughput no disponible.
- La latencia de reproduccion en vivo y en Windows no se ha medido, y la instalacion y el audio en vivo en Windows no estan verificados para este agente.
- El audio en vivo necesita PortAudio, por ejemplo `libportaudio2` en Debian/Ubuntu; los modos de fichero y texto no necesitan dispositivo de audio ni PortAudio.

## Comparativa con modelos similares

No se dispone de comparativas con otros agentes de voz en la informacion proporcionada. La unica comparativa interna es entre los dos modelos LLM soportados por el agente:

| Aspecto | Qwen2.5 0.5B | Qwen2.5 1.5B |
|---|---|---|
| RSS pico | 1.021,7 MiB (inicial) / 977,6 MiB (ajustado) | 2.192,2 MiB |
| Extremo a primer audio | 2,284 s (inicial) / 1,239 s (ajustado) | 4,437 s |
| Licencia de pesos | Apache-2.0 | Apache-2.0 |
| Cuantizacion | Q4_K_M | Q4_K_M |

No se conocen modelos comparables de la misma categoria con datos suficientes para una tabla adicional; se indica "no disponible".

## Limitaciones y advertencias

- El agente esta disenado para ingles; no se declaran idiomas adicionales para el pipeline de voz.
- La voz por defecto es una voz femenina estadounidense estandar de Piper, no la voz original de Caramel; la voz destilada de Caramel no esta disponible.
- El umbral mas estricto de VAD durante la reproduccion no es cancelacion de eco acustico; se recomienda usar auriculares.
- El reconocimiento es por turnos, no continuo, y el mecanismo es turn-taking interrumpible, no comprension simultanea de voz a voz.
- La muestra de benchmark es sintetica y pequena (62 palabras de referencia, cinco transcripciones), por lo que el WER de 6,5% no es una estimacion general de precision.
- La latencia de reproduccion en vivo y en Windows no se ha medido; la instalacion y el audio en vivo en Windows no estan verificados.
- Piper 1.9.2 tiene licencia GPL-3.0-or-later; instalar Piper via pip no elimina las obligaciones GPL si se redistribuye una aplicacion empaquetada o combinada, y hay que revisar las obligaciones de codigo fuente y avisos antes de distribuir.
- La licencia del agente en si no esta disponible en la informacion proporcionada; las licencias de los componentes individuales se listan en la seccion de especificaciones.
- No se mencionan sesgos conocidos ni riesgo de alucinacion en la informacion disponible, aunque al usar Qwen2.5 Instruct como generador subyacente aplican las limitaciones habituales de ese modelo.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio bidireccional.

## Enlaces

- Hugging Face: https://huggingface.co/nexiloopofficial/NEXI-Caramel-Agent
- Repositorio de ruedas de llama-cpp-python para CPU: https://abetlen.github.io/llama-cpp-python/whl/cpu
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.

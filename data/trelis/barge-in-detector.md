# Trelis/barge-in-detector

## Resumen

Trelis Barge-In Detector es un sistema de deteccion de interrupciones (barge-in) disenado especificamente para agentes de voz conversacionales. Desarrollado por Trelis, resuelve un problema concreto de la interaccion hablada: distinguir cuando un usuario interrumpe realmente al asistente (y este debe callarse) de cuando emite un backchannel o asentimiento ("ya", "vale", "mm-hmm") que no requiere detener la reproduccion. El paquete combina un detector de actividad de voz (Silero VAD), un mecanismo de armado ligado a la reproduccion, un reflejo de respuesta temprana de un segundo, un clasificador aprendido y un aislador de voz agresivo basado en FT8.

No es un modelo de lenguaje generativo, sino un componente de infraestructura de audio para pipelines de voz. El clasificador se apoya en una base Moonshine Tiny (MIT) descargada aparte, mientras que el resto del sistema (VAD, logica de armado, clasificador y aislador FT8) se distribuye empaquetado en el propio repositorio. La licencia es Apache 2.0 y el idioma declarado es ingles.

Es relevante ahora porque la latencia y la naturalidad de los agentes de voz dependen criticamente de gestionar bien las interrupciones: un agente que se calla ante cualquier ruido resulta fragil, y uno que ignora interrupciones reales resulta frustrante. Este componente aborda esa decision con una politica explicita y medible (ventana de reflejo de 1000 ms, umbral de clasificador de 0,5, cierre de episodio a 550 ms).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de audio: Silero VAD + logica de armado de reproduccion + clasificador aprendido sobre base Moonshine Tiny + aislador de voz FT8 (epoch-20) con runtime nativo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio: hasta 2 segundos de contexto de microfono para el clasificador; ventana de reflejo de 1000 ms |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (base Moonshine Tiny bajo MIT) |
| Formato de pesos | Pesos empaquetados en el repositorio; runtime nativo x86-64 Linux con glibc; no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema no es un transformer unico, sino una cadena de procesamiento de audio en tiempo real. El guard de VAD exige cinco tramas consecutivas de 32 ms de Silero con probabilidad mayor o igual a 0,8 para confirmar habla. Durante los primeros 1000 ms de una nueva respuesta del asistente, una confirmacion dispara un evento `barge` con razon `early_vad`, saltandose el clasificador (reflejo de respuesta temprana). Pasada esa ventana, las confirmaciones puntuan hasta dos segundos de contexto de microfono y un score mayor o igual a 0,5 dispara la razon `classifier`. No existe fallback basado solo en duracion.

El paquete incluye un aislador de voz FT8 (epoch-20) con runtime nativo y adaptador de streaming, que suprime habla de fondo y ruido antes del VAD y del clasificador. El cargador verifica los hashes del modelo y de la libreria nativa antes de cargar codigo nativo; el SHA-256 del modelo es `d4b2cdb7e9425120dc59ce50fb5413dda0f327e36895e44da9cd54500f2b6a71`. El clasificador descarga por separado la base Moonshine Tiny fijada. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del clasificador.

## Capacidades

- Deteccion de interrupciones (barge-in) durante la reproduccion de audio del asistente.
- Clasificacion de backchannels frente a interrupciones reales, evitando cortes innecesarios.
- Deteccion de actividad de voz mediante Silero VAD con umbral de probabilidad 0,8 sobre cinco tramas de 32 ms.
- Reflejo de respuesta temprana configurable (ventana de 1000 ms; desactivable con `reflex_window_ms=0`).
- Aislamiento de voz agresivo con FT8 para suprimir habla de fondo y ruido antes de la deteccion.
- Emision de eventos estructurados: `speech_onset`, `barge` y `speech_over`, con tiempos en milisegundos desde `playback_started()`.
- Integracion por streaming mediante `BargeDetector` y `load_voice_isolator` con un stream independiente por detector.
- Procesamiento en CPU (configuracion probada en Linux con Python 3.12 y PyTorch 2.11 CPU).

## Casos de uso

- Agentes de voz en atencion al cliente: el detector permite que el asistente se calle cuando el usuario le interrumpe de verdad, pero siga hablando ante asentimientos como "ya" o "vale", mejorando la naturalidad de conversaciones multi-turno.
- Asistentes telefonicos automatizados: al integrarse en el bucle de reproduccion TTS, evita cortes por ruido de fondo o por retroalimentacion del propio altavoz gracias al aislador FT8.
- Sistemas de IVR y call centers: permite gestionar interrupciones tempranas con el reflejo de 1000 ms, de modo que el usuario pueda cortar una locucion larga sin esperar al clasificador.
- Plataformas de agentes conversacionales en tiempo real: los eventos `speech_onset`, `barge` y `speech_over` se pueden mapear directamente a la logica de turnos de un orquestador de dialogos.
- Evaluacion y monitorizacion de calidad de agentes de voz: el score del clasificador y las razones de disparo (`early_vad`, `classifier`) permiten instrumentar y auditar el comportamiento de interrupcion en produccion.
- Investigacion en interaccion hablada: sirve como referencia reproducible para estudiar politicas de barge-in y backchannel con umbrales y ventanas explicitos.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU sobre Linux x86-64, puede integrarse en servidores sin GPU dedicada para el componente de deteccion.

## Benchmarks y rendimiento

La model card menciona una evaluacion historica con TurnBench (SesameAILabs) con fecha 26 de octubre de 2026, pero el texto proporcionado se interrumpe ("all 38") y no incluye cifras completas. No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: la configuracion documentada y probada usa PyTorch 2.11 y torchaudio 2.11 en modo CPU sobre Linux, sin requerir GPU.
- VRAM estimada: no disponible; el sistema esta pensado para ejecucion en CPU.
- GPU recomendadas: no aplica segun la documentacion; no se especifican requisitos de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Runtime nativo: requiere x86-64 Linux con glibc para el aislador FT8.
- Despliegue: paquete Python con `uv`, `huggingface-hub` 0.36.2 y Python 3.12; integracion por streaming mediante `BargeDetector` y `load_voice_isolator`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este componente de audio.
- Latencia y throughput: no disponibles; los tiempos de evento no compensan el retardo del modelo nativo segun la model card.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de barge-in o clasificacion de backchannels con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Idioma: el modelo declara soporte unicamente de ingles.
- El aislador FT8 es agresivo y puede eliminar palabras dichas en voz baja por el interlocutor; se recomienda mantener el ASR en un stream separado, en crudo o con un aislador menos agresivo evaluado de forma independiente.
- El runtime nativo del aislador FT8 requiere x86-64 Linux con glibc; no es portable a otros sistemas sin verificacion.
- Los tiempos de evento no compensan el retardo del modelo nativo, lo que puede afectar a la sincronizacion fina en produccion.
- El reflejo temprano (`early_vad`) se dispara sin clasificador durante los primeros 1000 ms, por lo que una interrupcion temprana no se distingue de un backchannel en esa ventana.
- No existe fallback basado solo en duracion; si el clasificador no alcanza el umbral de 0,5 no se dispara `barge`.
- Riesgo de alucinacion: no aplica directamente al no ser un modelo generativo, pero el clasificador puede producir falsos positivos o negativos en funcion del ruido y del aislador.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial; la base Moonshine Tiny esta bajo MIT y se descarga por separado, por lo que conviene revisar sus avisos de terceros.
- Para instalaciones reproducibles se recomienda descargar el repositorio en un commit completo por la verificacion de hashes.

## Enlaces

- Hugging Face: https://huggingface.co/Trelis/barge-in-detector
- Base Moonshine Tiny: https://huggingface.co/UsefulSensors/moonshine-tiny
- Trelis Voice Isolator (repositorio separado): https://huggingface.co/Trelis/voice-isolator
- TurnBench (SesameAILabs): https://github.com/SesameAILabs/turnbench

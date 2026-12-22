# tetiai/euphon-vad-r-GGUF

## Resumen

Euphon VAD-R en GGUF es la version cuantizada y empaquetada con runtime en C++ del detector de actividad de voz Euphon VAD-R 1.1.1, desarrollado por TetiAI S.r.l. (Milan, Italia). No es un modelo de lenguaje: es un detector de voz especializado en turn-taking para agentes de voz, que cada 20 ms indica si el usuario esta hablando, si ha terminado su turno, si una intervencion sobre el agente es una interrupcion real (barge-in) y donde encaja una reaccion corta (backchannel).

El modelo base tiene 6.519.132 parametros y se distribuye aqui en formato GGUF con dos cuantizaciones: q8_0 (6,8 MB) y f32 (24,9 MB). La relevancia de esta publicacion radica en que elimina dependencias de Python y de ONNX Runtime: incluye un runtime propio en C++ sobre ggml, con licencia Apache 2.0 para pesos y codigo, pensado para integrarse directamente en agentes de voz en produccion con latencias de milisegundos por fotograma.

Al estar orientado a la deteccion de actividad de voz y no a la generacion de texto, no es compatible con llama.cpp, Ollama ni LM Studio, y requiere el runtime incluido en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para deteccion de actividad de voz y turn-taking (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 6.519.132 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en fotogramas de 20 ms; entrada a 16 kHz mono) |
| Tipos de cuantizacion | q8_0 (6,8 MB) y f32 (24,9 MB) |
| Idiomas soportados | Multilingue (sin listado de idiomas concreto) |
| Licencia | Apache 2.0 (pesos y codigo); ggml bajo licencia MIT |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red (tipo de capas, mecanismo de atencion o diseno de las cabezas de salida). Se sabe que el modelo procesa audio a 16 kHz mono y emite, para cada fotograma de 20 ms, probabilidades por evento que luego se filtran mediante reglas de decision con umbrales calibrados almacenados en el propio archivo de pesos. La API expone tanto `listener.frame(...)`, que devuelve las probabilidades crudas por fotograma, como `listener.push(...)`, que aplica las reglas y devuelve eventos ya clasificados (`speech_start`, `speech_end`, `end_of_turn`, `barge_in`, `backchannel`).

Los datos de entrenamiento, el numero de tokens o horas de audio, la composicion del dataset y si hubo ajuste con RLHF o DPO no estan disponibles en la informacion proporcionada; la model card remite a la model card original de `tetiai/euphon-vad-r` para resultados, limitaciones y datos de entrenamiento. Como innovacion destacable, la version GGUF reproduce practicamente las probabilidades del modelo original en fp32: la diferencia maxima es de 0,035 para q8_0 y por debajo de 0,00001 para f32, medidas sobre 18 s de una conversacion de dos hablantes; ambos archivos generan los mismos eventos en los mismos instantes que el original. A modo de comparacion, el archivo ONNX int8 original difiere hasta 0,038.

## Capacidades

- Deteccion de actividad de voz (VAD) con resolucion temporal de 20 ms por fotograma.
- Deteccion de inicio y fin de habla (`speech_start`, `speech_end`) con marcas de onset y offset.
- Deteccion de fin de turno (`end_of_turn`) para decidir cuando el agente debe responder.
- Deteccion de interrupcion real (`barge_in`) cuando el usuario habla por encima del agente, distinguiendola de ruido o solapamiento no intencionado.
- Deteccion de backchannel: identifica momentos en los que encaja una reaccion corta del agente mientras el usuario sigue hablando.
- Entrada dual: audio del usuario y audio que el agente esta reproduciendo (opcional, puede pasarse como `nullptr`), lo que permite razonar sobre solapamientos.
- Procesamiento en streaming: acepta cualquier numero de muestras de audio float a 16 kHz mono.
- Multilingue, sin lista explicita de idiomas.
- Umbrales calibrados configurables: se leen del archivo y pueden modificarse copiando `model->config` y pasandolo al `Listener`.
- No realiza generacion de texto, razonamiento, codigo ni vision: su unica funcion es la clasificacion de eventos de voz.

## Casos de uso

- Agentes de voz en produccion con deteccion de fin de turno: el runtime en C++ permite decidir en unos 2 ms por fotograma (q8_0, un hilo de CPU) cuando el usuario ha terminado de hablar, evitando respuestas prematuras o esperas innecesarias en telefonos y asistentes conversacionales.
- Gestion de barge-in en asistentes de voz: cuando el usuario interrumpe al agente, el evento `barge_in` permite detener la reproduccion del TTS solo si la interrupcion es real, reduciendo cortes falsos por ruido de fondo o solapamiento.
- Backchanneling natural: el evento `backchannel` indica donde encaja una reaccion corta ("vale", "entiendo") sin interrumpir al usuario, mejorando la naturalidad percibida en conversaciones largas.
- Integracion embebida en dispositivos sin Python: al ser C++ puro sobre ggml, con 6,8 MB en q8_0 y sin ONNX Runtime, es adecuado para dispositivos edge, kioscos, automocion o hardware con recursos limitados.
- Pipelines de voz con separacion de hablantes y solapamiento: al recibir tambien el audio del agente, el modelo distingue entre el usuario hablando solo y el usuario hablando mientras el agente reproduce audio, util en sistemas de diarizacion o analisis de conversaciones.
- Segmentacion de audio para ASR: los eventos `speech_start` y `speech_end` con onset y offset permiten trocear flujos de audio antes de enviarlos a un motor de reconocimiento de voz, reduciendo coste y latencia.
- Analisis offline de grabaciones: el ejecutable de linea de comandos procesa archivos WAV de 16 kHz y emite eventos en JSON, util para evaluar conversaciones grabadas o generar conjuntos de datos etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son de latencia y fidelidad respecto al modelo original:

| Archivo | Tamano | CPU por 20 ms de audio (un hilo) | Diferencia maxima frente al original (fp32) |
|---|---|---|---|
| `euphon-vad-r-q8_0.gguf` | 6,8 MB | unos 2 ms | 0,035 |
| `euphon-vad-r-f32.gguf` | 24,9 MB | unos 4 ms | por debajo de 0,00001 |

Las diferencias se midieron sobre probabilidades de salida en 18 s de una conversacion de dos hablantes; ambos archivos producen los mismos eventos en los mismos instantes que el original. El archivo ONNX int8 original difiere hasta 0,038. Las pruebas se realizaron en Linux x86-64 con GCC 13.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; el modelo esta pensado para ejecutarse en CPU. El archivo q8_0 ocupa 6,8 MB y el f32 24,9 MB en memoria.
- GPU recomendadas: no disponibles; la model card solo documenta ejecucion en CPU (Linux x86-64, GCC 13).
- Cabe en cualquier equipo consumer: con 6,8 MB en q8_0 es viable en Raspberry Pi, dispositivos embebidos y cualquier CPU moderna.
- Opciones de despliegue: exclusivamente el runtime C++ incluido en el repositorio (`euphon-vad-r`), construido con CMake, que descarga ggml en una version fijada. No es compatible con llama.cpp, Ollama ni LM Studio porque no es un modelo de lenguaje.
- Latencia y throughput: aproximadamente 2 ms de CPU por cada 20 ms de audio con q8_0 en un hilo, y unos 4 ms con f32, lo que deja margen amplio para tiempo real (factor de tiempo real superior a 5x y 10x respectivamente).
- Requisitos de entrada: audio WAV a 16 kHz mono; la API C++ acepta muestras float de cualquier longitud.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas (por ejemplo, otros detectores de actividad de voz o modelos de turn-taking). La unica comparacion documentada es con el propio modelo original en ONNX int8, que difiere hasta 0,038 en probabilidades frente a 0,035 de la version q8_0 GGUF.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Euphon VAD-R GGUF (q8_0) | 6.519.132 | no disponible | ~2 ms por 20 ms de audio (1 hilo CPU) | Apache 2.0 | Hugging Face, runtime C++ incluido |
| Euphon VAD-R original (ONNX int8) | 6.519.132 | no disponible | no disponible | Apache 2.0 | Hugging Face, requiere ONNX Runtime |
| Otras alternativas VAD | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde preguntas; intentar cargarlo con llama.cpp, Ollama o LM Studio fallara.
- Dependencia de runtime propio: solo funciona con el runtime C++ del repositorio, que descarga ggml en una version fijada mediante CMake.
- Entrada restringida: el audio debe ser WAV a 16 kHz; no se documenta soporte para otras frecuencias de muestreo ni para formatos distintos.
- Idiomas: se declara multilingue, pero no se lista que idiomas han sido evaluados ni su rendimiento por idioma.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido habitual al no generar texto, pero si existen riesgos de falsos positivos y falsos negativos en la deteccion de eventos; los umbrales calibrados son configurables para ajustar este compromiso.
- Restricciones de licencia: Apache 2.0 permite uso comercial de pesos y codigo; ggml es MIT. Se recomienda citar el informe tecnico indicado en la model card.
- Caveat de produccion: los datos de entrenamiento, la composicion del dataset y las limitaciones detalladas solo aparecen en la model card original (`tetiai/euphon-vad-r`), no en esta version GGUF; conviene revisarla antes de desplegar.
- El repositorio figura con un tamano de 0.0 GB en los metadatos del Hub, lo que no refleja el tamano real de los archivos (6,8 MB y 24,9 MB).

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/tetiai/euphon-vad-r-GGUF
- Modelo original: https://huggingface.co/tetiai/euphon-vad-r
- Seccion de eventos del modelo original: https://huggingface.co/tetiai/euphon-vad-r#events
- ggml: https://github.com/ggml-org/ggml
- Informe tecnico (DOI): https://doi.org/10. (enlace incompleto en la informacion proporcionada)

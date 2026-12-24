# TigreGotico/audiosronnx-voiceisolator

## Resumen

`TigreGotico/audiosronnx-voiceisolator` es un paquete de grafos ONNX para extracción de voz objetivo (target-speaker extraction) y mejora de habla, empaquetado para el motor `voiceisolator` de la librería [audiosronnx](https://github.com/TigreGotico/audiosronnx). No es un modelo nuevo: es una exportación reproducible de los modelos Voice Isolator de Scicom-intl (Zolkepli, *The Voice on the Line*, arXiv:2610.35272) a un formato de inferencia en streaming por pasos.

El sistema conserva una única voz y elimina el resto de interlocutores y el ruido. Trabaja a 16 kHz de entrada y salida, de forma causal, con 10 ms de retardo, y requiere un vector de hablante obtenido de un clip de enrolamiento o, en su defecto, de los 3 segundos más energéticos de la entrada. Se distribuyen dos variantes: una de 22 M de parámetros para CPU y otra de 555 M parámetros para GPU que incorpora WavLM-Large.

El repo ocupa 4,7 GB y la ficha cobra relevancia porque demuestra una exportación de paridad numérica verificada (error máximo absoluto de 7,5e-8 frente a PyTorch en float32 en la variante `large/`) muy cerca del modelo original, además de ofrecer cuantización int8 y un modelo "agent" con *presence gate*. La licencia es Apache-2.0 según las model cards de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX por pasos (streaming) con STFT, enmascarado espectral y anillos de atención; la variante `large/` añade WavLM-Large convertido a causal |
| Parametros totales | 22 M (release CPU) / 555 M (release GPU `large/`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | En streaming causal; anillos de atención con ventana de 10 s antes de rellenarse. La variante `large/` procesa pasos fijos de 50 tramas (0,5 s) |
| Tipos de cuantizacion | float32 y int8 (`int8/` y `agent/int8/` en 25 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`step.onnx`, `enroll.onnx`, y `step.onnx.data` de 2,2 GB en `large/`); el runtime mantiene STFT, overlap-add y los anillos de atención en numpy |

## Arquitectura y entrenamiento

La arquitectura se organiza en dos grafos separados. Un codificador de hablante (`enroll.onnx`) produce el vector de hablante a partir de un clip de enrolamiento. El grafo de paso (`step.onnx`) recibe la STFT de las tramas nuevas junto con todo el estado del stream y devuelve el espectro enmascarado y el estado siguiente. La transformación, el solapamiento y suma (overlap-add) y los buffers de atención se gestionan en numpy dentro del runtime, lo que permite mantener el modelo completamente causal con 10 ms de retardo.

El procesamiento es en streaming con anillos de atención de 10 s de ventana, tal como verifican las pruebas de paridad de 14 s (superan el punto en el que los anillos de atención envuelven). Las carpetas de CPU son exactamente los grafos de origen sin cambios en la revisión `1dfac59`. Las carpetas `large/` proceden de la revisión `d41d6d8` y se exportaron con `conversion/export_voiceisolator.py`; su grafo de paso incorpora WavLM-Large, hecho causal, y opera en tramas fijas de 50 (0,5 s).

No hay información disponible sobre el dataset de entrenamiento, número de tokens de audio, uso de RLHF/DPO ni proceso de alineación. Las pruebas de paridad documentadas: error máximo absoluto 0.0 para los cuatro grafos de CPU frente a `voice_isolator/onnx_stream.py` (22 s); 7,5e-8 para `large/` frente a PyTorch `stream_step` (14 s, float32); y 1,2e-7 para `large/agent/` con la *presence gate* activada y desactivada.

## Capacidades

- Generación de audio a audio (audio-to-audio): recibe audio y devuelve audio limpio.
- Extracción de voz objetivo: conserva el hablante indicado y elimina otras voces y ruido.
- Selección del hablante mediante vector de enrolamiento o, alternativamente, a partir de los 3 s más energéticos de la entrada.
- Streaming causal: procesamiento en tiempo real con 10 ms de retardo.
- Muestra a 16 kHz de entrada y salida.
- *Presence gate* mediante el modelo `agent` (CPU y GPU) para detectar/decidir la presencia del hablante objetivo.
- Cuantización int8 disponible para reducir el tamaño y el coste en CPU.
- No hay indicación de soporte de tool calling, agentes multi-paso, visión, matemáticas ni otras capacidades de razonamiento: es un modelo puramente de audio.

## Casos de uso

- Limpieza de llamadas telefónicas: se enrola al cliente con `enrollment="cliente.wav"` y se aísla su voz frente al operador o ruido de fondo en un flujo de audio a 16 kHz y 10 ms de retardo.
- Filtrado previo para ASR: eliminar interlocutores no deseados antes de pasar el audio a un sistema de reconocimiento de voz, evitando transcripciones mezcladas en grabaciones de reuniones.
- Atención al cliente con grabación: procesar en tiempo real la conversación para extraer solo la voz del agente o del cliente y mejorar la inteligibilidad en el transcript.
- Detección de presencia del hablante en llamadas: usar el modelo `agent` como *presence gate* para activar o descartar segmentos antes de alimentar un pipeline posterior.
- Despliegue en dispositivos de borde: la variante CPU de 22 M en int8 ocupa 25 MB y permite ejecución en streaming sin GPU, por lo que encaja en gateways de telefonía o dispositivos con presupuesto de cómputo muy restringido.
- Grabaciones de conferencia y podcasts: aislar a un ponente concreto a partir de un clip de referencia cuando haya varias voces superpuestas y ruido de sala.
- Preprocesado de garabio de entrenamiento: generar datasets de habla limpia a partir de audio real filtrando fuentes interferentes, con el *presence gate* para descartar ventanas sin el hablante objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las únicas métricas facilitadas son de paridad numérica frente a las implementaciones de origen:

| Grafos | Referencia | Error absoluto máximo |
|---|---|---|
| CPU, las cuatro carpetas | upstream `voice_isolator/onnx_stream.py`, 22 s | 0,0 |
| `large/` | upstream PyTorch `stream_step`, 14 s, float32 | 7,5e-8 |
| `large/agent/`, gate activado y desactivado | upstream PyTorch `stream_step`, 14 s, float32 | 1,2e-7 |

Las ejecuciones de 14 s superan el punto en el que los anillos de atención de 10 s envuelven, lo que valida el comportamiento del estado en streaming.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. Como referencia por tamaño de grafo: 22 M parámetros en float32 (85 MB de grafo) y 555 M parámetros en `large/` (2,2 GB de fichero de datos `step.onnx.data`).
- Variante CPU: diseñada para ejecución en CPU; el grafo de paso `int8/` ocupa 25 MB y la variante `agent/int8/` otros 25 MB.
- Variante GPU: `large/` y `large/agent/`, con 2,2 GB de datos ONNX más el estado en numpy.
- Modelo `agent`: *presence gate* opcional disponible tanto en CPU (86 MB, int8 25 MB) como en GPU (2,2 GB).
- Encaje en GPU de consumidor: no confirmado; el tamaño de 2,2 GB hace plausible ejecutar la variante `large/` en GPUs de consumo con 4-6 GB de VRAM, pero no hay datos de latencia ni memoria pico publicados.
- Opciones de despliegue: el runtime oficial es la librería `audiosronnx` (Python, API `load_denoise`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 10 ms declarados de retardo causal en streaming.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos de extracción de voz objetivo en la información suministrada. Como referencias del mismo origen:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `TigreGotico/audiosronnx-voiceisolator` (ficha actual) | 22 M (CPU) / 555 M (GPU) | Streaming causal, anillos de 10 s | Apache-2.0 | Hugging Face, 4,7 GB |
| `Scicom-intl/voice-isolator` (origen GPU) | 555 M | Streaming causal | Apache-2.0 | Hugging Face |
| `Scicom-intl/voice-isolator-cpu` (origen CPU) | 22 M | Streaming causal | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un empaquetado de inferencia, no un modelo entrenado desde cero: cualquier limitación del modelo de origen (Voice Isolator de Scicom / Zolkepli) se hereda.
- No hay información sobre sesgos del modelo, idiomas soportados ni composición del dataset de entrenamiento.
- No hay benchmarks de calidad de separación (SI-SDR, PESQ, etc.) publicados en la información disponible: la única garantía es la paridad numérica frente a las implementaciones de origen.
- El retardo causal es de 10 ms, pero el comportamiento en pasos muy largos más allá de la ventana de los anillos de atención de 10 s debe validarse en producción.
- La variante `large/` fuerza tramas de 0,5 s (50 tramas fijas), lo que introduce una granularidad de paso distinta a la variante CPU.
- La licencia Apache-2.0 se basa en la declaración de las model cards del publicador original; conviene revisar los ficheros `LICENSE` de los repositorios de origen antes de un uso comercial.
- El repo pesa 4,7 GB por la inclusión de los grafos CPU, int8, agent y GPU: prever almacenamiento.
- No hay garantía ni SLA del autor, con 217 descargas y 0 likes en el momento de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/TigreGotico/audiosronnx-voiceisolator
- Librería audiosronnx: https://github.com/TigreGotico/audiosronnx
- Paper (*The Voice on the Line*): https://arxiv.org/abs/2610.35272
- Modelo GPU de origen: https://huggingface.co/Scicom-intl/voice-isolator
- Modelo CPU de origen: https://huggingface.co/Scicom-intl/voice-isolator-cpu

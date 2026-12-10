# sairaph-official/phonon-31m-en-ee374c3

## Resumen

Phonon 31M (English) es un modelo de síntesis de voz (text-to-speech) de tamano ultracompacto desarrollado originalmente por gradium y empaquetado para su despliegue en dispositivo por la comunidad LiteRT de Google. Se trata de un modelo de 31 millones de parametros que combina un backbone autoregresivo Llama FlowLM de 6 capas, una cabeza de flow-matching ConvNext de 3 capas y un decodificador de codec neuronal Mimi con estado, produciendo audio PCM mono a 24 kHz. Esta ficha concreta corresponde a una copia sin modificar del paquete `litert-community/phonon-31m-en` en el commit `ee374c3`, alojada por sairaph-official para su uso en la aplicacion TTS Server.

El modelo resuelve el problema de la sintesis de voz de baja latencia completamente en dispositivo, sin dependencias de fonemizador externo ni de Python en tiempo de ejecucion. El artefacto `phonon_int8.litertlm` ocupa 84 MB y empaqueta los subgrafos LiteRT en INT8, el tokenizador SentencePiece y los embeddings de condicionamiento de voz en un unico fichero mapeado en memoria, con un pico de memoria en tiempo de ejecucion de aproximadamente 120 MB.

Su relevancia actual radica en la combinacion de latencia muy baja (unos 45 ms de tiempo hasta el primer audio), soporte de streaming de tokens desde un LLM en el mismo dispositivo y una huella de memoria compatible con moviles Android e iOS, lo que habilita interfaces conversacionales por voz sin conexion a red. La licencia es Apache-2.0 y el unico idioma soportado es el ingles (en-US).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: backbone Llama FlowLM (6 capas) + cabeza flow-matching ConvNext (3 capas) + decodificador de codec neuronal Mimi con estado |
| Parametros totales | 31 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (artefacto `phonon_int8.litertlm`); el modelo base `gradium/phonon-31m-en` puede ofrecer otras, no disponibles en esta informacion |
| Idiomas soportados | Ingles (en-US) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT, empaquetado unico con tokenizador y voces); modelo base en formato no disponible |
| Frecuencia de muestreo de salida | 24 kHz mono, PCM float32 en rango [-1.0, 1.0] |
| Tamano del artefacto | 84 MB |
| Memoria pico en runtime | Aproximadamente 120 MB |
| Voces incluidas | `freya` (por defecto), `claire`, `lukas`, `sofia`, `lucas` |
| Plataformas | Android, iOS, macOS, Python, Web y C++ |

## Arquitectura y entrenamiento

El modelo combina tres componentes en un pipeline de sintesis. El backbone es un transformer autoregresivo de tipo Llama FlowLM con 6 capas que modela las representaciones latentes del audio. Sobre el se aplica una cabeza de flow-matching basada en ConvNext de 3 capas que genera las velocidades del flujo para producir los latentes de audio. Finalmente, un decodificador de codec neuronal Mimi con estado convierte esos latentes en audio PCM a 24 kHz. Todo el pipeline se empaqueta como subgrafos LiteRT en INT8, incluyendo la tabla de embeddings de texto, el backbone, la red de velocidad y el decodificador Mimi en streaming.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. El modelo base es `gradium/phonon-31m-en`, y esta version es una cuantizacion INT8 del mismo. Entre las innovaciones tecnicas destacables figuran el uso de flow-matching para la generacion de audio, la decodificacion en streaming con el codec Mimi con estado, la planificacion adaptativa del primer chunk (1 frame en el paso 0, 2 frames en los pasos 1 a 4, 4 frames en adelante) y la modificacion de escala temporal WSOLA que preserva el tono para el control de velocidad de habla.

## Capacidades

- Sintesis de voz a partir de texto en ingles (en-US) con salida PCM mono a 24 kHz.
- Streaming de sintesis de baja latencia mediante `synthesizeStream` / `synthesize_stream`, con aproximadamente 45 ms hasta el primer audio.
- Streaming de tokens desde un LLM en el mismo dispositivo: acepta deltas de texto incrementales con `pushText` / `push_text` y `finishInput` / `finish_input`, comenzando la sintesis en cuanto llega la primera clausula o se alcanza el umbral de frontera de palabra.
- Alineacion temporal a nivel de palabra: los resultados incluyen entradas `WordTimestamp` (`word`, `startChar`, `endChar`, `startSec`, `endSec`) mapeadas a offsets de caracteres del texto de entrada, utiles para resaltado de lectura en tiempo real.
- Cambio de voz en menos de 1 ms entre los embeddings de condicionamiento incluidos, sin recargar los pesos.
- Segmentacion inteligente de clausulas en parrafos multi-frase, con proteccion frente a abreviaturas comunes (`Dr.`, `Mr.`, `U.S.`, `e.g.`) y numeros decimales (`3.14`).
- Control de velocidad de habla mediante `speakingRate` en el rango (0.1, 4.0], con valor por defecto 1.0, usando modificacion de escala temporal WSOLA que preserva el tono.
- Cancelacion de sintesis en vuelo sin bloqueos (`cancel()` o cancelacion nativa de corrutinas Kotlin / `Task` de Swift) para interrupcion tipo barge-in.
- Enumeracion de voces disponibles en tiempo de ejecucion mediante `listVoices()` / `list_voices()`.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo de sintesis de voz.

## Casos de uso

- Lectura por voz en aplicaciones moviles sin conexion: el artefacto de 84 MB y el pico de 120 MB permiten integrar sintesis de voz en apps Android (minSdk 26, arm64-v8a) e iOS sin depender de servicios en la nube, usando la tarea `TextToSpeech` de MediaPipe.
- Asistentes conversacionales locales con LLM en dispositivo: el streaming de tokens (`openStream` / `pushText`) permite encadenar la salida de un LLM local directamente al sintetizador, iniciando el audio en cuanto llega la primera clausula, lo que reduce la latencia percibida en conversaciones por voz.
- Accesibilidad y lectura de pantalla: la alineacion temporal por palabra (`WordTimestamp`) con offsets de caracteres permite resaltar el texto a medida que se pronuncia, util en lectores de documentos, libros electronicos y apps de apoyo a personas con discapacidad visual.
- Interfaces de voz con interrupcion (barge-in): la cancelacion sin bloqueos y el cambio de voz en menos de 1 ms permiten construir dialogos donde el usuario interrumpe la respuesta y el sistema cambia de turno o de voz de forma inmediata.
- Navegacion y avisos en tiempo real: la latencia de unos 45 ms hasta el primer audio y el control de velocidad (0.1 a 4.0) son adecuados para instrucciones de navegacion GPS, avisos de seguridad o notificaciones que requieren respuesta vocal casi instantanea.
- Generacion de audio para contenido educativo o de lectura larga: la segmentacion inteligente de clausulas con proteccion de abreviaturas y decimales permite narrar articulos, manuales o material didactico de forma natural, con voz seleccionable entre las cinco incluidas.
- Integracion en aplicaciones web y de escritorio: al estar disponible para Web, macOS, Python y C++ mediante LiteRT, el mismo artefacto puede reutilizarse en demos web o herramientas de escritorio que necesiten sintesis local sin servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son operativos: aproximadamente 45 ms de tiempo hasta el primer audio (TTFA), pico de memoria en tiempo de ejecucion de unos 120 MB y cambio de voz en menos de 1 ms.

## Requisitos de hardware

- VRAM o memoria estimada: aproximadamente 120 MB de pico en tiempo de ejecucion para el artefacto INT8 de 84 MB; no requiere GPU dedicada.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU en dispositivo (delegado `Delegate.CPU` en MediaPipe).
- Compatibilidad con GPU de consumo: no procede; el objetivo son moviles y equipos de escritorio con CPU. No se documenta soporte de aceleracion por GPU.
- Opciones de despliegue: MediaPipe Text-to-Speech Task sobre LiteRT en Android (Kotlin, `com.google.mediapipe:tasks-audio`), iOS, macOS, Python, Web y C++; descarga del artefacto mediante `huggingface_hub` (`hf download`).
- Latencia y throughput: TTFA de aproximadamente 45 ms con la planificacion adaptativa de chunks; el throughput sostenido no esta disponible en la informacion proporcionada.
- Almacenamiento: 84 MB para el fichero `.litertlm`; el repositorio completo ocupa 0.1 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el propio ecosistema LiteRT/MediaPipe incluye otros paquetes de TTS en dispositivo, pero no se aportan sus parametros, contexto ni rendimiento en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato | Idiomas |
|---|---|---|---|---|---|
| Phonon 31M (esta ficha) | 31 M | No disponible | Apache-2.0 | `.litertlm` INT8 | Ingles |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta ingles (en-US); no se documenta soporte multilingue.
- Es exclusivamente un modelo de sintesis de voz: no genera texto, no razona, no ejecuta codigo ni soporta tool calling.
- No se dispone de informacion sobre sesgos de pronunciacion, acento o genero de las voces incluidas; las cinco voces empaquetadas son un conjunto cerrado y no se documenta clonacion de voz.
- Riesgo de alucinacion acustica o artefactos en entradas atipicas (simbolos, siglas no cubiertas, texto muy corto) no cuantificado en la informacion disponible.
- La longitud de contexto no esta especificada, por lo que el comportamiento con textos muy largos en una sola llamada no esta documentado; se recomienda usar la segmentacion por clausulas y el streaming.
- Licencia Apache-2.0, que permite uso comercial; no obstante, esta copia concreta es un reempaquetado de terceros y la atribucion y terminos aplicables son los del modelo original `gradium/phonon-31m-en` y `litert-community/phonon-31m-en`.
- El artefacto esta pensado para la tarea `TextToSpeech` de MediaPipe sobre LiteRT; su uso fuera de ese runtime no esta soportado segun la informacion disponible.
- En Android se requiere minSdk 26 y arquitectura arm64-v8a.
- No se documentan resultados de benchmarks que permitan validar la calidad subjetiva (MOS) frente a otros sistemas TTS.

## Enlaces

- Modelo en Hugging Face (esta copia): https://huggingface.co/sairaph-official/phonon-31m-en-ee374c3
- Modelo original empaquetado: https://huggingface.co/litert-community/phonon-31m-en/tree/ee374c33f0f6f8ed1d9f761e21cdb97df6accfe8
- Modelo base: https://huggingface.co/gradium/phonon-31m-en
- Artefacto `phonon_int8.litertlm`: https://huggingface.co/litert-community/phonon-31m-en/blob/main/phonon_int8.litertlm
- Documentacion de MediaPipe Text-to-Speech Task: https://ai.google.dev/edge/mediapipe/solutions/audio/text_to_speech
- Guia de MediaPipe TTS para Android: https://ai.google.dev/edge/mediapipe/solutions/audio/text_to_speech/android
- LiteRT: https://ai.google.dev/edge/litert
- Aplicacion de ejemplo Android: https://github.com/google-ai-edge/mediapipe-samples/tree/main/examples/text_to_speech/android
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

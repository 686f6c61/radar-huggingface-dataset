# sakasegawa/cohere-transcribe-2.0-nano-GGUF

## Resumen

`cohere-transcribe-2.0-nano-GGUF` es una conversión al formato GGUF del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano`, publicada por el usuario `sakasegawa` para su uso exclusivo con el runtime `speech.cpp`. El modelo base lo desarrolla Cohere Labs y combina un codificador FastConformer de 450M parámetros con un decodificador Transformer, lo que sitúa el total en unos 456M parámetros. Su función es transcribir audio a texto en 14 idiomas con puntuación, mayúsculas y control sobre el modo de transcripción (palabra por palabra o sin muletillas).

La relevancia de esta ficha no está en el modelo en sí, sino en el empaquetado: ofrece cinco niveles de cuantización (F16, Q8_0, Q6_K, Q5_K y Q4_K) que van de 0,92 GB a 0,27 GB, lo que permite ejecutar un sistema ASR de calidad en hardware muy modesto, incluida CPU sin GPU. Es importante advertir de que estos ficheros usan el layout propio de `speech.cpp` y no son compatibles con llama.cpp, LM Studio, Ollama ni otras herramientas que leen GGUF genérico.

El modelo cubre árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino. La licencia es Apache 2.0, heredada del modelo base, lo que facilita su uso comercial. La información pública sobre benchmarks del modelo base no está incluida en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer (450M) + decoder Transformer |
| Parametros totales | 455.945.095 (456M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el procesador trocea audio de más de 30 s en fragmentos de hasta 35 s en puntos de silencio |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (layout propio de speech.cpp, no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR con encoder FastConformer de aproximadamente 450M parámetros y un decoder Transformer autorregresivo. La conversión GGUF incluye el frontend de audio, el encoder, el decoder, el vocabulario y las cabeceras de alineamiento (alignment heads) que en la implementación oficial sirven para temporizar palabras; `speech.cpp` todavía no usa esas cabeceras para marcar tiempos. Las matrices de las capas lineales y el embedding de tokens se almacenan en el tipo de cuantización elegido (F16, Q8_0, Q6_K, Q5_K o Q4_K).

La conversión la realiza el script `reference/cohere-transcribe/convert.py` de `speech.cpp`, con el entorno de transformers fijado en un commit concreto (`1c5aa9c04e...`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La validación de la conversión se hizo comparando cada etapa contra la implementación `cohere_asr_v2` de transformers sobre clips de FLEURS del repositorio del modelo: una petición en japonés con idioma forzado, otra dejada en automático, una en inglés en modo sin muletillas y tres grabaciones de 46 a 70 s que el modelo trocea. La CPU en F32 sobre un Apple M5 reproduce los ids y el texto oficiales en las seis peticiones; la CPU en F16, Metal en F32/F16/Q8_0 y Vulkan sobre una RTX 2080 reproducen el texto oficial.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con puntuación y mayúsculas automáticas.
- Detección automática de idioma (`auto`) o forzado mediante el parámetro `language`.
- Modos de transcripción: palabra por palabra (verbatim) o sin muletillas (`--transcript-mode clean`).
- Troceado automático de audio largo (más de 30 s) en fragmentos de hasta 35 s cortados en puntos de silencio, replicando el procesador oficial.
- Ejecución en macOS con Metal, en Windows y Linux con Vulkan, y en CPU sola.
- Servidor HTTP integrado mediante `speech serve` con interfaz web (`--open`).
- No soporta tool calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No incluye temporización de palabras en esta versión de `speech.cpp`.

## Casos de uso

- Transcripción de reuniones y actas: el troceado automático en fragmentos de hasta 35 s permite procesar grabaciones de una hora sin intervención manual, y el modo `clean` elimina muletillas para generar actas legibles.
- Subtitulado de vídeo en 14 idiomas: el modelo produce texto con puntuación y mayúsculas, adecuado para generar ficheros de subtítulos que luego se alinean temporalmente con otra herramienta (la temporización por palabra aún no está disponible en `speech.cpp`).
- Asistentes de voz en local: con el fichero Q4_K de 0,27 GB se puede integrar ASR en un dispositivo sin GPU, como una Raspberry Pi o un portátil antiguo, manteniendo los datos de audio en el propio equipo.
- Dictado y notas de voz: la API HTTP de `speech serve` permite enviar clips cortos desde una aplicación móvil o de escritorio y recibir la transcripción en el idioma forzado, lo que mejora la precisión en clips de menos de 4 s según la model card.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de un archivo de podcasts o grabaciones de atención al cliente para construir un índice de texto buscable, con el fichero Q8_0 (0,49 GB) como equilibrio entre calidad y tamaño.
- Investigación en ASR multilingüe: al ser una conversión verificada contra la implementación oficial de transformers, sirve como referencia reproducible para comparar decodificación greedy entre runtimes y cuantizaciones.
- Transcripción en entornos sin conectividad: el despliegue en CPU sola con Vulkan o Metal permite usar el modelo en entornos aislados, sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificación de equivalencia con la implementación de transformers (coincidencia de ids y texto en las seis peticiones de prueba descritas), no métricas de WER, MMLU u otras.

## Requisitos de hardware

- VRAM/RAM estimada según fichero: F16 0,92 GB, Q8_0 0,49 GB, Q6_K 0,38 GB, Q5_K 0,32 GB, Q4_K 0,27 GB, más el overhead del runtime y del audio en memoria.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan (NVIDIA, AMD, Intel); la model card cita una RTX 2080 como hardware de validación.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de memoria libre; también funciona en CPU sola.
- Opciones de despliegue: exclusivamente `speech.cpp` 0.13.0 o superior (CLI `speech asr` y servidor `speech serve`). No es compatible con vLLM, llama.cpp, Ollama, LM Studio ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/audio | Idiomas | Licencia | Runtime compatible |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano (GGUF, esta ficha) | 456M | fragmentos de hasta 35 s | 14 | Apache 2.0 | speech.cpp |
| Whisper large-v3 | 1.550M | ventana de 30 s | ~99 | MIT | whisper.cpp, faster-whisper, transformers |
| Whisper small | 244M | ventana de 30 s | ~99 | MIT | whisper.cpp, faster-whisper, transformers |

La comparación con Whisper es la más directa por categoría (ASR multilingüe open source). Whisper large-v3 triplica el tamaño y cubre muchos más idiomas, pero exige más memoria; Whisper small es de tamaño comparable pero con menor cobertura idiomática declarada. No se dispone de datos de WER para comparar la calidad real entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Los ficheros GGUF solo funcionan en `speech.cpp` 0.13.0 o superior; intentar cargarlos en llama.cpp, Ollama o LM Studio fallará por el layout propio.
- No hay temporización de palabras en esta versión: las cabeceras de alineamiento están incluidas pero `speech.cpp` aún no las usa.
- El audio se trocea en fragmentos de hasta 35 s en puntos de silencio; audios con habla continua sin pausas pueden cortarse de forma subóptima.
- La model card del modelo base indica que forzar el idioma mejora la precisión en clips de menos de 4 s; en automático, el resultado no indica qué idioma se detectó.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes: no se documentan métricas de robustez.
- No se documentan sesgos conocidos del modelo base en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base en su repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-07, por lo que no hay evidencia de uso en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sakasegawa/cohere-transcribe-2.0-nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- speech.cpp (repositorio): https://github.com/nyosegawa/speech.cpp
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación del modelo en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/cohere-transcribe.md
- Documentación de la CLI: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md

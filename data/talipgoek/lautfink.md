# talipgoek/lautfink

## Resumen

Lautfink es un modelo de reconocimiento automático del habla (ASR) en alemán desarrollado por el usuario talipgoek, con un tamaño instalado de 6,52 MB. Su objetivo es ofrecer transcripción de voz completamente offline y en dispositivos con CPU, sin necesidad de Python ni conexión de red en tiempo de ejecución. Se distribuye junto con un runner en Rust que admite archivos WAV y audio en directo.

El modelo parte del encoder de Freya Miskal (`freyavoice/miskal-en`) y lo adapta al alemán mediante un encoder en bucle que ejecuta la misma pila de capas dos veces compartiendo pesos, una cabeza CTC de seis bloques y un modelo de lenguaje alemán en 4 bits para guiar la búsqueda por haces. Sobre el conjunto de test oficial de German MLS obtiene un 14,61 % de WER y un 5,94 % de CER, lo que lo sitúa como una alternativa de muy bajo consumo de memoria frente a Whisper Tiny o TinyASR en escenarios de transcripción local.

Su relevancia actual radica en la combinación de tamaño mínimo, licencia Apache 2.0 y ejecución en CPU a 55,5× tiempo real, lo que permite integrar transcripción de voz alemana en aplicaciones de escritorio, dispositivos embebidos o entornos sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder en bucle (looped encoder) heredado de Freya Miskal con cabeza CTC de seis bloques y LM alemán en 4 bits para beam search |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio entre 32 ms y 40 s) |
| Tipos de cuantizacion | Pesos cuantizados; modelo de lenguaje en 4 bits; tamaño instalado de 6,52 MB |
| Idiomas soportados | Alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de tamaño 0,0 GB; los pesos se ensamblan con `assemble.sh`) |

## Arquitectura y entrenamiento

Lautfink reutiliza el looped encoder de Freya Miskal (`freyavoice/miskal-en`). Para alemán, el encoder ejecuta la misma pila de capas dos veces compartiendo los pesos entre ambas pasadas. La salida de ambas pasadas alimenta una cabeza CTC de seis bloques que combina características de antes y después del bucle, y un modelo de lenguaje alemán cuantizado a 4 bits guía la búsqueda por haces durante la decodificación.

El entrenamiento se realizó sobre el conjunto German de `facebook/multilingual_librispeech` (MLS German), que contiene grabaciones de audiolibros. No se dispone de datos sobre el número de tokens o de horas de audio empleadas, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo base es `freyavoice/miskal-en` (fine-tuning). El modelo se distribuye con un runner en Rust que no requiere Python ni acceso a red en tiempo de ejecución.

## Capacidades

- Reconocimiento automático del habla en alemán a partir de audio de 16 kHz mono en formato WAV, con duraciones entre 32 ms y 40 s por clip.
- Transcripción en directo mediante el modo `--live`, incluyendo entrada continua por PCM de 16 bits signed little-endian.
- Salida de texto normalizada: minúsculas, sin puntuación y con compuestos con guion unidos.
- Ejecución completamente offline sobre CPU, sin dependencias de Python ni de red.
- Integración con un runner en Rust que emite líneas JSON por segmento durante la transcripción en directo.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada distinto al descrito.

## Casos de uso

- Transcripción de notas de voz en aplicaciones de escritorio: el modelo procesa clips WAV de hasta 40 s y transcribe en CPU a 55,5× tiempo real, por lo que puede integrarse en herramientas locales sin GPU ni servicios en la nube.
- Subtitulado de audiolibros o grabaciones largas: combinando segmentos con el modo `--live`, se puede procesar audio continuo por PCM y emitir actualizaciones JSON hasta el segmento final.
- Asistentes de voz embebidos en dispositivos con recursos limitados: al ocupar 6,52 MB y un pico de memoria física de 28,26 MB, cabe en dispositivos con CPU y poca RAM donde Whisper Tiny (78,20 MB) sería excesivo.
- Aplicaciones de dictado en alemán para entornos sin conectividad: al no requerir red ni Python en tiempo de ejecución, resulta adecuado para equipos aislados o con requisitos estrictos de privacidad.
- Transcripción en directo de reuniones o entrevistas en alemán: el modo `--live` reporta el segmento actual y marca el estado final, con un tiempo mediano hasta el primer texto de 1,28 s y un retardo mediano tras el fin del audio de 158 ms.
- Automatización de pipelines de procesamiento de audio en Rust: el runner se compila con Cargo y puede invocarse desde scripts que gestionen carpetas de WAV de 16 kHz mono, aprovechando el rendimiento de 55,5× tiempo real en dos hilos.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER y CER sobre German MLS, texto en minúsculas sin puntuación, CER con espacios):

| Conjunto | Clips | WER | CER |
|---|---:|---:|---:|
| German MLS · official test | 3.394 | 14,61 % | 5,94 % |
| German MLS · full development | 3.469 | 12,78 % | 4,95 % |

Comparativa del autor sobre las mismas 3.469 grabaciones de desarrollo de German MLS (30 hablantes):

| Modelo | Tamaño instalado | WER |
|---|---:|---:|
| Lautfink 7MB | 7,20 MB | 12,14 % |
| Lautfink | 6,52 MB | 12,78 % |
| Telegram TinyASR | 39,22 MB | 7,11 % |
| Whisper Tiny | 78,20 MB | 25,86 % |

Rendimiento en CPU (Apple M6 Mac mini, dos hilos): 55,5× tiempo real; 24,3 minutos de audio alemán (100 clips) transcritos en 26,2 s con un pico de memoria física de 28,26 MB. En reproducción en directo sobre 100 clips de desarrollo de German MLS: 13,87 % de WER, tiempo mediano hasta el primer texto de 1,28 s y retardo mediano tras el fin del audio de 158 ms.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU y el runner referencia compilaciones para macOS con Apple silicon.
- Memoria: pico de memoria física reportado de 28,26 MB con el modelo cargado.
- GPU recomendadas: no disponibles; no se indica soporte de GPU.
- Cabe en cualquier CPU consumer moderna: el autor reporta 55,5× tiempo real con dos hilos en un Apple M6 Mac mini.
- Despliegue: runner propio en Rust (`cargo build --manifest-path runner/Cargo.toml --release --locked --bin lautfink`) tras ejecutar `assemble.sh` para ensamblar y verificar los pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 55,5× tiempo real en CPU; tiempo mediano hasta el primer texto de 1,28 s y retardo mediano tras el fin del audio de 158 ms en modo directo.

## Comparativa con modelos similares

| Modelo | Tamaño instalado | WER (German MLS dev) | Licencia | Contexto de audio |
|---|---:|---:|---|---|
| Lautfink | 6,52 MB | 12,78 % | Apache 2.0 | 32 ms – 40 s por clip |
| Lautfink 7MB | 7,20 MB | 12,14 % | no disponible | no disponible |
| Telegram TinyASR | 39,22 MB | 7,11 % | no disponible | incluye detector de voz y modelo francés-alemán |
| Whisper Tiny | 78,20 MB | 25,86 % | no disponible en la información | no disponible |

Los datos de la comparativa proceden del autor y se evaluaron localmente con el mismo criterio de puntuación sobre las 3.469 grabaciones de desarrollo de German MLS (30 hablantes).

## Limitaciones y advertencias

- El modelo solo soporta alemán y devuelve texto en minúsculas sin puntuación, con compuestos con guion unidos; no es apto sin postprocesado para salidas que requieran formato editorial.
- La entrada está limitada a clips de entre 32 ms y 40 s en modo archivo; para audio más largo hay que segmentarlo o usar el modo `--live` por PCM.
- No se han publicado datos sobre sesgos, composición demográfica del entrenamiento ni robustez ante ruido, acento o audio fuera de dominio distinto de los audiolibros de MLS.
- El WER de 12,78 % en desarrollo y 14,61 % en test es sustancialmente peor que el de TinyASR (7,11 %), por lo que en entornos con margen de memoria conviene evaluar alternativas más grandes.
- Las métricas del test oficial (14,61 % WER, 5,94 % CER) figuran con `verified: false` en el model-index, es decir, no están verificadas por un tercero.
- El repositorio ocupa 0,0 GB y los pesos deben ensamblarse con `assemble.sh`; no se detalla el formato exacto de los pesos ni el proceso de ensamblado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `freyavoice/miskal-en` y las dependencias del runner deben revisarse por separado (el autor referencia `NOTICE.md`).
- El runner documentado se probó en macOS con Apple silicon; el comportamiento en Linux, Windows u otras CPUs no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/talipgoek/lautfink
- Modelo base: https://huggingface.co/freyavoice/miskal-en
- Dataset: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Licencia: https://huggingface.co/talipgoek/lautfink/blob/main/LICENSE
- Créditos: https://huggingface.co/talipgoek/lautfink/blob/main/NOTICE.md

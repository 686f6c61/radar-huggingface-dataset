# strangelab/Haas-ja-v1.5-CrispASR-GGUF

## Resumen

Haas-ja-v1.5-CrispASR-GGUF es una cuantizacion en formato GGUF del modelo de reconocimiento automatico del habla japones Haas-ja v1.5, publicado por el usuario strangelab y derivado del modelo base third-intelligence/Haas-ja-v1.5. El repositorio ofrece dos variantes listas para usar con el motor CrispASR en modo totalmente offline: una en Q4\_K de 386.398.304 bytes y otra mixta en Q3 de 295.117.920 bytes (que combina Q2\_K en 48 matrices feed-forward de las capas 4 a 15 con otras precisiones donde el cuantizador lo exige).

El modelo base cuenta con 615.896.096 parametros y esta especializado en transcripcion literal de japones: conversaciones y lecturas de audiolibros. La relevancia de esta publicacion radica en que los GGUF del publicador original no cargan en CrispASR 0.8.61 por un layout de tensores incompatible, por lo que esta conversion adaptada al layout por defecto de CrispASR resuelve el problema de despliegue en macOS arm64 (Apple Silicon) y CPU sin conexion.

La licencia es Apache 2.0, el repositorio ocupa 0.7 GB y el proyecto se ha creado el 18 de diciembre de 2026, con actualizacion el 25 de diciembre de 2026 y 702 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR base third-intelligence/Haas-ja-v1.5; conversion al layout de tensores por defecto de CrispASR) |
| Parametros totales | 615.896.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4\_K (386.398.304 bytes) y Q3 mixta: Q2\_K en 48 matrices feed-forward de capas 4-15, mas otras precisiones (295.117.920 bytes) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF / GGML |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: se parte del modelo third-intelligence/Haas-ja-v1.5 y se convierte al layout de tensores que espera CrispASR en su modo por defecto. La variante etiquetada como Q4\_K mantiene precision Q4\_K en el conjunto de pesos; la variante mixta etiquetada como Q3 aplica Q2\_K especificamente a 48 matrices feed-forward situadas en las capas 4 a 15, conservando otras precisiones en el resto del modelo donde el cuantizador las requiere. El archivo de reproduccion `benchmark.json` del repositorio documenta revisiones de origen, checksums, limites de clips y normalizacion.

Ambos exports omiten los pesos de los modos de voz y de modo alternativo del publicador, por lo que no heredan funcionalidades como seleccion de hablante, streaming, habla prevista o vocabulario personalizado. La evaluacion del autor se realizo con cuatro hilos en CPU sobre Apple M4, usando audios WAV mono de 16 kHz. No se dispone de informacion sobre el dataset exacto de preentrenamiento del modelo base, el numero de tokens de entrenamiento ni si se aplico RLHF o DPO.

## Capacidades

- Transcripcion automatica del habla (ASR) en japones en modo offline, produciendo texto literal.
- Procesamiento de conversaciones cortas (27 clips de dialogo evaluados) y de fragmentos largos de alrededor de un minuto (6 extractos evaluados).
- Transcripcion de audiolibros y lecturas (2 lecturas de LibriVox evaluadas).
- Salida de transcripcion a texto plano mediante el CLI de CrispASR (`-otxt -of transcript`).
- Ejecucion en CPUs Apple Silicon con cuatro hilos, sin conexion a internet una vez descargado el archivo.
- No soporta seleccion de hablante, streaming, habla prevista ni vocabulario personalizado.
- No dispone de tool calling, razonamiento multi-paso, agentes, vision ni audio de entrada adicional; es exclusivamente un sistema ASR.

## Casos de uso

- Transcripcion offline de reuniones y conversaciones de equipo en japones: el modelo procesa clips cortos y extractos de aproximadamente un minuto con errores medidos (515 ediciones sobre 1.741 caracteres en Q3 y 503 en Q4\_K), adecuado para entornos sin conectividad como grabaciones confidenciales o en zonas con red restringida.
- Digitalizacion de audiolibros y lecturas en japones: los resultados sobre LibriVox (187 ediciones en Q3, 179 en Q4\_K sobre 1.109 caracteres) indican un comportamiento mejor en habla leida que en conversacion, lo que hace esta variante util para pipelines de transcripcion de archivos de audio de larga duracion.
- Aplicaciones de escritorio en macOS Apple Silicon: el despliegue via CrispASR 0.8.61 con backend `haas` permite integrar ASR en herramientas nativas sin GPU dedicada, dado que la evaluacion se realizo en CPU M4.
- Subtitulado y archivo de contenido en japones: la salida a texto plano con `-otxt` facilita la generacion de transcripciones base que luego pueden formatearse o sincronizarse en etapas separadas.
- Sistemas de notas de voz y dictado personal: los archivos de 295-386 MB caben en equipos consumer y permiten transcripcion privada de notas sin enviar audio a servicios en la nube.
- Investigacion y evaluacion de modelos ASR: las dos cuantizaciones publicadas junto con `benchmark.json` permiten reproducir y comparar variantes de precision en el mismo conjunto de datos (haas-ja-dialogue-and-readings).

## Benchmarks y rendimiento

Los datos proceden del `model-index` del autor, ejecutados en CPU Apple M4 con cuatro hilos. La metrica es numero de ediciones de caracteres (inserciones, borrados y sustituciones); cuanto menor, mejor.

| Variante | Prueba | Ediciones | Caracteres de referencia |
|---|---|---:|---:|
| Q3 mixta | 27 clips de dialogo corto | 515 | 1.741 |
| Q4\_K | 27 clips de dialogo corto | 503 | 1.741 |
| Q3 mixta | 6 extractos largos de dialogo | 871 | 2.568 |
| Q4\_K | 6 extractos largos de dialogo | 833 | 2.568 |
| Q3 mixta | 2 lecturas LibriVox | 187 | 1.109 |
| Q4\_K | 2 lecturas LibriVox | 179 | 1.109 |

Comparativa incluida en la model card con el modelo v1.0 y el Q4\_K del publicador:

| Modelo | Tamano (MB) | Dialogo corto | Dialogo largo | Audiolibros |
|---|---:|---:|---:|---:|
| v1.0 Q4\_K (cstr) | 386 | 539 | 890 | 187 |
| v1.0 Q3 mixta (strangelab) | 295 | 551 | 887 | 188 |
| v1.5 Q4\_K app del publicador | 361 | 517 | 860 | 185 |
| v1.5 Q4\_K este repo | 386 | 503 | 833 | 179 |
| v1.5 Q3 mixta este repo | 295 | 515 | 871 | 187 |

El autor advierte de que la muestra es pequena y no permite establecer una clasificacion general; en concreto, el modelo Q3 mixta comete mas errores en habla larga que el Q4 del publicador.

## Requisitos de hardware

- VRAM/espacio en disco: 295.117.920 bytes (Q3 mixta) y 386.398.304 bytes (Q4\_K), segun los datos del repositorio. No se reporta VRAM especifica.
- GPU recomendadas: la evaluacion publicada es exclusivamente en CPU Apple M4 con cuatro hilos; no se reportan resultados en GPU dedicadas.
- Compatibilidad consumer: ambos archivos ocupan menos de 400 MB, por lo que caben en equipos con 4 GB o mas de RAM incluso en configuracion CPU. En Apple Silicon es viable en cualquier Mac con M-series.
- Despliegue: motor CrispASR 0.8.61 (macOS arm64 CLI probado), backend `haas`, con seleccion explicita de archivo (`--hf-repo strangelab/Haas-ja-v1.5-CrispASR-GGUF:<fichero>` o `-m /ruta/al/fichero` en modo offline). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Contexto | Rendimiento observado (dialogo corto) |
|---|---|---:|---:|---|---|---:|
| Haas-ja-v1.5-CrispASR-GGUF Q4\_K | 615.896.096 | GGUF | 386 MB | Apache 2.0 | no disponible | 503 ediciones |
| Haas-ja-v1.5-CrispASR-GGUF Q3 mixta | 615.896.096 | GGUF | 295 MB | Apache 2.0 | no disponible | 515 ediciones |
| Haas-ja v1.5 Q4\_K (publicador, third-intelligence) | 615.896.096 | GGUF propio | 361 MB | Apache 2.0 | no disponible | 517 ediciones |
| Haas-ja v1.0 Q4\_K (cstr) | no disponible | GGUF | 386 MB | no disponible | no disponible | 539 ediciones |
| Haas-ja v1.0 Q3 mixta (strangelab) | no disponible | GGUF | 295 MB | no disponible | no disponible | 551 ediciones |

## Limitaciones y advertencias

- Confusion de nombres de archivo: el publicador y este repositorio usan el mismo nombre `haas-ja-v1.5-q4_k.gguf`. El archivo de CrispASR mide 386.398.304 bytes; el del publicador mide 360.813.344 bytes y tiene otro layout. Si ambos coexisten, CrispASR puede fallar al cargar ("failed to load"). Requiere seleccion explicita del repositorio o renombrado local.
- Solo japones: no hay soporte multilingue declarado.
- Errores frecuentes de transcripcion por voces solapadas, muletillas, nombres propios y variantes ortograficas. Ningun clip corto de las pruebas fue perfecto.
- Repeticion ocasional: ambos archivos repitieron una palabra en un extracto largo; CrispASR advierte de repeticion con pesos japoneses de baja precision.
- Muestras pequenas: las metricas provienen de 27 clips cortos, 6 extractos largos y 2 lecturas; no son suficientes para un ranking general.
- Funcionalidades ausentes: los exports no incluyen pesos de voz ni de modo alternativo; no soportan seleccion de hablante, streaming, habla prevista ni vocabulario personalizado.
- No se ha probado en llamadas en vivo ni en sincronizacion de subtitulos.
- La salida con cinco segundos de silencio fue texto vacio.
- El modelo base es de terceros (third-intelligence/Haas-ja-v1.5); esta ficha no cubre otros modos del publicador, que deben usarse con su software oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Haas-ja-v1.5-CrispASR-GGUF
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- GGUF oficial del publicador: https://huggingface.co/third-intelligence/Haas-ja-v1.5-GGUF
- Software del publicador (Haas-ASR): https://github.com/third-intelligence/Haas-ASR
- Release CrispASR 0.8.61: https://github.com/CrispStrobe/CrispASR/releases/tag/v0.8.61
- Dataset IngCrowd (dialogos japoneses): https://huggingface.co/datasets/IngCrowd/japanese-themed-dialogue
- Lectura LibriVox de referencia (ごん狐): https://archive.org/details/gongitsune_um_librivox
- Variante previa v1.0 Q4\_K: https://huggingface.co/cstr/Haas-ja-v1.0-GGUF
- Variante previa v1.0 Q3 mixta: https://huggingface.co/strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed
- Benchmark de reproduccion del repositorio: ./benchmark.json

# Trinity-Inference/cohere-transcribe-2.0-nano-UD-MXFP4-Q6-GPTQ-GGUF

## Resumen

`Trinity-Inference/cohere-transcribe-2.0-nano-UD-MXFP4-Q6-GPTQ-GGUF` es una cuantizacion GGUF de precision mixta del modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-2.0-nano`, publicado por Trinity-Inference el 26 de diciembre de 2026. El modelo base es un encoder Conformer de 24 capas con decoder Transformer de 4 capas y 456 millones de parametros, entrenado por Cohere Labs para transcripcion multilingue en 14 idiomas con marcas de tiempo a nivel de palabra.

El checkpoint cuantizado ocupa 352,15 MiB (369.259.552 bytes), lo que corresponde a 6,48 bits por peso (bpw) y supone una reduccion de 2,55x frente al BF16 original (898,3 MiB). Segun la model card, mantiene la precision del modelo sin cuantizar (5,70% de error medio en 14 idiomas frente a 5,69% en BF16, +0,01 puntos porcentuales con intervalos de confianza bootstrap emparejados) y logra el mayor factor de tiempo real entre las cuantizaciones GGUF publicadas del modelo: 36,7x RT en CPU de escritorio de 4 hilos y 83,1x RT en iGPU Vulkan.

Su relevancia actual radica en que permite ejecutar ASR multilingue de calidad cercana a BF16 en hardware de consumo sin GPU dedicada, con un formato compatible con `transcribe.cpp` y Tacita, y sin las alucinaciones en audio no vocal que presentan alternativas de la misma franja de tamano (0/108 frente a 108/108 en `whisper-large-v3-turbo-Q4_K_M`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer (24 capas) + decoder Transformer (4 capas) |
| Parametros totales | 456.018.823 (metadatos Hub); 456M segun model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio a 16 kHz; duracion maxima de chunk no especificada) |
| Tipos de cuantizacion | GGUF de precision mixta UD-MXFP4-Q6-GPTQ (6,48 bpw); cabezas de marcas de tiempo en F32 |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`cohere-transcribe-2.0-nano-UD-MXFP4-Q6-GPTQ.gguf`, 369.259.552 bytes) |

Datos adicionales del checkpoint: SHA-256 `8e7e78c3399fcd399d4a2fed7edfdd0501557a8ee62907adc085db276c8e1948`; tamano del repositorio 0,4 GB; pipeline `automatic-speech-recognition`; tasa de muestreo de entrada 16 kHz.

## Arquitectura y entrenamiento

El modelo base `cohere-transcribe-2.0-nano` emplea una arquitectura hibrida secuencia-a-secuencia compuesta por un encoder Conformer de 24 capas (convolucion + autoatencion, habitual en ASR por su capacidad de capturar dependencias locales y globales) y un decoder Transformer autorregresivo de 4 capas. Trabaja sobre audio de 16 kHz y genera transcripciones con marcas de tiempo nativas a nivel de palabra mediante dos cabezas de marcas de tiempo dedicadas, que esta cuantizacion mantiene en F32 para no degradar su precision.

La cuantizacion de Trinity-Inference parte del GGUF intermedio de `handy-computer/cohere-transcribe-2.0-nano-gguf` y aplica una combinacion de MXFP4 (formato de coma flotante de 4 bits con escala compartida por bloque) y Q6 con GPTQ, manteniendo las capas lineales del encoder en una precision mixta compatible con `CPU_REPACK`. El autor indica que esta decision evita los caminos de ejecucion sin repack de Q5_K que lastran las builds estandar Q4_K_M y Q5_K_M, lo que explica que este checkpoint sea un 23% mas rapido en CPU que Q4_K_M pese a ser mas grande. No se dispone de informacion en la proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla multilingue en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Marcas de tiempo a nivel de palabra nativas (las dos cabezas de timestamps se conservan en F32).
- Dos modos de transcripcion: `verbatim` (transcripcion literal con disfluencias) y `clean` (transcripcion normalizada).
- Deteccion automatica de idioma sin indicacion previa.
- Robustez ante audio no vocal: 0 alucinaciones en 108 ejecuciones multilingues de audio no hablado.
- Ejecucion local en CPU con repack y en GPU integrada con Vulkan.
- No incluye tool calling, capacidad de agentes, vision ni audio-audio; es un modelo ASR puro.

## Casos de uso

- Transcripcion de reuniones y actas en entornos sin GPU: con 36,7x RT en un Ryzen 7 8845H de 4 hilos, una reunion de una hora se transcribe en menos de dos minutos en CPU, y las marcas de tiempo a nivel de palabra permiten segmentar y atribuir intervenciones.
- Subtitulado y generacion de SRT en tiempo casi real: las marcas de palabra nativas evitan un paso posterior de alineamiento forzado, y el factor 83,1x RT en iGPU Vulkan permite subtitular en directo en portatiles.
- Búsqueda y recuperacion sobre archivos audiovisuales: transcripcion masiva de archivo con normalizacion `clean`, indexando el texto y usando los timestamps para saltar al fragmento exacto en el reproductor.
- Atencion al cliente telefónica: transcripcion de llamadas en espanol, portugues, italiano o frances con un modelo de 352 MiB desplegable en contenedor sin GPU, cumpliendo requisitos de residencia local de datos.
- Sistemas de accesibilidad en tiempo real: dictado y transcripcion en aplicaciones de escritorio o moviles con encoder Conformer de 24 capas, ejecutando en la propia CPU del dispositivo con latencia inferior al tiempo real.
- Generacion de conjuntos de datos de habla: transcripcion de corpus FLEURS-like o grabaciones de campo multilingues, con control del modo `verbatim` para conservar disfluencias utiles en entrenamiento.
- Filtrado de contenido no vocal: la ausencia de alucinaciones en las 108 pruebas de audio no vocal lo hace adecuado para pipelines que reciben audio heterogeneo (musica, ruido, silencios) y en los que alternativas como Whisper producen texto inventado.

## Benchmarks y rendimiento

Evaluacion sobre el split de test completo de FLEURS en 14 idiomas (9.911 enunciados), formato W4A16, normalizacion de texto Whisper, CER para zh/ja/ko y WER para el resto. Hardware de medida: Ryzen 7 8845H (CPU, 4 hilos) y Radeon 780M (Vulkan), corpus de 140 clips y 26,9 minutos.

| Modelo | Tamano | Core-6 (zh/ja/ko/vi/ar/el) | Media 14 idiomas | Delta vs BF16 (IC 95%) | Audio no vocal | MAE marcas | CPU 4t (completo/ABBA) | Vulkan (completo/ABBA) |
|---|---:|---:|---:|---|---:|---:|---:|---:|
| BF16 | 898,3 MiB | 6,34% | 5,69% | Referencia | 0/108 | 0,00 ms | 13,5x / — | 39,5x / — |
| Q8_0 | 503,4 MiB | 6,33% | 5,68% | -0,01 pp [-0,03, +0,01] | 0/108 | — | 22,4x / — | 64,3x / — |
| Q6_K | 401,3 MiB | 6,28% | 5,65% | -0,04 pp [-0,08, +0,00] | 0/108 | 0,33 / 0,23 ms | 33,3x / 34,8x | 72,7x / 73,8x |
| Q5_K_M | 367,9 MiB | 6,32% | 5,68% | -0,01 pp [-0,04, +0,03] | 0/108 | 0,97 / 0,93 ms | 33,6x / 32,0x | 70,7x / 69,8x |
| UD-MXFP4-Q6-GPTQ (este) | 352,2 MiB | 6,35% | 5,70% | +0,01 pp [-0,04, +0,06] | 0/108 | 1,17 / 1,22 ms | 36,7x / 35,0x | 83,1x / 76,6x |
| Q4_K_M | 319,2 MiB | 6,35% | 5,72% | +0,03 pp [-0,01, +0,07] | 0/108 | 1,72 / 1,79 ms | 29,8x / 28,4x | 75,3x / 73,9x |

| Modelo (GGUF multilingues < 1 GB) | Tamano | Idiomas (de 14) | Core-6 | Media 14 | Alucin. no vocal | CPU 4t | Vulkan |
|---|---:|---:|---:|---:|---:|---:|---:|
| cohere-transcribe-2.0-nano-UD-MXFP4-Q6-GPTQ | 352,2 MiB | 14 | 6,35% | 5,70% | 0/108 | 36,7x RT | 83,1x RT |
| whisper-large-v3-turbo-Q4_K_M | 511,2 MiB | 14 | 9,35% | 7,42% | 108/108 | 1,6x RT | 10,6x RT |
| whisper-medium-Q4_K_M | 480,8 MiB | 14 | 13,32% | 10,11% | 37/108 | 2,6x RT | 11,5x RT |
| Qwen3-ASR-0.6B-Q4_K_M | 562,3 MiB | 14 | 20,03% | 15,50% | 9/108 | 8,7x RT | 23,6x RT |
| whisper-small-Q8_0 | 257,3 MiB | 14 | 21,83% | 16,07% | 16/108 | 4,7x RT | 24,1x RT |
| Fun-ASR-MLT-Nano-2512-Q4_K_M | 531,2 MiB | 10 | 25,33% | — | 108/108 | 5,9x RT | 17,8x RT |
| SenseVoiceSmall-Q8_0 | 241,0 MiB | 4 (zh/ja/ko/en) | — | — | 72/72 | 27,5x RT | 64,6x RT |

Precision por idioma (extracto de la tabla publicada, utterances sobre FLEURS):

| Idioma | Codigo | Metrica | Enunciados | BF16 | Este quant |
|---|---|---|---:|---:|---:|
| Mandarín | zh | CER | 945 | 5,97% | 6,08% |
| Japones | ja | CER | 650 | 4,25% | 4,27% |
| Coreano | ko | CER | 382 | 4,70% | 4,68% |
| Vietnamita | vi | WER | 857 | 7,09% | 6,83% |
| Arabe | ar | WER | 428 | no disponible en el extracto | no disponible en el extracto |

Los resultados completos por idioma no estan disponibles en la informacion proporcionada (la tabla se corta tras el arabe).

## Requisitos de hardware

- VRAM/almacenamiento: 352,15 MiB para los pesos en disco; en ejecucion el consumo de memoria del proceso no esta cuantificado, aunque la model card mide RSS sobre un corpus de 140 clips.
- CPU: el fabricante reporta 36,7x RT (35,0x en prueba ABBA) en un Ryzen 7 8845H con 4 hilos, es decir, se transcribe audio 35 veces mas rapido que el tiempo real sin GPU dedicada.
- GPU integrada: 83,1x RT (76,6x en ABBA) en una Radeon 780M con backend Vulkan.
- Cabe en cualquier GPU de consumo: con 352 MiB de pesos es viable incluso en GPUs con 2 GB de VRAM; los resultados publicados son de iGPU, no hay mediciones en dGPU de fabrica.
- Opciones de despliegue: `transcribe.cpp`, Tacita, y cualquier backend GGUF compatible con llama.cpp que soporte MXFP4 y GPTQ; el checkpoint esta optimizado para el camino `CPU_REPACK` de transcribe.cpp.
- Latencia: factor de tiempo real superior a 35x en CPU y 76x en iGPU; la MAE de marcas de tiempo es de 1,17-1,22 ms frente a 0,00 ms del BF16 y 0,33-0,23 ms de Q6_K.
- Alternativas oficiales en la misma familia para ajustar el compromiso memoria/precision: Q8_0 (503,4 MiB, 22,4x CPU), Q6_K (401,3 MiB, 33,3x) y Q4_K_M (319,2 MiB, 29,8x).

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Error medio 14 | Alucin. no vocal | CPU 4t | Vulkan | Licencia | Formato |
|---|---:|---:|---:|---:|---:|---:|---|---|
| cohere-transcribe-2.0-nano UD-MXFP4-Q6-GPTQ | 352,2 MiB | 14 | 5,70% | 0/108 | 36,7x | 83,1x | Apache-2.0 | GGUF |
| whisper-large-v3-turbo Q4_K_M | 511,2 MiB | 14 | 7,42% | 108/108 | 1,6x | 10,6x | MIT (modelo pesos) | GGUF |
| Qwen3-ASR-0.6B Q4_K_M | 562,3 MiB | 14 | 15,50% | 9/108 | 8,7x | 23,6x | Apache-2.0 | GGUF |
| SenseVoiceSmall Q8_0 | 241,0 MiB | 4 | — | 72/72 | 27,5x | 64,6x | no disponible | GGUF |

Frente a Whisper large-v3-turbo cuantizado, este checkpoint es un 31% mas pequeno, tiene 1,72 puntos porcentuales menos de error medio y evita por completo las alucinaciones en audio no vocal, con una ventaja de velocidad de 23x en CPU y 7,8x en Vulkan. Qwen3-ASR-0.6B queda por debajo en precision (15,50% frente a 5,70%) y es 1,6x mas grande. SenseVoiceSmall solo cubre 4 idiomas y alucina en todas las pruebas de audio no vocal.

## Limitaciones y advertencias

- La cuantizacion introduce un aumento de la MAE de marcas de tiempo hasta 1,17-1,22 ms, frente a 0,00 ms en BF16; los timestamps a nivel de palabra no son exactos al milisegundo.
- El error es ligeramente superior al BF16 en mandarín (6,08% frente a 5,97%), aunque el intervalo de confianza global del diferencia es [-0,04, +0,06] pp, compatible con cero.
- Cobertura limitada a 14 idiomas: no incluye espanol de America con variantes especificas cuantificadas ni idiomas con menos recursos como catalan, euskera o gallego, que pueden degradarse si se forzan.
- El checkpoint esta construido y validado para `transcribe.cpp` y Tacita: ejecutarlo en otros backends GGUF puede perder la ventaja de rapidez del camino `CPU_REPACK` o no soportar MXFP4 GPTQ.
- Licencia Apache-2.0, compatible con uso comercial, pero no se especifica en la informacion disponible la licencia del modelo base `CohereLabs/cohere-transcribe-2.0-nano` ni condiciones adicionales de uso aceptable de Cohere.
- Los benchmarks proceden del propio autor (Trinity-Inference) en un unico portatil (Ryzen 7 8845H y Radeon 780M); no hay verificacion independiente ni resultados en GPU dedicada.
- No hay informacion disponible sobre sesgos demograficos o dialectales del modelo base, ni sobre el dataset de entrenamiento.
- Riesgo de degradacion en audio de baja calidad, con solapamiento de voces o fuera de los 16 kHz de muestreo; no se proporcionan datos al respecto.
- Solo transcripcion: no genera traducciones, resumenes ni habla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trinity-Inference/cohere-transcribe-2.0-nano-UD-MXFP4-Q6-GPTQ-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- GGUF intermedio fuente: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Runtime Tacita: https://gitlab.com/integral-inference/tacita

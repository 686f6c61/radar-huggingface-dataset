# strickvl/taktak-asr

## Resumen

TakTak (ټک ټک) es un modelo de reconocimiento automático del habla (ASR) para pastún (`ps`) desarrollado por strickvl como fine-tune no oficial sobre el modelo TinyASR de Telegram (variante Zapformer v10 c6). Su propuesta principal es ejecutar transcripción en streaming completamente offline en CPU, sin GPU ni dependencias de nube, con un peso cuantizado a INT4 de 34,15 MiB.

El modelo parte del checkpoint en persa (`fa`) en float32 de TinyASR y se reentrena exclusivamente con datos de licencias Apache-2.0, CC0-1.0 y CC BY 4.0 (Omnilingual ASR Corpus de Meta y FLEURS de Google, entre otros), con particiones estrictas por hablante. Su relevancia radica en que la mayoría de los modelos ASR abiertos para pastún son fine-tunes de Whisper o wav2vec2 de entre 460 MB y 3 GB que requieren GPU y procesan ventanas de 30 segundos; TakTak compite con ellos en precisión con un peso 46 veces menor y una velocidad en CPU del orden de 100 veces superior.

La arquitectura es Zipformer con cuantización INT4 y decodificación en streaming en bloques de 320 ms, sin límite de 30 segundos. El repositorio de Hugging Face tiene un tamaño reportado de 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (Zapformer v10 c6, TinyASR), streaming en bloques de 320 ms |
| Parametros totales | 64M (según la tabla comparativa de la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de streaming de 320 ms, sin límite de 30 s) |
| Tipos de cuantizacion | INT4 (peso distribuido `taktak-ps.tzf.gz`, 34,15 MiB) |
| Idiomas soportados | Pastún (`ps`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tzf.gz` (formato propio del runtime Rust de TinyASR) |

## Arquitectura y entrenamiento

TakTak se construye sobre TinyASR de Telegram (`TelegramMessenger/TinyASR`), una arquitectura Zipformer (Zapformer v10 c6) que emplea un runtime en Rust sin dependencias (`dkaraush/tinyasr`). La inferencia es puramente en CPU y el modelo procesa audio en streaming continuo con bloques de 320 ms, lo que elimina la segmentación fija de 30 segundos típica de Whisper. El checkpoint de partida es la versión en persa (`fa`) en float32 de TinyASR, sobre la que se aplica un fine-tune a pastún.

El entrenamiento utiliza exclusivamente datos con licencias permisivas: `facebook/omnilingual-asr-corpus` (variantes Southern, Northern y Central Pashto) y `google/fleurs`, junto con Common Voice 22, 26 y 28 y Common Voice Spontaneous Speech 6.0 para evaluación. Las particiones se realizaron de forma estricta por hablante (speaker-disjoint). La cuantización a INT4 se documenta con comprobaciones de QAT (quantization-aware training) en el repositorio de GitHub. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. El repositorio incluye un parche de rendimiento para x86-64 con AVX-512 (`patches/tinyasr-x86-speed.patch`) que multiplica por algo más de 2 la velocidad de transcripción en CPU.

## Capacidades

- Transcripción de voz a texto en pastún (`ps`) en streaming continuo con bloques de 320 ms.
- Inferencia completamente offline en CPU, sin GPU ni llamadas a API en la nube.
- Procesamiento de audio en formato `.wav`, `.flac`, `.mp3`, `.m4a` y `.ogg` desde el script `scripts/transcribe.py`.
- Reconocimiento de voz con soporte de decodificación beam search (por ejemplo, `--beam 4`).
- Capacidad de transcripción de audio de formato largo sin la restricción de ventana de 30 segundos de los modelos Whisper.
- Rendimiento alto en CPU: hasta 113× tiempo real con 4 hilos en x86-64 con AVX-512 (53× con el runtime original) y 575–663× tiempo real en lotes sobre 16 núcleos.
- Normalizador de texto pastún incluido (`scripts/normalize_pashto.py`) que preserva las cinco variantes de la letra *yeh* (`ی / ي / ې / ۍ / ئ`).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada como modalidad multimodal ni razonamiento multietapa. El modelo es específicamente ASR.

## Casos de uso

- Transcripción de entrevistas y grabaciones de campo sensibles: el modelo procesa audio localmente en un portátil sin enviar datos a ninguna API en la nube y sin necesidad de GPU, lo que encaja con material periodístico, clínico o de investigación con requisitos de privacidad.
- Subtitulado y transcripción en directo de reuniones en pastún: el streaming en bloques de 320 ms y la ausencia de límite de 30 segundos permiten transcribir conversaciones largas en tiempo real en una máquina de sobremesa.
- Transcripción masiva en entornos con recursos limitados: a 113× tiempo real con 4 hilos, una hora de audio se transcribe en unos 32 segundos, lo que permite procesar archivos por lotes en servidores de CPU sin GPU.
- Digitalización de archivos de radio o televisión en pastún: el modelo soporta audio largo (monólogos de ~66 segundos de media en pruebas de Common Voice Spontaneous Speech) sin segmentación manual.
- Integración en aplicaciones de escritorio o móviles: los 34,15 MiB del peso INT4 caben en dispositivos con poca memoria y el runtime Rust no tiene dependencias externas, lo que facilita empaquetar el modelo en herramientas locales.
- Investigación en lingüística computacional y dialectología pastún: las tablas por dialecto (Southern, Northern, Central) permiten analizar errores sistemáticos y comparar variantes regionales con un modelo homogéneo.
- Evaluación reproducible de ASR en pastún: el repositorio de GitHub incluye manifiestos y scripts (`scripts/eval_tzf.py`) para reproducir los resultados con el mismo normalizador de texto.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 6 conjuntos de prueba de pastún (6.725 clips, 14,78 horas: Common Voice 22, Common Voice 26, Google FLEURS y Meta Omnilingual Southern, Northern y Central Pashto), con normalización de texto idéntica y velocidad medida con 4 hilos de CPU:

| Modelo | Tamaño | Streaming | WER normalizado (6 benchmarks) | CER normalizado | Velocidad CPU (4 hilos) |
|---|---:|---:|---:|---:|---:|
| `nassimjp/whisper-v1-pashto-turbo` (809M) | ~1,54 GiB | No | 16,79% | 6,78% | 1,1× RT |
| **TakTak (`taktak-ps.tzf.gz`, 64M INT4)** | **34,15 MiB** | **Sí (320 ms)** | **17,12%** | **6,92%** | **113,2× RT** |
| `hf-audio/omniasr-ctc-1b-v2` (Meta, 976M) | ~1,86 GiB | No | 22,66% | 7,75% | 3,4× RT |
| `mibarhim/whisper-small-pashto` (244M) | ~461 MiB | No | 25,53% | 10,68% | 2,6× RT |
| `Nasimbahar/pashto-ghag-whisper-medium` (769M) | ~1,46 GiB | No | 26,11% | 15,38% | 1,1× RT |
| `uzair0/Katib-ASR` (Whisper Large v3, 1,55B) | ~2,95 GiB | No | 28,68% | 10,27% | 0,6× RT |
| `hf-audio/omniasr-ctc-300m-v2` (Meta, 300M) | ~600 MiB | No | 33,63% | 11,27% | 8,9× RT |
| `ihanif/wav2vec2-xls-r-300m-pashto` (315M) | ~602 MiB | No | 55,57% | 20,57% | 8,4× RT |
| `openai/whisper-large-v3` (zero-shot, 1,55B) | ~2,95 GiB | No | 78,06% | 28,31% | 0,6× RT |
| `openai/whisper-tiny` (zero-shot, 39M) | ~75 MiB | No | 136,16% | 130,34% | 13,7× RT |

Resultados adicionales reportados:

| Conjunto de prueba | Clips | WER normalizado | CER | Velocidad |
|---|---:|---:|---:|---:|
| Common Voice 28.0 (speaker-disjoint) | 2.014 | 14,38% | 5,81% | 136,9× RT |
| Common Voice Spontaneous Speech 6.0 (~66 s/media, 12 hablantes) | 85 | 34,46% | 18,04% | 77,0× RT |
| FLEURS sin dígitos | — | 28,8% (frente a 30,0% con dígitos) | — | — |

Por dialecto, TakTak supera al Whisper Turbo de 809M en grabaciones de campo del sur (16,0% vs 17,4%) y del norte (12,8% vs 14,0%) de pastún.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo corre en CPU sin GPU.
- Memoria RAM: no disponible de forma explícita; el peso cuantizado ocupa 34,15 MiB, por lo que la huella en memoria es mínima.
- GPU recomendadas: ninguna; no es necesario GPU. Funciona en cualquier CPU x86-64 (con AVX-512 se logra el rendimiento máximo de 113× RT con 4 hilos; sin el parche, 53× RT).
- Cabe en GPU de consumo: sí, aunque el diseño es CPU-first; al ser de 34,15 MiB, cabría en cualquier GPU, pero no se documentan benchmarks en GPU.
- Opciones de despliegue: runtime Rust sin dependencias (`dkaraush/tinyasr`), script Python `scripts/transcribe.py`, evaluación con `scripts/eval_tzf.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: streaming en bloques de 320 ms; 113× tiempo real en 4 hilos x86-64 (AVX-512), 53× con el runtime sin parche, 575–663× RT en lotes con 16 núcleos. Una hora de audio tarda unos 32 segundos en 4 hilos y unos 10 segundos en 16 núcleos.
- Plataformas: x86-64 documentado (parche AVX-512); no se detalla soporte ARM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | WER 6-bench | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **TakTak** | 64M (INT4) | Streaming 320 ms, sin límite | 17,12% | Apache-2.0 | Hugging Face + GitHub |
| Whisper Turbo Pashto (`nassimjp`) | 809M | Ventana 30 s | 16,79% | No disponible en la información | Hugging Face |
| OmniASR CTC 1B v2 (Meta) | 976M | No streaming | 22,66% | No disponible en la información | Hugging Face |
| Whisper small Pashto (`mibarhim`) | 244M | Ventana 30 s | 25,53% | No disponible en la información | Hugging Face |
| Katib-ASR (Whisper Large v3) | 1,55B | Ventana 30 s | 28,68% | No disponible en la información | Hugging Face |

TakTak es el único modelo en streaming CPU de la comparativa y gana en precisión a todos los modelos de menos de 500 MB. Frente al Whisper Turbo de 809M queda a 0,33 puntos de WER, pero es 46 veces más pequeño y unas 103 veces más rápido en CPU.

## Limitaciones y advertencias

- El modelo escribe los números hablados como palabras, lo que aumenta el WER cuando las referencias contienen dígitos ASCII (en FLEURS sin dígitos, el WER normalizado baja de 30,0% a 28,8%).
- El pastún tiene cinco caracteres distintos de *yeh* (`ی / ي / ې / ۍ / ئ`); el entrenamiento los conserva todos, por lo que un WER estricto puede penalizar diferencias ortográficas que no afectan a la transcripción real.
- El modelo solo cubre pastún (`ps`); no transcribe otros idiomas ni variantes dialectales fuera de las documentadas.
- Es un fine-tune no oficial de la comunidad, no respaldado por Telegram ni por Meta.
- La cuantización INT4 puede introducir degradación adicional en grabaciones con ruido de fondo o acentos poco representados; la model card muestra caída de precisión en habla espontánea (WER 34,46% en Common Voice Spontaneous Speech 6.0).
- No hay datos de sesgos conocidos en la información disponible; el reparto de datos entre dialectos y hablantes no se detalla.
- El formato de pesos `.tzf.gz` y el runtime `tinyasr` no son estándar (no son safetensors, GGUF ni compatibles con vLLM o llama.cpp), lo que limita la integración con infraestructuras habituales.
- El repositorio de Hugging Face registra 0 descargas y 0 likes y un tamaño reportado de 0,0 GB, lo que sugiere un proyecto muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/strickvl/taktak-asr
- GitHub del proyecto: https://github.com/strickvl/taktak-asr
- Documentación de benchmarks: https://github.com/strickvl/taktak-asr/blob/main/docs/benchmarks.md
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Runtime Rust de TinyASR: https://github.com/dkaraush/tinyasr
- Dataset Omnilingual ASR Corpus: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs

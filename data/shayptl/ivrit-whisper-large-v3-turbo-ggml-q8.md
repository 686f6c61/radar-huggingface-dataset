# shayptl/ivrit-whisper-large-v3-turbo-ggml-q8

## Resumen

`shayptl/ivrit-whisper-large-v3-turbo-ggml-q8` es una cuantizacion a q8_0 del modelo de reconocimiento automatico del habla (ASR) en hebreo de ivrit.ai, derivado a su vez de `openai/whisper-large-v3-turbo`. El autor, shayptl, publica el fichero GGML listo para usar con whisper.cpp, evitando al usuario tener que descargar el f16 oficial (1,55 GiB) y cuantizarlo por su cuenta. El resultado ocupa 834 MiB y, segun las mediciones del autor en un servidor ARM64 sin GPU, mantiene la misma tasa de error de palabra (WER) que el f16 y resulta aproximadamente 1,7 veces mas rapido.

La relevancia practica es doble: por un lado, reduce el peso y el consumo de memoria (unos 1,1 GB de RSS frente a 1,9 GB del f16) manteniendo la precision en hebreo; por otro, el proceso de cuantizacion es reproducible byte a byte con whisper.cpp 1.9.1, y el repositorio incluye el sha256 del fichero y de su origen. El instalador de ShayPanel lo descarga fijado a un commit y verifica el checksum, con retroceso al f16 oficial si falla.

No es un modelo nuevo ni un fine-tune adicional: es exclusivamente una conversion de formato y precision. La licencia es Apache 2.0, heredada de ivrit.ai, y conserva el aviso MIT de OpenAI para Whisper large-v3-turbo. No tiene relacion oficial con ivrit.ai ni con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de tipo Whisper (large-v3-turbo), conversion GGML para whisper.cpp |
| Parametros totales | no disponible (el modelo base Whisper large-v3-turbo tiene 809 M parametros; el autor no lo indica en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como contexto de texto; ventanas de audio de 30 s por defecto, con `-ac` configurable (p. ej. 512 = ventana de 10 s) |
| Tipos de cuantizacion | q8_0 (fichero publicado); comparado con f16 y q5_0 en las mediciones del autor |
| Idiomas soportados | hebreo (he); el fine-tune no traduce y degrada la deteccion automatica de idioma |
| Licencia | Apache 2.0 (con aviso MIT de OpenAI Whisper en `LICENSE-MIT-openai-whisper.txt`) |
| Formato de pesos | GGML binario (`ggml-ivrit-turbo-q8_0.bin`) para whisper.cpp |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder con atencion completa, adaptado al hebreo por ivrit.ai mediante fine-tuning. La model card de este repositorio no detalla el dataset ni el procedimiento de entrenamiento de ivrit.ai; remite a la model card del modelo base para esa informacion. No se indica en la informacion disponible si hubo RLHF, DPO ni el numero de tokens de entrenamiento.

La unica transformacion aplicada aqui es la cuantizacion de f16 a q8_0 con `whisper-quantize` de whisper.cpp 1.9.1 (commit `6fc7c33b4c3a2cec83e4b65abd5e96a890480375`, Linux ARM64). Las matrices grandes de pesos pasan a q8_0, mientras que las convoluciones, sesgos, normalizaciones y embeddings posicionales se mantienen en f16/f32. No hay entrenamiento ni fusion de pesos; vocabulario, filtros mel e hiperparametros son identicos al original. El proceso es reproducible: dos ejecuciones produjeron ficheros identicos byte a byte, con sha256 `123a936e686b06d45b52dc1790251a1418841352ca94079ae643d57893ffc9a6`.

## Capacidades

- Transcripcion de voz a texto en hebreo con marcas de tiempo, a partir de audio de 16 kHz mono.
- Generacion de subtitulos para video (el caso de uso del Video Studio de ShayPanel).
- Dictado por voz integrado en aplicaciones (el instalador lo configura como `whisper_model: ivrit-turbo`).
- Ejecucion local sin GPU mediante whisper.cpp, con soporte de hilos (`-t`) y ventana de audio ajustable (`-ac`).
- No soporta traduccion: el fine-tune de ivrit.ai no traduce.
- La deteccion automatica de idioma esta degradada; se recomienda forzar `-l he`.
- No dispone de tool calling, function calling ni razonamiento multi-paso; es un modelo ASR puro.
- No tiene capacidades de vision ni de audio mas alla de la transcripcion.

## Casos de uso

- Subtitulado automatico de video en hebreo: se invoca `whisper-cli -m ggml-ivrit-turbo-q8_0.bin -l he -f audio.wav` sobre el audio extraido con ffmpeg a 16 kHz mono; el modelo genera el texto con marcas de tiempo que se pueden volcar a SRT.
- Dictado por voz en escritorio o servidor sin GPU: con 834 MiB en disco y unos 1,1 GB de RSS, cabe en maquinas modestas y ARM64, lo que permite integrarlo en herramientas de productividad locales.
- Transcripcion por lotes en servidores ARM64: las mediciones del autor (14,5-18,8 s por ventana de 30 s en un Neoverse-N1 de 4 nucleos) permiten planificar el procesamiento de archivos largos sin acelerador.
- Archivado y busqueda de reuniones o clases en hebreo: el modelo convierte grabaciones en texto indexable, y el menor consumo de memoria permite ejecutar varias instancias en paralelo en el mismo host.
- Integracion en pipelines de CI o scripts de automatizacion: el fichero se descarga con `hf download` o `curl` y se verifica con `sha256sum -c SHA256SUMS`, lo que facilita despliegues reproducibles.
- Uso dentro de ShayPanel: el instalador lo selecciona como modelo de transcripcion del Video Studio y como motor de dictado, con retroceso automatico al f16 oficial si el repositorio no esta accesible o el checksum no coincide.
- Prototipado de aplicaciones ASR en hebreo con presupuesto de memoria ajustado: frente al f16 (1,9 GB de RSS), el q8_0 deja mas margen para otros procesos en el mismo equipo.

## Benchmarks y rendimiento

Mediciones del autor en un ARM64 de 4 nucleos (Neoverse-N1), sin GPU, whisper.cpp 1.9.1, `-t 4`, `-l he`, con el servidor bajo carga (load 2-9). No se midio x86.

| Metrica | q8_0 (este fichero) | f16 (ivrit.ai) | q5_0 |
|---|---|---|---|
| Tamano del fichero | 834 MiB | 1.550 MiB | 547 MiB |
| Encoder, una ventana de 30 s | 14,5-18,8 s | 25,9-28,8 s | 39,9-54,3 s |
| Clip de 35 s: tiempo total / WER | 67,6 s / 2,9% | 81-83 s / 2,9% | 184 s / 2,9% |
| 54 s de habla real: tiempo total | 45,5 s | 70-102 s | 142 s |
| Memoria (RSS) | ~1,1 GB | ~1,9 GB | ~0,9 GB |

Comprobaciones adicionales: en tres clips cortos de hebreo (7-8 s), q8_0 y f16 produjeron el mismo texto; con `-ac 512` (ventana de 10 s) un clip de 7 s tardo 6,6-11 s en total sin perdida de precision; y una prueba de sanidad sobre este fichero concreto con un clip de 8,2 s dio 13 de 13 palabras correctas (WER 0%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM: no requiere GPU; en CPU el consumo medido es de aproximadamente 1,1 GB de RSS para q8_0.
- GPU recomendadas: no aplica para whisper.cpp en este formato; el autor solo midio en CPU ARM64. Para aceleracion GPU habria que usar otros backends (por ejemplo, el modelo original en PyTorch con CUDA), no cubiertos en la model card.
- Cabe en cualquier equipo consumer: 834 MiB en disco y ~1,1 GB de RAM; tambien en placas ARM64 y servidores pequenos.
- Despliegue: whisper.cpp (`whisper-cli`, `whisper-quantize`); el formato GGML no es compatible directamente con vLLM, TGI ni Ollama.
- Latencia y throughput: en el Neoverse-N1 de 4 nucleos, 14,5-18,8 s por ventana de 30 s en el encoder y 67,6 s para un clip de 35 s; el autor indica que en una maquina ociosa los tiempos son menores. No hay datos de x86 ni de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ivrit-whisper-large-v3-turbo-ggml-q8 (este) | no disponible (base 809 M) | ventana de audio de 30 s (ajustable) | WER 2,9% en el clip de prueba; ~1,7x mas rapido que f16 | Apache 2.0 | Hugging Face, 834 MiB |
| ivrit-ai/whisper-large-v3-turbo-ggml (f16) | no disponible (base 809 M) | ventana de audio de 30 s | WER 2,9%; referencia de precision | Apache 2.0 | Hugging Face, 1.550 MiB |
| q5_0 (misma familia) | no disponible (base 809 M) | ventana de audio de 30 s | WER 2,9%, pero 184 s en el clip de 35 s | Apache 2.0 | Generado localmente con whisper-quantize |
| openai/whisper-large-v3-turbo | 809 M | ventana de audio de 30 s | no disponible en esta informacion para hebreo | MIT | Hugging Face |

La comparacion se limita a variantes de la misma familia porque la model card no aporta datos frente a otros sistemas ASR en hebreo.

## Limitaciones y advertencias

- Solo hebreo: el fine-tune no traduce y la deteccion automatica de idioma esta degradada; hay que pasar siempre `-l he`, lo que ademas evita ejecutar el encoder dos veces.
- Riesgo de alucinacion y errores en audio con ruido, acentos o vocabulario tecnico; el WER de 2,9% corresponde a un clip concreto y no garantiza el mismo resultado en dominios distintos.
- Las mediciones de velocidad proceden de un unico servidor ARM64 bajo carga; no hay datos de x86 ni de GPU, por lo que el rendimiento en otras plataformas es incierto.
- La reproducibilidad byte a byte solo se verifico con whisper.cpp 1.9.1 en ARM64; otras versiones pueden generar bytes distintos y romper la comprobacion de checksum.
- Licencia Apache 2.0 permite uso comercial, pero se deben conservar `LICENSE`, `NOTICE` y `LICENSE-MIT-openai-whisper.txt`; el modelo no esta afiliado ni respaldado por ivrit.ai ni por OpenAI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia; no hay historial de mantenimiento.
- El formato GGML esta atado a whisper.cpp; no es portable a otros runtimes sin conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shayptl/ivrit-whisper-large-v3-turbo-ggml-q8
- Modelo base (ivrit.ai, fine-tune en hebreo): https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- Conversion GGML f16 oficial de ivrit.ai: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo-ggml
- Whisper large-v3-turbo de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Codigo de entrenamiento de ivrit.ai: https://github.com/ivrit-ai/asr-training
- ShayPanel (instalador que consume este fichero): https://codeberg.org/shayPatael/panelServer

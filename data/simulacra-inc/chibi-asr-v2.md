# simulacra-inc/chibi-asr-v2

## Resumen
chibi-asr-v2 es un modelo de reconocimiento automático del habla (ASR) en japonés desarrollado por simulacra-inc, diseñado para transcripción en streaming con una latencia de 320 ms por bloque y 25,0 M de parámetros. Convierte audio de 16 kHz en texto mientras el hablante sigue hablando, y los mismos pesos permiten también transcribir una locución completa con contexto total.

El modelo se apoya en una arquitectura zipformer con decodificador transducer, e incluye control sobre muletillas (como えー o あの) y preferencia por palabras registradas por el usuario. Su relevancia radica en que, con solo 25 M de parámetros, obtiene un CER estricto de 8,60 % en streaming y 6,95 % en modo de locución completa sobre asr-ja-bench v2.0, situándose por delante de modelos bastante más grandes como Whisper large-v3 (1.543,5 M) o Kotoba-Whisper v2.0 (756,4 M) en la métrica de locución completa.

Está publicado bajo licencia Apache 2.0, con pesos en safetensors (float32) y etiquetas que mencionan también GGUF, y se distribuye mediante el paquete Python `chibi_asr_v2` del repositorio de GitHub del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer con decodificador transducer |
| Parametros totales | 25,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de streaming de 320 ms por bloque; modo de locución completa con contexto total) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en float32; las etiquetas mencionan GGUF) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32); etiquetas con GGUF |

## Arquitectura y entrenamiento
chibi-asr-v2 emplea una arquitectura zipformer, una variante eficiente de conformer, con decodificador de tipo transducer (RNN-T). El modelo procesa audio a 16 kHz y emite texto en bloques de 320 ms en modo streaming, con una latencia aproximada de 0,45 s según la model card, además de permitir la transcripción de una locución completa con búsqueda en haz de 8.

Los datos de entrenamiento incluyen los conjuntos reazon-research/reazonspeech y espnet/yodas3.1. La model card no detalla el número total de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Como innovaciones destacables, el modelo permite escribir u omitir muletillas (えー, あの), priorizar palabras registradas por el usuario en streaming y operar con decodificación greedy o beam search.

## Capacidades
- Reconocimiento de voz en japonés en streaming, con emisión de texto cada 320 ms.
- Transcripción de locuciones completas con contexto total (modo `recognize`).
- Control de muletillas: opción de escribirlas o eliminarlas (`fillers=True/False`).
- Preferencia por palabras registradas por el usuario (`words=[...]`).
- Decodificación con búsqueda en haz (beam search de 8) o greedy.
- Procesamiento por bloques de cualquier número de muestras en streaming.
- No dispone de capacidades de visión, audio generativo, tool calling ni agentes; es un modelo exclusivamente ASR.

## Casos de uso
- Subtitulado en tiempo real de vídeo japonés: el modelo emite texto cada 320 ms con 0,45 s de latencia, lo que permite generar subtítulos en directo en plataformas de retransmisión o reuniones.
- Transcripción de reuniones y entrevistas: el modo de locución completa con beam search de 8 ofrece un CER estricto del 6,95 %, adecuado para actas y notas automáticas en japonés.
- Atención al cliente con transcripción en vivo: la capacidad de priorizar palabras registradas permite asegurar la transcripción correcta de nombres de producto o términos de marca.
- Sistemas de voz integrados en dispositivos de bajo consumo: con 25 M de parámetros y un checkpoint de 100,1 MB en float32, cabe en dispositivos con recursos limitados.
- Investigación en ASR japonés: el repositorio incluye código de entrenamiento y benchmarks reproducibles sobre asr-ja-bench, útil como línea base ligera.
- Limpieza de muletillas en transcripciones: la opción `fillers=False` permite generar texto más limpio para indexación o búsqueda documental.
- Integración en pipelines de voz a texto con detección de actividad de voz: el modelo está pensado para recibir segmentos con habla detectados por un VAD.

## Benchmarks y rendimiento
CER estricto (flex) y CER kana sobre asr-ja-bench v2.0 (19.817 locuciones de ocho conjuntos), con jacer 1.2, decodificación beam search de 8 y muletillas escritas.

Streaming:

| Modelo | Parametros | CER estricto (flex) | CER kana |
|---|---:|---:|---:|
| Haas-ja-v1.5, latencia 0,80 s | 629,0 M | 5,55 | – |
| chibi-asr-v2, latencia ~0,45 s | 25,0 M | 8,60 (6,36) | 4,16 |
| moonshine-streaming-small-ja | 112,9 M | 9,18 (6,98) | 4,86 |
| nemotron-3.5-asr-streaming-japanese | 626,6 M | 9,89 (7,42) | 4,44 |
| moonshine-streaming-tiny-ja | 27,0 M | 10,87 (8,66) | 5,80 |
| TinyASR ja | 66,5 M | 10,98 (8,69) | 6,28 |

Locución completa (modelos abiertos bajo 10 % y hasta 300 M bajo 11 %, uno por familia):

| Modelo | Parametros | CER estricto (flex) | CER kana |
|---|---:|---:|---:|
| Haas-ja-v1.5 | 629,0 M | 5,11 (2,97) | 2,13 |
| Cohere Transcribe 2.0 | 2.147,3 M | 5,84 (3,53) | 2,46 |
| KLab-ASR v1.0 | 612,9 M | 5,98 (3,65) | 2,73 |
| Kanaria v1.0 | 263,3 M | 6,35 (3,99) | 2,70 |
| Nemotron 3.5 Transcribe 30B-A4B | 33.697,1 M | 6,59 (4,35) | 3,49 |
| chibi-asr-v2 | 25,0 M | 6,95 (4,73) | 3,02 |
| Whisper large-v3 | 1.543,5 M | 7,12 (4,89) | 3,35 |
| Parakeet TDT+CTC 0.6B (ja) | 622,5 M | 7,15 (3,76) | 2,79 |
| Granite-Speech 5.0 470m TurboCTC | 473,0 M | 7,15 (4,62) | 3,64 |
| reazonspeech-k2-v2 | 159,3 M | 7,28 (4,20) | 3,09 |
| Qwen3-ASR 1.7B | 2.349,2 M | 7,53 (5,21) | 3,55 |
| Kotoba-Whisper v2.0 | 756,4 M | 7,93 (5,64) | 3,74 |
| FunASR Nano (2512) | 868,9 M | 9,23 (7,07) | 4,93 |
| japanese-zipformer-base-k2-rs35kh | 96,5 M | 10,37 (7,86) | 7,70 |
| whisper-ja-51M | 51,4 M | 10,90 (8,53) | 5,70 |

Nota: según la model card, Kanaria con el motor Parapper-ASR que añade 320 ms de silencio a cada lado obtiene 6,15 % (flex 3,83 %, kana 2,57 %), y la cifra de streaming de Haas-ja-v1.5 daría 5,91 % a 0,56 s. También se menciona asr-ja-noise-bench, pero los datos quedaron truncados en la información disponible.

## Requisitos de hardware
- VRAM para inferencia: el checkpoint float32 ocupa 100,1 MB; 25,0 M de parámetros en float32 suponen alrededor de 100 MB de pesos, por lo que la inferencia cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la model card; por tamaño, el modelo puede ejecutarse en CPU y en GPUs como RTX 3060, RTX 4090, A100 o H100 sin problemas de memoria.
- Cabe en GPU consumer: sí, en cualquier GPU con más de ~200 MB de VRAM, e incluso en CPU.
- Opciones de despliegue: paquete Python `chibi_asr_v2` (`pip install git+https://github.com/simulacra-inc/chibi-asr-v2`); las etiquetas mencionan GGUF, pero no se detallan runners concretos.
- Latencia y throughput estimados: streaming con latencia de ~0,45 s (bloques de 320 ms); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | CER streaming (estricto) | CER locucion completa (estricto) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| chibi-asr-v2 | 25,0 M | 8,60 | 6,95 | Apache 2.0 | Hugging Face + GitHub |
| Haas-ja-v1.5 | 629,0 M | 5,55 (0,80 s) | 5,11 | no disponible en la info | Hugging Face |
| moonshine-streaming-tiny-ja | 27,0 M | 10,87 | no disponible | no disponible en la info | Hugging Face |
| Whisper large-v3 | 1.543,5 M | no disponible | 7,12 | no disponible en la info | Hugging Face |
| reazonspeech-k2-v2 | 159,3 M | no disponible | 7,28 | no disponible en la info | Hugging Face |

chibi-asr-v2 destaca en streaming dentro de su rango de tamaño (25 M): supera a moonshine-streaming-tiny-ja (27,0 M) y a modelos de más de 100 M y 600 M en CER estricto, aunque queda por detrás de Haas-ja-v1.5 (629,0 M) en precisión.

## Limitaciones y advertencias
- Solo soporta japonés; no hay soporte multilingüe.
- En audio sin habla (silencio digital o ruido muy débil), la búsqueda en haz de `recognize` suele emitir interjecciones cortas como あっ！ o はい。, y el modo streaming puede hacerlo con ruido débil; la búsqueda greedy no emitió texto en esos casos. Es necesaria una detección de actividad de voz previa.
- Índice de alucinación concreto en silencio/ruido, según la model card; no se detallan sesgos demográficos ni otros sesgos.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribución.
- La etiqueta GGUF aparece en los metadatos, pero no se documenta formato de cuantización ni herramientas de conversión.
- El modelo no incluye VAD ni herramientas de post-procesado; la calidad depende del segmentado previo del audio.
- CER en streaming notablemente superior al de locución completa (8,60 % frente a 6,95 %), por lo que en aplicaciones de alta precisión conviene el modo offline.

## Enlaces
- Hugging Face: https://huggingface.co/simulacra-inc/chibi-asr-v2
- GitHub: https://github.com/simulacra-inc/chibi-asr-v2
- Documentación de benchmarks: https://github.com/simulacra-inc/chibi-asr-v2/blob/main/docs/benchmarks.md
- Resultados de benchmarks: https://github.com/simulacra-inc/chibi-asr-v2/tree/main/benchmarks
- Dataset asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Herramienta jacer: https://github.com/third-intelligence/jacer
- Haas-ja-v1.5: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- moonshine-streaming-small-ja: https://huggingface.co/moonshine-ai/moonshine-streaming-small-ja
- nemotron-3.5-asr-streaming-japanese: https://huggingface.co/Parakeet-Inc/nemotron-3.5-asr-streaming-japanese
- moonshine-streaming-tiny-ja: https://huggingface.co/moonshine-ai/moonshine-streaming-tiny-ja
- TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- KLab-ASR v1.0: https://huggingface.co/TUT-SLP-lab/KLab-ASR-v1.0
- Kanaria v1.0: https://huggingface.co/Parakeet-Inc/kanaria
- Nemotron 3.5 Transcribe 30B-A4B: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Whisper large-v3: https://huggingface.co/openai/whisper-large-v3
- Parakeet TDT+CTC 0.6B (ja): https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- Granite-Speech 5.0 470m TurboCTC: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- reazonspeech-k2-v2: https://huggingface.co/reazon-research/reazonspeech-k2-v2
- Qwen3-ASR 1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Kotoba-Whisper v2.0: https://huggingface.co/kotoba-tech/kotoba-whisper-v2.0
- FunASR Nano (2512): https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- japanese-zipformer-base-k2-rs35kh: https://huggingface.co/reazon-research/japanese-zipformer-base-k2-rs35kh
- whisper-ja-51M: https://huggingface.co/efwkjn/whisper-ja-51M

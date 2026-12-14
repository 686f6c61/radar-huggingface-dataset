# Xavrir/perkutut-tdt-0.6b-v1

## Resumen

Perkutut TDT 0.6B v1 es un modelo de reconocimiento automatico del habla (ASR) de 600 millones de parametros, ajustado a partir de `nvidia/parakeet-tdt-0.6b-v3`, que emplea la arquitectura FastConformer-TDT (transducer con decodificacion por token y duracion). Lo desarrolla Xavrir y esta especializado en indonesio y en habla mezclada indonesio-ingles, el registro coloquial conocido como "Jaksel" que se da en reuniones y conversaciones urbanas de Indonesia. El modelo resuelve el problema de transcribir audio real de reuniones (Zoom, Teams, WebRTC) con salida en mayusculas y minusculas y con puntuacion, algo que el checkpoint base no cubre para indonesio.

La relevancia actual del modelo esta en su doble via de despliegue: funciona en GPU mediante NVIDIA NeMo a 1.110,7x tiempo real en una RTX PRO 6000 Blackwell, y en CPU local a traves de sherpa-onnx con cuantizacion selectiva INT8 (909,92 MiB, 80,9x tiempo real sobre 8 hilos de servidor). Esto lo hace util para transcripcion offline en entornos con recursos limitados. Se entreno sobre 1.830,35 horas limpias (2.287,39 horas totales con DSP WebRTC calibrado) y 395.999 enunciados, partiendo de un corpus que combina YODAS2, FLEURS y Common Voice 17.

El modelo se publica bajo licencia CC-BY-4.0, con pesos en formato NeMo y exportacion ONNX para sherpa-onnx, y declara resultados de WER en FLEURS indonesio y en varios conjuntos de evaluacion de reuniones. La version es la v1.0.0 y el autor documenta una progresion clara desde un piloto v0.1 de 273 horas hasta el entrenamiento final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (`EncDecRNNTBPEModel`, `aux_ctc_weight = 0.0`) |
| Parametros totales | ~600 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono, 128 log-mel, normalizacion `per_feature`) |
| Tipos de cuantizacion | FP32 y selective INT8 (`sel_int8`) para sherpa-onnx; exportacion ONNX |
| Idiomas soportados | indonesio (id) e ingles (en), incluido habla mezclada id-en |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo (`.nemo`) y ONNX (sherpa-onnx) |
| Tokenizer | SentencePiece BPE de 8.192 tokens, mixed-case |
| Duraciones TDT | `[0, 1, 2, 3, 4]` |
| Formato de salida | Mayusculas y minusculas con puntuacion |
| Modelo base | `nvidia/parakeet-tdt-0.6b-v3` (CC-BY-4.0) |
| Corpus de entrenamiento | 1.830,35 h limpias / 2.287,39 h totales, 395.999 enunciados |
| Computo de entrenamiento | 1x NVIDIA RTX PRO 6000 Blackwell Server Edition, 25.000 pasos (3.088,51 h de audio vistas), media top-5 de checkpoints |

## Arquitectura y entrenamiento

El modelo es un transducer FastConformer-TDT: un encoder Conformer con atencion eficiente (FastConformer) acoplado a un decoder TDT (Token-and-Duration Transducer) que predice conjuntamente el token y su duracion, lo que acelera la decodificacion frente a un RNN-T clasico. El tokenizer es el BPE de 8.192 tokens del checkpoint base, en mixed-case, y el autor verifico 0 `<unk>` sobre 2.000 enunciados de entrenamiento muestreados. La entrada de audio es a 16 kHz mono con 128 caracteristicas log-mel y normalizacion `per_feature`. El modelo se entreno con `aux_ctc_weight = 0.0`, es decir, sin cabeza CTC auxiliar.

El entrenamiento partio de `nvidia/parakeet-tdt-0.6b-v3` y uso 1.830,35 horas limpias (2.287,39 horas totales tras aplicar DSP WebRTC calibrado) sobre 395.999 enunciados, con 25.000 pasos y 3.088,51 horas de audio vistas, promediando los 5 mejores checkpoints. El autor realizo una ablacion de tokenizer a 4.000 pasos comparando el BPE stock de 8.192 tokens frente a un BPE custom de 1.536 tokens para indonesio+ingles; el vocabulario stock supero al custom en 2,16 pp de WER en `fleurs_id_dev` (IC bootstrap pareado del 95%: 0,94), aunque el brazo custom congelo el encoder durante los primeros 1.000 pasos y el stock no (`freeze_encoder_steps = 0`), lo que introduce un sesgo en la comparacion. No se documenta RLHF ni DPO, al tratarse de un modelo ASR supervisado.

## Capacidades

- Reconocimiento automatico del habla en indonesio con salida en mayusculas y minusculas y puntuacion.
- Transcripcion de habla mezclada indonesio-ingles (code-switching "Jaksel"), con recall de ingles del 97,62% en `meeting_jaksel_dev` y del 90,63% en `private_real_meeting_eval`.
- Transcripcion de audio de reuniones reales (Zoom, Teams) y de audio degradado por WebRTC.
- Inferencia offline en GPU mediante NVIDIA NeMo y en CPU mediante sherpa-onnx con cuantizacion selectiva INT8.
- Exportacion a ONNX para despliegue en sherpa-onnx.
- Deteccion limitada de silencio y no-habla: tasa de alucinacion del 2,50% (1 palabra, 0 bucles) en `silence_nonspeech_test`.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion de reuniones corporativas en Indonesia: el modelo esta ajustado sobre reuniones reales de Zoom y Teams (`private_real_meeting_eval`, WER 5,14%) y maneja habla espontanea con puntuacion, lo que permite generar actas automaticas con contexto de reunion.
- Subtitulado y transcripcion de contenido en indonesio coloquial: el normalizador v1.0.0 preserva formas habladas como `gak`, `udah` o `banget`, adecuado para podcasts y videos donde la transcripcion literal importa.
- Reconocimiento de habla mezclada indonesio-ingles en entornos urbanos: con recall de ingles del 97,62% en `meeting_jaksel_dev`, sirve para equipos bilingues que alternan idiomas en la misma frase.
- Despliegue en CPU sin GPU: con sherpa-onnx `sel_int8` a 80,9x tiempo real sobre 8 hilos y 909,92 MiB, permite transcripcion offline en servidores sin acelerador o en estaciones de trabajo modestas.
- Procesamiento por lotes en GPU: a 1.110,7x tiempo real en una RTX PRO 6000 Blackwell via NeMo, adecuado para transcribir grandes volumenes de audio archivado.
- Transcripcion de audio telefonico o VoIP degradado: el modelo se entreno con DSP WebRTC calibrado y se evaluo en `meeting_webrtc_test` (WER 35,49% en estres sintetico duro), lo que lo hace util en escenarios de red pobre con expectativas de precision mas bajas.
- Investigacion en ASR de code-switching: la ablacion de tokenizer y los conjuntos de evaluacion publicados permiten reproducir y comparar estrategias de vocabulario para indonesio-ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con normalizador v1.0.0. El checkpoint base zero-shot `nvidia/parakeet-tdt-0.6b-v3` obtuvo 93,78% WER (41,92% CER) en un subconjunto de 64 enunciados de `fleurs_id_dev`.

Test congelado v1.0 (1.177 enunciados, 16.219,1 s / 4,51 h):

| Split | Enunciados | NeMo GPU (1.110,7x) | sherpa-onnx FP32 (53,3x) | sherpa-onnx sel_int8 (80,9x CPU) | sel_int8 vs NeMo |
|---|---:|---:|---:|---:|---:|
| `fleurs_id_test` | 687 | 9,13% | 9,06% | 9,01% | -0,12 pp |
| `meeting_spontaneous_test` | 239 | 6,74% | 6,62% | 6,84% | +0,10 pp |
| `meeting_jaksel_test` (id+en) | 40 | 4,63% | 4,21% | 4,56% | -0,07 pp |
| `private_real_meeting_eval` | 61 | 5,14% | 4,82% | 4,82% | -0,32 pp |
| `meeting_webrtc_test` | 150 | 35,33% | 35,77% | 35,49% | +0,16 pp |
| **Overall** | **1.177** | **12,33%** (CER 4,79%) | **12,30%** (CER 4,80%) | **12,31%** (CER 4,80%) | **-0,02 pp** |

Progresion v0.1 (273 h limpias) vs v1_full (1.830,35 h limpias), evaluado en NeMo:

| Split | Enunciados | v0.1 WER | v1_full WER | v1_full CER | Delta (pp) | Recall EN v1_full |
|---|---:|---:|---:|---:|---:|---:|
| `meeting_jaksel_dev` | 29 | 14,29% | 4,62% | 1,65% | -9,66 | 97,62% (41/42) |
| `private_real_meeting_eval` | 61 | 17,26% | 5,14% | 1,94% | -12,11 | 90,63% (29/32) |
| `meeting_spontaneous_dev` | 250 | 17,64% | 6,60% | 2,04% | -11,04 | 97,62% (41/42) |
| `fleurs_id_dev` | 350 | 23,75% | 8,79% | 2,48% | -14,96 | n/a |
| `meeting_webrtc_dev` | 150 | 46,87% | 28,28% | 14,32% | -18,58 | 75,00% (21/28) |
| `silence_nonspeech_test` | 40 | 0,00% | 2,50% (1 palabra, 0 bucles) | n/a | +2,50 | n/a |

## Requisitos de hardware

- GPU: inferencia via NeMo en una RTX PRO 6000 Blackwell Server Edition a 1.110,7x tiempo real. El checkpoint FP32 de ~600 M parametros ocupa aproximadamente 2,4 GB en memoria, por lo que cabe en GPUs de consumo como RTX 4090, RTX 3090 o superiores; no se documentan requisitos minimos de VRAM.
- CPU: sherpa-onnx con `sel_int8` ocupa 909,92 MiB y alcanza 80,9x tiempo real sobre 8 hilos de servidor. sherpa-onnx FP32 alcanza 53,3x tiempo real.
- Despliegue: NVIDIA NeMo (GPU) y sherpa-onnx (CPU, ONNX). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR.
- Latencia y throughput: los factores de tiempo real citados (1.110,7x en GPU, 80,9x en CPU con sel_int8, 53,3x en CPU con FP32) son los unicos datos publicados; no se detallan latencias por utterance.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER FLEURS id test | Licencia | Formato |
|---|---|---|---|---|---|
| Perkutut TDT 0.6B v1 | ~600 M | id, en (code-switching) | 9,13% (NeMo) / 9,01% (sel_int8) | CC-BY-4.0 | NeMo, ONNX |
| `nvidia/parakeet-tdt-0.6b-v3` (base) | ~600 M | multilingue (sin ajuste id) | 93,78% en subconjunto de 64 enunciados de `fleurs_id_dev` | CC-BY-4.0 | NeMo |
| Alternativas ASR indonesio de otro tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con el checkpoint base solo esta disponible en el subconjunto reducido de `fleurs_id_dev` (93,78% WER zero-shot), no en el test completo, por lo que la mejora en `fleurs_id_test` no es directamente atribuible con los datos publicados. No se dispone de datos de otros modelos ASR indonesios en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); no han pasado una evaluacion independiente.
- El WER en audio degradado por WebRTC es alto (35,33% en NeMo, 35,49% en sel_int8 en `meeting_webrtc_test`), por lo que en condiciones de red pobres la calidad cae de forma notable.
- Los conjuntos `meeting_spontaneous`, `meeting_jaksel`, `meeting_webrtc` y `private_real_meeting_eval` usan transcripciones de referencia generadas por doble profesor, y `private_real_meeting_eval` esta pendiente de comprobacion humana, lo que introduce incertidumbre en esas cifras.
- Tasa de alucinacion del 2,50% en silencio/no-habla (1 palabra, 0 bucles); en produccion conviene aplicar deteccion de voz (VAD) previa.
- El modelo cubre solo indonesio e ingles; no soporta otros idiomas.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero obliga a citar al autor y mantener la licencia en obras derivadas; conviene revisar los terminos del checkpoint base `nvidia/parakeet-tdt-0.6b-v3`.
- El repo ocupa 969,6 GB, lo que implica un coste de almacenamiento y descarga elevado para el despliegue.
- La ablacion de tokenizer presenta un sesgo (congelacion del encoder solo en el brazo custom), por lo que la conclusion sobre el vocabulario stock debe tomarse con cautela.
- No se documentan sesgos demograficos, acentuales ni de dominio; el entrenamiento se centra en reuniones y corpus generales, lo que puede limitar el rendimiento en dominios muy especificos (medico, legal, jerga regional no cubierta).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xavrir/perkutut-tdt-0.6b-v1
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Dataset YODAS2: https://huggingface.co/datasets/espnet/yodas2
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17: https://huggingface.co/datasets/fsicoli/common_voice_17_0
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo

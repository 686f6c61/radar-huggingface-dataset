# Olaotse07/click-asr-omni-300m

## Resumen

click-asr-omni-300m es un modelo de reconocimiento automático del habla (ASR) con arquitectura CTC que cubre 13 lenguas del sur de África en una única cabeza compartida, sin necesidad de indicación de idioma ni adaptadores por lengua. Lo desarrolla el usuario Olaotse07 y deriva por ajuste fino de `hf-audio/omniasr-ctc-300m-v2`, con unos 326 millones de parámetros. Su relevancia radica en cubrir las 11 lenguas oficiales de Sudáfrica más Khoekhoegowab (`naq`) y ndebele septentrional (`nde`), incluyendo lenguas con clics consonánticos que los modelos multilingües genéricos suelen transcribir con errores severos.

El modelo se distribuye con un artefacto ONNX INT8 autocontenido de 312 MB pensado para inferencia en CPU, lo que facilita el despliegue en entornos con recursos limitados como centralitas telefónicas o dispositivos de borde. Además incluye un modelo de lenguaje de palabras de 3-gramas sobre 10 lenguas para decodificación beam offline.

La versión v1.1 se publica bajo licencia Apache-2.0 y está orientada a transcripción de audio telefónico (8 kHz) y de corpus de habla general del sur de África.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CTC (OmniASRForCTC) con frontend CNN congelado de 7 capas |
| Parametros totales | 325.982.768 (~326 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio hasta 40 s durante entrenamiento) |
| Tipos de cuantizacion | INT8 dinámica (QUInt8 ONNX); pesos FP32/BF16 en PyTorch |
| Idiomas soportados | af, en, nr, nd, nso, ss, st, tn, ts, ve, xh, zu, naq (13 lenguas del sur de África) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (FP32 e INT8), tokenizador y vocabulario JSON/TXT |

## Arquitectura y entrenamiento

El modelo es una red CTC basada en transformer con un extractor de características convolucional de 7 capas congelado y una cabeza CTC única compartida entre las 13 lenguas. No emplea indicación explícita de idioma ni adaptadores por lengua, por lo que la identificación del idioma es implícita a través de la salida del modelo. El tamaño de pesos (~326 M parámetros) es coherente con un modelo compacto optimizado para CPU.

El entrenamiento se realizó en una RTX 4090 con precisión bf16, usando `ctc_zero_infinity=True`, equilibrado de temperaturas (`alpha=0.5`) y una duración máxima de audio de 40 segundos. El currículo fue en tres etapas: Stage 1 (v0.1, 3.564 pasos, lr=4e-5) sobre `basis-click-speech`, Stage 2 (v1.0) y Stage 3 (v1.1) con datos adicionales de NCHLT, Lwazi-8k, FLEURS (solo evaluación), entre otros. No se detallan en la información disponible el número total de tokens, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla multilingüe en 13 lenguas del sur de África (inglesa, afrikáans, zulú, xhosa, sesotho, setsuana, siSwati, isiNdebele, xitsonga, tshivenda, ndebele septentrional, Khoekhoegowab y ndebele sudafricano distinguido del septentrional).
- Transcripción de audio telefónico (8 kHz) y de corpus de habla general.
- Manejo específico de consonantes de clic: el modelo mejora ampliamente la precisión en clics frente al modelo base zero-shot (recall de clics del 84-88% en varios corpus frente a 0% del base).
- Salida CTC (sin modelo de lenguaje integrado por defecto); puede combinarse con el LM de 3-gramas incluido para decodificación beam.
- No incluye, según la información disponible, capacidades de visión, audio entendimiento (solo ASR), tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües con cambio implícito de idioma (no se requiere especificar idioma por utterance).

## Casos de uso

- Transcripción de llamadas telefónicas en Sudáfrica y países vecinos: el modelo está entrenado y evaluado sobre el corpus Lwazi-8k (audio telefónico de 8 kHz) con 9 lenguas, y su artefacto INT8 de 312 MB permite ejecutarlo en servidores de CPU sin GPU, ideal para centralitas VoIP o centros de atención al cliente.
- Subtitulado y transcripción de contenido audiovisual en lenguas oficiales sudafricanas: el modelo cubre las 11 lenguas oficiales más Khoekhoegowab, lo que permite un único checkpoint para servicios de accesibilidad multilingües.
- Investigación lingüística y documentación de lenguas con clics: el modelo alcanza ~84-88% de recall en clics en varios corpus (Basis `naq`, `xho`, `zul`, `ssw`), lo que lo hace útil para digitalización de corpus orales de lenguas con clics.
- Integración en dispositivos de borde o embebidos: el artefacto ONNX INT8 de 312 MB con un pico de RSS de 1,25 GB (4 hilos, x86_64) permite ejecutarse en mini-PC o servidores modestos; con RTF ≈ 0,03 para audio de 5 s (~33,8× tiempo real).
- Evaluación académica y benchmarking de lenguas de bajos recursos: los splits de test son speaker-disjoint y FLEURS se mantuvo estrictamente fuera de entrenamiento, lo que proporciona una base reproducible para comparar modelos ASR en lenguas del sur de África.
- Sistemas de transcripción para servicios públicos en Sudáfrica (sanidad, educación, administración): el modelo puede transcodificar audio y generar texto en múltiples lenguas sin cambios de infraestructura.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes (todos sobre splits speaker-disjoint, 65.312 utterances):

| Benchmark | Zero-Shot (omniasr-300m-v2) | Stage 2 v1.0 | Stage 3 v1.1 |
|---|---|---|---|
| Basis Click Speech (n=3.482, 5 lenguas) | 57,31% WER / 16,89% CER / 39,79% Click | 33,87% / 7,10% / 17,22% | 33,51% / 7,08% / 16,77% |
| Lwazi-8k Telephony (n=10.647, 9 lenguas) | 65,29% WER / 23,99% CER / 61,83% Click | 33,47% / 7,61% / 25,61% | 32,95% / 7,48% / 25,60% |
| FLEURS (n=3.596, 5 lenguas, eval-only) | 33,24% WER / 8,25% CER / 28,61% Click | 55,64% / 14,61% / 32,98% | 40,17% / 11,02% / 32,94% |
| NCHLT (n=42.198, 10 lenguas SA) | 53,74% WER / 11,99% CER / 48,77% Click | 17,78% / 3,27% / 21,86% | 21,25% / 3,63% / 23,87% |
| NCHLT English (n=5.607, eng) | 40,97% WER / 11,40% CER | 14,24% / 3,03% | 17,54% / 3,66% |

Precisión en clics (v1.1):

| Corpus / Lengua | Utterances | WER (%) | CER (%) | Click-Cluster CER (%) | Click-Place CER (%) | Click Recall (%) |
|---|---:|---:|---:|---:|---:|---:|
| Basis `naq` | 515 | 40,26 | 11,43 | 17,95 | 6,89 | 84,53 |
| Basis `nde` | 287 | 24,26 | 4,39 | 16,29 | 11,74 | 87,88 |
| Basis `ssw` | 365 | 32,63 | 5,74 | 16,00 | 4,33 | 87,33 |
| Basis `xho` | 1.166 | 31,93 | 6,01 | 13,99 | 7,08 | 88,20 |
| Basis `zul` | 1.149 | 38,49 | 7,82 | 19,62 | 14,05 | 84,23 |
| Lwazi-8k `nbl` | 1.189 | 31,73 | 6,00 | 35,64 | 29,46 | 69,80 |
| Lwazi-8k `sot` | 1.190 | 32,36 | 8,94 | 31,15 | 23,77 | 79,51 |
| Lwazi-8k `ssw` | 1.143 | 32,49 | 6,08 | 19,17 | 10,66 | 83,62 |
| Lwazi-8k `xho` | 1.231 | 30,92 | 5,63 | 13,96 | 6,77 | 87,50 |
| Lwazi-8k `zul` | 1.136 | 41,85 | 10,00 | 28,07 | 19,20 | 75,63 |

Datos de velocidad y paridad CPU (v1.1, 4 hilos, x86_64 Linux):

| Artifacto | Tamaño | Peak RSS | 5 s p50/p95 (RTF) | 15 s p50/p95 (RTF) |
|---|---:|---:|---:|---:|
| FP32 ONNX | 1.243,77 MB | 2.025,54 MB | 203,2 / 204,0 ms (0,0406) | 740,9 / 742,2 ms (0,0494) |
| INT8 ONNX | 312,18 MB | 1.256,21 MB | 147,9 / 148,1 ms (0,0296 ≈ 33,8× RT) | 612,2 / 613,8 ms (0,0408 ≈ 24,5× RT) |

Paridad verificada: `frame_argmax_agreement = 1,0` en FP32 (`max_abs_diff = 5,1e-5`) y en INT8 (`max_abs_diff = 3,08`). En 300 utterances estratificadas de Basis, PyTorch BF16 obtuvo 29,76% WER / 6,22% CER / 17,54% Click-Cluster frente a INT8 ONNX 31,05% WER / 6,64% CER (+0,42%) / 18,55% Click-Cluster.

## Requisitos de hardware

- Inferencia en CPU: artefacto ONNX INT8 de 312 MB con pico de RSS de 1,25 GB (4 hilos, x86_64). RTF de ~0,03 para audio de 5 s y ~0,04 para audio de 15 s, lo que supone ~24-34× tiempo real.
- Inferencia en GPU: no se especifican requisitos; los pesos completos en safetensors ocupan ~1,24 GB, por lo que caben en GPUs convencionales (RTX 3090/4090, A10, L4, etc.).
- Cabe en GPU de consumo (sí): cualquier GPU con al menos ~2 GB de VRAM libre puede cargar el checkpoint en BF16/FP16; no se han publicado cifras específicas.
- Opciones de despliegue: `transformers` (modelo PyTorch) y ONNX Runtime (artefacto INT8/FP32). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la documentación disponible.
- Latencia/throughput: ~33,8× RT (5 s) y ~24,5× RT (15 s) en CPU x86_64 con 4 hilos usando ONNX INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Rendimiento de referencia |
|---|---|---|---|---|---|
| Olaotse07/click-asr-omni-300m (v1.1) | ~326 M | audio hasta ~40 s (entrenamiento) | 13 lenguas del sur de África | Apache-2.0 | 33,5% WER Basis / 33,0% WER Lwazi / 40,2% FLEURS / 21,3% NCHLT |
| hf-audio/omniasr-ctc-300m-v2 (base zero-shot) | ~300 M | no disponible | multilingüe (amplio) | no disponible en la información | 57,3% WER Basis / 65,3% WER Lwazi / 33,2% FLEURS / 53,7% NCHLT |
| Olaotse07/clickformer-mini-v1 | no disponible | streaming 320 ms (offline + live) | no disponible | no disponible | no disponible en la información |
| Whisper Large-v3 (referencia externa, no en la información) | no disponible | no disponible | multilingüe | MIT | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el rendimiento varía notablemente entre lenguas (por ejemplo, WER del 24,26% en `nde` frente a 41,85% en `zul`).
- Riesgo de alucinación: como todo modelo ASR CTC, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o fuera de dominio; no se cuantifica en la información disponible.
- Limitaciones de contexto/idioma: aunque el modelo es multilingüe, no cubre lenguas fuera del conjunto de 13; en FLEURS el WER sube al 40,17% (peor que el base zero-shot, 33,24%), lo que indica posible pérdida de generalización en dominios no sudafricanos.
- En NCHLT, v1.1 (21,25% WER) empeora respecto a v1.0 (17,78%); en NCHLT English también sube (17,54% frente a 14,24%). Advertencia importante si se usa en esos dominios.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card señala que el audio de entrenamiento no se redistribuye y que se respetan restricciones de datasets upstream (incluidas condiciones no-TTS de Swivuriso). Verificar esos términos antes de uso comercial.
- Caveat de producción: el modelo es solo CTC ASR (sin modelo de lenguaje integrado por defecto); el LM de 3-gramas incluido es opcional y offline. No se documentan salvaguardas ni filtrado de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Olaotse07/click-asr-omni-300m
- Modelo base: https://huggingface.co/hf-audio/omniasr-ctc-300m-v2
- Hermano con streaming TDT: https://huggingface.co/Olaotse07/clickformer-mini-v1
- Código fuente y scripts: https://github.com/Olaotse07/Click-asr-omni-300m
- Datasets referenciados en la model card: `basis-ai/basis-click-speech`, `dsfsi-anv/multilingual-nchlt-dataset`, `danielshaps/nchlt_speech_eng`, `dsfsi-anv/za-african-next-voices`, `rareRabbit/lwazi-asr-corpus-compressed`, `voice-biomarkers/openslr-32-hq-SA-languages-Afrikaans`, `openslr/librispeech_asr`, `google/fleurs`.

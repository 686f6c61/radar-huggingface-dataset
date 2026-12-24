# Olaotse07/click-asr-omni-300m

## Resumen

`click-asr-omni-300m` es un modelo de reconocimiento automático de voz (ASR) basado en CTC, desarrollado por el usuario Olaotse07 y ajustado a partir de `hf-audio/omniasr-ctc-300m-v2` (~326 M de parámetros). Su objetivo es transcribir de forma conjunta 13 lenguas del sur de África —incluidos los 11 idiomas oficiales de Sudáfrica, Khoekhoegowab (`naq`) y ndebele septentrional (`nde`)— usando una única cabeza CTC compartida, sin identificador de idioma ni cambio de adaptadores.

La relevancia principal del modelo reside en los **idiomas con clics consonánticos** (Khoekhoegowab, xhosa, zulú, swati), que los sistemas multilingües genéricos suelen transcribir mal: el modelo base en modo zero-shot obtiene un 0 % de recall de clics sobre `naq`, mientras que esta versión alcanza un 84,53 %. Se distribuye con un artefacto ONNX INT8 autocontenido de 312 MB pensado para inferencia en CPU, y está orientado a telefonía de banda estrecha (8 kHz), un escenario habitual en la región.

La arquitectura es un encoder de reconocimiento de voz con frontend convolucional congelado de 7 capas y una cabeza CTC; el entrenamiento se realizó con un currículo de tres etapas sobre una única RTX 4090. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de ASR con frontend CNN de 7 capas (congelado) y cabeza CTC compartida (`OmniASRForCTC`) |
| Parametros totales | 325.982.768 (~326 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (duración máxima de entrenamiento: 40,0 s por segmento) |
| Tipos de cuantizacion | Dinámica QUInt8 (ONNX INT8); checkpoint original en FP32/BF16 |
| Idiomas soportados | 13 variantes: afr, eng, nbl, nde, nso, sot, ssw, tsn, tso, ven, xho, zul y naq (Khoekhoegowab) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint `transformers`), ONNX (INT8 y FP32) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `hf-audio/omniasr-ctc-300m-v2` y conserva su frontend convolucional de 7 capas y subsampling (`subsampling.conv_layers`), que se mantiene congelado durante el ajuste fino. La cabeza CTC es única y compartida entre las 13 lenguas, de modo que el modelo no requiere indicar el idioma al transcribir. El entrenamiento empleó `ctc_zero_infinity=True`, un esquema de balanceo por temperatura (`alpha=0.5`) y una duración máxima por segmento de 40,0 s, todo en `bf16` sobre una sola NVIDIA RTX 4090.

El currículo consta de tres etapas. La etapa 1 (v0.1, 3.564 pasos, `lr=4e-5`) usó `basis-click-speech` (93,7 h, 5 lenguas con clics). La etapa 2 (v1.0, 29.235 pasos, `lr=3e-5`) empleó 374.184 enunciados (~515 h) en las 13 lenguas, combinando `basis-click-speech`, NCHLT limitado, `Swivuriso` (~12 h por idioma en streaming) y 37.345 clips reales de 8 kHz de Lwazi, con un 20 % de datos de banda estrecha de 8 kHz y G.711 μ-law generados al vuelo. La etapa 3 corresponde a la versión v1.1 publicada. El conjunto de test es disjunto a nivel de hablante y FLEURS se usó exclusivamente para evaluación, sin datos ni de audio ni de texto en el entrenamiento o en la construcción del modelo de lenguaje.

Se incluye además un modelo de lenguaje opcional de 3-gramas de palabras sobre Wikipedia en 10 lenguas (`lm/sa_multilingual_3gram.json.gz`, 1,18 MB) para decodificación beam offline. Los artefactos publicados son el checkpoint `transformers` (1,24 GB), el ONNX INT8 (312,18 MB), el ONNX FP32 (1.243,77 MB) y el vocabulario con el informe de paridad numérica.

## Capacidades

- Transcripción automática de voz en 13 lenguas del sur de África con una sola pasada y sin indicación de idioma.
- Reconocimiento de consonantes con clic (clicks), con un 84,53 % de recall en Khoekhoegowab frente al 0 % del modelo base en zero-shot.
- Inferencia orientada a CPU mediante el artefacto ONNX INT8 autocontenido, con paridad de agregación por fotograma (`frame_argmax_agreement = 1.0`).
- Robustez ante audio telefónico de banda estrecha (8 kHz, G.711 μ-law).
- Decodificación beam opcional con un modelo de 3-gramas offline de 10 lenguas.
- Distinción explícita entre ndebele sudafricano (`nbl`) y ndebele septentrional/zimbabuense (`nde`).
- No incluye tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento: es exclusivamente un modelo ASR CTC.

## Casos de uso

- **Sistemas de atención ciudadana en Sudáfrica**: permite transcribir llamadas entrantes en cualquiera de los 11 idiomas oficiales sin configurar el idioma del interlocutor, gracias a la cabeza CTC compartida y a la gestión de 8 kHz de las líneas telefónicas.
- **Transcripción de centros de llamadas (contact centers)**: el artefacto ONNX INT8 de 312 MB permite desplegar transcripción sobre CPU en servidores sin GPU, con un RTF de 0,0296 (~33,8× tiempo real) en púberes de 5 s con 4 hilos.
- **Subtitulado y accesibilidad para contenido en lenguas locales**: los plazos de duración de entrenamiento (hasta 40 s por segmento) encajan con segmentos de vídeo o audio de radio; el modelo puede integrarse en un pipeline de transcripción por lotes.
- **Preservación y documentación de Khoekhoegowab y sonidos con clic**: el recall de clics del 84,53 % sobre `naq` lo hace viable para proyectos lingüísticos que transcripción audio para archivo, siempre que se valide terminología especializada.
- **Procesamiento de grabaciones de archivo de banda estrecha**: los clips reales de 8 kHz de Lwazi en el entrenamiento (37.345 clips) y el 20 % de datos sintéticos narrowband permiten transcribir corpus radiofónicos y telefónicos históricos.
- **Integración en aplicaciones de movilidad o salud en zonas con cobertura móvil limitada**: al ejecutarse en CPU y admitir inferencia offline con el modelo de 3-gramas, puede desplegarse en equipos locales sin conectividad.
- **Búsqueda por voz en archivos institucionales multilingües**: transcripción previa de audio para generar índices de búsqueda en inglés y lenguas locales combinados, con el mismo checkpoint.

## Benchmarks y rendimiento

Evaluación sobre 65.312 enunciados de test disjuntos por hablante (FLEURS estrictamente eval-only):

| Benchmark | Zero-shot (omniasr-300m-v2) | v1.0 | v1.1 (esta versión) |
|---|---|---|---|
| Basis Click Speech (n=3.482, 5 lenguas) | 57,31 % WER / 16,89 % CER / 39,79 % Click | 33,87 % / 7,10 % / 17,22 % | 33,51 % / 7,08 % / 16,77 % |
| Lwazi-8k Telephony (n=10.647, 9 lenguas) | 65,29 % WER / 23,99 % CER / 61,83 % Click | 33,47 % / 7,61 % / 25,61 % | 32,95 % / 7,48 % / 25,60 % |
| FLEURS (n=3.596, 5 lenguas) | 33,24 % WER / 8,25 % CER / 28,61 % Click | 55,64 % / 14,61 % / 32,98 % | 40,17 % / 11,02 % / 32,94 % |
| NCHLT (n=42.198, 10 lenguas SA) | 53,74 % WER / 11,99 % CER / 48,77 % Click | 17,78 % / 3,27 % / 21,86 % | 21,25 % / 3,63 % / 23,87 % |
| NCHLT English (n=5.607) | 40,97 % WER / 11,40 % CER | 14,24 % / 3,03 % | 17,54 % / 3,66 % |

Precisión en consonantes con clic (v1.1):

| Corpus / lengua | Enunciados | WER (%) | CER (%) | Click-Cluster CER (%) | Click-Place CER (%) | Click recall (%) |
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

Velocidad en CPU (4 hilos, x86_64 Linux):

| Artefacto | Tamaño | Peak RSS | 5 s p50/p95 (RTF) | 15 s p50/p95 (RTF) |
|---|---:|---:|---:|---:|
| ONNX FP32 | 1.243,77 MB | 2.025,54 MB | 203,2 / 204,0 ms (0,0406) | 740,9 / 742,2 ms (0,0494) |
| ONNX INT8 | 312,18 MB | 1.256,21 MB | 147,9 / 148,1 ms (0,0296, ~33,8× RT) | 612,2 / 613,8 ms (0,0408, ~24,5× RT) |

Paridad numérica: `frame_argmax_agreement = 1.0` en FP32 (`max_abs_diff = 5,1e-5`) e INT8 (`max_abs_diff = 3,08`). En 300 enunciados estratificados de Basis, PyTorch BF16 obtiene 29,76 % WER / 6,22 % CER / 17,54 % Click-Cluster frente a 31,05 % / 6,64 % / 18,55 % en ONNX INT8 (+0,42 % de CER).

## Requisitos de hardware

- **VRAM**: no disponible de forma explícita; el checkpoint FP32/BF16 de 1,24 GB en disco sugiere unos 2 GB de memoria en GPU, mientras que el ONNX INT8 ejecuta en CPU con un Peak RSS de 1.256,21 MB.
- **GPU recomendadas**: el entrenamiento se realizó en una RTX 4090 con BF16; no se publican pruebas en A100, H100 u otras GPU.
- **Consumer GPU**: los ~326 M de parámetros y los 1,24 GB de pesos permiten ejecutar el checkpoint `transformers` en GPUs de consumo con al menos ~3 GB de memoria libre; el autor no publica mediciones de latencia en GPU.
- **Despliegue**: `transformers` (checkpoint `OmniASRForCTC`), ONNX Runtime CPU (artefacto INT8 y FP32) y decodificación beam con el 3-grama incluido. No se indica soporte probado de vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: CPU x86_64 con 4 hilos, RTF de 0,0296 (~33,8× tiempo real) en púberes de 5 s y 0,0408 (~24,5×) en púberes de 15 s con INT8; FP32 usa RTF 0,0406 y 0,0494 respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas / contexto | Rendimiento relevante | Licencia |
|---|---|---|---|---|
| `Olaotse07/click-asr-omni-300m` v1.1 | ~326 M | 13 lenguas del sur de África, segmentos hasta 40 s | NCHLT 21,25 % WER; `naq` 84,53 % click recall | Apache-2.0 |
| `hf-audio/omniasr-ctc-300m-v2` (base) | ~326 M | multilingüe (sin conciencia de clics) | NCHLT 53,74 % WER; `naq` 0 % click recall | No disponible en la información |
| v1.0 del autor | ~326 M | 13 lenguas | NCHLT 17,78 % WER; FLEURS 55,64 % WER | Apache-2.0 |
| Otros modelos ASR de ~300 M (p. ej. Whisper-small) | no disponible | no disponible | no disponible | no disponible |

No se aportan comparaciones frente a Whisper u otros motores ASR en la información disponible; las únicas referencias son el modelo base y la versión anterior del propio autor.

## Limitaciones y advertencias

- **WER alto en condiciones reales**: los WER absolutos siguen siendo elevados (21,25 % en NCHLT, 32,95 % en Lwazi-8k). No es adecuado para transcripción literal sin revisión humana en dominios críticos.
- **Regresión en algunos benchmarks**: v1.1 empeora ligeramente respecto a v1.0 en NCHLT (21,25 % frente a 17,78 % WER) y en inglés NCHLT (17,54 % frente a 14,24 %). Si el dominio principal es NCHLT general, conviene evaluar v1.0.
- **Recursos con clics con menor recall**: en `nbl` (Lwazi-8k) el recall de clics baja al 69,80 % y el Click-Cluster CER sube al 35,64 %; los clics en nsindeble sudafricano y sesoto son puntos débiles.
- **Segmentos limitados**: la duración máxima de entrenamiento es de 40,0 s; no hay evidencia de comportamiento correcto en audios más largos.
- **Dependencia de datos y licencias de terceros**: el modelo se entrenó con `Swivuriso`, `basis-click-speech`, NCHLT y Lwazi; el autor señala que no redistribuye el audio crudo y que respeta las restricciones de los datasets de origen, incluidos términos no-TTS de Swivuriso. Quien reutilice los pesos debe comprobar la compatibilidad de esos términos con su uso comercial.
- **FLEURS y NCHLT**: FLEURS se usó solo como evaluación; NCHLT aparece con un límite en el entrenamiento. Esto no exime de comprobar la licencia y condiciones de uso de los datos de evaluación en aplicaciones de producción.
- **Sesgos**: no se reportan análisis de sesgo por género, edad o variante dialectal; el único control es la disjunción por hablante en test.
- **No es un modelo de propósito general**: no soporta tool calling, agentes, visión ni generación; solo ASR CTC. El modelo de 3-gramas cubre 10 de las 13 lenguas, por lo que la decodificación beam es asimétrica.
- **Diferencia numérica ONNX INT8**: `max_abs_diff = 3,08` a nivel de fotograma y un deterioro de +0,42 % de CER en Basis; debe validarse la degradación en el dominio de despliegue antes de sustituir FP32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Olaotse07/click-asr-omni-300m
- Código, configuración, scripts de evaluación e informes JSON: https://github.com/Olaotse07/Click-asr-omni-300m
- Modelo base: https://huggingface.co/hf-audio/omniasr-ctc-300m-v2
- Datasets citados en la model card: `basis-ai/basis-click-speech`, `dsfsi-anv/multilingual-nchlt-dataset`, `danielshaps/nchlt_speech_eng`, `dsfsi-anv/za-african-next-voices`, `rareRabbit/lwazi-asr-corpus-compressed`, `voice-biomarkers/openslr-32-hq-SA-languages-Afrikaans`, `openslr/librispeech_asr`, `google/fleurs` (todos en Hugging Face).
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.

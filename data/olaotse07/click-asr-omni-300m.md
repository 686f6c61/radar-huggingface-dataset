# Olaotse07/click-asr-omni-300m

## Resumen

`click-asr-omni-300m` (v1.1) es un modelo de reconocimiento automático del habla (ASR) basado en CTC, publicado por Olaotse07 y afinado a partir de `hf-audio/omniasr-ctc-300m-v2`. Con unos 326 millones de parámetros, cubre en una única cabeza CTC compartida trece lenguas del África austral: las once lenguas oficiales de Sudáfrica (`afr`, `eng`, `nbl`, `nso`, `sot`, `ssw`, `tsn`, `tso`, `ven`, `xho`, `zul`), el khoekhoegowab (`naq`) y el ndebele septentrional/zimbabuense, mantenido separado del `nbl` sudafricano. No requiere prompt de identificación de idioma ni conmutación de adaptadores.

Su relevancia radica en el tratamiento especializado de los chasquidos consonánticos (clicks) de las lenguas khoisan y nguni, un fenómeno que los modelos multilingües genéricos suelen transcribir mal: según la model card, el modelo base en cero disparo obtiene un 100 % de CER en el lugar de articulación de los clicks y un 0 % de recuperación sobre 2.379 clicks en el conjunto Basis `naq`, frente al 6,89 % de CER de lugar y el 84,53 % de recuperación de esta versión.

Se distribuye con pesos PyTorch (`safetensors`) y, de forma destacada, un artefacto ONNX INT8 autocontenido de 312,18 MB pensado para inferencia en CPU, con un factor de tiempo real de 0,0296 en audio de 5 segundos (unas 33,8 veces más rápido que tiempo real) con 4 hilos en x86_64 Linux.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer CTC (`OmniASRForCTC`) con frontend CNN de 7 capas congeladas durante el ajuste fino |
| Parámetros totales | 325.982.768 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; la model card no declara ventana de audio máxima) |
| Tipos de cuantización | FP32 (ONNX) e INT8 dinámica QUInt8 (ONNX); checkpoint PyTorch en BF16/FP32 |
| Idiomas soportados | 13: af, en, nr, nd, nso, ss, st, tn, ts, ve, xh, zu, naq (etiquetas de test correspondientes a afr/eng/nbl/nso/sot/ssw/tsn/tso/ven/xho/zul, nde y naq) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (1,24 GB con config, tokenizer y processor), `onnx/model.int8.onnx` (312,18 MB) y ONNX FP32 (1.243,77 MB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `OmniASRForCTC`: un encoder de tipo transformer con un frontend convolucional de 7 capas (`subsampling.conv_layers`) que reduce la secuencia de entrada, seguido de una cabeza CTC lineal compartida entre las trece lenguas. El ajuste fino se realizó manteniendo congelado ese frontend convolucional y entrenando en precisión `bf16` sobre una única NVIDIA RTX 4090, según el resumen de entrenamiento de la model card (el texto disponible se corta en ese punto). El currículo consta de tres etapas: la versión `v1.0` corresponde a la etapa 2 y `v1.1`, la publicada, a la etapa 3.

Los datos de entrenamiento provienen de ocho conjuntos declarados: `basis-ai/basis-click-speech`, `dsfsi-anv/multilingual-nchlt-dataset`, `danielshaps/nchlt_speech_eng`, `dsfsi-anv/za-african-next-voices`, `rareRabbit/lwazi-asr-corpus-compressed`, `voice-biomarkers/openslr-32-hq-SA-languages-Afrikaans`, `openslr/librispeech_asr` y `google/fleurs`. FLEURS se usa exclusivamente como conjunto de evaluación: no hay audio ni texto de FLEURS en entrenamiento ni en la construcción del modelo de lenguaje. La evaluación se hace sobre 65.312 enunciados de test con partición disjunta por hablante, con canonización de hablantes en NCHLT y los conjuntos auxiliares. Se incluye además un modelo de lenguaje 3-grama opcional (`lm/sa_multilingual_3gram.json.gz`, 1,18 MB) construido sobre Wikipedia en diez lenguas, sin fuga de datos, para decodificación por haz con beam search offline. No se documenta en la información disponible el uso de RLHF, DPO ni un volumen total de tokens de entrenamiento.

## Capacidades

- Reconocimiento automático del habla en una sola pasada y sin indicar el idioma, con una cabeza CTC compartida para 13 lenguas del África austral.
- Transcripción de consonantes con chasquido (clicks) con métricas específicas de recuperación, grupo y lugar de articulación.
- Robustez en audio telefónico de banda estrecha: el conjunto Lwazi-8k (9 lenguas, 10.647 enunciados) es uno de los benchmarks principales.
- Inferencia en CPU mediante ONNX INT8, útil en entornos sin GPU, y exportación FP32 para entornos con aceleración.
- Decodificación por haz opcional con un modelo de lenguaje 3-grama multilingüe offline.
- Sin marca de visón, sin audio, sin tool calling, sin modo de razonamiento ni capacidades de agente: es un modelo puramente ASR (CTC).

## Casos de uso

- Transcripción telefónica en call centers sudafricanos: el modelo cubre las once lenguas oficiales con un único checkpoint, lo que simplifica el enrutado y la atención al cliente en llamadas en isiXhosa, isiZulu o sesotho, y está validado sobre audio de 8 kHz (Lwazi-8k, 32,95 % de WER).
- Reconocimiento offline en dispositivos sin GPU: el ONNX INT8 de 312 MB con 1,25 GB de RSS pico permite transcribir audio de 5 segundos en 148 ms en CPU de 4 hilos, viable en equipos de campo o portátiles modestos.
- Subtitulado y transcripción de contenido en lenguas nguni y khoisan: la recuperación de clicks del 84–88 % en `naq`, `xho`, `zul` y `ssw` sobre el conjunto Basis permite generar transcripciones aprovechables en medios educativos.
- Digitalización de archivos lingüísticos y corpus de documentación: la revisión de materiales en khoekhoegowab o ndebele septentrional, habitualmente excluidos de los modelos generalistas, se beneficia de un modelo específico y con licencia permisiva.
- Aplicaciones de accesibilidad y atención pública: transcripción de consultas o avisos institucionales multilingües sin depender de servicios en la nube, con la ventaja de un artefacto ONNX autocontenido para despliegue local.
- Integración en pipelines de procesamiento por lotes: el modelo se puede ejecutar con `transformers` en GPU o con ONNX Runtime en CPU para vaciar colas de grabaciones (entrevistas, formularios de voz, encuestas) donde no se requiere baja latencia, sino throughput.
- Investigación en lenguas con chasquidos: métricas de lugar y grupo de click permiten usar el modelo como línea base o componente de sistemas de ASR para khoekhoegowab y ndebele.

## Benchmarks y rendimiento

Resultados de la model card sobre 65.312 enunciados de test con partición disjunta por hablante.

| Benchmark | Zero-shot (`omniasr-300m-v2`) | `v1.0` (etapa 2) | `v1.1` (etapa 3) |
|---|---|---|---|
| Basis Click Speech (n=3.482, 5 lenguas) | 57,31 % WER / 16,89 % CER / 39,79 % Click | 33,87 % / 7,10 % / 17,22 % | 33,51 % / 7,08 % / 16,77 % |
| Lwazi-8k Telephony (n=10.647, 9 lenguas) | 65,29 % WER / 23,99 % CER / 61,83 % Click | 33,47 % / 7,61 % / 25,61 % | 32,95 % / 7,48 % / 25,60 % |
| FLEURS (n=3.596, 5 lenguas, solo evaluación) | 33,24 % WER / 8,25 % CER / 28,61 % Click | 55,64 % / 14,61 % / 32,98 % | 40,17 % / 11,02 % / 32,94 % |
| NCHLT (n=42.198, 10 lenguas SA) | 53,74 % WER / 11,99 % CER / 48,77 % Click | 17,78 % / 3,27 % / 21,86 % | 21,25 % / 3,63 % / 23,87 % |
| NCHLT English (n=5.607, eng) | 40,97 % WER / 11,40 % CER | 14,24 % / 3,03 % | 17,54 % / 3,66 % |

Precisión en consonantes con click (`v1.1`):

| Corpus / lengua | Enunciados | WER (%) | CER (%) | CER grupo de click (%) | CER lugar de click (%) | Recuperación de clicks (%) | Clicks de referencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| Basis `naq` (Khoekhoegowab) | 515 | 40,26 | 11,43 | 17,95 | 6,89 | 84,53 | 2.379 |
| Basis `nde` (N. Ndebele) | 287 | 24,26 | 4,39 | 16,29 | 11,74 | 87,88 | 528 |
| Basis `ssw` (siSwati) | 365 | 32,63 | 5,74 | 16,00 | 4,33 | 87,33 | 300 |
| Basis `xho` (isiXhosa) | 1.166 | 31,93 | 6,01 | 13,99 | 7,08 | 88,20 | 1.737 |
| Basis `zul` (isiZulu) | 1.149 | 38,49 | 7,82 | 19,62 | 14,05 | 84,23 | 989 |
| Lwazi-8k `nbl` (isiNdebele SA) | 1.189 | 31,73 | 6,00 | 35,64 | 29,46 | 69,80 | 404 |
| Lwazi-8k `sot` (Sesotho) | 1.190 | 32,36 | 8,94 | 31,15 | 23,77 | 79,51 | 122 |
| Lwazi-8k `ssw` (siSwati) | 1.143 | 32,49 | 6,08 | 19,17 | 10,66 | 83,62 | 647 |
| Lwazi-8k `xho` (isiXhosa) | 1.231 | 30,92 | 5,63 | 13,96 | 6,77 | 87,50 | 960 |
| Lwazi-8k `zul` (isiZulu) | 1.136 | 41,85 | 10,00 | 28,07 | 19,20 | 75,63 | 677 |

En cero disparo, `hf-audio/omniasr-ctc-300m-v2` sobre Basis `naq` daba 47,64 % CER, 100,00 % CER en lugar de click y 0,00 % de recuperación sobre 2.379 clicks.

Velocidad y paridad en CPU ONNX (4 hilos, x86_64 Linux):

| Artefacto | Tamaño | RSS pico | 5 s p50 / p95 (RTF) | 15 s p50 / p95 (RTF) |
|---|---:|---:|---:|---:|
| ONNX FP32 | 1.243,77 MB | 2.025,54 MB | 203,2 / 204,0 ms (0,0406) | 740,9 / 742,2 ms (0,0494) |
| ONNX INT8 | 312,18 MB | 1.256,21 MB | 147,9 / 148,1 ms (0,0296, ≈33,8× RT) | 612,2 / 613,8 ms (0,0408, ≈24,5× RT) |

Paridad: coincidencia de `frame_argmax` de 1,0 tanto en FP32 (`max_abs_diff = 5,1e-5`) como en INT8 (`max_abs_diff = 3,08`). Sobre 300 enunciados estratificados de Basis, PyTorch BF16 obtiene 29,76 % WER / 6,22 % CER / 17,54 % CER de grupo de click frente a 31,05 % WER / 6,64 % CER (+0,42 %) / 18,55 % CER de grupo de click en ONNX INT8.

## Requisitos de hardware

- VRAM estimada: sin cuantizar, en `bf16` ocupa alrededor de 0,65 GB en pesos (326 M parámetros) más activaciones; el checkpoint distribuido ocupa 1,24 GB en disco. Con ONNX INT8 ocupa 312 MB en disco y 1,25 GB de RSS pico en CPU.
- GPU recomendadas: el entrenamiento se hizo en una única RTX 4090 (bf16). Para inferencia, cualquier GPU con 4 GB o más de VRAM sirve en FP16/BF16; A100, H100 o L4 para despliegue de alta concurrencia.
- Cabe en GPU de consumo: sí, en cualquier tarjeta mediante transformers o ONNX Runtime, y funciona enteramente en CPU con el artefacto INT8.
- Opciones de despliegue: `transformers` (clase `OmniASRForCTC`), ONNX Runtime (recomendado el artefacto INT8 para CPU), tokenizador y vocabulario incluidos en `onnx/tokens.txt` y `onnx/vocab.json`. No se documenta soporte de vLLM, llama.cpp ni TGI en la información disponible.
- Latencia y throughput: en CPU x86_64 con 4 hilos, 147,9 ms p50 para 5 s de audio y 612,2 ms p50 para 15 s con el ONNX INT8. En GPU no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Olaotse07/click-asr-omni-300m` v1.1 | 325,98 M | No disponible | Basis 33,51 % WER; Lwazi-8k 32,95 % WER; NCHLT 21,25 % WER | Apache-2.0 | Hugging Face, ONNX INT8/FP32 y PyTorch |
| `hf-audio/omniasr-ctc-300m-v2` (modelo base) | ≈300 M | No disponible | Basis 57,31 % WER; Lwazi-8k 65,29 % WER; REC de click 0 % en Basis `naq` | No indicada para el base en esta ficha | Hugging Face |
| `Olaotse07/click-asr-omni-300m` v1.0 | 325,98 M | No disponible | NCHLT 17,78 % WER; FLEURS 55,64 % WER | Apache-2.0 | Versión anterior del mismo autor |
| `Olaotse07/clickformer-mini-v1` (ClickFormer-Mini) | No disponible | No disponible (streaming de 320 ms en CPU) | Arquitectura TDT/CTC híbrida, 28,45 ms por bloque de 320 ms | No indicada en la información disponible | Hugging Face y GitHub |

En la información disponible no hay otros modelos directamente comparables (ASR dedicado a lenguas del África austral con soporte de clicks); los únicos puntos de comparación son el modelo base y la versión previa del propio autor.

## Limitaciones y advertencias

- El WER absoluto sigue siendo alto en varias combinaciones: 33–42 % en Lwazi-8k y hasta 40,26 % en khoekhoegowab, por lo que no es apto para transcripción automática sin revisión humana en muchos escenarios.
- La recuperación de clicks cae en elementos de proximidad y en `nbl` de Lwazi-8k (69,80 % de recuperación, 35,64 % CER de grupo de click): conviene validar por lengua antes de producción.
- El modelo base tenía 33,24 % de WER en FLEURS y la versión 1.1 sube a 40,17 %: el ajuste fino mejora las lenguas sudafricanas a costa de un retroceso en FLEURS.
- La preservación de `nde` (Ndebele septentrional) separado de `nbl` (isiNdebele sudafricano) se gestiona sin identificador de lengua en la interfaz, lo que puede provocar confusiones en audio con acento mixto.
- El frontend CNN queda congelado durante el ajuste fino, lo que limita la adaptación a dominios acústicos muy distintos de los datos de entrenamiento.
- Riesgo de alucinación en CTC: no es aplicable la alucinación generativa clásica, pero sí la inserción o borrado de caracteres en silencios y ruido; conviene usar el modelo de lenguaje 3-grama solo cuando su vocabulario cubra el dominio, porque puede sesgar la decodificación.
- No se redistribuye el audio de entrenamiento bruto; la model card indica que se respetan restricciones de los corpus de origen, incluidos los términos no TTS de Swivuriso. Para uso comercial aplica Apache-2.0, pero conviene revisar las condiciones de los datasets subyacentes.
- No hay soporte documentado de marcas de voz, diarización, puntuación ni capitalización.
- Cifras de latencia medidas solo en una plataforma concreta (x86_64 Linux, 4 hilos); no hay datos de ARM, GPU o móvil.
- Modelo con pocas descargas (104) y 2 likes en el momento de la consulta: ecosistema e issues limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Olaotse07/click-asr-omni-300m
- Modelo base: https://huggingface.co/hf-audio/omniasr-ctc-300m-v2
- Repositorio de código: https://github.com/Olaotse07/Click-asr-omni-300m
- Modelo hermano streaming: https://huggingface.co/Olaotse07/clickformer-mini-v1
- Repositorio del modelo hermano: https://github.com/Olaotse07/ClickFormer-Mini
- Dataset Basis Click Speech: https://huggingface.co/datasets/basis-ai/basis-click-speech
- Dataset NCHLT multilingüe: https://huggingface.co/datasets/dsfsi-anv/multilingual-nchlt-dataset
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs

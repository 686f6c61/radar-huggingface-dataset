# Olaotse07/click-asr-omni-300m

## Resumen

click-asr-omni-300m (v1.1) es un modelo de reconocimiento automático del habla (ASR) multilingüe basado en arquitectura CTC, desarrollado por Olaotse07 y ajustado a partir de `hf-audio/omniasr-ctc-300m-v2` (~325 millones de parámetros). Su rasgo diferencial es que cubre en un único checkpoint, con una sola cabeza CTC compartida y sin prompt de identificación de idioma ni conmutación de adaptadores, 13 lenguas del sur de África: las 11 lenguas oficiales de Sudáfrica (afrikáans, inglés, ndebele meridional, sesotho sa leboa, sesotho, siSwati, setsuana, xitsonga, tshivenda, isiXhosa e isiZulu), además de khoekhoegowab (`naq`) y ndebele septentrional/zimbabuense (`nde`, mantenido separado del ndebele sudafricano `nbl`).

El modelo está pensado específicamente para el fenómeno de los consonantes de clic (click consonants) propios de las lenguas khoisan y nguni, un caso históricamente problemático para modelos ASR entrenados principalmente con datos europeos. El autor reporta mejoras sustanciales frente al modelo base en zero-shot: por ejemplo, en khoekhoegowab (`naq`) del corpus Basis, el CER baja de 47,64% a 11,43% y la tasa de acierto en el lugar de articulación del clic pasa de 0,00% a 6,89% de CER con una tasa de recuperación de clics del 84,53%.

Se distribuye con licencia Apache-2.0 y un artefacto ONNX cuantizado dinámicamente a INT8 de 312,18 MB autocontenido para inferencia en CPU, con un rendimiento de aproximadamente 33,8× tiempo real en audio de 5 segundos y 24,5× en audio de 15 segundos con 4 hilos en x86_64 Linux. También incluye un modelo de lenguaje de 3-gramas opcional (1,18 MB comprimido) para decodificación con haz offline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CTC (OmniASRForCTC) con frontend CNN de 7 capas congeladas (`subsampling.conv_layers`) |
| Parámetros totales | ~325 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; duración máxima de entrenamiento 40,0 s) |
| Tipos de cuantización | INT8 (QUInt8 dinámico, ONNX); FP32 ONNX; BF16 en PyTorch |
| Idiomas soportados | 13: af, en, nr, nd, nso, ss, st, tn, ts, ve, xh, zu, naq (más `nde` en la documentación del autor) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1,24 GB), ONNX FP32 (1,24 GB), ONNX INT8 (312,18 MB) |

## Arquitectura y entrenamiento

El modelo es un sistema ASR CTC puro (`OmniASRForCTC`), sin decodificador autorregresivo, lo que permite inferencia en una sola pasada y baja latencia. El frontend es una pila convolucional de 7 capas (`subsampling.conv_layers`) que se mantiene congelada durante el ajuste fino, y la cabeza de salida es una única matriz CTC compartida entre los 13 idiomas, de modo que no se necesita indicar el idioma de entrada ni cargar adaptadores por lengua. El entrenamiento se realizó en una única NVIDIA RTX 4090 en `bf16`, con `ctc_zero_infinity=True`, balanceo de temperaturas `alpha=0.5` y `max_duration_sec=40.0`.

El ajuste fino siguió un currículo de tres etapas. La etapa 1 (v0.1, 3.564 pasos, `lr=4e-5`) usó las 93,7 horas de `basis-click-speech` en 5 lenguas con clics. La etapa 2 (v1.0, 29.235 pasos, `lr=3e-5`) amplió a 374.184 enunciados (~515 h) en las 13 lenguas, combinando `basis-click-speech`, NCHLT con límite de muestras, aproximadamente 12 h por idioma de Swivuriso en streaming y 37.345 clips reales de 8 kHz de Lwazi, con un 20% de aumento on-the-fly a banda estrecha de 8 kHz y G.711 μ-law para robustez telefónica. La etapa 3 (v1.1, esta release) refina el modelo con énfasis en los corpus de clics y telefonía. Los conjuntos de evaluación son estrictamente disjuntos por hablante y FLEURS se usó solo para evaluación, sin audio ni texto en entrenamiento ni en la construcción del modelo de lenguaje.

## Capacidades

- Reconocimiento de voz multilingüe en un solo checkpoint para 13 lenguas del sur de África, sin necesidad de prompt de idioma ni adaptadores.
- Transcripción de consonantes de clic con una tasa de recuperación reportada del 84-88% en las lenguas nguni y khoekhoegowab del corpus Basis.
- Robustez telefónica: entrenado con clips reales de 8 kHz (Lwazi) y aumento G.711 μ-law, adecuado para audio de telefonía de banda estrecha.
- Inferencia en CPU mediante ONNX INT8 autocontenido, sin dependencia de GPU.
- Decodificación con haz opcional mediante un modelo de lenguaje de 3-gramas de 10 lenguas construido con Wikipedia (sin fuga de datos de evaluación).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo ASR puro.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de llamadas de atención al cliente en Sudáfrica: el modelo procesa audio telefónico de 8 kHz en las 11 lenguas oficiales con un único despliegue, lo que evita mantener 11 modelos separados y simplifica el enrutamiento de llamadas multilingües.
- Subtitulado y transcripción de medios en lenguas nguni: para cadenas de radio o televisión que emiten en isiXhosa, isiZulu o siSwati, el modelo transcribe con CER del 5-7% en audio limpio (corpus Basis) y puede ejecutarse en servidores sin GPU.
- Documentación clínica y administrativa en zonas rurales: con un ONNX INT8 de 312 MB y 1,26 GB de RSS pico, se puede desplegar en equipos de sobremesa o portátiles modestos para dictado en sesotho, setsuana o xitsonga.
- Investigación lingüística sobre lenguas khoisan: la métrica de acierto en el lugar de articulación del clic (6,89% de CER en `naq` frente al 100% del modelo base) permite transcribir corpus de khoekhoegowab con calidad utilizable para análisis fonético.
- Sistemas de voz para servicios públicos: integración en líneas de atención ciudadana o quioscos de voz en municipios sudafricanos, con latencia de 148 ms para audio de 5 s en CPU de 4 hilos.
- Pipeline de transcripción offline en entornos con conectividad limitada: el artefacto INT8 autocontenido y el modelo de lenguaje de 3-gramas de 1,18 MB permiten decodificación con haz completamente local, sin servicios en la nube.
- Evaluación comparativa de ASR de bajo recurso: el repositorio incluye scripts de evaluación y reportes JSON en bruto, útil para reproducir resultados en corpus NCHLT, Lwazi o Basis.

## Benchmarks y rendimiento

Comparativa macro (WER / CER / Click) sobre 65.312 enunciados de test disjuntos por hablante:

| Benchmark | Zero-shot (`omniasr-300m-v2`) | v1.0 | v1.1 (esta release) |
|---|---|---|---|
| Basis Click Speech (n=3.482, 5 lenguas) | 57,31% / 16,89% / 39,79% | 33,87% / 7,10% / 17,22% | 33,51% / 7,08% / 16,77% |
| Lwazi-8k Telephony (n=10.647, 9 lenguas) | 65,29% / 23,99% / 61,83% | 33,47% / 7,61% / 25,61% | 32,95% / 7,48% / 25,60% |
| FLEURS (n=3.596, 5 lenguas, solo eval) | 33,24% / 8,25% / 28,61% | 55,64% / 14,61% / 32,98% | 40,17% / 11,02% / 32,94% |
| NCHLT (n=42.198, 10 lenguas SA) | 53,74% / 11,99% / 48,77% | 17,78% / 3,27% / 21,86% | 21,25% / 3,63% / 23,87% |
| NCHLT English (n=5.607, eng) | 40,97% / 11,40% | 14,24% / 3,03% | 17,54% / 3,66% |

Precisión en consonantes de clic (v1.1):

| Corpus / Idioma | Enunciados | WER (%) | CER (%) | Click-Cluster CER (%) | Click-Place CER (%) | Recall de clic (%) | Clics de referencia |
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

Velocidad y paridad en CPU ONNX (v1.1, 4 hilos, x86_64 Linux):

| Artefacto | Tamaño | RSS pico | 5 s p50 / p95 (RTF) | 15 s p50 / p95 (RTF) |
|---|---:|---:|---:|---:|
| FP32 ONNX | 1.243,77 MB | 2.025,54 MB | 203,2 / 204,0 ms (0,0406) | 740,9 / 742,2 ms (0,0494) |
| INT8 ONNX | 312,18 MB | 1.256,21 MB | 147,9 / 148,1 ms (0,0296 ≈ 33,8× RT) | 612,2 / 613,8 ms (0,0408 ≈ 24,5× RT) |

Paridad por fotograma: `frame_argmax_agreement = 1.0` tanto en FP32 (`max_abs_diff = 5,1e-5`) como en INT8 (`max_abs_diff = 3,08`). En una muestra estratificada de 300 enunciados de Basis, PyTorch BF16 obtiene 29,76% WER / 6,22% CER / 17,54% Click-Cluster frente a 31,05% WER / 6,64% CER / 18,55% Click-Cluster en ONNX INT8 (+0,42% CER).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU, el checkpoint PyTorch safetensors de 1,24 GB en BF16 requiere aproximadamente 2-3 GB de VRAM incluyendo activaciones para audio de duración moderada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM sirve para el checkpoint completo; el autor entrenó en una RTX 4090. No se reportan requisitos específicos para A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier RTX 30/40 de gama media o superior, y también en CPU pura con el artefacto INT8.
- Opciones de despliegue: `transformers` (OmniASRForCTC), ONNX Runtime (artefacto INT8 autocontenido), y decodificación con haz offline con el modelo de 3-gramas incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo CTC de ASR.
- Latencia y throughput: 147,9 ms p50 para 5 s de audio (RTF 0,0296, ~33,8× tiempo real) y 612,2 ms p50 para 15 s (RTF 0,0408, ~24,5× tiempo real) con 4 hilos en CPU x86_64 Linux y ONNX INT8. Consumo de memoria: 1.256 MB de RSS pico en INT8 frente a 2.026 MB en FP32.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| click-asr-omni-300m v1.1 | ~325 M | 13 lenguas del sur de África con clics | Apache-2.0 | safetensors, ONNX FP32/INT8 | Ajuste específico para clics y telefonía; 33,51% WER en Basis |
| hf-audio/omniasr-ctc-300m-v2 (base) | ~325 M | Multilingüe general | No disponible en la información | safetensors | Zero-shot: 57,31% WER en Basis, 0% de recall de clic en `naq` |
| Whisper (tamaño equivalente) | ~244-769 M según variante | ~99 idiomas, cobertura débil en lenguas africanas | MIT | safetensors, GGUF, ONNX | No disponible comparativa numérica en la información proporcionada |

No se dispone de resultados de benchmarks de terceros comparables en la información suministrada; la única comparación cuantitativa documentada es frente al modelo base `omniasr-ctc-300m-v2` en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo es un ASR CTC puro: no genera texto libre, no razona, no soporta tool calling ni agentes, y no debe usarse para tareas fuera de la transcripción de voz.
- En FLEURS el rendimiento empeora respecto al zero-shot (40,17% WER frente a 33,24%), lo que sugiere un cierto olvido catastrófico en dominios no representados en el ajuste fino; conviene validar en el dominio concreto de despliegue.
- En NCHLT el rendimiento también retrocede ligeramente frente a v1.0 (21,25% WER frente a 17,78%), aunque mejora en Basis y Lwazi.
- El ndebele septentrional (`nde`) se mantiene separado del ndebele sudafricano (`nbl`); mezclar ambos en un mismo flujo puede degradar la precisión.
- La tasa de recuperación de clics en Lwazi-8k `nbl` es la más baja (69,80%), y el Click-Place CER en telefonía es notablemente peor que en audio limpio (hasta 29,46% en `nbl`).
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte de que el audio de entrenamiento no se redistribuye y se respetan las restricciones de los datasets originales, incluidos los términos no-TTS de Swivuriso; verificar las condiciones de cada corpus upstream antes de derivados.
- No se han publicado análisis de sesgos por género, edad o acento dentro de las lenguas cubiertas.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado del repo es 0,0 GB pese a que la model card describe artefactos de más de 1,5 GB en total; conviene verificar la integridad de los ficheros al descargar.
- La fecha de creación y actualización del repositorio (2026-12-20) es posterior a la fecha actual; tratar los metadatos con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Olaotse07/click-asr-omni-300m
- Modelo base: https://huggingface.co/hf-audio/omniasr-ctc-300m-v2
- Código fuente, configuraciones y scripts de evaluación: https://github.com/Olaotse07/Click-asr-omni-300m
- Dataset Basis Click Speech: https://huggingface.co/datasets/basis-ai/basis-click-speech
- Dataset NCHLT multilingüe: https://huggingface.co/datasets/dsfsi-anv/multilingual-nchlt-dataset
- Dataset NCHLT Speech English: https://huggingface.co/datasets/danielshaps/nchlt_speech_eng
- Dataset ZA African Next Voices: https://huggingface.co/datasets/dsfsi-anv/za-african-next-voices
- Corpus Lwazi ASR: https://huggingface.co/datasets/rareRabbit/lwazi-asr-corpus-compressed
- OpenSLR 32 lenguas de Sudáfrica: https://huggingface.co/datasets/voice-biomarkers/openslr-32-hq-SA-languages-Afrikaans
- LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
- FLEURS: https://huggingface.co/datasets/google/fleurs

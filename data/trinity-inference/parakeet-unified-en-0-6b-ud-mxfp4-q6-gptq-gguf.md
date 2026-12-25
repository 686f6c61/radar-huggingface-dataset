# Trinity-Inference/parakeet-unified-en-0.6b-UD-MXFP4-Q6-GPTQ-GGUF

## Resumen

Parakeet Unified EN 0.6B es un modelo de reconocimiento automático del habla (ASR) desarrollado por NVIDIA, y esta ficha cubre la cuantización GGUF de precisión mixta publicada por Trinity-Inference. El modelo resuelve la transcripción de voz a texto en inglés con una arquitectura FastConformer-RNNT de 24 capas de encoder, `d_model=1024`, `d_ff=4096` y 8 cabezas de atención, con un predictor de 2 capas y 640 de dimensión oculta y un vocabulario de 1024 tokens BPE más el token blank. Los pesos completos originales suman 618.309.121 parámetros.

La variante aquí documentada reduce el peso a 356,35 MiB (4,835 bits por peso, 3,32 veces más pequeña que FP16) mediante una mezcla de MXFP4, Q6_K y Q8_0 con GPTQ de Hessian exacto en `float64` y búsqueda de exponentes E8M0 de segundo orden. Está construida específicamente para los runtimes transcribe.cpp y Tacita, con soporte de inferencia en CPU x86_64/ARM64 (W4A8) y en Metal/Vulkan (W4A16).

Su relevancia ahora radica en que es la primera cuantización MXFP4 o GPTQ-Cholesky de Parakeet disponible en Hugging Face, y el autor reporta que supera al modelo FP16 sin cuantizar en dictado mantenido fuera, reuniones ruidosas AMI y voz a -20 dB, sin alucinaciones de audio no vocal. El repositorio ocupa 0,4 GB y acumula 524 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT (Unified): 24 capas de encoder, `d_model=1024`, `d_ff=4096`, `n_heads=8`, predictor de 2 capas con 640 de dimensión oculta, vocabulario 1024 BPE + blank, entrada 128-mel a 16 kHz |
| Parametros totales | 618.309.121 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de precisión mixta: 182 tensores MXFP4 (486,54 M params, 78,69%), 82 tensores Q6_K (117,44 M, 18,99%), 9 tensores Q8_0 (13,12 M, 2,12%), 688 tensores F32 (1,20 M, 0,19%); 4,835 bits por peso |
| Idiomas soportados | Ingles (`en`) |
| Licencia | NVIDIA Open Model License (heredada del modelo base) |
| Formato de pesos | GGUF (`parakeet-unified-en-0.6b-UD-MXFP4-Q6-GPTQ-d10.gguf`, 373.661.696 bytes, SHA-256 `79a4ecc013e23b5666976285086ff01738b558dcc9e50d9b8c414e15d1da8e6d`) |

## Arquitectura y entrenamiento

La arquitectura base es un modelo FastConformer unificado con salida RNNT: un encoder convolucional y de atención de 24 bloques más un predictor recurrent y una red conjunta (joint). La cuantización se aplica de forma selectiva según sensibilidad: los módulos `pred.*`, `joint.*` y `enc.pre_encode.*` permanecen en Q8_0; 82 proyecciones sensibles (`attn.linear_out`, `attn.linear_pos`, `conv.pointwise2` en los 24 bloques, más `ff1.linear2` y `ff2.linear2` en los bloques 16, 19, 21, 22 y 23) se mantienen en Q6_K; las 182 capas lineales restantes pasan a MXFP4 (E2M1 con exponente E8M0 compartido por bloque de 32 elementos); y normas, sesgos y convoluciones depthwise quedan en F32.

El proceso de cuantización emplea Hessian completas en `float64` (8,39 GB en 265 matrices) recogidas sobre 300 enunciados disjuntos de GigaSpeech (34,1 minutos, sin solapamiento con los conjuntos de prueba) mediante cuBLAS Sgemm en una RTX 5090. Cada matriz MXFP4 se cuantizó con cuSOLVER `dpotrf` y cuBLAS `dtrsm`/`dgemm` en `float64`, con compensación de error alineada a bloques de 32 y búsqueda de exponentes E8M0 de segundo orden sobre `{e0-1, e0, e0+1}`. No hubo fallbacks de Cholesky (`max_chol_chk = 2.76e-13`) y el error relativo ponderado por Hessian medio bajó del 7,851% (RTN) al 4,743% (GPTQ), reduciendo el MSE medio de salida un 63,5% (hasta -91,9% en `enc.blocks.17.ff1.linear2`). El damping Tikhonov se fijó en `--damp 0.10` para evitar el sobreajuste al subespacio nulo limpio que producía `--damp 0.01`. No se informa de etapas de RLHF o DPO en la información disponible.

## Capacidades

- Reconocimiento automático del habla en inglés a partir de audio de 16 kHz (entrada log-mel de 128 bandas).
- Transcripción de dictado limpio, reuniones multihablante con ruido (AMI) y voz de baja intensidad (hasta -20 dB).
- Salida RNNT end-to-end (audio a texto) sin necesidad de modelos externos de puntuación en el modelo.
- Inferencia cuantizada W4A8 en CPU x86_64/ARM64 y W4A16 en Apple Metal y AMD Vulkan.
- Ejecución local multiplataforma mediante Tacita (Windows, macOS, Linux) y transcribe.cpp.
- Cero alucinaciones de audio no vocal reportadas en el conjunto de prueba de 18 muestras no-speech.
- No soporta tool calling, agentes ni capacidades de visión o audio generativo, dado que es un modelo ASR puro.

## Casos de uso

- Dictado local en escritorio: integración en Tacita o transcribe.cpp en Windows, macOS y Linux con el modelo ocupando 356,35 MiB, apto para portátiles sin GPU dedicada.
- Transcripción de reuniones multihablante ruidosas: entrenado/evaluado con el conjunto AMI, con WER de 8,80% (W4A8) y 8,82% (W4A16) sin degradación respecto a FP16 (8,91%).
- Reconocimiento de voz a distancia o en entornos con bajo volumen: robusto a -20 dB (WER 16,50% / 16,73% frente a 17,24% de FP16), útil en salas grandes o micrófonos lejanos.
- Aplicaciones móviles (iOS, Android) con Tacita: el formato GGUF mixto y el tamaño inferior a 400 MB lo hacen viable en dispositivos con memoria limitada, con la app móvil anunciada.
- Transcripción en tiempo real o por streaming de audio corto: el modelo incluye soporte de variantes `stream0` evaluadas en dictado (WER 4,18% / 4,14%), adecuado para dictado interactivo.
- Pipelines de subtitulado y notas de voz a texto en servidores sin GPU: ejecución en CPU x86_64/ARM64 con activaciones Q8_0 (W4A8) con precisión equivalente a Metal/Vulkan.
- Integración en herramientas de accesibilidad: conversión de voz a texto en tiempo real en sistemas de asistencia personal.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor sobre el mismo checkpoint evaluado con distintas precisiones y backends:

| Modelo | Tamaño | Activaciones | FLEURS (647) | Dict `stream0` (24) | Dict raw | AMI-1000 | -20 dB quiet | Non-speech (18) |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ONNX int8 (`rqpw`) | 688 MB | INT8 | 3,60% | 4,28% | — | 8,90% | — | 0 |
| `F16-pw` (sin cuantizar) | 1.181,6 MiB | FP16 | 3,52% | 4,23% | 4,28% | 8,91% | 17,24% | 0 |
| `Q8_0-pw` | 629,9 MiB | W8A8 | 3,51% | 4,23% | 4,32% | 8,90% | 16,87% | 0 |
| `MXFP4-pw` (Blackwell CUDA) | 321,8 MiB | W4A4 | 3,70% | 5,07% | 6,55% | 9,85% | 20,26% | 0 |
| `UD-MXFP4-Q6-GPTQ-d10` | 356,35 MiB | W4A8 | — | 4,18% | — | 8,80% | 16,50% | 0 |
| `UD-MXFP4-Q6-GPTQ-d10` | 356,35 MiB | W4A16 | — | 4,14% | — | 8,82% | 16,73% | 0 |

Los valores de WER son porcentajes; menor es mejor. El autor señala que la cuantización uniforme MXFP4 ingenua produce degradaciones de +1,58 pp en dictado (`4,28% → 5,86%`), +0,37 pp en AMI ruidoso y +1,30 pp a -20 dB, resueltas con el esquema mixto.

## Requisitos de hardware

- VRAM estimada: ~356 MiB para los pesos en GGUF mixto; consumo adicional de activaciones y KV menor que el tamaño de los pesos, apto para GPUs de gama baja o inferencia integrada.
- GPUs compatibles: Apple Metal (M-series) y AMD Vulkan con activaciones FP16 (W4A16); NVIDIA Blackwell `sm_120` ejecutando MXFP4 requiere activaciones W4A16 (W4A8/FP16) para evitar la degradación de W4A4 observada.
- CPU: x86_64 y ARM64 con activaciones Q8_0 (W4A8), con precisión equiparable a W4A16 según el autor (diferencias de 0,02-0,05 pp).
- Cabe en cualquier GPU consumer actual con tan solo 400 MB disponibles (GTX 1050, RTX 3050, RTX 4090, etc.) y en portátiles sin GPU dedicada.
- Opciones de despliegue: transcribe.cpp (repositorio handy-computer) y Tacita (GitLab integral-inference/tacita), ambos orientados a inferencia local.
- Latencia y throughput: no se proporcionan valores numéricos de tokens por segundo ni de tiempo real por audio en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Idiomas | Licencia | Formato | Notas |
| --- | ---: | ---: | --- | --- | --- | --- |
| `nvidia/parakeet-unified-en-0.6b` (base) | 618.309.121 | ~1.181,6 MiB (FP16) | en | NVIDIA Open Model License | ONNX / pesos sin cuantizar | Mejor WER en FLEURS (3,52%) pero 3,32 veces más grande |
| `Q8_0-pw` (GGUF cuantizado 8 bit) | 618,3 M | 629,9 MiB | en | NVIDIA Open Model License | GGUF | WER similar (3,51% FLEURS) pero 1,77 veces más grande |
| `MXFP4-pw` uniforme | 618,3 M | 321,8 MiB | en | NVIDIA Open Model License | GGUF | Peor WER en dictado (5,07-6,55%) y AMI (9,85%) por cuantización ingenua |
| Este modelo (`UD-MXFP4-Q6-GPTQ-d10`) | 618,3 M | 356,35 MiB | en | NVIDIA Open Model License | GGUF | Mejor WER que FP16 en dictado, AMI y -20 dB, con 3,32 veces menos peso |

En palabras del autor, en el momento de la publicación no existía ninguna otra cuantización MXFP4 o GPTQ-Hessian de Parakeet en Hugging Face; se probaron 50 variantes sobre 7 benchmarks mantenidos fuera y 4 dispositivos físicos. No se dispone de comparativa con otros modelos ASR (Whisper, Wav2Vec, Canary) en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce inglés (`en`); no soporta otros idiomas.
- Al ser un modelo ASR específico, no ejecuta razonamiento, generación condicional ni tool calling.
- La licencia es la NVIDIA Open Model License, no estrictamente de código abierto permisivo: conviene revisar sus términos comerciales antes de producción (el repositorio local Tacita sí es Apache 2.0).
- El comportamiento en GPUs Blackwell con la ruta CUDA MMQ estándar de `ggml` puede caer a W4A4 y degradar el WER (hasta 5,07% en dictado y 9,85% en AMI); debe forzarse W4A8/W4A16.
- La calibración se hizo con 300 enunciados de GigaSpeech (34,1 min); el comportamiento en dominios muy distintos (acentos no cubiertos, audio muy reverberante o con música) no está evaluado.
- Riesgo de errores de transcripción en nombres propios, siglas y términos técnicos fuera del vocabulario BPE de 1024 tokens; puede haber alucinaciones en condiciones extremas no evaluadas, aunque en el conjunto non-speech de 18 muestras se reportan 0 alucinaciones.
- No se publican métricas de latencia ni de throughput, lo que dificulta planificar despliegues con requisitos de tiempo real.
- El SHA-256 del archivo GGUF debe verificarse tras la descarga para descartar corrupción del archivo de 373.661.696 bytes.

## Enlaces

- Hugging Face: https://huggingface.co/Trinity-Inference/parakeet-unified-en-0.6b-UD-MXFP4-Q6-GPTQ-GGUF
- Modelo base: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicación Tacita: https://gitlab.com/integral-inference/tacita
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

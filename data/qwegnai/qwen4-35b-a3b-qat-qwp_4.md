# qwegnai/Qwen4-35B-A3B-QAT-QWP_4

## Resumen

Qwen4-35B-A3B-QAT-QWP_4 es un checkpoint cuantizado con entrenamiento consciente de cuantizacion (QAT) del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario qwegnai. Se distribuye en el formato propietario QWP1 de Qwegn, disenado para ejecucion nativa en Apple Silicon (M1-M6) sin dependencias de runtime en Python o C, y no es compatible con safetensors, GGUF ni MLX.

El modelo base es un transformer hibrido MoE de 40 capas con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos (8+1 expertos enrutados de 256), que combina 30 capas Gated DeltaNet con 10 capas QSA de Key-Pool comprimido, conexiones Hyper-Connections de 4 ramas, MTP-1 nativo, un ViT de Qwen4 y una ventana de contexto maxima de 1 millon de tokens. El pack aplica cuantizacion mixta de 4,90 bits por peso (HQ4_G32, HQ8_G32 y HQ4_G64) con QAT en dos etapas y destilacion KL contra el BF16 exacto.

Es relevante porque demuestra que un MoE de 35B con vision y contexto de 1M puede ejecutarse en un Mac con memoria unificada a velocidades de decodificacion superiores a 250 tok/s en configuracion HTTP y mas de 400 tok/s con decodificacion especulativa, manteniendo una fidelidad cercana al modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 capas (30 Gated DeltaNet con output gating sigmoide + 10 QSA de Key-Pool comprimido), 256 expertos enrutados con 8+1 activos, 4-branch Hyper-Connections (hc_lowrank=256), MTP-1 nativo, ViT de Qwen4 |
| Parametros totales | 36.342.803.056 (backbone + ViT + MTP) |
| Parametros activos | No disponible de forma explicita; el nombre A3B indica aproximadamente 3.000 millones activos |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | HQ4_G32 (500 proyecciones densas 2D), HQ8_G32 (lm_head), HQ4_G64 (82 stacks 3D de expertos); 752 tensores en BF16; 4,90 bpw medios |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 + QNGRAM v3 (propietario de Qwegn); no compatible con safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

La arquitectura base es un MoE hibrido de 40 capas que mezcla 30 capas Gated DeltaNet (con gating de salida sigmoide) y 10 capas QSA de Key-Pool comprimido. Cada capa MoE enruta entre 256 expertos con 8+1 activos. Incorpora Hyper-Connections de 4 ramas con rango bajo de 256, una capa PLE en el indice 2, prediccion multi-token nativa (MTP-1), un codificador visual ViT de Qwen4 y soporte de contexto de hasta 1M de tokens. El pipeline es image-text-to-text.

El entrenamiento QAT se realizo en dos etapas con Qwegn-Gym. La etapa 1 aplica STE por bloques sobre las 40 capas (dense y expertos 3D enrutados), calibrando secuencialmente contra activaciones BF16 exactas de 40 capas (64 filas estratificadas x 512 tokens, 36 pasos por capa, 16,01 GiB de pico en Metal UMA, 0/40 reversiones), con SplitBlockOptimizer (dense_lr_cap=1e-5 AdamW y trust-region RMS por experto con expert_lr_cap=2e-4). Esto mejora el SQNR de los expertos 3D de 19,34 dB a 21,33 dB (+1,99 dB) y el de las capas densas de 20,97 dB a 22,53 dB. La etapa 2 aplica LoRA global con forward_kl puro contra BF16 exacto durante 90 pasos (rank 16, alpha 32, 43,7M parametros entrenables, 34,84 GiB de pico), destilando contra una cache teacher top-128 de 400 filas Think+Direct y 346.478 tokens supervisados, con zero SFT/CE contamination. La exportacion se hace en una sola pasada desde el BF16 original, sin doble cuantizacion.

## Capacidades

- Generacion de texto, razonamiento y modo thinking (etiquetas think en el modelo base).
- Capacidades multimodales de imagen a texto mediante el ViT de Qwen4 (pipeline image-text-to-text).
- Generacion de codigo y matematicas: el pack reporta 76/100 en Code-100, 71/92 en Core-92, 96,7% en GSM8K y 80,0% en GPQA-30.
- Contexto largo de hasta 1M de tokens, con pruebas a 4K, 16K, 56,7K y 65,4K.
- Soporte multilingue limitado a ingles y chino.
- Decodificacion especulativa mediante el pack complementario DFlash2 (block-diffusion Split-KV/NAX).
- Inferencia nativa en Apple Silicon (M1-M6) con Metal 4 y sin dependencias de Python o C.
- Conformidad de API: 294/294 pruebas MUST de API Conformance.

## Casos de uso

- Asistente local en Mac con contexto de 1M: el modelo puede mantener conversaciones multi-turno sobre documentos extensos (informes, libros, bases de codigo) gracias a la ventana de 1M tokens y a la decodificacion de 250-430 tok/s en hardware Apple Silicon, sin necesidad de servidores externos.
- Analisis de imagenes y documentos escaneados: el ViT integrado permite extraer informacion de capturas, diagramas o PDFs renderizados como imagen y responder preguntas sobre ellos en el mismo flujo conversacional.
- Generacion de codigo asistida en el editor: con 76/100 en Code-100 y soporte de modo thinking, es adecuado para autocompletado, refactorizacion y explicacion de codigo en un IDE local sobre Mac.
- Razonamiento matematico y cientifico: el 96,7% en GSM8K y 80,0% en GPQA-30 lo hacen util para resolver problemas de nivel escolar y preguntas de posgrado en un entorno sin conexion.
- Procesamiento por lotes de alto rendimiento: con 5.676 tok/s de prefill a 4K y 614,6 tok/s con concurrencia x8, sirve para clasificar, resumir o extraer informacion de grandes volumenes de texto en una estacion de trabajo.
- Investigacion sobre cuantizacion QAT: el pack incluye metricas detalladas de fidelidad KL frente al BF16 y sirve como referencia reproducible para estudiar el impacto de la cuantizacion mixta en MoE.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en local con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la maquina.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| GSM8K | 96,7% |
| GPQA-30 | 80,0% |
| Code-100 | 76/100 |
| Core-92 | 71/92 |
| API Conformance (MUST) | 294/294 en 6m 11s |
| Prefill @4K | 5.676 tok/s |
| Prefill @16K (HTTP q4) | 5.425 tok/s |
| Decodificacion especulativa | 424,3-433,0 tok/s |
| Decodificacion HTTP q4 | 250,4 tok/s |
| Decodificacion HTTP f16 | 234,7-246,0 tok/s |
| CLI DFlash-2 (lossless) | 301,9 tok/s |
| GPU estocastico T=1.0 | 254,1 tok/s |
| GPU T=0.7 LC | 113,3 tok/s (+380%) |
| Contexto 65,4K predecible | 362,4 tok/s (212,8 estocastico) |
| Concurrencia x8 | 614,6 tok/s |
| Cache caliente 4K | 7-8 ms exacto, 57 ms turno 2, 122 ms parcial |
| KL frente a BF16 | -48,8% menor que PTQ estandar |
| Apple9 DFlash-2 | 190,6 tok/s |
| Perplejidad BF16 de referencia | 2,0185 (NLL 0,70235) |

## Requisitos de hardware

- El pack ocupa 20,727 GiB en `model.qwp` y 10,900 GiB en la tabla PLE QNGRAM v3, para un total de 31,626 GiB en disco.
- Requiere Apple Silicon (M1-M6) con macOS 26.2 o superior y Metal 4; no se ejecuta en GPU NVIDIA ni AMD.
- El pico de memoria unificada reportado durante el entrenamiento QAT fue de 16,01 GiB (etapa 1) y 34,84 GiB (etapa 2); para inferencia se necesita memoria suficiente para los 31,6 GiB del pack mas el KV cache, por lo que se recomienda un Mac con al menos 48-64 GB de memoria unificada.
- Opciones de despliegue: exclusivamente el runtime Qwegn (v0.48.0+, verificado en v0.52.1), instalable via `brew install --cask qwegnai/tap/qwegn`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- El pack complementario DFlash2 (`qwegnai/Qwen4-35B-A3B-DFlash2-QWP_4`, 401,73 MiB) anade decodificacion especulativa con +144,7% de velocidad.
- Latencia y throughput estimados: ver tabla de benchmarks (250 tok/s en HTTP q4, 430 tok/s con especulacion, 5.676 tok/s de prefill a 4K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT-QWP_4 (este) | 36,3B totales, ~3B activos | 1M | QWP1 (Qwegn) | Apache 2.0 | 4,90 bpw, 20,73 GiB, solo Apple Silicon |
| Qwen4-35B-A3B-QAT-QWP-Mixed | 36,3B totales | 1M | QWP1 (Qwegn) | Apache 2.0 | 21,58 GiB, +0,85 GiB, tronco denso HQ8, -62,1% KL, 289/372 en benchmarks duros, 83,0% MMLU-Pro-100, 77,26% IFEval |
| Qwen/Qwen4-35B-A3B (BF16 original) | 36,3B totales | 1M | safetensors | Apache 2.0 | Referencia sin cuantizar, PPL 2,0185, requiere mucho mas espacio y memoria |

## Limitaciones y advertencias

- El formato QWP1 es propietario de Qwegn: solo se carga en ese runtime y no es portable a ecosistemas estandar (safetensors, GGUF, MLX, vLLM).
- Solo funciona en Apple Silicon con macOS 26.2+ y Metal 4; no hay soporte para GPU NVIDIA, AMD ni CPU x86.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion de 4 bits introduce perdida de fidelidad frente al BF16 original, aunque el autor reporta -48,8% de KL respecto a PTQ estandar; no se dispone de la tabla completa de fidelidad en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado de forma especifica en la documentacion.
- El pack depende de un archivo PLE externo (`ngram.bin`, 10,9 GiB) que debe descargarse junto al modelo; omitirlo degrada el comportamiento.
- El modelo base soporta etiquetas think; en produccion conviene gestionar el modo thinking para controlar latencia y coste.
- Licencia Apache 2.0 permite uso comercial, pero el runtime Qwegn tiene sus propias condiciones que deben revisarse.
- Los datos de rendimiento son del autor y se midieron en hardware Apple Silicon concreto; no hay verificacion independiente disponible.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP_4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack mixto: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP-Mixed
- Pack especulativo DFlash2: https://huggingface.co/qwegnai/Qwen4-35B-A3B-DFlash2-QWP_4
- Repositorio Qwegn: https://github.com/qwegnai/qwegn
- Documentacion de cuantizacion: https://github.com/qwegnai/qwegn/blob/main/docs/quantization.md
- Web oficial: https://qwegn.app

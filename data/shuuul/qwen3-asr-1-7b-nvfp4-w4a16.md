# shuuul/Qwen3-ASR-1.7B-NVFP4-W4A16

## Resumen

Qwen3-ASR-1.7B-NVFP4-W4A16 es una cuantización del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B, desarrollado originalmente por el equipo Qwen de Alibaba. Esta variante la publica el usuario shuuul y aplica cuantización NVFP4 de solo pesos (W4A16) sobre las capas lineales del decodificador del modelo de lenguaje, manteniendo el codificador de audio, las normas, los embeddings y la `lm_head` en bf16. El objetivo es reducir el peso en memoria y acelerar la decodificación sin degradar la precisión de transcripción.

El modelo base es un sistema ASR de 1.434 millones de parámetros con arquitectura multimodal (codificador de audio más decodificador transformer de 28 capas). Esta versión cuantizada mantiene las activaciones en bf16 y cuantiza 168 matrices lineales de las capas 2 a 25 del decodificador a NVFP4 (valores e2m1, escala float8 e4m3 cada 16 elementos y una escala fp32 por tensor). El resultado es un checkpoint de 2,3 GB que cabe holgadamente en GPUs de consumo.

La relevancia de esta ficha reside en que demuestra que la cuantización FP4 de solo pesos puede aplicarse a modelos ASR de producción con pérdida de precisión despreciable: en la puerta de validación del autor, el WER en inglés y el CER en mandarín mejoran ligeramente respecto al modelo bf16, y la velocidad de decodificación se multiplica por 1,8 en hardware DGX Spark. Es un caso práctico de despliegue eficiente de ASR con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal ASR: codificador de audio convolucional + transformer con decodificador de 28 capas (variante Qwen3-ASR) |
| Parametros totales | 1.434.072.704 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos e2m1, escalas float8 e4m3 cada 16 y fp32 por tensor; activaciones bf16); capas 2-25 del decodificador cuantizadas, resto en bf16 |
| Idiomas soportados | Ingles y mandarin (usados en calibracion y validacion); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `quantization_config` ModelOpt: `quant_method: modelopt`, `quant_algo: W4A16_NVFP4`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-1.7B combina un codificador de audio (audio tower) con un decodificador transformer de 28 capas que genera la transcripción como texto. Esta variante cuantizada no reentrena el modelo: parte de la revisión `7278e1e70fe206f11671096ffdd38061171dd6e5` del checkpoint original y aplica cuantización GPTQ con calibración mediante NVIDIA Model-Optimizer 0.47.0. Concretamente, cuantiza a NVFP4 168 matrices lineales (1208 millones de parámetros) de las capas 2 a 25 del decodificador: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de cada capa. El codificador de audio, las dos primeras y las dos últimas capas del decodificador, las normas, los embeddings y la `lm_head` permanecen en bf16.

La calibración se realizó con 256 clips (128 en inglés de LibriSpeech `train.clean.100` y 128 en mandarín de AISHELL-1), procesados con el procesador del paquete `qwen-asr` y forzando como objetivo la transcripción del propio modelo bf16 (7734 tokens de respuesta en total). El autor publica un `manifest.json` con cada módulo, el conjunto de calibración, las versiones y el sha256 de cada fichero. La innovación técnica principal es el uso de NVFP4 con escalas de bloque de 16 elementos, que permite mantener las activaciones en bf16 y ejecutar las lineales con kernels Marlin NVFP4 en vLLM sin necesidad de cómputo FP4 nativo en la GPU.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en inglés y mandarín, con clips de 5 a 600 segundos en las pruebas del autor.
- Generación de transcripciones con terminación correcta en EOS (120/120 en la puerta de validación; 64/64 en las pruebas de motor).
- Procesamiento de audio de larga duración: vLLM trocea clips de más de 30 segundos y los agrupa en lotes.
- Integración con el paquete `qwen-asr` mediante `Qwen3ASRModel.LLM` y el método `transcribe`.
- Compatibilidad con vLLM (kernel Marlin NVFP4) y SGLang (con `--quantization modelopt_fp4`), además de carga manual en transformers previa de-cuantización.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio más allá de ASR ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa clips de hasta 600 segundos y mantiene la coherencia de la transcripción, adecuado para generar actas automáticas en inglés o mandarín con un solo flujo de decodificación.
- Subtitulado de vídeo a escala: con un factor de tiempo real de 0,0306 en clips de hasta 30 segundos en DGX Spark, permite generar subtítulos en lote con latencia muy inferior a la duración del audio.
- Atención al cliente por voz: la transcripción en tiempo casi real (RTF bajo) y el reducido peso en memoria (5,57 GiB de proceso completo) permiten desplegar el modelo junto a otros servicios en una sola GPU.
- Archivado y búsqueda de grabaciones: la cuantización a 2,29 GiB en vLLM facilita mantener el modelo residente en memoria mientras se indexan grandes volúmenes de audio histórico.
- Investigación en ASR multilingüe: sirve como punto de comparación reproducible entre bf16 y NVFP4, con métricas de WER y CER publicadas y un manifiesto de calibración verificable.
- Despliegue en hardware de borde o estaciones de trabajo: al caber en GPUs de consumo y en el DGX Spark (GB10), es viable para transcripción local sin conexión a la nube.
- Evaluación de pipelines de cuantización: el gate del autor (WER y CER frente al bf16) lo convierte en referencia para validar recetas de cuantización FP4 en modelos multimodales.

## Benchmarks y rendimiento

Puerta de validación del autor frente al modelo bf16 en transformers, con decodificación greedy sobre clips reservados:

| Medida | bf16 | NVFP4 | Delta | Umbral | Resultado |
|---|---|---|---|---|---|
| WER LibriSpeech (60 clips) | 0,0203 | 0,0195 | -0,0008 | <= 0,005 | Pasa |
| CER AISHELL (60 clips) | 0,0194 | 0,0170 | -0,0024 | <= 0,005 | Pasa |
| Respuestas que terminan en EOS | 120/120 | 120/120 | — | todas | Pasa |
| Respuestas idénticas al bf16 (tokens) | — | 110/120 | — | informado | — |

Rendimiento medido en DGX Spark (GB10) sobre 64 clips (inglés y mandarín, 5 s a 600 s, 4202 s en total), greedy:

| Métrica | zspark bf16 | zspark NVFP4 | vLLM bf16 | vLLM NVFP4 |
|---|---|---|---|---|
| WER inglés / CER mandarín (referencia) | 1,618% / 9,728% | 1,656% / 9,668% | 1,887% / 9,37-9,44% | 1,849% / 9,28-9,32% |
| Cambio frente al bf16 del motor | — | +0,04 / -0,06 pts | — | -0,04 / -0,05 a -0,17 pts |
| Respuestas que terminan en EOS | 64/64 | 64/64 | — | 64/64 |
| Decodificación, un flujo (tok/s) | 62,2 | 111,9 | 46,1 | 90,6-92,2 |
| Factor de tiempo real, clips hasta 30 s | 0,0519 | 0,0306 | 0,0692 | 0,036 |
| Factor de tiempo real, los 64 clips | 0,0486 | 0,0296 | 0,0198 | 0,011 |
| Pesos en memoria | 7,19 GiB (proceso completo) | 5,57 GiB (proceso completo) | 4,48 GiB | 2,29 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 2,29 GiB de pesos en vLLM con NVFP4; 5,57 GiB de proceso completo en el motor zspark; el checkpoint en disco ocupa 2,3 GB.
- GPU recomendadas: el autor valida en NVIDIA DGX Spark (GB10) y compila en A100-PCIE-40GB; vLLM con kernel Marlin NVFP4 funciona en GPUs sin cómputo FP4 nativo (emite un aviso, no un error).
- Cabe en GPU de consumo: el peso de 2,29 GiB en vLLM permite ejecutarlo en tarjetas con 8 GB o más de VRAM, aunque el autor no publica pruebas en RTX 4090 ni similares.
- Opciones de despliegue: vLLM (fork `local-inference-lab/vllm` v0.29.1rc0 con `vllm[audio]`), SGLang con `--quantization modelopt_fp4`, y transformers con de-cuantización manual (no hay cargador ModelOpt NVFP4 nativo).
- Latencia y throughput: 111,9 tok/s en zspark NVFP4 frente a 62,2 tok/s en bf16; 90,6-92,2 tok/s en vLLM NVFP4 frente a 46,1 tok/s en bf16; factor de tiempo real de 0,0306 (clips hasta 30 s) y 0,0296 (todos) en zspark NVFP4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shuuul/Qwen3-ASR-1.7B-NVFP4-W4A16 | 1,43 B | No disponible | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ASR-1.7B (base) | 1,43 B | No disponible | bf16 | Apache 2.0 | Hugging Face |
| Whisper large-v3 (referencia de categoría) | 1,55 B | No disponible | bf16, int8 | MIT | Hugging Face |

La comparación con Whisper large-v3 se incluye como referencia de categoría ASR de tamaño similar; no se dispone en la información proporcionada de métricas comparativas directas entre ambos modelos, por lo que no se presentan cifras de rendimiento cruzadas.

## Limitaciones y advertencias

- Un clip de mandarín (`zh_s07`) repite sus dos últimos caracteres antes de detenerse, tanto en zspark como en vLLM; es un fallo conocido del checkpoint cuantizado.
- Solo se valida en inglés y mandarín; no hay información sobre el rendimiento en otros idiomas ni sobre la lista completa de idiomas del modelo base.
- El CER en mandarín (9,28-9,73%) es notablemente superior al WER en inglés (1,6-1,9%), lo que limita su uso en producción para chino sin revisión humana.
- transformers no tiene cargador nativo para ModelOpt NVFP4; requiere de-cuantizar manualmente los pesos, lo que añade complejidad al despliegue.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del checkpoint cuantizado en dominios distintos de los de calibración.
- El motor zspark usado en las mediciones no es público, por lo que las cifras de rendimiento asociadas no son reproducibles por terceros.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos o solapamiento de hablantes no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shuuul/Qwen3-ASR-1.7B-NVFP4-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio de la receta de cuantización ModelQuant: https://github.com/shuuul/ModelQuant
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset AISHELL-1: https://huggingface.co/datasets/AISHELL/AISHELL-1

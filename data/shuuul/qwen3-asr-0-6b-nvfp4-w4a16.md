# shuuul/Qwen3-ASR-0.6B-NVFP4-W4A16

## Resumen

Qwen3-ASR-0.6B-NVFP4-W4A16 es una cuantizacion del modelo de reconocimiento automatico del habla Qwen3-ASR-0.6B de Alibaba Qwen, publicada por el usuario shuuul. El modelo base es un sistema ASR multimodal de 0,6 mil millones de parametros que combina un codificador de audio con un decodificador de lenguaje de 28 capas; esta version mantiene el codificador de audio, las embeddings y las capas primera, segunda, penultima y ultima del decodificador en bf16, mientras que las capas lineales de las capas 2 a 25 se almacenan en NVFP4 (valores e2m1 con escala float8 e4m3 cada 16 elementos y una escala fp32 por tensor), con activaciones en bf16 (esquema W4A16).

La relevancia de esta ficha es practica: demuestra que una cuantizacion de 4 bits por pesos en un modelo ASR pequeno puede reducir el uso de memoria y aumentar el throughput sin degradar de forma medible la tasa de error de palabra (WER) en ingles ni la tasa de error de caracter (CER) en mandarin. Segun las mediciones del autor en una DGX Spark (GB10), el modelo cuantizado pasa de 139,2-140,0 tok/s a 205,3-206,4 tok/s en decodificacion de un solo flujo, con un factor de tiempo real de 0,0159 frente a 0,0224 del bf16.

El checkpoint se construyo con NVIDIA Model-Optimizer 0.47.0 (metodo GPTQ calibrado) mediante la receta `recipes/qwen3-asr-0.6b` del proyecto ModelQuant, y se distribuye bajo licencia Apache 2.0, la misma del modelo base. Es un artefacto pensado para despliegue en vLLM o SGLang, no para transformers, que carece de cargador para NVFP4 de ModelOpt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal ASR: codificador de audio (audio_tower) + decodificador de lenguaje de 28 capas (thinker) |
| Parametros totales | 593.682.432 (dato real de safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16: pesos e2m1 con escala float8 e4m3 cada 16 y escala fp32 por tensor; activaciones bf16; 168 lineales cuantizadas (377 M parametros) |
| Idiomas soportados | no disponible en la model card; la calibracion usa ingles y mandarin |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-0.6B sigue una arquitectura de dos torres: un codificador de audio (`thinker.audio_tower`) con 18 capas de atencion y proyecciones fc1/fc2, y un decodificador de lenguaje (`thinker.model`) de 28 capas con atencion multi-cabeza y MLP tipo SwiGLU (gate_proj, up_proj, down_proj). La cuantizacion afecta exclusivamente a las lineales del decodificador en las capas 2 a 25: 24 modulos por cada uno de los siete tipos (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), sumando 168 lineales y 377 M parametros en 4 bits. Permanecen en bf16 el codificador de audio completo, las embeddings (con lm_head atado), las normas, y las capas 0, 1, 26 y 27 del decodificador.

El proceso de cuantizacion empleo GPTQ calibrado con 256 clips (128 de LibriSpeech train.clean.100 y 128 de AISHELL-1), procesados con el processor y el prompt del paquete qwen-asr y forzados por profesor contra las transcripciones del modelo bf16, totalizando 7716 tokens de respuesta. El autor advierte explicitamente que en un modelo de 0,6B "hay menos que ahorrar y mas que perder", ya que cada peso de 4 bits soporta una fraccion mayor del modelo; por ello la compuerta de calidad se evalua contra el base bf16 antes de recomendar su uso. Existe una variante `keep-o-down` que mantiene tambien o_proj y down_proj en bf16.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en ingles y mandarin, segun la calibracion y las pruebas del autor.
- Procesamiento de audio de duracion variable: las pruebas cubren clips de 5 s a 600 s.
- Generacion de transcripciones con terminacion controlada en EOS (120/120 respuestas terminaron en EOS en la compuerta).
- Integracion con el paquete qwen-asr mediante `Qwen3ASRModel.LLM` para transcripcion directa de ficheros WAV.
- Despliegue en vLLM con kernel Marlin NVFP4 y en SGLang con `--quantization modelopt_fp4`.
- Soporte de tool calling, agentes, vision, audio adicional o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues mas alla de ingles y mandarin: no disponible.

## Casos de uso

- Transcripcion por lotes de reuniones y entrevistas: el modelo procesa clips de hasta 600 s con un factor de tiempo real de 0,0159 en DGX Spark, lo que permite transcribir horas de audio en minutos sobre una sola maquina.
- Subtitulado automatizado en ingles y mandarin: la WER de 2,253 % en ingles y la CER de 10,450 % en mandarin medidas sobre 64 clips son adecuadas para generar subtitulos con revision humana ligera.
- Asistentes de voz en produccion: al cargarse en vLLM como `modelopt_fp4` con el kernel Marlin, se puede servir mediante una API compatible con OpenAI y encadenar con un LLM para respuestas conversacionales.
- Despliegue en hardware con memoria limitada: el proceso consume 4,23 GiB frente a 4,74 GiB del bf16, lo que facilita ejecutar el servicio junto a otros componentes en una sola GPU.
- Analisis de llamadas de atencion al cliente: la transcripcion rapida (205 tok/s en un flujo) permite procesar colas de grabaciones y alimentar pipelines de analitica de sentimiento o extraccion de entidades.
- Investigacion en cuantizacion de modelos ASR: el repositorio incluye `manifest.json` con modulos, conjunto de calibracion, versiones y sha256 de cada fichero, lo que lo convierte en una referencia reproducible para estudiar el impacto de NVFP4 en modelos pequenos.
- Prototipado de accesibilidad (transcripcion en vivo): el bajo factor de tiempo real y la memoria reducida permiten experimentar en equipos de una sola GPU sin necesidad de infraestructura dedicada.

## Benchmarks y rendimiento

Compuerta de calidad frente al base bf16 en transformers, decodificacion greedy, sobre clips reservados:

| Medida | bf16 | NVFP4 | Delta | Umbral | Pasa |
|---|---|---|---|---|---|
| WER LibriSpeech (60 clips) | 0,0225 | 0,0218 | -0,0008 | <= 0,005 | Si |
| CER AISHELL (60 clips) | 0,0267 | 0,0242 | -0,0024 | <= 0,005 | Si |
| Respuestas que terminan en EOS | 120/120 | 120/120 | - | todas | Si |
| Respuestas identicas en tokens al bf16 | - | 101/120 | - | reportado | - |

Medicion en DGX Spark (GB10) sobre 64 clips (ingles y mandarin, 5 s a 600 s, 4202 s en total), greedy, una sola maquina, 2026-10-28:

| Metrica | bf16 base | NVFP4 |
|---|---|---|
| WER ingles / CER mandarin (referencia) | 2,118 % / 10,404 % | 2,253 % / 10,450 % |
| Cambio frente a bf16 | - | +0,14 / +0,05 pts |
| Respuestas que terminan en EOS | 64/64 | 64/64 |
| Decodificacion, un flujo (tok/s) | 139,2-140,0 | 205,3-206,4 |
| Factor de tiempo real, 64 clips | 0,0224 | 0,0159 |
| Memoria del proceso | 4,74 GiB | 4,23 GiB |

vLLM cargo el checkpoint tal cual y transcribio seis clips de prueba con los mismos recuentos de error que la build de 1,7B; no se midio su latencia.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 1,0 GB en disco; la memoria del proceso medida en DGX Spark es de 4,23 GiB (NVFP4) frente a 4,74 GiB (bf16), incluyendo runtime y buffers.
- GPU recomendadas: DGX Spark (GB10) es la plataforma medida por el autor; A100-PCIE-40GB se uso para construir la cuantizacion. vLLM advierte que la GPU no tiene computo FP4 nativo, algo que un checkpoint weight-only no necesita, por lo que cualquier GPU con soporte de kernel Marlin NVFP4 es candidata.
- GPU de consumo: no se han publicado mediciones en RTX 4090, RTX 3090 u otras GPU de consumo; no disponible.
- Opciones de despliegue: vLLM (fork `local-inference-lab/vllm` v0.29.1rc0 con `vllm[audio]`, carga sin flags), SGLang (`--quantization modelopt_fp4`), y transformers solo mediante dequantizacion manual (no hay cargador ModelOpt NVFP4).
- Latencia y throughput: 205,3-206,4 tok/s en un flujo en DGX Spark, factor de tiempo real 0,0159 sobre 4202 s de audio; no se midio el throughput en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER/CER medidos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-NVFP4-W4A16 (este) | 593,7 M | no disponible | WER 2,253 % / CER 10,450 % (64 clips, DGX Spark) | Apache 2.0 | Hugging Face, 34 descargas |
| Qwen/Qwen3-ASR-0.6B (base bf16) | 0,6 B | no disponible | WER 2,118 % / CER 10,404 % (mismos 64 clips) | Apache 2.0 | Hugging Face |
| Qwen3-ASR-1.7B (build NVFP4 mencionada) | 1,7 B | no disponible | mismos recuentos de error en 6 clips de prueba que la build de 1,7B | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos ASR comparables (Whisper, Parakeet, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno: el propio autor advierte que en 0,6B "hay menos que ahorrar y mas que perder", y recomienda leer la compuerta antes de elegir esta version frente al base bf16.
- Degradacion ligera pero real: en la medicion en DGX Spark el WER ingles sube 0,14 puntos y la CER mandarin 0,05 puntos frente al bf16; en la compuerta en transformers el delta es negativo (mejora), lo que indica variabilidad segun el conjunto de evaluacion.
- Solo 101 de 120 respuestas son identicas en tokens al bf16, por lo que puede haber diferencias de formato o puntuacion en las transcripciones.
- Idiomas: la calibracion y las pruebas se limitan a ingles y mandarin; no hay datos sobre otros idiomas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion en transcripciones: no cuantificado en la model card; aplican las limitaciones generales de los modelos ASR.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-ASR-0.6B.
- Compatibilidad: transformers no puede cargar el checkpoint directamente; requiere vLLM, SGLang o dequantizacion manual.
- El motor zspark usado para las mediciones no es publico, por lo que esos numeros de latencia no son reproducibles con ese software.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shuuul/Qwen3-ASR-0.6B-NVFP4-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B (revision `5eb144179a02acc5e5ba31e748d22b0cf3e303b0`)
- Repositorio ModelQuant: https://github.com/shuuul/ModelQuant
- Dataset de calibracion LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset de calibracion AISHELL-1: https://huggingface.co/datasets/AISHELL/AISHELL-1

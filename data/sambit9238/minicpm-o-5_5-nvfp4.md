# sambit9238/MiniCPM-o-5_5-NVFP4

## Resumen

MiniCPM-o-5_5-NVFP4 es una cuantización mixta NVFP4/FP8 del modelo multimodal any-to-any openbmb/MiniCPM-o-5_5, publicada por el usuario de la comunidad sambit9238. El modelo original es un transformer MoE multimodal de OpenBMB que procesa texto, imagen y audio como entrada y genera texto y voz como salida; esta versión cuantizada reduce el peso en disco de 72 GB a 24 GB (3x menos) y acelera la decodificación aproximadamente 1,85x-1,98x en texto y 1,22x-1,31x en síntesis de voz.

La cuantización emplea NVIDIA ModelOpt 0.49.0 en modo post-training (sin QAT ni fine-tuning): los expertos MoE enrutados se cuantizan a NVFP4 (pesos y activaciones de 4 bits) y el resto de capas de texto a FP8, manteniendo en BF16 los codificadores de visión y audio, el resampler, el TTS, embeddings, routers y normas. Está pensada para ejecutarse en una única GPU NVIDIA Blackwell (probado en DGX Spark, GB10, 128 GB de memoria unificada).

Su relevancia actual radica en que permite desplegar un modelo multimodal con entrada de voz y salida de voz en hardware de un solo nodo con memoria unificada reducida, manteniendo diferencias de calidad dentro del intervalo de confianza en las pruebas publicadas. Es un lanzamiento no oficial, no afiliado a OpenBMB ni a NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (any-to-any) con atención completa y atención lineal; codificadores de visión y audio, resampler y TTS |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño) |
| Parametros activos | No disponible (MoE con 40 capas x 256 expertos enrutados; 8 de 256 expertos activos por token según la model card) |
| Longitud de contexto | Hasta 131072 tokens en la configuración de vLLM de ejemplo (`--max-model-len 131072`) |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados, pesos y activaciones de 4 bits), FP8 (resto de capas de texto), BF16 (embeddings, `lm_head`, routers MoE, `in_proj_a`/`in_proj_b` y conv1d de atención lineal, normas, codificadores de visión y audio, resampler y TTS); KV cache sin cuantizar |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con configuración de cuantización en `config.json`; también se mencionan ONNX/vLLM en los tags |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal any-to-any con 40 capas, cada una con 256 expertos enrutados (30.720 proyecciones en total) y 8 expertos activos por token. Combina capas de atención completa con proyecciones de atención lineal y dispone de codificadores de visión y audio, un resampler y un módulo TTS para la generación de voz. La cuantización se realizó con NVIDIA ModelOpt 0.49.0 mediante cuantización post-entrenamiento, sin fine-tuning ni QAT, aplicando la receta `nvfp4_experts_mse-fp8_rest` de ModelOpt (originalmente para Qwen3.5-MoE) con los nombres de capa adaptados y la cuantización de la KV cache desactivada.

La calibración se hizo con 128 muestras de texto de 1.024 tokens cada una procedentes de `HuggingFaceH4/ultrachat_200k`; no se usaron datos de calibración de imagen ni de audio. La revisión del modelo base es `b2edea784972888c43d42ce5c76d97ea5814d4b9`. El error relativo medio de los pesos de expertos NVFP4 es 0,081 y el de los pesos FP8 es 0,027; los 1.391 tensores no cuantizados son idénticos al original. La decisión de cuantizar a FP8 las capas de texto restantes (que se leen en cada token) se justifica porque solo 8 de los 256 expertos se leen por token, lo que reduce la lectura de memoria por token. No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento configurable mediante la opción `enable_thinking` de la plantilla de chat (etiquetas think).
- Procesamiento de imagen como entrada: MMMU-Pro del 61,4 % y ChartQA del 77,7 % en los subconjuntos evaluados.
- Procesamiento de audio como entrada: reconocimiento de voz con una tasa de error de palabras del 1,82 % en LibriSpeech test-clean (300 muestras).
- Generación de voz (salida TTS): respuestas habladas con clonación/repetición de hablante (WER de 3,00 % al repetir voz, similitud CAM++ de 0,82).
- Tool calling / function calling: parser `qwen3_coder` compatible con BFCL V4 multi-turn (57,5 % en el subconjunto de 200 conversaciones).
- Capacidad any-to-any: combina entrada de texto, imagen y audio con salida de texto y audio.
- Idiomas: inglés y chino, tanto en texto como en voz generada.
- Despliegue con vLLM (texto, imagen y audio de entrada) y vLLM-Omni (salida de voz, experimental).

## Casos de uso

- Atención al cliente multimodal: el modelo acepta texto, imagen y audio y genera respuestas habladas, con una ventana de contexto de hasta 131072 tokens en la configuración de vLLM, adecuada para conversaciones multi-turno con historial largo y adjuntos.
- Asistente por voz en tiempo real: la síntesis de voz alcanza 4,5x-7,2x segundos de audio por segundo de cómputo (según concurrencia) en DGX Spark, lo que permite respuestas habladas con latencia baja y repetición de hablante.
- Transcripción y comprensión de audio: la tasa de error de palabras del 1,82 % en LibriSpeech test-clean permite tareas de dictado, subtitulado o análisis de llamadas en inglés y chino.
- Agentes con tool calling: el soporte de function calling con parser `qwen3_coder` y BFCL V4 multi-turn (57,5 %) permite integrar el modelo en flujos de agente con múltiples pasos y llamadas a herramientas.
- Análisis de documentos con gráficos: los resultados de ChartQA (77,7 %) y MMMU-Pro (61,4 %) lo hacen apto para responder preguntas sobre gráficas y figuras en pipelines de extracción de información.
- Despliegue en un único nodo con memoria unificada: la versión cuantizada ocupa 24 GB en disco y 21,8 GiB de pesos en memoria, lo que permite servir el modelo completo en una DGX Spark (GB10, 128 GB de memoria unificada) con 8 usuarios concurrentes a 298 tok/s totales.
- Evaluación comparativa de cuantizaciones: el repositorio incluye scripts de reproducción y Dockerfiles que sirven como referencia para validar recetas NVFP4/FP8 en modelos MoE multimodales.

## Benchmarks y rendimiento

Resultados publicados por el autor, ejecutados en una DGX Spark (GB10), comparando BF16 frente a la versión NVFP4/FP8. Son subconjuntos, no benchmarks completos.

| Test | Muestras | BF16 | Este modelo | Diferencia (IC 95 %) |
|---|---:|---:|---:|---:|
| MMLU-Pro | 500 | 80,8 % | 79,6 % | -1,2 (±2,3) |
| MMMU-Pro (estándar, 10 opciones) | 500 | 61,0 % | 61,4 % | +0,4 (±2,5) |
| ChartQA | 300 | 77,7 % | 77,7 % | 0,0 (±2,3) |
| BFCL V4 multi-turn | 200 | 60,0 % | 57,5 % | -2,5 (±4,7) |
| LibriSpeech test-clean (WER, menor es mejor) | 300 | 1,82 % | 1,82 % | 0,0 (-0,12 a +0,13) |

BFCL V4 multi-turn por categoría (50 conversaciones cada una): Base 80 % frente a 78 %; contexto largo 70 % frente a 72 %; parámetros ausentes 46 % frente a 48 %; funciones ausentes 34 % frente a 42 %. Sobre las 1.500 preguntas puntuadas (todas menos LibriSpeech), el modelo pierde 60 respuestas correctas del BF16 y gana 51 incorrectas: -0,6 puntos (±1,4).

| Medida de velocidad | BF16 | Este modelo | Ganancia |
|---|---:|---:|---:|
| Tamaño en disco | 72 GB | 24 GB | 3x menor |
| Pesos en memoria | 66,2 GiB | 21,8 GiB | 3x menor |
| Decodificación, 1 usuario | 32,7 tok/s | 60,5 tok/s | 1,85x |
| Throughput total, 8 usuarios | 150 tok/s | 298 tok/s | 1,98x |
| Primer token, prompt de 92 tokens | 0,17 s | 0,07 s | 2,4x |
| Primer token, prompt de 4.043 tokens | 0,99 s | 0,51 s | 1,9x |

| Voz generada (100 respuestas) | BF16 | Este modelo |
|---|---:|---:|
| Error de transcripción, respuestas en inglés (30) | 1,08 % | 1,14 % |
| Error de transcripción, respuestas en chino (10) | 3,68 % | 2,52 % |
| Repetir hablante, voz a voz, WER (60) | 2,69 % | 3,00 % |
| Naturalidad (UTMOS, sobre 5) | 4,18 | 4,16 |
| Similitud con la voz de referencia (CAM++ coseno) | 0,82 | 0,82 |

| Velocidad de voz (segundos de audio por segundo) | BF16 | Este modelo | Ganancia |
|---|---:|---:|---:|
| 1 petición a la vez | 3,7x | 4,5x | 1,22x |
| 4 a la vez, repitiendo hablante | 4,8x | 6,3x | 1,31x |
| 4 a la vez, preguntas abiertas | 5,8x | 7,2x | 1,25x |

## Requisitos de hardware

- VRAM/memoria: los pesos cuantizados ocupan 21,8 GiB en memoria (frente a 66,2 GiB en BF16); el tamaño del repositorio es de 25,6 GB. Hay que sumar KV cache, activaciones y codificadores de visión/audio/TTS, que permanecen en BF16. El autor usó 128 GB de memoria unificada con `--gpu-memory-utilization 0.8`.
- GPU recomendadas: se requiere una GPU NVIDIA Blackwell para NVFP4; solo se ha probado en DGX Spark (GB10).
- GPU de consumo: no se dispone de datos sobre ejecución en GPU de consumo; NVFP4 requiere arquitectura Blackwell, por lo que no se indica compatibilidad con RTX 4090 u otras GPUs consumer.
- Opciones de despliegue: vLLM (build con el PR #76852; probado con el nightly en el commit `e48a6315`) para texto, imagen y audio de entrada; vLLM-Omni (main en `1b2ae8bd` con un parche de una línea) para salida de voz; se menciona ONNX en los tags. La configuración de cuantización se lee de `config.json`, sin flag adicional. La salida de voz es experimental y requiere parches y un perfil de una sola GPU.
- Latencia y throughput: 60,5 tok/s de decodificación con 1 usuario, 298 tok/s totales con 8 usuarios, primer token en 0,07 s (prompt de 92 tokens) y 0,51 s (prompt de 4.043 tokens); voz a 4,5x-7,2x tiempo real según concurrencia, todo ello en DGX Spark.

## Comparativa con modelos similares

| Modelo | Formato | Contexto | Calidad (MMLU-Pro / BFCL V4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 original (BF16) | BF16 (72 GB en disco) | Hasta 131072 tokens | 80,8 % / 60,0 % | Apache 2.0 | Hugging Face (openbmb/MiniCPM-o-5_5) |
| MiniCPM-o 5.5 NVFP4 (este modelo) | NVFP4/FP8 (24 GB en disco) | Hasta 131072 tokens | 79,6 % / 57,5 % | Apache 2.0 | Hugging Face (sambit9238/MiniCPM-o-5_5-NVFP4) |
| Otros modelos any-to-any comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa más relevante es frente al modelo base en BF16: misma arquitectura, licencia y contexto, con 3x menos tamaño y aproximadamente 1,85x-1,98x más velocidad, a cambio de diferencias de -0,6 puntos de media en 1.500 preguntas puntuadas. No se han encontrado en la información disponible otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Es un lanzamiento no oficial de la comunidad, sin afiliación con OpenBMB ni con NVIDIA; no se garantiza soporte ni mantenimiento.
- Requiere una GPU NVIDIA Blackwell para NVFP4; no funciona en arquitecturas anteriores.
- La salida de voz es experimental: necesita vLLM 0.36.0 con el PR #76852 aplicado, vLLM-Omni main con un parche y un perfil de una sola GPU; sin el parche de nombres de capas cuantizadas, la carga falla.
- Los resultados se obtuvieron sobre subconjuntos (200-500 muestras), no sobre benchmarks completos; pequeñas caídas de calidad no pueden descartarse. En BFCL V4, la categoría de funciones ausentes cae de 42 % a 34 %.
- Las pruebas de calidad no usaron datos de calibración de imagen ni de audio, por lo que el comportamiento en esas modalidades no está validado específicamente para la cuantización.
- Los clips de voz generados son aproximadamente un 4 % más cortos de media (7,8 s frente a 8,1 s), una diferencia estadísticamente significativa que el autor no ha explicado.
- Idiomas limitados a inglés y chino; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos para esta versión; el modelo base no documenta sesgos conocidos en la información disponible.
- La KV cache no está cuantizada, por lo que los requisitos de memoria crecen con la longitud de contexto.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las obligaciones de atribución y aviso de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/sambit9238/MiniCPM-o-5_5-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- PR de vLLM #76852: https://github.com/vllm-project/vllm/pull/76852
- Repositorio del modelo (scripts de reproducción y Dockerfiles): https://huggingface.co/sambit9238/MiniCPM-o-5_5-NVFP4/tree/main/reproduce

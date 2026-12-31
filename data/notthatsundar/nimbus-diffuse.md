# notthatsundar/Nimbus-Diffuse

## Resumen

Nimbus Diffuse es un ajuste fino (fine-tune) de DiffusionGemma 26B-A4B, el modelo de difusión de texto con arquitectura mixta y mezcla de expertos de Google, realizado por el usuario notthatsundar. La particularidad principal es que reconfigura el tamaño de bloque de generación de 256 a 64 tokens (parámetro `canvas_length` en `config.json`), lo que reduce notablemente el tiempo por respuesta a costa de algo de calidad en documentos largos. Incorpora trazas de razonamiento destiladas de Qwen4-35B-A3B y se distribuye en formato MLX cuantizado a 4 bits para Apple silicon.

El modelo mantiene la entrada multimodal texto-imagen del modelo base y el modo de razonamiento (etiquetas think). Según la model card, es aproximadamente 1,8 veces más rápido por respuesta que los mismos pesos con bloques de 256 tokens y 1,4 veces más rápido que DiffusionGemma en su configuración por defecto, aunque el autor advierte explícitamente de que no es "más inteligente": la media sobre 400 preguntas es de 79,0 frente a 79,5 del modelo base.

Es relevante ahora porque demuestra que en modelos de difusión de texto el tamaño de bloque es un parámetro de compromiso velocidad-calidad ajustable sin reentrenar, y porque ofrece una vía práctica de ejecución local en Mac con memoria unificada de gama alta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión de texto con mezcla de expertos (diffusion_gemma), bloques de 64 tokens (`canvas_length: 64`) |
| Parámetros totales | 26B (según el nombre del modelo base; recuento sin verificar) |
| Parámetros activos | 4B (según el nombre del modelo base: A4B; sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (MLX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | MLX safetensors (librería mlx-vlm); tamaño del repo 16,6 GB |

## Arquitectura y entrenamiento

Nimbus Diffuse parte de `google/diffusiongemma-26B-A4B-it`, un modelo de difusión de texto con mezcla de expertos (26B totales, 4B activos según la nomenclatura del base). En lugar de generar token a token de forma autorregresiva, el modelo desruida bloques de tokens en paralelo mediante pasos de denoising (por defecto 96 pasos por bloque en los ejemplos de la model card). El ajuste cambia el tamaño de bloque de 256 a 64 tokens, lo que acelera la generación pero degrada la coherencia en contextos largos.

El entrenamiento consistió en un ajuste fino supervisado sobre trazas de razonamiento destiladas de Qwen4-35B-A3B, usando un conjunto de datasets que cubren matemáticas (OpenR1-Math-220k, DeepMath-103K, hendrycks_math, GSM8K), conocimiento general (MMLU, AI2-ARC), código (MBPP), texto-a-SQL (synthetic_text_to_sql), function calling (hermes-function-calling-v1) y multilingüe (aya_dataset). El autor indica que se eligió la versión final (el adaptador a media intensidad) usando resultados de AIME 2026 y HMMT. No se detallan hiperparámetros, número de tokens de entrenamiento ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking (etiquetas think), activable con `--enable-thinking`.
- Resolución de problemas matemáticos (MATH-500, GSM8K) y de conocimiento científico (GPQA-Diamond, MMLU-Pro).
- Generación y evaluación de código (LiveCodeBench v6).
- Entrada multimodal imagen-texto: preguntas sobre imágenes con `--image`.
- Seguimiento de instrucciones (IFEval) y generación de SQL a partir de texto (DataBench).
- Soporte de function calling, según el dataset hermes-function-calling-v1 incluido en el ajuste.
- Comprensión de documentos largos, aunque con degradación notable respecto al base (NoLiMa).
- Inferencia local en Apple silicon mediante MLX (mlx-vlm 0.8.5).

## Casos de uso

- Asistente matemático local en Mac: el modelo obtiene 100 en MATH-500 con bloques de 64 tokens, por lo que es adecuado para resolver problemas paso a paso en un entorno sin GPU dedicada, con modo thinking activado.
- Generación de código en un flujo de desarrollo: la capacidad de LiveCodeBench (58) y el soporte de function calling permiten integrarlo en editores o scripts de automatización en local.
- Consultas sobre imágenes en escritorio: al admitir entrada imagen-texto, puede usarse para describir capturas, gráficos o documentos escaneados sin enviar datos a la nube.
- Generación de consultas SQL: el dataset de texto-a-SQL del ajuste respalda tareas de traducción de lenguaje natural a SQL, aunque con menor rendimiento que el base en BIRD-SQL según la evaluación amplia.
- Chat de baja latencia: en conversaciones cortas, la primera respuesta aparece en menos de 1 segundo frente a unos 4 segundos del base, lo que lo hace útil para interfaces interactivas.
- Prototipado de agentes con razonamiento: las trazas destiladas y el modo thinking permiten experimentar con flujos multi-paso en local antes de pasar a despliegues mayores.
- Evaluación comparativa de estrategias de decodificación por bloques: útil para investigadores que quieran medir el compromiso velocidad-calidad al variar `canvas_length` entre 64 y 256.

## Benchmarks y rendimiento

Resultados de la model card, 50 preguntas por test, thinking activado, 96 pasos de denoising, temperatura 1.0, mlx-vlm 0.8.5, en un Mac Studio M4 Max:

| Test | DiffusionGemma, 256 | Nimbus Diffuse, 256 | Nimbus Diffuse, 64 |
|---|---|---|---|
| MATH-500 | 90 | 96 | 100 |
| GPQA-Diamond | 72 | 64 | 70 |
| MMLU-Pro | 86 | 84 | 80 |
| IFEval | 90 | 92 | 90 |
| LiveCodeBench v6 | 58 | 66 | 58 |
| ChartQA | 96 | 92 | 92 |
| DataBench | 82 | 84 | 90 |
| NoLiMa (documentos largos) | 62 | 46 | 52 |
| Media sobre 400 preguntas | 79,5 | 78,0 | 79,0 |
| Respuestas cortadas (de 400) | 11 | 21 | 25 |
| Respuestas vacías (de 400) | 13 | 21 | 25 |

Velocidad media por respuesta (mismas 400 preguntas):

| Configuración | Segundos por respuesta |
|---|---|
| DiffusionGemma, bloques de 256 | 60,8 |
| Nimbus Diffuse, bloques de 256 | 77,8 |
| Nimbus Diffuse, bloques de 64 | 43,6 |

Evaluación amplia previa (bloques de 256, 25 tests, 1.351 preguntas): índice de 57,3 frente a 60,0 de DiffusionGemma; cambio medio por test de −0,3 puntos, mejor en 12 tests, peor en 11 y mismo resultado en 2. Mayores ganancias en FRTR-Bench (+20), PPTC (+14) y LiveCodeBench (+8); mayores caídas en NoLiMa (−16), SpreadsheetBench (−14), BIRD-SQL (−12) y AA-LCR (−10). El autor advierte de que con 50 preguntas por test las diferencias inferiores a unos 10 puntos pueden deberse al azar.

## Requisitos de hardware

- Descarga de aproximadamente 15 GB y pico de memoria de 17 GB para una petición corta en la máquina de prueba (Mac Studio M4 Max).
- Diseñado para Apple silicon con memoria unificada; no se han publicado requisitos para GPU CUDA.
- No cabe en GPU de consumo con menos de 16 GB de VRAM en su cuantización de 4 bits; en Apple silicon, se recomienda equipos con al menos 24 GB de memoria unificada.
- Despliegue mediante MLX y mlx-vlm 0.8.5 (`python -m mlx_vlm.generate`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia: 43,6 segundos de media por respuesta en el Mac Studio M4 Max con bloques de 64 tokens; primera respuesta en menos de 1 segundo en chats cortos.
- Speedup declarado: 1,8 veces más rápido que los mismos pesos con bloques de 256; 1,4 veces más rápido que DiffusionGemma en bloques de 256; 1,3–1,4 veces más rápido en chats cortos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento relevante |
|---|---|---|---|---|
| Nimbus Diffuse (bloques de 64) | 26B totales, 4B activos | No disponible | Apache 2.0 | Media 79,0 en 8 tests; 43,6 s por respuesta |
| DiffusionGemma 26B-A4B-it (bloques de 256) | 26B totales, 4B activos | No disponible | Gemma 4 (Apache 2.0 según cabecera) | Media 79,5 en 8 tests; 60,8 s por respuesta |
| Nimbus Diffuse (bloques de 256) | 26B totales, 4B activos | No disponible | Apache 2.0 | Media 78,0 en 8 tests; 77,8 s por respuesta |

El autor cita Qwen4-35B-A3B como fuente de las trazas de razonamiento, pero no se han publicado datos comparativos directos con él en la información disponible.

## Limitaciones y advertencias

- No es más inteligente que el modelo base: la media sobre 400 preguntas es de 79,0 frente a 79,5 de DiffusionGemma.
- Debilidad clara en documentos largos: en NoLiMa obtuvo 52 frente a 62 del base, con 23 respuestas cortadas y 23 vacías de 50 preguntas.
- Mayor tasa de respuestas vacías o cortadas en general: 25 de 400 frente a 11 y 13 respectivamente en el base.
- Menor ganancia de velocidad en chats cortos (1,3–1,4 veces), aunque la primera respuesta llega antes.
- Parte del beneficio de velocidad proviene del tamaño de bloque de 64 tokens, que DiffusionGemma también puede configurar; a igual tamaño de bloque, Nimbus Diffuse es aproximadamente un 16 % más lento que DiffusionGemma.
- Con 50 preguntas por test, las diferencias inferiores a unos 10 puntos pueden ser ruido estadístico.
- Solo soporta inglés según la metadatos (`language: en`).
- Las evaluaciones se hicieron en un Mac Studio M4 Max y no se ha verificado el comportamiento en CUDA ni en otros aceleradores.
- El recuento de parámetros de Hugging Face no está verificado; los 26B/4B provienen del nombre del modelo base.
- La licencia Apache 2.0 incluye un enlace a la licencia de Gemma 4 de Google, cuya interacción con Apache 2.0 debería revisarse antes de uso comercial.
- Riesgo de alucinación propio de modelos de difusión de texto y de modelos ajustados con destilación sintética; no hay datos de evaluación específicos de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/notthatsundar/Nimbus-Diffuse
- Modelo base: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Qwen4-35B-A3B (fuente de trazas de razonamiento): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Datasets: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k, https://huggingface.co/datasets/zwhe99/DeepMath-103K, https://huggingface.co/datasets/EleutherAI/hendrycks_math, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/cais/mmlu, https://huggingface.co/datasets/google-research-datasets/mbpp, https://huggingface.co/datasets/allenai/ai2_arc, https://huggingface.co/datasets/gretelai/synthetic_text_to_sql, https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1, https://huggingface.co/datasets/CohereLabs/aya_dataset

# Xylolabs/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por Xylolabs para su ejecución en Apple Silicon. El modelo original es un transformer híbrido con mezcla de expertos (MoE) que combina atención lineal y atención dispersa, con un contexto nativo de hasta 1.000.000 de tokens y un diseño orientado a eficiencia en inferencia y tareas agénticas de larga duración. Esta versión concreta elimina el codificador de visión y el módulo MTP del modelo base, por lo que es exclusivamente de texto.

La cuantización reduce el peso de los pesos de aproximadamente 111 GB en BF16 (estimado a partir de los 55.518 millones de parámetros) a 34,8 GB, lo que permite ejecutar el modelo en equipos Mac con memoria unificada de 48 GB o superior. La model card reporta métricas de fidelidad frente a la referencia BF16 medidas en `mlx-lm` sobre WikiText-2, conversación y un conjunto held-out multilingüe, con una divergencia KL media de 0,0536 en WikiText-2 y una tasa de coincidencia top-1 del 90,36%.

Es relevante ahora porque permite desplegar localmente un modelo MoE de 55.500 millones de parámetros totales en hardware de consumo Apple, algo impensable con pesos en precisión completa, manteniendo una licencia Apache 2.0 que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal + atención dispersa y n-gram embeddings (qwen4_moe) |
| Parametros totales | 55.518.000.128 (según safetensors) |
| Parametros activos | no disponible (el nombre "A3B" sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | Hasta 1.000.000 de tokens en el modelo base; en esta cuantización la model card indica 32K (64 GB), 128K (128 GB) y 256K (256 GB) según memoria unificada |
| Tipos de cuantizacion | 4-bit MLX (existen variantes MLX-8bit, 6bit, 4bit y 3bit del mismo autor) |
| Idiomas soportados | no disponible (la model card menciona conjunto held-out coreano, pero no lista idiomas oficiales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención híbrida: combina capas de atención lineal con capas de atención dispersa, lo que reduce drásticamente la huella de caché KV y acelera la inferencia en secuencias largas, permitiendo un contexto nativo de 1.000.000 de tokens. Incorpora además n-gram embeddings, una técnica que mejora la calidad del modelo sin coste adicional de cómputo ni de memoria del acelerador. El modelo fue post-entrenado por Qwen (el repositorio base contiene los pesos en formato Transformers compatibles con vLLM, SGLang y TokenSpeed), aunque la información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

Esta versión de Xylolabs es una conversión de los pesos de texto a MLX y su posterior cuantización a 4 bits, omitiendo el codificador de visión y el módulo MTP (multi-token prediction) del modelo original. El autor reporta métricas de fidelidad frente a BF16 en `mlx-lm` (WikiText-2, chat y un held-out de coreano, código y prosa), con comprobaciones "7-Q" de consistencia (6/7 superadas en 4 bits). No se documentan detalles sobre el proceso de cuantización más allá de que se realizó con herramientas propias (tensix-bfp-gptq).

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento de largo horizonte y tareas agénticas sostenidas (el modelo base está diseñado para "long-horizon agentic applications").
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales (según la model card del base).
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.
- Capacidades multilingües (el conjunto de evaluación incluye coreano, aunque no se detalla la lista completa).
- Esta cuantización es solo texto: no incluye visión ni audio.

## Casos de uso

- Asistente de desarrollo local en Mac: un desarrollador puede ejecutar el modelo con `mlx_lm.generate` en un Mac Studio de 128 GB con contexto de 128K para autocompletar, refactorizar y explicar código sin enviar datos a la nube.
- Procesamiento de documentos largos: gracias al contexto extendido (hasta 256K en hardware de 256 GB) se pueden resumir o analizar contratos, informes o bases de código completas en una sola pasada.
- Agentes autónomos de larga duración: el diseño del modelo base para tareas sostenidas y su eficiencia de tokens lo hacen adecuado para pipelines agénticos que requieren muchas rondas de razonamiento con bajo coste por tarea.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y menor número de interacciones gracias a la concisión del razonamiento, desplegado en infraestructura Apple local.
- Generación de código en flujos de trabajo de creación visual: frontend, prototipado 3D o scripting para motores de juego, aprovechando las capacidades del modelo base en entregables creativos.
- Investigación y experimentación con MoE en Apple Silicon: permite estudiar el comportamiento de un MoE de 55.500 millones de parámetros cuantizado a 4 bits en hardware de consumo, con métricas de fidelidad publicadas.
- Prototipado offline y entornos air-gapped: al ejecutarse localmente con MLX, no requiere conexión ni servicios externos, útil en entornos con restricciones de privacidad.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente a la referencia BF16 (no benchmarks de capacidad como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 59,35 GB | 0,026875 | 93,37% | 0,012320 | 0,027814 | 94,05% | 7/7 |
| MLX-6bit | 46,17 GB | 0,029675 | 93,21% | 0,015203 | 0,033112 | 93,65% | 7/7 |
| **MLX-4bit** | 34,81 GB | 0,053613 | 90,36% | 0,031849 | 0,063852 | 91,72% | 6/7 |
| MLX-3bit | 27,76 GB | 0,116015 | 86,54% | 0,066542 | 0,156930 | 86,83% | 6/7 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 34,8 GB para los pesos en 4 bits; se necesita margen adicional para caché KV y activaciones.
- MacBook Pro / Mac mini (M4/M5 Max) con 48 GB unificados: cabe, pero requiere elevar el límite de memoria GPU de macOS.
- MacBook Pro / Mac Studio (M4/M5 Max) con 64 GB unificados: contexto de 32K.
- Mac Studio M5 Max con 128 GB unificados: contexto de 128K.
- Mac Studio M5 Ultra con 256 GB unificados: contexto de 256K.
- GPU NVIDIA: no es el objetivo de esta cuantización (formato MLX); para CUDA habría que usar los pesos originales en Transformers/vLLM/SGLang.
- Despliegue: `mlx-lm` (requiere `mlx >= 0.32.5` y soporte Qwen4, PR #2140); comando `mlx_lm.generate --model Xylolabs/Qwen4-35B-A3B-MLX-4bit --prompt "Hello"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-MLX-4bit | 55.518 M totales | hasta 256K en 256 GB (1M nativo en base) | 4-bit MLX | Apache 2.0 | Hugging Face, 717 descargas |
| Xylolabs Qwen4-35B-A3B-MLX-8bit | 55.518 M totales | igual | 8-bit MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 55.518 M totales | 1.000.000 nativo | BF16 | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Esta cuantización es solo texto: omite el codificador de visión y el módulo MTP del modelo base, por lo que no admite entradas de imagen ni decodificación especulativa multi-token.
- La fidelidad a 4 bits es inferior a 8 y 6 bits: KL de 0,0536 frente a 0,0269 en WikiText-2 y top-1 del 90,36% frente al 93,37%; en el held-out multilingüe la KL sube a 0,0639. Puede degradar tareas sensibles a matices.
- El check "7-Q" solo supera 6 de 7 pruebas en 4 bits, lo que indica alguna inconsistencia frente a BF16.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones específicas de sesgo en la información disponible.
- Idiomas soportados no documentados oficialmente; la evaluación incluye coreano pero no se garantiza cobertura completa.
- El contexto práctico depende de la memoria unificada del equipo: 32K en 64 GB, 128K en 128 GB y 256K en 256 GB, muy por debajo del 1M nativo del modelo base.
- Requiere `mlx >= 0.32.5` y una versión de `mlx-lm` con soporte Qwen4 (PR #2140 aún no fusionada según la model card), lo que implica instalar desde una rama de desarrollo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los avisos del modelo base Qwen4-35B-A3B.
- No se han publicado benchmarks de capacidad, por lo que el rendimiento real en tareas concretas debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- PR de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit/blob/main/accuracy-by-size.csv

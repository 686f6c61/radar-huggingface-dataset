# ThakiCloud/Qwen3.8-27B-W4A16-GPTQ

## Resumen

Qwen3.8-27B-W4A16-GPTQ es una cuantización de tipo GPTQ (W4A16, pesos int4 con activaciones en 16 bits) del modelo base Qwen/Qwen3.8-27B, publicada por ThakiCloud. El checkpoint ocupa 18,59 GB y está pensado específicamente para tarjetas de 32 GB de VRAM, donde la versión NVFP4 del mismo modelo (30,14 GB) no deja espacio para la caché KV. La licencia es Apache 2.0 y los idiomas declarados son inglés y coreano.

El modelo subyacente es un transformador híbrido multimodal de 64 capas: 16 de atención completa y 48 de atención lineal recurrente (GDN, *gated delta network*). Esa mezcla hace que la aritmética ingenua "27B a 4 bits ≈ 13,5 GB" no se cumpla, porque la torre de visión, los embeddings y el estado recurrente se mantienen en precisión original (`re:.*vision.*`, `re:.*visual.*`, `lm_head`, `re:.*embed_tokens.*`). El contexto nativo del modelo base es de 262.144 tokens.

La ficha incluye un aviso metodológico del propio autor que es tan relevante como las especificaciones: dos construcciones con la exactamente misma receta GPTQ no son reproducibles en comportamiento de abstención, con una diferencia de hasta 27,08 puntos porcentuales en tasa de fabricación en un test de RAG con información ausente. Si el modelo se va a usar como sistema de preguntas y respuestas sobre documentos, conviene leer la sección de limitaciones antes de elegirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal: 64 capas, 16 de atención completa y 48 de atención lineal recurrente (GDN) |
| Parametros totales | 27B (según nombre de modelo y metadatos; recuento no verificado) |
| Parametros activos | No aplica (no es MoE); no disponible |
| Longitud de contexto | 262.144 tokens nativos; la configuración de servicio publicada usa `--max-model-len 131072` |
| Tipos de cuantizacion | GPTQ W4A16, `pack-quantized`, grupo de tamaño 128, int4 simétrico, `actorder: static`, `dampening_frac: 0.01`; vision tower, embeddings y `lm_head` sin cuantizar |
| Idiomas soportados | Inglés y coreano (declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (compatible con transformers y vLLM); cuantización realizada con `llmcompressor` |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del base Qwen/Qwen3.8-27B mediante `llmcompressor`, con calibración sobre 1.024 muestras de 2.048 tokens y un tiempo de cuantización aproximado de 38 minutos en una sola GPU. El modelo base combina 16 capas de atención completa con 48 capas de atención lineal recurrente (GDN), lo que lo convierte en un híbrido SSM/transformer; por ello, el servidor de vLLM exige `--mamba-cache-mode align`. La torre de visión, los embeddings y la cabeza de salida se dejaron en precisión original, de modo que el archivo final pesa 18,59 GB en lugar de los ~14 GB que sugeriría un 27B a 4 bits. El orden de cuantización es estático (`actorder: static`).

No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del corpus, fases de RLHF/DPO) en la información proporcionada. Tampoco se describe en la card ninguna innovación adicional específica del checkpoint cuantizado más allá del esquema W4A16, salvo el detalle de que las capas recurrentes y la torre visual se mantienen a mayor precisión.

## Capacidades

- Generación de texto conversacional, con pipeline `text-generation` y también etiquetado como `image-text-to-text` (capacidad multimodal del modelo base).
- Soporte multilingüe limitado a inglés y coreano según los metadatos de la model card.
- Capacidad de razonamiento matemático evaluada sobre el conjunto completo de GSM8K (1.319 ítems) en inglés y coreano.
- Los metadatos incluyen la etiqueta `endpoints_compatible`, compatible con endpoints de inferencia estándar.
- Ejecución con vLLM, incluyendo caché KV en fp8 y modo de caché Mamba; el modelo es apto para despliegue en entornos de produción con `--mamba-cache-mode align`.
- El modelo base es una versión híbrida VL (vision-language), por lo que se espera soporte de entrada imagen-texto; la model card no detalla el pipeline de visión en la cuantización.

## Casos de uso

- Atención al cliente bilingüe inglés-coreano: el modelo puede gestionar conversaciones multi-turno en ambos idiomas con una ventana de hasta 262.144 tokens nativos, lo que permite mantener historiales largos o bases de conocimiento inyectadas en contexto. La configuración publicada de servicio con 131.072 tokens y `--max-num-seqs 256` es adecuada para cargas de alta concurrencia en tarjetas de 32 GB.
- Asistencia matemática y resolución de problemas numéricos: la modelo card valida GSM8K en el conjunto completo en inglés y coreano, con métricas flexible y estricta, lo que lo hace apto para asistentes de tutoría o cálculo paso a paso en ambos idiomas.
- Extracción y consulta sobre documentos de contratación pública (coreano): el autor validó el checkpoint con una suite RAG sobre documentos de compra coreanos, por lo que el modelo es aplicable a tareas de respuestas fundamentadas en documentos con la salvedad de abstención detallada en limitaciones.
- Inferencia en tarjetas de 32 GB (edge y servidores de gama media): el checkpoint de 18,59 GB deja aproximadamente 13 GB de margen para caché KV incluso con un contexto amplio, lo que permite desplegar un modelo de 27B en hardware como GGX de 32 GB con `--kv-cache-dtype fp8` (que duplica el pool de caché KV).
- Evaluación comparativa de recetas de cuantización: el autor publica el dataset de ruido de reconstrucción (`ThakiCloud/quantization-rebuild-noise-floor`), útil para investigadores que quieran medir la variabilidad entre reconstrucciones del mismo esquema GPTQ.
- Despliegue de un modelo codificador-generador multimodal en pipelines de captura de imágenes y texto (etiqueta `image-text-to-text`), siempre que se valide la calidad de la torre de visión con la cuantización aplicada.
- Servicio de generación de texto con vLLM en producción: soportado por compressed-tensors y vLLM 0.27.1 según los resultados del autor, con configuración verificada de `--mamba-cache-mode align`.

## Benchmarks y rendimiento

El autor publica resultados de GSM8K (conjunto completo de 1.319 ítems, greedy, vLLM 0.27.1 + lm-eval 0.4.12). El autor aclara en una corrección de 2026-12-24 que las filas comparadas no provienen de una única sesión de servicio, aunque la configuración de servicio es idéntica.

| Modelo | en strict | en flexible | ko strict | ko flexible |
|---|---|---|---|---|
| bf16 | 0.5421 | 0.5481 | 0.6171 | 0.6353 |
| **Qwen3.8-27B-W4A16-GPTQ (este build)** | **0.5155** | **0.5603** | **0.5785** | **0.6505** |
| INT4 de terceros | no disponible en este extracto | no disponible | no disponible | no disponible |

El autor reporta que, frente a bf16 en extracción flexible, este checkpoint obtiene +2,28 pp en inglés y +1,52 pp en coreano, dentro de ruido; frente a un build INT4 de terceros, +0,76 pp / +0,08 pp. Recomienda evaluar con `flexible-extract`, ya que `strict-match` penaliza respuestas correctas por formato (35 de 40 casos disputados revisados por cuatro jueces ciegos eran respuestas correctas rechazadas por formato).

Ruido de reconstrucción: el autor reconstruyó el mismo checkpoint con la misma receta y la misma calibración, y midió las siguientes diferencias entre ambos builds:

| Tarea | Métrica | Diferencia entre dos builds idénticos |
|---|---|---|
| GSM8K (en) | strict | 3,56 pp |
| GSM8K (en) | flexible | 2,27 pp |
| GSM8K (ko) | strict / flexible | 2,13 pp / 1,37 pp |
| RAG, información ausente | tasa de fabricación | 27,08 pp (7,5σ) |

En RAG con información ausente (n=240), este build fabricó una respuesta el 9,17% de las veces; el segundo build idéntico, el 36,25%; un INT4 de terceros, el 1,25%; y bf16, el 3,33%.

Rendimiento (B200, configuración de servicio idéntica, 2.048 tokens de entrada / 256 de salida):

| Build | Techo tok/s | TTFT | Tamaño |
|---|---|---|---|
| NVFP4 (`-NVFP4-GPTQ-txt`) | 3.597,9 | 2,09 s | 30,14 GB |
| **W4A16 Marlin (este build)** | **1.022,8** | **10,66 s** | **18,59 GB** |

El autor indica que este build es 3,52 veces más lento en techo y 5,1 veces peor en TTFT que el NVFP4, porque W4A16 pasa por descompresión Marlin mientras NVFP4 usa un kernel nativo de Blackwell. Con `--kv-cache-dtype fp8` se duplica el pool de KV (1,95×) sin coste medido de calidad ni throughput, ya que el KV de este modelo es de 64 KiB/token y solo las 16 capas de atención completa contribuyen a él.

No hay datos de MMLU, HumanEval ni otros benchmarks fuera de GSM8K, la suite RAG coreana y las mediciones de rendimiento.

## Requisitos de hardware

- Tamaño del checkpoint: 18,59 GB en disco (el repositorio ocupa 18,6 GB). Es el checkpoint más pequeño publicado por el autor para este modelo base.
- Tarjeta de 32 GB: caso de uso principal; deja aproximadamente 13 GB para caché KV, pesos del grafo y overhead. Con `--kv-cache-dtype fp8` el pool de KV se duplica.
- Tarjeta de 96 GB (p. ej. H100, B200): el NVFP4 de 30,14 GB es preferible por rendimiento, según el propio autor, ya que el ahorro de memoria no aporta nada en ese hardware.
- No cabe en GPUs de consumo de 24 GB (RTX 4090/3090) en esta configuración, salvo con reducción de contexto. No se dispone de datos de VRAM de inferencia exactos, solo del tamaño del archivo.
- Opciones de despliegue: vLLM 0.27.1 (configuración publicada con `--max-model-len 131072 --max-num-seqs 256 --kv-cache-dtype fp8 --mamba-cache-mode align`), transformers con compressed-tensors. No hay soporte confirmado de llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: 1.022,8 tok/s de techo y TTFT de 10,66 s en B200 con 2.048 tokens de entrada / 256 de salida, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad GSM8K (flexible en/ko) | Licencia | Tamaño | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-W4A16-GPTQ (este) | 27B (no verificado) | 262.144 nativos | 0.5603 / 0.6505 | Apache 2.0 | 18,59 GB | Hugging Face, 74 descargas |
| Qwen3.8-27B-NVFP4-GPTQ-txt | 27B (no verificado) | 262.144 nativos | no disponible | Apache 2.0 (heredada) | 30,14 GB | Hugging Face |
| Qwen3.8-27B bf16 | 27B (no verificado) | 262.144 nativos | 0.5481 / 0.6353 | Apache 2.0 | no disponible | no disponible |
| INT4 de terceros (mismo base) | no disponible | no disponible | no disponible; diferencia frente a este build de +0,76 pp (en) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No reproducibilidad de la abstención: dos reconstrucciones del mismo checkpoint con la misma receta y calibración produjeron tasas de fabricación de 9,17% y 36,25% en un test RAG con información ausente (n=240). El autor no conoce la causa y recomienda usar un artefacto congelado de terceros o evaluar el archivo concreto que se vaya a desplegar si la abstención es crítica.
- Esta falla es invisible a las métricas de precisión: el build con 36,25% de fabricación tuvo la mayor precisión de extracción de los cuatro brazos comparados y puntuación idéntica de respuesta fundamentada; una puerta basada solo en precisión lo aprobaría.
- Regla de ruido: el autor indica que una diferencia inferior al doble del suelo de ruido para esa métrica no es atribuible a la receta; esto invalida varias comparaciones que ellos mismos publicaron, incluidas algunas en sus fichas hermanas.
- Benchmark con `strict-match` penaliza este tipo de builds cuantizados: 35 de 40 respuestas rechazadas por formato eran correctas; evaluar con `flexible-extract`.
- Cobertura de idiomas limitada a inglés y coreano según metadatos; el modelo no está verificado en castellano.
- Sesgos: no se documentan sesgos específicos en la información proporcionada.
- Licencia Apache 2.0: uso comercial permitido con las condiciones estándar de la licencia; sin restricción adicional declarada.
- En producción, es necesario `--mamba-cache-mode align` en vLLM (modelo híbrido SSM); omitirlo puede causar errores de ejecución.
- El alcance de validación es limitado: GSM8K (en/ko), una suite RAG de contratación pública coreana (n=240) y rendimiento en una B200; no hay cobertura de otros benchmarks ni de tareas de visión en la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3.8-27B-W4A16-GPTQ
- Dataset de ruido de reconstrucción: https://huggingface.co/datasets/ThakiCloud/quantization-rebuild-noise-floor
- Modelo base: Qwen/Qwen3.8-27B (en Hugging Face)
- Modelo hermano NVFP4: `ThakiCloud/Qwen3.8-27B-NVFP4-GPTQ-txt` (referenciado en la model card)
- No se han encontrado paper, blog, repositorio adicional ni demo en la información proporcionada.

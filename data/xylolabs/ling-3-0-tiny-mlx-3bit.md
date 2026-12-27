# Xylolabs/Ling-3.0-tiny-MLX-3bit

## Resumen

Ling-3.0-tiny-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería `mlx` y `mlx-lm`. El modelo original es un MoE híbrido de razonamiento con 7,9B de parámetros totales y solo 1,3B de parámetros activos por token, lo que lo orienta a despliegue local y en dispositivos con memoria limitada.

La versión cuantizada aplica una precisión mixta: capas de atención MLA (`embed_q`, `unembed_out`) y normas/convoluciones en BF16/FP32 sin pérdida, embeddings, `lm_head`, MLP del bloque 0, atención restante y `shared_experts` en 8 bits afín con `group_size=64`, y las 23 capas de `switch_mlp` en 3 bits afín. El repositorio ocupa 4,1 GB y la inferencia se realiza con `mlx_lm.generate`.

Es relevante porque permite ejecutar un modelo MoE con arquitectura híbrida KDA-MLA en portátiles Apple Silicon con un coste de memoria reducido, manteniendo una fidelidad de top-1 del 82-88 % frente a BF16 según los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido KDA-MLA con MoE disperso (arquitectura base `bailing_hybrid`) |
| Parametros totales | 7,9B (modelo base) |
| Parametros activos | 1,3B por token (modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (se mencionan pruebas a 8K en el modelo base) |
| Tipos de cuantizacion | MLX 3-bit (precisión mixta: 3-bit afín en `switch_mlp`, 8-bit afín en el resto, BF16/FP32 en atención MLA y normas) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida lineal de tipo `bailing_hybrid`: bloques de 4 capas con apilamiento alterno 3:1 de KDA (Kimi Delta Attention) y MLA (Multi-Head Latent Attention). El FFN es un MoE disperso con 128 expertos enrutados, de los que se activan 8 expertos enrutados y 1 experto compartido por token. Esta combinación busca equilibrar modelado de contexto largo, eficiencia de parámetros y coste computacional.

La cuantización de Xylolabs respeta una "precision map" explícita: las capas `model.layers.{3,7,11,15,19,23}.attention.{embed_q,unembed_out}` y normas/convoluciones se mantienen en BF16/FP32 sin pérdida; `word_embeddings`, `lm_head`, `layers.0.mlp.*`, el resto de atención y `shared_experts` usan 8 bits afín con `group_size=64`; las 23 capas de 128 expertos `switch_mlp.{gate,up,down}_proj` usan 3 bits afín con `group_size=64`. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`).
- Razonamiento híbrido configurable por petición mediante el parámetro `enable_thinking`.
- Capacidades agénticas y de razonamiento multi-paso según el modelo base.
- Razonamiento matemático y científico, generación de código e instrucciones según el modelo base.
- Soporte de contexto largo mediante la combinación KDA-MLA del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Ejecución local en Apple Silicon: desplegar el modelo en un MacBook o Mac mini con `mlx-lm` aprovechando el formato MLX y un tamaño de repositorio de 4,1 GB para tareas de razonamiento y chat sin GPU dedicada.
- Prototipado de agentes en portátil: usar el modo thinking configurable para iterar sobre cadenas de razonamiento multi-paso en entornos de desarrollo con memoria limitada.
- Asistentes conversacionales de bajo coste: el modelo base activa solo 1,3B parámetros por token, lo que reduce el coste computacional por respuesta en despliegues de chat.
- Evaluación de cuantizaciones: el repositorio incluye métricas KL y top-1 frente a BF16 (WikiText-2, chat y prosa retenida), útil para comparar el impacto de la cuantización en la calidad.
- Integración en pipelines de código con agentes: se puede invocar desde agentes de programación mediante el prompt de inicio rápido documentado en la model card.
- Inferencia en dispositivos con menos de 8 GB libres: la cuantización de 3 bits con precisión mixta reduce el espacio frente a las variantes de 4, 6 y 8 bits del mismo autor.
- Docencia e investigación en cuantización: permite reproducir y comparar curvas de divergencia KL por tamaño de archivo con los gráficos incluidos.

## Benchmarks y rendimiento

El autor publica comparativas de fidelidad frente a BF16 en `mlx-lm` 0.32.2:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Prosa retenida KL | Prosa retenida top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,062 | 0,189333 | 81,98 % | 0,090432 | 87,89 % | 0,130691 | 83,74 % | 6/7 |
| Xylolabs MLX 4-bit | 5,521 | 0,061203 | 89,65 % | 0,027711 | 93,25 % | 0,038613 | 90,60 % | 6/7 |
| Xylolabs MLX 6-bit | 6,607 | 0,016817 | 94,14 % | 0,008599 | 96,29 % | 0,012662 | 94,72 % | 6/7 |
| Xylolabs MLX 8-bit | 8,868 | 0,011073 | 95,44 % | 0,005724 | 96,97 % | 0,008039 | 95,87 % | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 4,1 GB en disco; la memoria necesaria en ejecución será algo superior por el estado KV y el runtime de MLX.
- Hardware objetivo: Apple Silicon (MacBook y Mac mini con M4 Pro) y, según el modelo base, NVIDIA DGX Spark.
- Cabe en GPU de consumidor: orientado expresamente a memoria limitada; no hay datos específicos de GPUs NVIDIA para la versión MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), con el modelo cargado como `Xylolabs/Ling-3.0-tiny-MLX-3bit`.
- Latencia y throughput: no disponibles para esta cuantización. El modelo base con FP8 reporta aproximadamente 100-105 tokens/s en DGX Spark y 86-90 tokens/s en un MacBook con M4 Pro, con unos 8,34 GiB de pico de memoria a contexto de 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-MLX-3bit | 7,9B (1,3B activos) | No disponible | KL frente a BF16 en la tabla anterior | MIT | Hugging Face (repo de 4,1 GB) |
| Ling-3.0-tiny-MLX-4bit | 7,9B (1,3B activos) | No disponible | KL menor (0,061 en WikiText-2) | MIT | Hugging Face (5,5 GB) |
| Ling-3.0-tiny-MLX-6bit | 7,9B (1,3B activos) | No disponible | KL menor (0,017 en WikiText-2) | MIT | Hugging Face (6,6 GB) |
| Ling-3.0-tiny-MLX-8bit | 7,9B (1,3B activos) | No disponible | KL menor (0,011 en WikiText-2) | MIT | Hugging Face (8,9 GB) |

## Limitaciones y advertencias

- La cuantización de 3 bits introduce una degradación medible frente a BF16 (hasta 81,98 % de top-1 en WikiText-2), mayor que las variantes de 4, 6 y 8 bits; el autor la recomienda explícitamente para casos con memoria limitada.
- Idioma y cobertura lingüística no declarados; conviene validar el rendimiento en castellano antes de su uso en producción.
- Longitud de contexto máxima no indicada específicamente para esta cuantización; el modelo base se probó a 8K.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado alpacaevals ni evaluaciones de sesgo en la información disponible.
- Requiere `mlx` y `mlx-lm`; el modelo base es la referencia para benchmarks y documentación, por lo que los detalles de entrenamiento no están en esta ficha.
- El recuento de parámetros no está verificado; las cifras de tamaño y memoria deben tratarse como orientativas.
- Licencia MIT: permite uso comercial, pero conviene revisar los avisos del modelo base inclusionAI/Ling-3.0-tiny.

## Enlaces

- Repositorio: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Variante 4-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-mlx-3bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Organización inclusionAI: https://huggingface.co/inclusionAI
- inclusionAI en ModelScope: https://modelscope.cn/organization/inclusionAI
- Ling-3.0-tiny en OpenRouter: https://openrouter.ai/inclusionai/ling-3.0-tiny:free
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

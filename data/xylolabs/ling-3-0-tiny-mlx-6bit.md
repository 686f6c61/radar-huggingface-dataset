# Xylolabs/Ling-3.0-tiny-MLX-6bit

## Resumen

Ling-3.0-tiny-MLX-6bit es una cuantización en 6 bits del modelo Ling-3.0-tiny de inclusionAI, publicada por Xylolabs en formato MLX para su ejecución en Apple Silicon. Se trata de una conversión con cuantización OBS/GPTQ que reduce el peso del modelo base a 6,607 GB, manteniendo las proyecciones críticas (`embed_q`, `unembed_out` y normas/convoluciones) en BF16/FP32 sin pérdida para conservar la compatibilidad con `mlx-lm`.

El modelo base, Ling-3.0-tiny, es un MoE híbrido de razonamiento con 7,9B parámetros totales y solo 1,3B activados por token. Su arquitectura alterna capas KDA (Kimi Delta Attention) y MLA (Multi-Head Latent Attention) en proporción 3:1, con un FFN MoE disperso de 128 expertos enrutados (8 activos más 1 compartido). Está diseñado para despliegue local y en el borde, con soporte de modo de razonamiento configurable por petición.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento y capacidades agénticas en un MacBook o Mac mini con Apple Silicon, sin GPU de centro de datos, a costa de una pérdida de calidad medida y documentada frente a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido con atención lineal KDA + MLA (3:1) y FFN MoE disperso |
| Parametros totales | 7,9B (modelo base) |
| Parametros activos | 1,3B por token (8 expertos enrutados + 1 compartido de 128) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine (group_size=64) con capas críticas en BF16/FP32; el base ofrece BF16, FP8 e INT4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida lineal: por cada bloque de 4 capas, 3 son KDA (Kimi Delta Attention) y 1 es MLA (Multi-Head Latent Attention), lo que reduce el coste computacional en contextos largos frente a atención completa. El FFN es un MoE disperso con 128 expertos enrutados del que se activan 8 por token, más 1 experto compartido, lo que explica la relación 7,9B/1,3B.

La cuantización de esta ficha se realizó con OBS/GPTQ en `mlx-lm 0.32.2` (kernel `bailing_hybrid`). El mapa de precisión mantiene en BF16/FP32 sin pérdida las proyecciones `embed_q` y `unembed_out` de las capas 3, 7, 11, 15, 19 y 23, así como normas y convoluciones. `lm_head`, `layers.0.mlp.*`, las proyecciones de atención restantes y `shared_experts.*` se cuantizan a 8 bits affine (group_size=64), mientras que `word_embeddings` y las 23 capas de `switch_mlp.{gate,up,down}_proj` se cuantizan a 6 bits affine (group_size=64). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional y de instrucciones.
- Razonamiento híbrido: modo rápido y modo de razonamiento multi-paso configurable por petición mediante `enable_thinking`.
- Capacidades agénticas y de tareas generales de agente.
- Programación (coding) y razonamiento matemático y científico.
- Seguimiento de instrucciones (instruction following).
- Soporte de despliegue local en Apple Silicon (MacBook, Mac mini) y NVIDIA DGX Spark.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistente local en MacBook: ejecutar el modelo con `mlx_lm.generate` en un portátil Apple Silicon para tareas de razonamiento y conversación sin conexión a la nube, aprovechando el tamaño de 6,6 GB y el modo de razonamiento configurable.
- Automatización de agentes en el borde: desplegar flujos multi-paso de agentes en un Mac mini o DGX Spark, donde el modelo base reporta 86-90 tokens/s en M4 Pro y 100-105 tokens/s en DGX Spark con FP8.
- Generación y revisión de código en local: usar el modelo como asistente de programación en entornos de desarrollo sin GPU de centro de datos, activando `enable_thinking` para tareas complejas.
- Razonamiento matemático y científico de apoyo: resolver problemas de varios pasos con el modo de razonamiento activado, adecuado para prototipos y validación de pipelines.
- Prototipado de asistentes conversacionales: integrar el modelo en aplicaciones de chat mediante la librería MLX, con cuantización de 6 bits para reducir el uso de memoria.
- Evaluación de cuantizaciones: comparar el rendimiento de la variante 6-bit frente a las de 4 y 8 bits de Xylolabs usando las métricas KL y top-1 publicadas, para elegir el equilibrio tamaño/calidad en producción.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a la referencia BF16, medidas en `mlx-lm 0.32.2` (`bailing_hybrid`):

| Cuantización | Tamaño (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,607 | 0,016817 | 94,14% | 0,008599 | 96,29% | 0,012662 | 94,72% | 6/7 |
| Xylolabs MLX 8-bit | 8,868 | 0,011073 | 95,44% | 0,005724 | 96,97% | 0,008039 | 95,87% | 6/7 |
| Xylolabs MLX 4-bit | 5,521 | 0,061203 | 89,65% | 0,027711 | 93,25% | 0,038613 | 90,60% | 6/7 |

Rendimiento del modelo base con FP8 reportado por inclusionAI: aproximadamente 100-105 tokens/s en NVIDIA DGX Spark y 86-90 tokens/s en un MacBook M4 Pro, con un pico de memoria de ~8,34 GiB a 8K de contexto.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 6,6 GB en disco; el modelo base con FP8 reporta ~8,34 GiB de pico a 8K de contexto.
- GPU recomendadas: Apple Silicon (MacBook M4 Pro, Mac mini) y NVIDIA DGX Spark son los entornos validados por el autor del modelo base.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no se dispone de datos para GPUs NVIDIA de consumo con este formato MLX.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); el modelo base ofrece BF16, FP8 e INT4 para otros entornos.
- Latencia y throughput: 86-90 tokens/s en M4 Pro y 100-105 tokens/s en DGX Spark (modelo base con FP8); no se reportan cifras específicas para la variante MLX 6-bit.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-MLX-6bit | 7,9B totales / 1,3B activos | no disponible | MIT | MLX safetensors 6-bit | HF (Xylolabs) |
| Ling-3.0-tiny-MLX-8bit | 7,9B / 1,3B | no disponible | MIT | MLX safetensors 8-bit | HF (Xylolabs) |
| Ling-3.0-tiny-MLX-4bit | 7,9B / 1,3B | no disponible | MIT | MLX safetensors 4-bit | HF (Xylolabs) |
| inclusionAI/Ling-3.0-tiny | 7,9B / 1,3B | no disponible | no disponible | BF16, FP8, INT4 | HF (inclusionAI), ModelScope, OpenRouter |

## Limitaciones y advertencias

- La cuantización a 6 bits introduce pérdida de calidad medible: KL de 0,016817 en WikiText-2 y top-1 del 94,14% frente a la referencia BF16; inferior a la variante 8-bit y superior a la 4-bit.
- El formato MLX está orientado a Apple Silicon; para GPUs NVIDIA u otros entornos conviene usar el modelo base o sus variantes BF16/FP8/INT4.
- La longitud de contexto no está especificada en la información disponible; el dato de 8K corresponde a la medición de memoria del modelo base.
- Los idiomas soportados no están documentados en la información disponible.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- La licencia MIT permite uso comercial, pero conviene verificar los términos del modelo base inclusionAI/Ling-3.0-tiny, cuyo campo de licencia no está disponible en la información proporcionada.
- El recuento de parámetros del repo no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo tiene 70 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ling-3.0-tiny-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Organización inclusionAI en ModelScope: https://modelscope.cn/organization/inclusionAI
- OpenRouter (versión gratuita del base): https://openrouter.ai/inclusionai/ling-3.0-tiny:free
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

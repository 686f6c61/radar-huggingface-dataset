# Xylolabs/Qwen3.5-27B-MLX-6bit

## Resumen
Xylolabs/Qwen3.5-27B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Qwen3.5-27B de Qwen, empaquetada por Xylolabs para su uso con `mlx-lm` y `oMLX` en Apple Silicon y GPU NVIDIA. El modelo base Qwen3.5-27B es un modelo híbrido causal con visión que combina Gated DeltaNet (atención lineal) y atención con puertas junto a bloques FFN, entrenado con fusión temprana sobre tokens multimodales y RL a gran escala. La cuantización realiza un ajuste OBS con un mapa de precisión mixto que mantiene en 6 bits las proyecciones de atención y MLP, en 8 bits los embeddings y `lm_head`, y en BF16/FP32 las normas y los parámetros de GatedDeltaNet.

La ficha de Xylolabs reporta una degradación medida frente a BF16 muy baja en WikiText-2, chat y texto reservado (KL de 0,003230 y top-1 del 97,97% en WikiText-2), frente a las pérdidas apreciables de la variante de 4 bits. El repositorio ocupa 23,0 GB e incluye además un drafter de 8 bits para decodificación especulativa MTP con oMLX >= 0.8.6rc1. La licencia es Apache 2.0, tanto en el modelo base como en la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model híbrido con Vision Encoder: Gated DeltaNet (atención lineal) + Gated Attention alternadas en layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), 64 capas |
| Parametros totales | 27B (modelo base; cantidad de parámetros activos no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6 bits affine (group_size=64) en proyecciones de atención y MLP; MLX 8 bits affine (group_size=64) en embeddings, `lm_head` y las proyecciones `in_proj_a`/`in_proj_b` de la atención lineal; BF16/FP32 en normas y en `A_log`/`dt_bias`/`conv1d` de GatedDeltaNet; drafter MTP de 8 bits incluido |
| Idiomas soportados | No disponible en la cuantización (el modelo base declara cobertura de 201 idiomas y dialectos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), biblioteca `mlx`, 23,0 GB en el repositorio; incluye `model-mtp.safetensors` |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-27B es un transformer causal híbrido con encoder de visión: 64 capas, dimensión oculta 5120, embeddings y salida de 248320 tokens, dimensión intermedia del FFN de 17408, 48 cabezas de atención lineal para V y 16 para QK en Gated DeltaNet (dimensión de cabeza 128) y 24 cabezas Q / 4 KV con dimensión 256 en Gated Attention (Rotary Position Embedding de dimensión 64). El entrenamiento del base pasó por pre-entrenamiento y post-entrenamiento, con fusión temprana sobre tokens multimodales, escalado de RL sobre millones de entornos de agentes y un marco de RL asíncrono; la model card del base no detalla el número de tokens de pre-entrenamiento ni la composición exacta del dataset.

La cuantización de Xylolabs se ha generado con OBS (una técnica de cuantización de la librería de Xylolabs, `tensix-bfp-gptq`) y aplica un mapa de precisión por capas en lugar de un esquema uniforme: los pesos más sensibles se quedan a 8 bits o en BF16/FP32. Incluye un drafter MTP de 8 bits para decodificación especulativa activable con `mtp_enabled = true` en oMLX >= 0.8.6rc1.

## Capacidades
- Generación de texto conversacional y razonamiento; el base integra además razonamiento multimodal y comprensión visual por su fusion temprana con encoder de visión.
- Capacidades de programación y agentes, apoyadas en el entrenamiento de RL de Qwen3.5 sobre entornos de agentes.
- Cobertura multilingüe amplia según el modelo base (201 idiomas y dialectos declarados), aunque no verificada en la cuantización.
- Decodificación especulativa MTP mediante drafter de 8 bits incluido (oMLX >= 0.8.6rc1).
- No se menciona soporte explícito de tool calling/function calling en la información disponible.

## Casos de uso
- Inferencia local en Mac con Apple Silicon: el formato MLX con 23,0 GB de pesos encaja en máquinas con memoria unificada de 32 GB o más, permitiendo ejecutar un modelo de 27B sin GPU dedicada mediante `mlx-lm`.
- Servidores oMLX con decodificación especulativa: activando `mtp_enabled = true` con el drafter de 8 bits se reduce la latencia en generación interactiva manteniendo la fidelidad del 6 bits.
- Chat conversacional multilingüe: el base soporta 201 idiomas, por lo que la cuantización sirve para despliegues de atención al público en múltiples lenguas.
- Agentes de programación en local: la relación tamaño/acuerdo top-1 (97,97% en WikiText-2) justifica su uso como backend de asistentes de código en un equipo de desarrollo con hardware Apple.
- Análisis de imagen en equipo local: al proceder de un basemodel multimodal con encoder de visión, puede abordar tareas de comprensión visual siempre que el pipeline MLX lo permita (no documentado en la cuantización).
- Evaluación e investigación: su precisión medida frente a BF16 permite reproducir experimentos de cuantización mixta con pérdida BASFA KL y comparar 4/6/8 bits.
- Prototipado de agentes con RL-friendly razonamiento: el entrenamiento del base con RL a escala soporta tareas de planificación multi-paso, útil para pruebas locales antes de escalar a GPU.

## Benchmarks y rendimiento

La model card de Xylolabs ofrece únicamente comparativas de fidelidad de cuantización frente a BF16 (medido en NVIDIA H200 con `mlx-lm`), no benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 22,998 | 0,003230 | 97,97% | 0,001296 | 98,42% | 0,001827 | 98,24% |
| Xylolabs MLX 8-bit | 29,080 | 0,002319 | 98,41% | 0,000775 | 98,69% | 0,000902 | 98,64% |
| Xylolabs MLX 4-bit | 15,995 | 0,017967 | 93,84% | 0,013345 | 95,18% | 0,019931 | 94,05% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/memoria: el repositorio ocupa 23,0 GB; con cavidades de activación y caché de contexto se recomienda al menos 24–32 GB de memoria unificada en Apple Silicon o VRAM en GPU.
- GPU recomendadas: Apple M2/M3/M4 Pro/Max/Ultra con 32 GB o más para MLX; la medición de precisión se hizo en NVIDIA H200, aunque el formato MLX está pensado para Apple Silicon.
- Cabe en GPU de consumo (RTX 4090) solo con cuantizaciones menores (por ejemplo, la variante de 4 bits de 15,995 GB); la versión de 6 bits de 23 GB no cabe cómodamente en una RTX 4090 de 24 GB junto con el resto del sistema.
- Despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX` >= 0.8.6rc1 con `omlx serve`, y descarga local con `hf download`; no se indica compatibilidad directa con vLLM, llama.cpp, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles; solo se menciona la opción de decodificación especulativa MTP como mejora de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-MLX-6bit | 27B (base) | No disponible | Apache 2.0 | MLX safetensors, 23,0 GB | Hugging Face, 702 descargas |
| Xylolabs/Qwen3.5-27B-MLX-8bit | 27B (base) | No disponible | Apache 2.0 | MLX safetensors, 29,08 GB | Hugging Face |
| Xylolabs/Qwen3.5-27B-MLX-4bit | 27B (base) | No disponible | Apache 2.0 | MLX safetensors, 15,995 GB | Hugging Face |
| Qwen/Qwen3.5-27B | 27B | No disponible | Apache 2.0 | Transformers safetensors | Hugging Face |

En la comparativa, la variante de 6 bits ofrece un equilibrio entre tamaño y fidelidad: reduce alrededor del 21% de tamaño frente a la de 8 bits con una caída de top-1 de aproximadamente 0,44 puntos en WikiText-2, mientras que la de 4 bits ocupa un 30% menos pero pierde más de 4 puntos de top-1.

## Limitaciones y advertencias
- Alucinaciones: el modelo base es un LLM causal y, como tal, no está exento de generar información falsa; la cuantización añade además una degradación pequeña pero no nula (KL de 0,003230 en WikiText-2).
- Sesgos: la model card no documenta sesgos específicos; el riesgo es el habitual de los modelos entrenados con datos web masivos.
- Idioma y contexto: la cuantización no lista idiomas ni longitud de contexto; las cifras de 201 idiomas pertenecen al modelo base y no se han verificado tras la cuantización.
- Licencia: Apache 2.0 permite uso comercial, pero sin garantías; conviene conservar el aviso de licencia y los notices del modelo base.
- Compatibilidad restringida: los pesos son MLX; no son directamente utilizables en vLLM, TGI o llama.cpp sin conversión.
- El recuento de parámetros está sin verificar; no se deben inferir tamaño de pesos ni VRAM a partir de él.
- El drafter MTP solo funciona con oMLX >= 0.8.6rc1; en otras herramientas quedará inutilizado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-4bit
- Guía de la Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-27b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks de la cuantización: https://huggingface.co/Xylolabs/Qwen3.5-27B-MLX-6bit/blob/main/BENCHMARKS.md

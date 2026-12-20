# Xylolabs/hydra-1-flash-MLX-4bit

## Resumen
Xylolabs/hydra-1-flash-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo multimodal Perplexity Hydra 1 Flash, desarrollado por Perplexity AI. El modelo base es un MoE de 321B parámetros (8 de 288 expertos activos por token) post-entrenado mediante RL asíncrono a gran escala desde GLM-5.3-Flash para investigación web en modo agente único y multi-agente. Esta versión reduce el checkpoint FP8 original de 328,37 GB a 182,03 GB distribuidos en 47 shards safetensors, manteniendo el layout nativo de `mlx-vlm` (glm5_next).

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 321B parámetros en hardware Apple con memoria unificada de 256 GB o 512 GB (Mac Studio), algo inviable con el checkpoint FP8 original. El modelo destaca por su entrenamiento específico con RL para tareas de research multi-agente, con mejoras reportadas de más de 35 puntos porcentuales sobre GLM-5.3-Flash en el benchmark WANDR a esfuerzo equivalente.

La cuantización es selectiva: los expertos MoE enrutados usan pesos afines de 4 bits (`group_size=64`), mientras que embeddings, `lm_head`, bloques de atención, expertos compartidos y capas densas 0 a 2 permanecen en 8 bits; la torre de visión, normas, hyper-connections y routers se mantienen en BF16/F32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con 288 expertos por capa, 8 activos por token) con torre de visión |
| Parametros totales | 321B (modelo base) |
| Parametros activos | 8 de 288 expertos por token (número absoluto de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (expertos MoE enrutados, `group_size=64`), 8-bit MLX (embeddings, `lm_head`, atención, expertos compartidos, capas densas 0-2), BF16/F32 (torre de visión, normas, hyper-connections, routers) |
| Idiomas soportados | no disponible (evaluación de fidelidad en inglés y coreano; idiomas oficiales no declarados) |
| Licencia | MIT (con atribución en NOTICE) |
| Formato de pesos | safetensors (47 shards, layout `mlx-vlm` glm5_next) |

## Arquitectura y entrenamiento
El modelo base Perplexity Hydra 1 Flash es un MoE de 321B parámetros derivado de zai-org/GLM-5.3-Flash mediante post-entrenamiento con RL puro (sin supervisión sobre mensajes entre agentes). El entrenamiento empleó LoRA de rango 32, CISPO con centrado top-k de scores, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica más coste de herramientas. Se entrenaron aproximadamente 212B tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante unos 5 días.

La innovación principal es el entrenamiento multi-agente asíncrono: varios peers comparten los mismos pesos de política, ejecutan búsquedas web y código en un sandbox JavaScript, y se coordinan mediante un tablero de mensajes compartido. El escalado de equipo K=1 a K=4 a esfuerzo alto eleva la recompensa media en WANDR de 65,5% a 80,6% y reduce la latencia modelada de 97 a 69,3 minutos, generalizando zero-shot a K=8 y K=16. Los pesos upstream están en formato FP8-GPTQ fusionado.

## Capacidades
- Generación de texto y razonamiento con tres niveles de esfuerzo (`low`, `high`, `max`).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, torre de visión incluida).
- Ejecución de búsquedas web y código en sandbox JavaScript.
- Coordinación multi-agente asíncrona mediante tablero de mensajes compartido.
- Investigación web en modo agente único (K=1) y multi-agente (K=4, K=8, K=16).
- Razonamiento multi-paso orientado a tareas de research legal y financiero.
- Soporte multilingüe: no disponible (evaluación de fidelidad en inglés y coreano).

## Casos de uso
- Investigación web automatizada: el modelo ejecuta búsquedas y código en sandbox JavaScript de forma nativa, por lo que puede desplegarse como agente de research autónomo con herramientas externas y coordinación entre peers.
- Investigación legal asistida: en Legal Research Bench v2 de Vals AI el modelo se sitúa en la frontera Pareto coste-precisión, adecuado para flujos de revisión documental con recuperación externa.
- Análisis financiero con agentes: en Finance Agent v2.1 de Vals AI el modelo compite en la frontera Pareto, apto para pipelines que combinan recuperación de datos y razonamiento multi-paso.
- Orquestación multi-agente en producción: al compartir pesos entre peers y coordinarse por tablero, permite escalar de K=1 a K=4 reduciendo latencia modelada de 97 a 69,3 minutos con recompensa de 65,5% a 80,6%.
- Procesamiento de documentos con imágenes: el pipeline `image-text-to-text` y la torre de visión permiten extraer y razonar sobre contenido visual en flujos documentales.
- Despliegue local en Apple Silicon de alta memoria: con 182,03 GB en 4 bits cabe en Mac Studio de 256 GB o 512 GB, habilitando inferencia privada sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: útil como referencia de compromiso precisión-tamaño (Mean KL 0,128 frente a 0,066 en 8 bits y 0,226 en 3 bits).

## Benchmarks y rendimiento
Evaluación de fidelidad frente al checkpoint FP8 upstream dequantizado a BF16, sobre WikiText-2, transcripciones de chat y texto inglés/coreano retenido (ventanas de 512 tokens):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 334,24 GB | 0,016711 | 0,155292 | 0,024539 | 0,065514 | 95,59% | 94,27% | 7/7 |
| Xylolabs MLX-6bit | 258,14 GB | 0,021682 | 0,170458 | 0,026800 | 0,072980 | 94,86% | 94,46% | 6/7 |
| Xylolabs MLX-4bit | 182,03 GB | 0,075158 | 0,251295 | 0,058282 | 0,128245 | 90,99% | 91,46% | 7/7 |
| Xylolabs MLX-3bit | 143,98 GB | 0,185194 | 0,377262 | 0,115682 | 0,226046 | 85,68% | 87,54% | 6/7 |

Resultados del modelo base en WANDR: recompensa media de 65,5% (K=1, esfuerzo alto) y 80,6% (K=4, esfuerzo alto), con mejora de más de 35 puntos porcentuales sobre GLM-5.3-Flash a esfuerzo equivalente. Supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste por tarea. En evaluaciones independientes de Vals AI (Legal Research Bench v2 y Finance Agent v2.1) se sitúa en la frontera Pareto coste-precisión frente a GLM-5.3-Flash, GPT-6.2 Sol y modelos públicos.

## Requisitos de hardware
- VRAM/memoria unificada: 182,03 GB de pesos en 4 bits; requiere Mac Studio con 256 GB o 512 GB de memoria unificada según la model card.
- GPU recomendadas: Apple Silicon con memoria unificada de 256 GB o 512 GB (Mac Studio). No se indican GPU NVIDIA para esta versión MLX.
- No cabe en GPU de consumo (RTX 4090, etc.) por el tamaño del checkpoint.
- Opciones de despliegue: `mlx-vlm` (rama `main` con soporte `glm5_next`). Formatos alternativos del mismo autor: GGUF, NVFP4, MLX-8bit, MLX-6bit y MLX-3bit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/hydra-1-flash-MLX-4bit | 321B MoE (8/288 activos) | no disponible | Mean KL 0,128; Top-1 90,99%/91,46% | MIT | Hugging Face (140 descargas) |
| Xylolabs/hydra-1-flash-MLX-8bit | 321B MoE | no disponible | Mean KL 0,066; Top-1 95,59%/94,27% | MIT | Hugging Face |
| Xylolabs/hydra-1-flash-MLX-3bit | 321B MoE | no disponible | Mean KL 0,226; Top-1 85,68%/87,54% | MIT | Hugging Face |
| perplexity-ai/hydra-1-flash (FP8) | 321B MoE | no disponible | Referencia BF16 dequantizada | MIT | Hugging Face |
| zai-org/GLM-5.3-Flash (base) | 321B MoE | no disponible | Inferior en WANDR (>35 pp por debajo a esfuerzo equivalente) | no disponible | Hugging Face |

## Limitaciones y advertencias
- La cuantización 4 bits introduce degradación medible: Mean KL de 0,128 frente a 0,066 en 8 bits (casi el doble), con Wiki Top-1 cayendo de 95,59% a 90,99%.
- El checkpoint requiere 182,03 GB, lo que excluye cualquier GPU de consumo y limita el despliegue a estaciones Apple con 256 GB o más de memoria unificada.
- La versión MLX solo es ejecutable con `mlx-vlm` en Apple Silicon; no es portable a CUDA sin usar los formatos GGUF o NVFP4 alternativos.
- Idiomas soportados no declarados oficialmente; la evaluación de fidelidad solo cubre inglés y coreano.
- Longitud de contexto no disponible, lo que impide planificar cargas de contexto largo sin validación previa.
- Riesgo de alucinación inherente a modelos de research con búsqueda web: las respuestas dependen de la calidad de las herramientas y del sandbox JavaScript.
- El modelo está especializado en research multi-agente; su rendimiento en tareas generales fuera de ese dominio no está documentado.
- Licencia MIT con atribución obligatoria en NOTICE; verificar el cumplimiento al redistribuir.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/hydra-1-flash-mlx-4bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Variante GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-8bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Benchmark Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research

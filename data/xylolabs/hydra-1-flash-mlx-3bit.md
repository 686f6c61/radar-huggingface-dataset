# Xylolabs/hydra-1-flash-MLX-3bit

## Resumen

hydra-1-flash-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo perplexity-ai/hydra-1-flash, publicada por Xylolabs. El modelo original es un MoE de 321.000 millones de parametros totales (8 de 288 expertos activos por token) post-entrenado a partir de zai-org/GLM-5.3-Flash mediante RL puro para investigacion web en modo agente unico y multiagente. Esta variante reduce el checkpoint FP8 original de 328,37 GB a 143,98 GB repartidos en 47 shards safetensors, con el objetivo de ejecutarlo en equipos Apple Silicon con memoria unificada limitada.

La cuantizacion aplica pesos afines de 3 bits (group_size=64) solo a los expertos MoE enrutados, mientras que embeddings, lm_head, bloques de atencion, expertos compartidos y las capas densas 0 a 2 se mantienen en 8 bits (group_size=64); la torre de vision, normalizaciones, hyper-connections y routers permanecen en BF16/F32. El resultado es un modelo multimodal image-text-to-text cargable con mlx-vlm (arquitectura glm5_next) que, segun la model card, cabe en un Mac Studio de 192 GB o 256 GB de memoria unificada.

Su relevancia radica en que permite ejecutar localmente un modelo de investigacion agentica de escala frontier en hardware de escritorio de gama alta, a costa de una perdida de fidelidad medible frente al checkpoint FP8 (KL medio de 0,226 frente a 0,0655 en la variante de 8 bits). La licencia es MIT, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (glm5_next), con torre de vision; 288 expertos por capa, 8 activos por token |
| Parametros totales | 321.000 millones (modelo base) |
| Parametros activos | 8 de 288 expertos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3 bits (expertos enrutados, group_size=64), 8 bits (embeddings, lm_head, atencion, expertos compartidos, capas densas 0-2), BF16/F32 (torre de vision, norms, hyper-connections, routers) |
| Idiomas soportados | no disponible (la evaluacion de la cuantizacion usa texto en ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 47 shards, 143,98 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE derivado de GLM-5.3-Flash con 321.000 millones de parametros totales y 288 expertos por capa, de los cuales 8 se activan por token. El post-entrenamiento se realizo con RL puro sobre el checkpoint base: LoRA de rango 32, CISPO con centrado top-k de scores, entrenamiento de esfuerzo mixto y modelado de latencia de camino critico junto con coste de herramientas. No hubo supervision sobre los mensajes entre agentes. El entrenamiento consumio aproximadamente 212.000 millones de tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante unos 5 dias. Los pesos upstream se distribuyen en formato FP8-GPTQ fusionado.

La variante MLX-3bit de Xylolabs no reentrena el modelo: es una cuantizacion post-entrenamiento que preserva en mayor precision las capas mas sensibles (atencion, embeddings, lm_head, expertos compartidos, primeras capas densas y torre de vision) y comprime agresivamente los expertos enrutados, que concentran la mayor parte del peso. Incluye el tokenizer, la plantilla de chat y el procesador de vision del modelo original. La evaluacion de la cuantizacion se hizo contra el checkpoint FP8 desquantizado a BF16 sobre WikiText-2, transcripciones de chat formateadas y texto en ingles y coreano reservado, con ventanas de 512 tokens.

## Capacidades

- Generacion de texto multimodal: pipeline image-text-to-text, con torre de vision incluida en el checkpoint.
- Razonamiento y resolucion de tareas de investigacion web en modo agente unico y multiagente.
- Ejecucion de busquedas web y codigo en un sandbox JavaScript (segun la model card del modelo base).
- Coordinacion asincrona entre pares mediante un tablero de mensajes compartido; los agentes comparten los mismos pesos de politica.
- Escalado de equipo: el modelo base generaliza zero-shot de K=1 a K=8 y K=16 agentes.
- Modos de esfuerzo de razonamiento configurables (low, high, max).
- Soporte de tool calling: no se detalla de forma explicita en la informacion disponible, aunque el entrenamiento con recompensas de coste de herramientas y latencia implica uso de herramientas.
- Capacidades multilingues: no disponibles; la evaluacion de cuantizacion cubre ingles y coreano.

## Casos de uso

- Investigacion web automatizada en local: el modelo puede ejecutar ciclos de busqueda, lectura y sintesis sobre un Mac Studio de 192-256 GB sin depender de API externas, gracias a su entrenamiento especifico en tareas de research con recompensas de coste y latencia.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer y razonar sobre capturas, graficos o PDFs escaneados en flujos de investigacion legal o financiera, ambitos donde el modelo base fue evaluado de forma independiente por Vals AI.
- Prototipado de sistemas multiagente: con K=1 a K=4 agentes compartiendo pesos y un tablero de mensajes, es adecuado para experimentar con arquitecturas de coordinacion asincrona en entornos de investigacion.
- Asistente de analisis financiero: el modelo base aparece en la frontera de Pareto de coste-precision en Finance Agent v2.1 de Vals AI, por lo que puede usarse para tareas de extraccion y comparacion de datos financieros con herramientas de retrieval.
- Evaluacion de cuantizaciones y pipelines MLX: para desarrolladores que quieran medir el impacto de 3 bits frente a 4, 6 y 8 bits en un MoE grande, este repo incluye BENCHMARKS.md y accuracy-by-size.csv con KL y top-1 por tamano.
- Generacion de codigo en sandbox: el entrenamiento del modelo base incluye ejecucion de codigo JavaScript en sandbox, lo que permite usarlo en tareas de scripting y verificacion de resultados dentro de un entorno controlado.
- Docencia e investigacion academica: al ser MIT y ejecutable en hardware Apple, sirve para estudiar RL multiagente y comportamiento de MoE cuantizados sin coste de infraestructura cloud.

## Benchmarks y rendimiento

Evaluacion de la cuantizacion frente al checkpoint FP8 desquantizado a BF16 (ventanas de 512 tokens; KL menor es mejor):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 334,24 GB | 0,016711 | 0,155292 | 0,024539 | 0,065514 | 95,59% | 94,27% | 7/7 |
| Xylolabs MLX-6bit | 258,14 GB | 0,021682 | 0,170458 | 0,026800 | 0,072980 | 94,86% | 94,46% | 6/7 |
| Xylolabs MLX-4bit | 182,03 GB | 0,075158 | 0,251295 | 0,058282 | 0,128245 | 90,99% | 91,46% | 7/7 |
| Xylolabs MLX-3bit | 143,98 GB | 0,185194 | 0,377262 | 0,115682 | 0,226046 | 85,68% | 87,54% | 6/7 |

Resultados del modelo base (model card upstream): en WANDR, Hydra con K=1 supera a GLM-5.3-Flash en mas de 35 puntos porcentuales de recompensa media a igual esfuerzo, supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste por tarea. Al escalar de K=1 a K=4 en esfuerzo high, la recompensa media sube de 65,5% a 80,6% y la latencia modelada baja de 97 a 69,3 minutos. No se publican resultados numericos completos de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 143,98 GB de pesos en disco; la model card indica que cabe en un Mac Studio con 192 GB o 256 GB de memoria unificada (el margen para KV cache y activaciones es reducido en el modelo de 192 GB).
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada (Mac Studio 192 GB o 256 GB). No es ejecutable en GPU NVIDIA con el runtime MLX.
- GPU de consumo: no cabe en ninguna GPU de consumo actual (ni RTX 4090 de 24 GB ni similares); requiere hardware Apple de gama workstation.
- Opciones de despliegue: mlx-vlm (rama main con soporte glm5_next). Existen formatos alternativos de Xylolabs para otros runtimes: GGUF (llama.cpp), NVFP4, MLX-8bit, MLX-6bit y MLX-4bit.
- Latencia y throughput: no disponibles para esta variante; la model card no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hydra-1-flash-MLX-3bit | 321B MoE (8/288 activos) | no disponible | Mean KL 0,226 frente a FP8; Top-1 85,68% Wiki | MIT | Hugging Face, MLX |
| hydra-1-flash-MLX-4bit | 321B MoE (8/288 activos) | no disponible | Mean KL 0,128; Top-1 90,99% Wiki | MIT | Hugging Face, MLX |
| hydra-1-flash-MLX-8bit | 321B MoE (8/288 activos) | no disponible | Mean KL 0,0655; Top-1 95,59% Wiki | MIT | Hugging Face, MLX |
| perplexity-ai/hydra-1-flash (FP8) | 321B MoE (8/288 activos) | no disponible | Referencia de evaluacion | MIT | Hugging Face |
| zai-org/GLM-5.3-Flash | 321B MoE | no disponible | Base del post-entrenamiento; Hydra K=1 lo supera en mas de 35 pp en WANDR | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion de 3 bits degrada de forma notable la fidelidad: el Mean KL de 0,226 es aproximadamente 3,5 veces el de la variante de 4 bits y 14 veces el de 8 bits; la model card la etiqueta como "below 4.5 bpw" y destinada a entornos con memoria limitada.
- El Question Check baja a 6/7 en 3 bits, frente a 7/7 en 8 y 4 bits, lo que sugiere fallos ocasionales en preguntas factuales.
- El checkpoint upstream ya es FP8-GPTQ, por lo que la evaluacion compara contra una referencia ya cuantizada y no contra el modelo en BF16 nativo.
- Riesgo de alucinacion: no se publican tasas de alucinacion; en tareas de investigacion web el modelo depende de herramientas externas de busqueda y verificacion.
- El entrenamiento del modelo base es RL puro sin supervision en mensajes entre agentes, lo que puede producir comportamientos de coordinacion dificiles de predecir en produccion.
- Idiomas soportados no documentados; la evaluacion de cuantizacion solo cubre ingles y coreano.
- Ejecucion limitada al ecosistema MLX (Apple Silicon); para GPU NVIDIA hay que usar las variantes GGUF o NVFP4 de Xylolabs.
- Licencia MIT con atribucion (NOTICE); no hay restricciones de uso comercial conocidas, pero conviene revisar el NOTICE del repo.
- El repositorio ocupa 144 GB en disco; la descarga y el almacenamiento requieren planificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base de GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-8bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/hydra-1-flash-mlx-3bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Harness y CLI de Hydra: https://github.com/perplexityai/hydra
- Informe tecnico de Hydra: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Benchmark Legal Research Bench v2 de Vals AI: https://www.vals.ai/benchmarks/legal_research

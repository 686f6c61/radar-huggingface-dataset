# Xylolabs/hydra-1-flash-MLX-3bit

## Resumen

Hydra 1 Flash es un modelo MoE de 321B parámetros desarrollado por Perplexity AI, post-entrenado a partir de GLM-5.3-Flash mediante RL puro (LoRA de rango 32, CISPO con centrado top-k, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica y coste de herramientas) para investigación web en modo agente único y multiagente. Cada token activa 8 de los 288 expertos por capa, y los agentes pueden compartir pesos de política, ejecutar búsquedas web y código en un sandbox JavaScript y coordinarse de forma asíncrona mediante un tablero de mensajes compartido.

La ficha corresponde a la cuantización MLX de 3 bits publicada por Xylolabs, que reduce el checkpoint FP8 original de 328,37 GB a 143,98 GB en 47 shards safetensors con el formato nativo de `mlx-vlm` (arquitectura `glm5_next`). Es relevante porque permite ejecutar un modelo de razonamiento agéntico de 321B parámetros en Apple Silicon con memoria unificada de 192 GB o 256 GB (Mac Studio), algo inviable con el checkpoint original.

El modelo tiene licencia MIT, soporta entrada de imagen y texto (`image-text-to-text`) y está diseñado para cargas de trabajo de investigación con múltiples pasos y uso intensivo de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base GLM-5.3-Flash, layout `glm5_next` en MLX) |
| Parametros totales | 321B |
| Parametros activos | 8 de 288 expertos por capa |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit (expertos enrutados: affine 3-bit, `group_size=64`; embeddings, `lm_head`, atención, expertos compartidos y capas densas 0-2 en 8-bit; torre de visión, normas, hyper-connections y routers en BF16/F32). El autor publica además variantes NVFP4, MLX-8bit, MLX-6bit y MLX-4bit |
| Idiomas soportados | no disponible (la evaluación del cuantizador usa texto en inglés y coreano) |
| Licencia | MIT (con atribución en NOTICE, igual que el modelo base) |
| Formato de pesos | safetensors (47 shards, 143,98 GB), librería `mlx` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 321B parámetros derivado de zai-org/GLM-5.3-Flash, con 288 expertos por capa y 8 activos por token. El post-entrenamiento de Perplexity se realizó con RL puro: LoRA de rango 32, CISPO con centrado top-k de puntuaciones, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica junto con coste de herramientas. No hubo supervisión sobre los mensajes entre agentes. Se entrenaron aproximadamente 212B tokens en 12.000 sandboxes usando 1.000 GPU NVIDIA GB300 durante unos 5 días. Los pesos originales se distribuyen en formato FP8-GPTQ fusionado.

La cuantización de Xylolabs aplica 3-bit affine solo a los expertos MoE enrutados, manteniendo en 8-bit las partes sensibles (embeddings, `lm_head`, bloques de atención, expertos compartidos y capas densas 0 a 2) y en BF16/F32 la torre de visión, normas, hyper-connections y routers. El checkpoint incluye el tokenizador, la plantilla de chat y el procesador de visión originales, y se carga con `mlx-vlm` desde `main` con soporte para `glm5_next`.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Investigación web agéntica: búsqueda web y ejecución de código en sandbox JavaScript.
- Coordinación multiagente asíncrona mediante tablero de mensajes compartido, con generalización zero-shot de K=1 hasta K=8 y K=16 pares.
- Soporte de entrada de imagen y texto (pipeline `image-text-to-text`), con torre de visión en BF16.
- Uso de herramientas y razonamiento multi-paso como parte del entrenamiento por RL.
- Capacidades multilingües: no documentadas; la evaluación del cuantizador cubre inglés y coreano.

## Casos de uso

- Investigación legal automatizada: el modelo alcanza el puesto #1 entre modelos de pesos abiertos en Legal Research Bench v2 (55,77% a 0,09 USD por tarea), por lo que es adecuado para pipelines de revisión documental y búsqueda jurisprudencial con coste controlado.
- Análisis financiero agéntico: en Finance Agent v2.1 obtiene 63,52% a 0,06 USD frente a 60,59% a 0,07 USD del modelo base, lo que lo hace idóneo para consultas de datos de mercado con herramientas externas.
- Investigación web multiagente: desplegando K=4 agentes en esfuerzo `high` el reward medio sube de 65,5% a 80,6% y la latencia modelada baja de 97 a 69,3 minutos, útil para tareas de recopilación y síntesis de información en paralelo.
- Ejecución de código en sandbox: el harness de Perplexity permite lanzar código JavaScript para validar hipótesis o procesar datos dentro del bucle de razonamiento, adecuado para agentes de análisis reproducible.
- Asistentes de investigación en estación de trabajo local: al caber en un Mac Studio de 192 GB o 256 GB de memoria unificada, permite prototipar agentes de investigación sin depender de API externas.
- Evaluación comparativa de cuantizaciones: con las métricas KL y Top-1 publicadas por Xylolabs (Wiki, Chat y Held-out), se puede usar como referencia para decidir entre 8-bit, 6-bit, 4-bit y 3-bit según presupuesto de memoria y tolerancia a degradación.

## Benchmarks y rendimiento

Evaluación del cuantizador frente al checkpoint FP8 upstream dequantizado a BF16, en ventanas de 512 tokens:

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 334,24 GB | 0,016711 | 0,155292 | 0,024539 | 0,065514 | 95,59% | 94,27% | 7/7 |
| MLX-6bit | 258,14 GB | 0,021682 | 0,170458 | 0,026800 | 0,072980 | 94,86% | 94,46% | 6/7 |
| MLX-4bit | 182,03 GB | 0,075158 | 0,251295 | 0,058282 | 0,128245 | 90,99% | 91,46% | 7/7 |
| MLX-3bit | 143,98 GB | 0,185194 | 0,377262 | 0,115682 | 0,226046 | 85,68% | 87,54% | 6/7 |

Resultados del modelo base (Hydra 1 Flash, sin cuantizar a 3-bit):

- WANDR: Hydra K=1 supera a GLM-5.3-Flash en más de 35 puntos porcentuales a igual esfuerzo, supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste por tarea. Con K=4 en esfuerzo `high`, el reward medio pasa de 65,5% a 80,6%.
- Legal Research Bench v2 (Vals AI): 55,77% a 0,09 USD frente a 47,60% a 0,23 USD de GLM-5.3-Flash; #1 open-weight a 16 de diciembre de 2026.
- Finance Agent v2.1 (Vals AI): 63,52% a 0,06 USD frente a 60,59% a 0,07 USD del base.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint MLX-3bit ocupa 143,98 GB, por lo que necesita al menos 192 GB de memoria unificada en Apple Silicon para cargar con margen; el autor indica Mac Studio de 192 GB o 256 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 192 GB o superior (Mac Studio). No es un formato ejecutable en GPU NVIDIA (para ello el autor ofrece la variante NVFP4).
- No cabe en GPU de consumo estándar (RTX 4090 de 24 GB, etc.) ni en GPUs de datacenter de 80 GB en esta cuantización.
- Despliegue: librería `mlx-vlm` (desde `main` con soporte `glm5_next`); harness y CLI en Rust de Perplexity (`perplexityai/hydra`).
- Latencia y throughput: no disponibles en la información proporcionada. El modelo base reporta latencias modeladas de 97 minutos (K=1) y 69,3 minutos (K=4) en esfuerzo `high` para WANDR, pero no son medidas de inferencia directa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra 1 Flash (este, MLX-3bit) | 321B MoE (8/288 activos) | no disponible | Mean KL 0,226; Wiki Top-1 85,68% | MIT | Hugging Face, formato MLX |
| Hydra 1 Flash MLX-4bit | 321B MoE | no disponible | Mean KL 0,128; Wiki Top-1 90,99% | MIT | Hugging Face |
| Hydra 1 Flash MLX-8bit | 321B MoE | no disponible | Mean KL 0,066; Wiki Top-1 95,59% | MIT | Hugging Face |
| GLM-5.3-Flash (base) | 321B MoE (8/288 activos) | no disponible | Legal Research Bench v2: 47,60% a 0,23 USD; Finance Agent v2.1: 60,59% a 0,07 USD | MIT | Hugging Face |
| Claude Sonnet 5.5 / Opus 5.5 | no disponible | no disponible | Hydra K=1 los supera o empata en WANDR según el informe | propietaria | API |

## Limitaciones y advertencias

- La cuantización de 3 bits está por debajo de 4,5 bpw y el propio autor advierte de que se verifique con prompts propios antes de usarla en producción; el Mean KL sube de 0,128 (4-bit) a 0,226 (3-bit) y el Top-1 cae unos 5 puntos.
- El Question Check de la variante 3-bit es 6/7, frente a 7/7 en 8-bit y 4-bit.
- Riesgo de alucinación inherente a modelos de razonamiento con búsqueda web; no se documentan tasas específicas.
- Longitud de contexto e idiomas soportados no disponibles; la evaluación del cuantizador solo cubre inglés y coreano.
- Restricción de plataforma: el formato MLX solo se ejecuta en Apple Silicon; para NVIDIA hay que usar la variante NVFP4 u otra.
- Requiere `mlx-vlm` desde `main` con soporte `glm5_next`, lo que implica dependencia de una rama no estable.
- Licencia MIT con obligación de atribución según NOTICE; el uso comercial está permitido.
- El modelo está orientado a cargas agénticas con harness específico; su comportamiento fuera del harness de Perplexity puede diferir del reportado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-8bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Legal Research Bench v2 (Vals AI): https://www.vals.ai/benchmarks/legal_research
- Finance Agent v2.1 (Vals AI): https://www.vals.ai/benchmarks/fabv2-1

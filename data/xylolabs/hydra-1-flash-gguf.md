# Xylolabs/hydra-1-flash-GGUF

## Resumen

Hydra 1 Flash GGUF es la distribucion cuantizada en formato GGUF de Perplexity Hydra 1 Flash, un modelo MoE de 321.000 millones de parametros (313,33 B segun los metadatos del Hub) desarrollado por Perplexity y publicado por Xylolabs. El modelo base es un post-entrenamiento por RL puro sobre GLM-5.3-Flash, orientado especificamente a investigacion web con un solo agente o con equipos de agentes que comparten pesos de politica y coordinan busquedas y ejecucion de codigo en un sandbox de JavaScript.

Lo relevante de esta ficha es que Xylolabs ofrece doce niveles de cuantizacion (desde IQ1_S de 90,79 GB hasta Q8_0 de 333,58 GB), cada uno partido en ficheros de 45 GB, mas tres proyectores de vision (`mmproj-Q8_0.gguf`, `mmproj-F16.gguf` y `mmproj-BF16.gguf`) para entrada de imagen. El pipeline es image-text-to-text, la licencia es MIT (con atribucion) y el modelo funciona en llama.cpp upstream (variante `glm5_next`) a partir de la build b13681. Con casi 50.000 descargas en una semana y actualizacion el 24 de diciembre de 2026, es una de las exportaciones GGUF de mayor tamano publicadas hasta la fecha.

La ficha incluye las metricas internas de fidelidad de cuantizacion (KL, Top-1 y comprobacion de preguntas) publicadas por el autor para cada tier, que son el dato practico clave para decidir que cuantizacion cabe en el hardware disponible sin degradar la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (288 expertos por capa, 8 activos por token); base GLM-5.3-Flash; exportacion GGUF en llama.cpp (`glm5_next`) |
| Parametros totales | 321 B (313.326.811.966 segun metadatos del Hub) |
| Parametros activos | 8 de 288 expertos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa `-c 8192`) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, Q4_K_M, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_XXS, IQ1_M, IQ1_S (12 tiers, calibrados con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | MIT (con atribucion) |
| Formato de pesos | GGUF partido en ficheros de 45 GB por tier; proyectores de vision GGUF (`mmproj-Q8_0`, `mmproj-F16`, `mmproj-BF16`). Otros formatos del mismo autor: NVFP4, MLX-8bit, MLX-6bit, MLX-4bit, MLX-3bit |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts derivado de zai-org/GLM-5.3-Flash: 321 B de parametros totales con 288 expertos por capa y 8 activos por token, lo que da una fraccion activa muy reducida respecto al total. Perplexity aplico un post-entrenamiento de RL puro (rank-32 LoRA, CISPO con top-k score centering, entrenamiento de esfuerzo mixto y shaping de latencia en camino critico y coste de herramientas) sin supervisicion sobre los mensajes entre agentes. El entrenamiento supuso unos 212.000 millones de tokens sobre 12.000 sandboxes en 1.000 GPU NVIDIA GB300 durante aproximadamente 5 dias.

Los pesos del modelo base se publican como FP8-GPTQ fusionados. La exportacion de Xylolabs convierte esos pesos a GGUF con calibracion imatrix y doce niveles de precision, verificando la fidelidad frente al original mediante KL en tres conjuntos (Wiki, Chat y Held) y accuracy Top-1. Los tamaños de fichero saltan de 90,79 GB en IQ1_S a 333,58 GB en Q8_0, y cada tier se distribuye partido en bloques de 45 GB. El pipeline de vision requiere un `mmproj` externo de 0,62 GB (Q8_0), 1,13 GB (F16) o 1,16 GB (BF16); `llama-server -hf` descarga automaticamente `mmproj-Q8_0.gguf`.

## Capacidades

- Generacion de texto conversacional y de razonamiento prolongado, con tres niveles de esfuerzo (`low`, `medium`/`high`, `max` segun el caso de uso evaluado).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`) mediante los proyectores `mmproj`.
- Investigacion web: busquedas en web reales y ejecucion de codigo en un sandbox de JavaScript como parte de la politica entrenada.
- Colaboracion multi-agente de un solo modelo: varias instancias comparten los mismos pesos de politica, se coordinan de forma asincrona sobre un tablon de mensajes compartido y escalan de K=1 a K=16 sin reentrenamiento (generalizacion zero-shot a K=8 y K=16).
- Ajuste por latencia y coste de herramientas durante el RL, con politicas especificas para `low`, `high` y `max` effort.
- Soporte de codigo (ejecucion en sandbox) integrado en el bucle de investigacion.
- Compatible con `endpoints_compatible` en el Hub y con llama-server de llama.cpp.
- No hay informacion disponible sobre tool calling generico, function calling estructurado ni cobertura multilingue explicita.

## Casos de uso

- Investigacion web profunda por un solo agente: el modelo ejecuta busquedas, abre paginas y sintetiza informes con citas. El RL de Perplexity esta orientado precisamente a este flujo, por lo que supera a GLM-5.3-Flash en mas de 35 puntos porcentuales de recompensa media en WANDR al mismo esfuerzo.
- Equipos de investigacion multi-agente: desplegando K instancias con los mismos pesos que se coordinan mediante el tablon de mensajes, la recompensa sube de 65,5 a 80,6 al pasar de K=1 a K=4 en esfuerzo `high`, con latencia modelada de 97 a 69,3 minutos. Util para informes de due diligence con subagentes por sector.
- Investigacion legal automatizada: el modelo se evaluo en Vals AI Legal Research Bench v2, un dominio donde requiere leer documentos legales y buscar jurisprudencia. La combinacion de RL con busqueda web reduce el coste por tarea frente a Claude Opus 5.5.
- Agentes financieros: evaluado en Vals AI Finance Agent v2.1, aplicable a extraccion de eventos de mercado y conciliacion de informes; el coste de herramientas esta incorporado a la funcion de recompensa, lo que penaliza llamadas innecesarias.
- Ejecucion y depuracion de codigo con sandbox JavaScript: el policy ejecuta codigo en el sandbox durante el razonamiento, util para validar hipotesis sobre datos recuperados de la web antes de responder.
- Analisis de imagen + texto en entornos con VRAM limitada: los `mmproj` de 0,62-1,16 GB permiten usar los tiers IQ2/IQ3 (90-118 GB) junto a un proyector Q8_0 para tareas de lectura de capturas o diagramas.
- Investigacion en entornos de un solo nodo H100/H200 o GB300: con los tiers IQ4_XS (153,68 GB) o Q4_K_XL (195,62 GB) cabe en una GPU de 141-180 GB o en dos de 80 GB, lo que permite probar el escalado multi-agente K=4 sin cluster.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas internas de fidelidad de cuantizacion publicadas por el autor (KL frente al original y accuracy Top-1):

| Cuantizacion | Tamano (GB) | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 333,58 | 0,021570 | 0,158246 | 0,022754 | 0,067523 | 95,27% | 94,34% | 7/7 |
| Xylolabs Q6_K_XL | 285,60 | 0,020405 | 0,166763 | 0,026734 | 0,071301 | 95,08% | 94,18% | 7/7 |
| Xylolabs Q5_K_XL | 235,30 | 0,027597 | 0,180628 | 0,031031 | 0,079752 | 94,47% | 93,53% | 6/7 |
| Xylolabs Q4_K_XL | 195,62 | 0,051520 | 0,230511 | 0,043630 | 0,108554 | 92,48% | 92,38% | 7/7 |
| Xylolabs Q4_K_M | 189,56 | 0,073946 | 0,304371 | 0,063280 | 0,147199 | 90,88% | 90,99% | 6/7 |
| Xylolabs IQ4_XS | 153,68 | 0,117450 | 0,349842 | 0,090612 | 0,185968 | 88,51% | 89,05% | 7/7 |
| Xylolabs Q3_K_XL | 144,39 | 0,156545 | 0,386308 | 0,104358 | 0,215737 | 86,75% | 88,07% | 7/7 |
| Xylolabs IQ3_XXS | 118,06 | 0,283040 | 0,526847 | 0,175156 | 0,328347 | 82,54% | 84,99% | 7/7 |
| Xylolabs Q2_K_XL | 106,43 | 0,377732 | 0,582126 | 0,223489 | 0,394449 | 79,31% | 82,80% | 6/7 |
| Xylolabs IQ2_XXS | 99,55 | 0,447519 | 0,608439 | 0,274416 | 0,443458 | 77,14% | 81,39% | 7/7 |
| Xylolabs IQ1_M | 95,29 | 0,567680 | 0,717445 | 0,341016 | 0,542047 | 73,91% | 78,82% | 6/7 |
| Xylolabs IQ1_S | 90,79 | 0,670937 | 0,777560 | 0,388356 | 0,612284 | 71,22% | 77,54% | 6/7 |

Datos de tareas (no de cuantizacion) reportados por Perplexity en la model card del modelo base:

| Evaluacion | Dato |
|---|---|
| WANDR, Hydra K=1 vs GLM-5.3-Flash | Mejora de mas de 35 puntos porcentuales en recompensa media al mismo esfuerzo |
| WANDR, Hydra K=1 vs Claude Sonnet 5.5 | Hydra por encima; empata con Claude Opus 5.5 a menor coste por tarea |
| WANDR, K=1 a K=4 en esfuerzo `high` | Recompensa media de 65,5% a 80,6%; latencia modelada de 97 a 69,3 minutos |
| WANDR, generalizacion | Zero-shot a K=8 y K=16 |
| Vals AI Legal Research Bench v2 y Finance Agent v2.1 | Referenciados en la model card; resultados numericos no disponibles en la informacion proporcionada |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los ficheros van de 90,79 GB (IQ1_S) a 333,58 GB (Q8_0). El propio autor indica que IQ3_XXS (118,06 GB) consume unos 120 GB de memoria en una GPU, es decir, el total de pesos mas activaciones y KV cache.
- GPU recomendadas: NVIDIA GB300/H100 80 GB (necesario multi-GPU para casi todos los tiers), H200 (141 GB) para IQ4_XS o Q4_K_XL en una sola tarjeta, y configuraciones de 4x80 GB o 2x141 GB para Q5_K_XL y superiores.
- Consumer GPU: no cabe en ninguna GPU de consumo actual. Q8_0 (333,58 GB) exige al menos cuatro RTX 4090 de 24 GB o dos RTX Pro 6000 de 96 GB, y aun asi con KV cache reducida. Los tiers IQ1/IQ2 (90-106 GB) son el minimo absoluto y aun requieren 96 GB o mas; plantearlos con offload a RAM via llama.cpp.
- Opciones de despliegue: llama.cpp upstream build b13681 o posterior con `glm5_next` (`llama-server -hf Xylolabs/hydra-1-flash-GGUF:IQ3_XXS -c 8192`), descarga automatica del proyector de vision `mmproj-Q8_0.gguf`. Formatos alternativos del mismo autor para Apple Silicon: MLX-8bit, MLX-6bit, MLX-4bit, MLX-3bit; NVFP4 para NVIDIA. No hay informacion sobre vLLM, TGI ni Ollama.
- Latencia y throughput: solo el dato agregado de WANDR (latencia modelada de 97 a 69,3 minutos por tarea completa con K=1 a K=4 en esfuerzo `high`). No hay tokens/s publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (WANDR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Perplexity Hydra 1 Flash (base) | 321 B totales, 8/288 expertos activos | No disponible | Referencia; supera a GLM-5.3-Flash en mas de 35 pp, empata con Claude Opus 5.5 a menor coste | MIT | Hugging Face (perplexity-ai/hydra-1-flash), FP8-GPTQ fusionado |
| Xylolabs hydra-1-flash-GGUF (esta ficha) | 313.326.811.966 (metadatos Hub) | No disponible | Fidelidad: 88,5-95,3% Top-1 segun tier | MIT | Hugging Face, 12 tiers GGUF, 45 GB por parte |
| zai-org/GLM-5.3-Flash | 321 B totales, 288 expertos por capa | No disponible | Inferior en mas de 35 pp en WANDR | No disponible en la informacion proporcionada | Hugging Face |
| Claude Sonnet 5.5 / Claude Opus 5.5 | Propietarios | No disponible | Hydra les supera / empata; los resultados de Hydra no son reproducibles fuera del harness | Propietaria | API |
| Xylolabs hydra-1-flash-NVFP4 / MLX-8/6/4/3-bit | Mismo modelo base | No disponible | No disponible | MIT | Hugging Face; alternativas para NVIDIA y Apple Silicon |

## Limitaciones y advertencias

- El modelo esta post-entrenado para investigacion web con busqueda y sandbox de JavaScript; fuera de ese entorno la politica puede degradarse, ya que no hubo supervisicion sobre los mensajes entre agentes.
- Los tiers por debajo de 4,5 bits por peso (marcados con asterisco en la tabla del autor) estan pensados para entornos con poca memoria: IQ1_S baja al 71,22% de Top-1 en Wiki y Q2_K_XL al 79,31%. No se recomienda usarlos en produccion.
- La licencia MIT exige atribucion conforme al fichero NOTICE; al derivar del modelo base hay que conservar tambien los avisos de Perplexity y de zai-org.
- El repo ocupa 2.050,8 GB en el Hub y cada tier se parte en ficheros de 45 GB, lo que complica el despliegue en entornos con espacio limitado y exige verificacion de integridad de las partes.
- No hay informacion publicada sobre idiomas soportados ni sobre sesgos; al estar entrenado con datos web en su mayoria ingleses, es esperable un rendimiento inferior en castellano y un riesgo alto de alucinacion en citas si el sandbox o la busqueda no se ejecutan correctamente.
- La longitud de contexto efectiva no esta documentada; el ejemplo de despliegue usa 8192 tokens, muy por debajo de las ventanas habituales de los modelos de 300 B.
- El modelo requiere llama.cpp b13681 o superior con soporte `glm5_next`; builds anteriores fallan al cargar los tensores.
- Los resultados de WANDR, Vals AI Legal Research Bench y Finance Agent provienen del harness propio de Perplexity (github.com/perplexityai/hydra); su reproducibilidad con llama.cpp no esta verificada.
- El escalado multi-agente K=4 exige cuatro instancias del modelo simultaneas, lo que multiplica la VRAM necesaria (minimo ~480 GB con IQ3_XXS).
- No se han documentado capacidades de tool calling generico ni function calling estructurado; las herramientas se ejecutan dentro del harness de Perplexity, no via JSON schema.

## Enlaces

- Hugging Face, modelo cuantizado: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Hugging Face, modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Hugging Face, base de GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Formato NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Formato MLX-8bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Formato MLX-6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Formato MLX-4bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Formato MLX-3bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Guia de despliegue (Model Zoo): https://modelzoo.xylolabs.com/m/hydra-1-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del harness y CLI de Hydra: https://github.com/perplexityai/hydra
- Informe tecnico, Hydra: Scaling Multi-Agent Reinforcement Learning for Research: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Repositorio Xylolabs tensix-bfp-gptq (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq

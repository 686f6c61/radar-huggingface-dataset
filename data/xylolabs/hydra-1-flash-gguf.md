# Xylolabs/hydra-1-flash-GGUF

## Resumen

Hydra 1 Flash es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Perplexity AI, con 321.000 millones de parametros totales y 8 de 288 expertos activos por token. Se obtiene mediante post-entrenamiento con aprendizaje por refuerzo a gran escala sobre GLM-5.3-Flash, orientado especificamente a investigacion web en modo agente unico y multiagente. La variante aqui documentada, `Xylolabs/hydra-1-flash-GGUF`, es una cuantizacion en formato GGUF para `llama.cpp` publicada por Xylolabs en doce niveles de precision, con soporte de entrada de imagen mediante proyectores multimodales `mmproj`.

La relevancia del modelo radica en su enfoque: varios agentes que comparten los mismos pesos de politica ejecutan busquedas web y codigo en un sandbox de JavaScript y se coordinan de forma asincrona mediante un tablero de mensajes compartido. Segun la model card, el modelo supera a GLM-5.3-Flash en mas de 35 puntos porcentuales en el benchmark WANDR a igual esfuerzo de razonamiento, y escala de 65,5% a 80,6% de recompensa media al pasar de un agente a cuatro. La licencia es MIT, lo que facilita su uso comercial.

La cuantizacion GGUF de Xylolabs ocupa 2050,1 GB en el repositorio y ofrece desde Q8_0 (333,58 GB) hasta IQ1_S (90,79 GB), con metricas de divergencia KL y Top-1 frente al modelo original para cada nivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 288 expertos por capa, 8 activos por token |
| Parametros totales | 321B (313.326.811.966 segun metadatos del Hub) |
| Parametros activos | 8 de 288 expertos por token (numero absoluto de parametros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, Q4_K_M, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_XXS, IQ1_M, IQ1_S; tambien NVFP4 y MLX (8, 6, 4, 3 bits) en repos separados |
| Idiomas soportados | no disponible |
| Licencia | MIT (con atribucion en NOTICE) |
| Formato de pesos | GGUF (partido en ficheros de 45 GB por nivel); proyectores mmproj-BF16.gguf (1,16 GB) y mmproj-F16.gguf (1,13 GB) |

## Arquitectura y entrenamiento

El modelo base es `zai-org/GLM-5.3-Flash`, un MoE de 321B parametros con 288 expertos por capa y 8 activos por token. Los pesos se distribuyen en formato FP8-GPTQ fusionado. El post-entrenamiento de Hydra 1 Flash es RL puro: LoRA de rango 32, CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y modelado de latencia de ruta critica mas coste de herramientas. No hay supervision sobre los mensajes entre agentes. El entrenamiento abarco aproximadamente 212.000 millones de tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante unos 5 dias.

La innovacion principal es el entrenamiento multiagente asincrono: los agentes comparten pesos de politica, ejecutan busquedas web y codigo en un sandbox de JavaScript y se coordinan mediante un tablero de mensajes compartido. La model card reporta generalizacion zero-shot a 8 y 16 agentes aunque el entrenamiento se centre en equipos pequenos. La cuantizacion de Xylolabs anade un pipeline propio de calibracion con `imatrix` y evaluacion de divergencia KL por nivel, lo que permite elegir el compromiso tamano-fidelidad con datos medidos.

## Capacidades

- Generacion de texto y razonamiento con modos de esfuerzo configurables (`low`, `high`, `max`).
- Investigacion web agente: busqueda web y ejecucion de codigo en sandbox de JavaScript.
- Coordinacion multiagente asincrona sobre un tablero de mensajes compartido, con escalado de 1 a 16 agentes.
- Entrada de imagen (pipeline `image-text-to-text`) mediante proyectores `mmproj` en BF16 o F16.
- Conversacion multiturno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad de codigo dentro del sandbox, no documentada como generacion de codigo general fuera de el.
- Soporte de tool calling: no disponible de forma explicita en la informacion; las herramientas documentadas son busqueda web y sandbox de codigo.

## Casos de uso

- Investigacion web automatizada: el modelo ejecuta busquedas y sintetiza resultados con modos de esfuerzo ajustables, lo que permite equilibrar coste y profundidad en tareas de research.
- Investigacion legal y financiera: los benchmarks de Vals AI (Legal Research Bench v2 y Finance Agent v2.1) muestran que el modelo alcanza la frontera de Pareto coste-precision, adecuado para flujos de analisis documental con recuperacion externa.
- Pipelines multiagente de analisis: desplegar K=4 agentes con los mismos pesos reduce la latencia modelada de 97 a 69,3 minutos y sube la recompensa media de 65,5% a 80,6%, util para tareas de research paralelizable.
- Analisis de documentos con imagenes: el soporte `image-text-to-text` via `mmproj` permite procesar capturas, graficos o PDF renderizado junto con texto en un mismo flujo.
- Despliegue local o soberano con llama.cpp: las doce cuantizaciones GGUF permiten elegir el nivel segun hardware, desde Q8_0 en clusters grandes hasta IQ2/IQ1 en entornos con menos memoria, con metricas KL publicadas para decidir.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, util para equipos que calibran el impacto de la cuantizacion en sus propios prompts.
- Integracion en endpoints compatibles: el tag `endpoints_compatible` y el formato GGUF facilitan servirlo con `llama.cpp` detras de una API compatible con OpenAI.

## Benchmarks y rendimiento

La model card de Xylolabs publica metricas de fidelidad de cuantizacion (divergencia KL y Top-1) frente al modelo original:

| Cuantizacion | GB | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 333,58 | 0,021570 | 0,158246 | 0,022754 | 0,067523 | 95,27% | 94,34% | 7/7 |
| Q6_K_XL | 285,60 | 0,020405 | 0,166763 | 0,026734 | 0,071301 | 95,08% | 94,18% | 7/7 |
| Q5_K_XL | 235,30 | 0,027597 | 0,180628 | 0,031031 | 0,079752 | 94,47% | 93,53% | 6/7 |
| Q4_K_XL | 195,62 | 0,051520 | 0,230511 | 0,043630 | 0,108554 | 92,48% | 92,38% | 7/7 |
| Q4_K_M | 189,56 | 0,073946 | 0,304371 | 0,063280 | 0,147199 | 90,88% | 90,99% | 6/7 |
| IQ4_XS | 153,68 | 0,117450 | 0,349842 | 0,090612 | 0,185968 | 88,51% | 89,05% | 7/7 |
| Q3_K_XL | 144,39 | 0,156545 | 0,386308 | 0,104358 | 0,215737 | 86,75% | 88,07% | 7/7 |
| IQ3_XXS | 118,06 | 0,283040 | 0,526847 | 0,175156 | 0,328347 | 82,54% | 84,99% | 7/7 |
| Q2_K_XL | 106,43 | 0,377732 | 0,582126 | 0,223489 | 0,394449 | 79,31% | 82,80% | 6/7 |
| IQ2_XXS | 99,55 | 0,447519 | 0,608439 | 0,274416 | 0,443458 | 77,14% | 81,39% | 7/7 |
| IQ1_M | 95,29 | 0,567680 | 0,717445 | 0,341016 | 0,542047 | 73,91% | 78,82% | 6/7 |
| IQ1_S | 90,79 | 0,670937 | 0,777560 | 0,388356 | 0,612284 | 71,22% | 77,54% | 6/7 |

En tareas de agente, la model card reporta que Hydra (K=1) mejora a GLM-5.3-Flash en mas de 35 puntos porcentuales en WANDR a igual esfuerzo, supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste por tarea. En Legal Research Bench v2 de Vals AI aparece como el modelo abierto numero 1 a 16 de diciembre de 2026, con 55,77% a 0,09 USD frente a 47,60% a 0,23 USD de GLM-5.3-Flash. En Finance Agent v2.1 tambien alcanza la frontera de Pareto coste-precision. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde unos 91 GB en IQ1_S hasta 334 GB en Q8_0 solo para pesos; anadir memoria para el contexto KV, no cuantificado en la informacion disponible.
- GPU recomendadas: el modelo base se entreno en NVIDIA GB300; para inferencia de los niveles altos se requiere un nodo multi-GPU (por ejemplo, 4x H100 80 GB o superior) o memoria unificada de gran capacidad. Los niveles IQ2/IQ1 pueden caber en configuraciones de 2 GPUs de 80 GB o en sistemas Apple con memoria unificada de 128 GB o mas (existen variantes MLX).
- No cabe en GPU de consumo individual: ni siquiera IQ1_S (90,79 GB) entra en una RTX 4090 (24 GB); se necesita offload a RAM o multiples GPUs.
- Opciones de despliegue: `llama.cpp` con soporte `glm5_next` (el README indica apuntar `-m` al primer fichero partido de la carpeta del nivel y pasar `--mmproj` para imagen); variantes NVFP4 y MLX para otros backends; compatibilidad con endpoints.
- Latencia y throughput: no disponibles. La model card reporta latencia modelada de 97 a 69,3 minutos para K=1 a K=4 en WANDR, pero no throughput de inferencia en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra 1 Flash (Perplexity) | 321B MoE, 8/288 activos | no disponible | #1 abierto en Legal Research Bench v2 (55,77%); 80,6% WANDR con K=4 | MIT | GGUF, NVFP4, MLX |
| GLM-5.3-Flash (base) | 321B MoE | no disponible | 47,60% en Legal Research Bench v2; mas de 35 pp por debajo de Hydra en WANDR | MIT | FP8-GPTQ |
| Claude Sonnet 5.5 | no disponible | no disponible | superado por Hydra (K=1) en WANDR | propietaria | API |
| Claude Opus 5.5 | no disponible | no disponible | igualado por Hydra a menor coste por tarea | propietaria | API |

Los datos de contexto y de parametros de los modelos Claude no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_XXS, IQ1_M, IQ1_S) pierden fidelidad notablemente: Mean KL sube de 0,186 a 0,612 y Wiki Top-1 cae de 88,51% a 71,22%. El autor recomienda verificarlas con prompts propios antes de usarlas en produccion.
- La longitud de contexto no esta documentada; no debe asumirse una ventana concreta para planificar cargas.
- Los idiomas soportados no estan disponibles; el rendimiento multilingue no puede evaluarse con la informacion dada.
- El modelo esta especializado en investigacion web agente; su comportamiento fuera de ese dominio (generacion general, matematicas, codigo fuera del sandbox) no esta documentado.
- El entrenamiento no supervisa los mensajes entre agentes; en despliegues multiagente la coordinacion emergente puede ser menos predecible que en flujos deterministas.
- El repositorio GGUF ocupa 2050,1 GB; el almacenamiento y la descarga de los niveles altos son costosos.
- Riesgo de alucinacion: no se publican tasas especificas; en tareas de research conviene mantener verificacion de fuentes y herramientas de recuperacion externa, como en las evaluaciones de Vals AI.
- La licencia MIT permite uso comercial con atribucion; deben respetarse los ficheros LICENSE y NOTICE del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-8bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe tecnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Benchmark Legal Research Bench v2 (Vals AI): https://www.vals.ai/benchmarks/legal_research
- Repositorio de assets y herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

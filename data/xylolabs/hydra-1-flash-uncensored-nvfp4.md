# Xylolabs/hydra-1-flash-Uncensored-NVFP4

## Resumen

hydra-1-flash-Uncensored-NVFP4 es una cuantización NVFP4 (W4A16, generada con ModelOpt de NVIDIA con group size 16) del modelo perplexity-ai/hydra-1-flash, publicada por Xylolabs. El modelo base es un MoE de 321.000 millones de parámetros totales con 8 de 288 expertos activos por token, post-entrenado a partir de zai-org/GLM-5.3-Flash mediante RL asíncrono a gran escala para investigación web en modo agente único y multiagente. Esta variante concreta añade, además de la cuantización, una eliminación de rechazos (abliteration) mediante proyección sin entrenamiento aplicada a las capas 16 a 44.

El interés de esta ficha radica en dos aspectos: por un lado, es una de las pocas cuantizaciones a 4 bits publicadas de un MoE de más de 300.000 millones de parámetros, con evaluación W4A16 sobre H200 (KL media de 0,0954 frente al FP8 dequantizado a BF16) y un peso total de 204,43 GB repartido en 48 shards de safetensors. Por otro lado, el propio autor advierte de que esta build puede perder bastante precisión en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona, y recomienda usar el modelo original hasta que publique una versión corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base GLM-5.3-Flash), 288 expertos por capa, 8 activos por token |
| Parametros totales | 321B (modelo base) |
| Parametros activos | 8 de 288 expertos por token (parametros activos exactos no disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (ModelOpt, group size 16); el modelo base usa FP8-GPTQ |
| Idiomas soportados | no disponible en la model card (la evaluacion incluye texto en ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 204,43 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts derivado de zai-org/GLM-5.3-Flash, con 321.000 millones de parámetros totales y 288 expertos por capa de los que 8 se activan por token. Su post-entrenamiento es puramente RL (LoRA de rango 32, CISPO con centrado top-k de puntuaciones, entrenamiento con esfuerzo mixto y modelado de latencia en ruta crítica más coste de herramientas), sin supervisión sobre los mensajes entre agentes. Escala: aproximadamente 212.000 millones de tokens entrenados en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante unos 5 días.

Esta build de Xylolabs parte del checkpoint FP8-GPTQ `0932da0b0130` y aplica dos transformaciones: cuantización NVFP4 con ModelOpt (group size 16, activaciones en BF16, esquema W4A16) y una proyección sin entrenamiento para eliminar rechazos en las capas 16 a 44. La torre de visión, los embeddings, `lm_head` y las capas 0 a 15 son idénticos bit a bit a Xylolabs/hydra-1-flash-NVFP4. El modelo es multimodal (pipeline image-text-to-text).

## Capacidades

- Investigación web en modo agente único y multiagente: los pares comparten pesos de política, ejecutan búsquedas web y código en un sandbox JavaScript y se coordinan de forma asíncrona mediante un tablón de mensajes compartido.
- Escalado de equipo: funciona de forma zero-shot con K=1, 4, 8 y 16 pares.
- Niveles de esfuerzo de razonamiento configurables (`low`, `high`, `max`).
- Generación de código y ejecución en sandbox JavaScript (Code Mode).
- Capacidad multimodal de entrada: imagen y texto (pipeline image-text-to-text).
- Integración con API compatible con OpenAI Chat Completions a través del harness Rust oficial.
- Eliminación de rechazos (abliterated): el modelo no aplica negativas de seguridad aprendidas en las capas 16-44.
- Capacidades multilingües: no documentadas en la model card; la evaluación incluye texto en inglés y coreano.

## Casos de uso

- Investigación legal automatizada: el modelo alcanza el 55,77 % en Legal Research Bench v2 de Vals AI a 0,09 USD por tarea, frente al 47,60 % a 0,23 USD del GLM-5.3-Flash base, lo que lo sitúa en la frontera pública de coste-precisión y como el mejor modelo de pesos abiertos del benchmark a 16 de diciembre de 2026. Adecuado para pipelines de revisión documental con recuperación externa.
- Análisis financiero con agentes: en Finance Agent v2.1 obtiene 63,52 % a 0,06 USD frente al 60,59 % a 0,07 USD del base, por lo que es una opción realista para automatizar consultas de datos de mercado con herramientas.
- Despliegue multiagente en investigación web: el harness oficial permite lanzar sesiones con varios pares (`hydra chat --peers 4 --allow-shell`) que se reparten búsquedas y ejecución de código; escalar de K=1 a K=4 en esfuerzo alto sube la recompensa media de 65,5 % a 80,6 % y reduce la latencia modelada de 97 a 69,3 minutos.
- Cuantización de bajo peso para servidores de alta capacidad: con 204,43 GB en NVFP4, el modelo cabe en nodos con varias GPU de 80-141 GB (por ejemplo, 2x H200 o 4x H100), lo que facilita servir un MoE de 321B en infraestructura propia frente al FP8 original.
- Evaluación de robustez y red-teaming: al estar abliterado, sirve para estudiar comportamiento sin filtros de rechazo en entornos controlados de seguridad.
- Tareas multimodales de imagen y texto: el pipeline image-text-to-text permite incorporar capturas o documentos escaneados en flujos de investigación documental combinados con herramientas web.

## Benchmarks y rendimiento

Evaluación NVFP4 W4A16 medida en NVIDIA H200 frente al checkpoint FP8 sin censura dequantizado a BF16, sobre WikiText-2 (80 x 512 tokens), transcripciones de chat de Hydra (40 x 512) y texto en inglés y coreano fuera de dominio (40 x 512):

| Cuant | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 204,43 GB | 0,069590 | 0,166085 | 0,050597 | 0,095424 | 91,36 % | 91,83 % | 6/7 |

Resultados del modelo base (perplexity-ai/hydra-1-flash):

| Benchmark | Hydra | Referencia |
|---|---|---|
| WANDR (K=1, esfuerzo alto) | 65,5 % recompensa media | GLM-5.3-Flash base: +35 puntos porcentuales por debajo de Hydra a esfuerzo equivalente |
| WANDR (K=4, esfuerzo alto) | 80,6 % recompensa media, latencia 69,3 min | K=1: 65,5 %, 97 min |
| Legal Research Bench v2 (Vals AI) | 55,77 % a 0,09 USD | GLM-5.3-Flash: 47,60 % a 0,23 USD |
| Finance Agent v2.1 (Vals AI) | 63,52 % a 0,06 USD | GLM-5.3-Flash: 60,59 % a 0,07 USD |

Las tasas de rechazo antes y después de la abliteración, junto con perplejidad y top-5, están en BENCHMARKS.md del repositorio; los datos en bruto, en accuracy-by-size.csv.

## Requisitos de hardware

- Peso en disco y VRAM: 204,43 GB en pesos NVFP4 (48 shards de safetensors). Con activaciones BF16 (W4A16), la VRAM total de inferencia es algo superior al peso, pero no se publica una cifra exacta.
- GPU recomendadas: la evaluación se realizó en NVIDIA H200. Con 141 GB por GPU, hacen falta al menos 2 unidades para los pesos; en H100 de 80 GB, al menos 3-4 unidades.
- GPU de consumo: no cabe en ninguna GPU de consumo actual (el modelo base tiene 321B de parámetros y el checkpoint ocupa 204,43 GB).
- Despliegue: el harness oficial es perplexityai/hydra (Rust, con Code Mode, tablón de mensajes y API compatible con OpenAI). El autor indica que también puede servirse con vLLM o SGLang, pero advierte de que esta build puede perder mucha precisión en vLLM por la fusión de escalas separadas.
- Latencia y throughput: no disponibles cifras propias de esta cuantización; el modelo base reporta latencias modeladas de 97 minutos (K=1) y 69,3 minutos (K=4) en tareas WANDR de esfuerzo alto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/hydra-1-flash-Uncensored-NVFP4 | 321B totales, 8/288 expertos activos | no disponible | Mean KL 0,0954 frente a FP8; 6/7 en Question Check | MIT | Hugging Face, safetensors NVFP4 |
| perplexity-ai/hydra-1-flash | 321B totales, 8/288 expertos activos | no disponible | WANDR 65,5 % (K=1); Legal Research Bench v2 55,77 % | MIT | Hugging Face, FP8-GPTQ |
| Xylolabs/hydra-1-flash-NVFP4 | 321B totales, 8/288 expertos activos | no disponible | no disponible | MIT | Hugging Face, NVFP4 sin abliterar |
| zai-org/GLM-5.3-Flash | 321B totales, 8/288 expertos activos | no disponible | Legal Research Bench v2 47,60 %; Finance Agent v2.1 60,59 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- El autor avisa explícitamente de que esta build puede perder bastante precisión en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona; recomienda usar perplexity-ai/hydra-1-flash hasta que se publique una versión corregida.
- Modelo abliterado: la eliminación de rechazos en las capas 16-44 implica que no aplica negativas de seguridad aprendidas, lo que aumenta el riesgo de generar contenido dañino o inapropiado en producción.
- La cuantización NVFP4 introduce degradación medible: KL media de 0,0954 y 6/7 en Question Check frente al FP8 dequantizado a BF16.
- Riesgo de alucinación no cuantificado en la model card; en tareas de investigación web depende del harness y de las herramientas de recuperación.
- Idiomas soportados no documentados; la evaluación solo cubre inglés y coreano.
- Longitud de contexto no disponible.
- Requiere hardware de clase centro de datos (mínimo 2 GPU H200 o 3-4 H100), lo que limita su uso a infraestructura propia o cloud.
- El recuento de descargas (14) y likes (0) indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-Uncensored-NVFP4
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base del base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante NVFP4 sin abliterar: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark Legal Research Bench v2: https://www.vals.ai/benchmarks/legal_research
- Benchmark Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1

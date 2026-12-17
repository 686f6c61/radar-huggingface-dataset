# Xylolabs/hydra-1-flash-MLX-4bit

## Resumen

Hydra 1 Flash MLX 4-bit es una cuantización en 4 bits para MLX del modelo Perplexity Hydra 1 Flash, desarrollada por Xylolabs. El modelo original es un MoE de 321 000 millones de parámetros (8 de 288 expertos activos por token) postentrenado mediante RL asíncrono a gran escala a partir de GLM-5.3-Flash, orientado a investigación web en modo agente único y multiagente. Esta versión reduce el checkpoint FP8 original de 328,37 GB a 182,03 GB repartidos en 47 shards safetensors en el formato nativo `mlx-vlm` (`glm5_next`).

La relevancia de esta cuantización es que permite ejecutar un modelo de 321B en hardware Apple Silicon con memoria unificada de 256 GB o 512 GB (Mac Studio), algo imposible con el checkpoint FP8 original. La cuantización es mixta: los expertos MoE enrutados usan pesos afines de 4 bits con `group_size=64`, mientras que embeddings, `lm_head`, bloques de atención, expertos compartidos y capas densas 0 a 2 permanecen en 8 bits; el tower de visión, normas, hiperconexiones y routers se mantienen en BF16/F32.

El modelo está pensado para cargas de trabajo agénticas con búsqueda web, ejecución de código en sandbox JavaScript y coordinación asíncrona entre pares mediante un tablero de mensajes compartido. La licencia es MIT tanto en el modelo base como en esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower (pipeline image-text-to-text, layout `glm5_next` en `mlx-vlm`) |
| Parametros totales | 321B (modelo base); el recuento de parámetros de esta cuantización no está verificado |
| Parametros activos | 8 de 288 expertos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín (`group_size=64`) en expertos MoE enrutados; 8-bit (`group_size=64`) en embeddings, `lm_head`, atención, expertos compartidos y capas densas 0-2; BF16/F32 en tower de visión, normas, hiperconexiones y routers |
| Idiomas soportados | no disponible (la evaluación del autor incluye texto en inglés y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 47 shards, 182,03 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 321 000 millones de parámetros con 288 expertos por capa y 8 activos por token, derivado de `zai-org/GLM-5.3-Flash`. El postentrenamiento se realizó con RL puro: LoRA de rango 32, CISPO con centrado de puntuaciones top-k, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica más coste de herramientas. No hubo supervisión sobre los mensajes entre agentes. El entrenamiento consumió aproximadamente 212 000 millones de tokens en 12 000 sandboxes sobre 1 000 GPU NVIDIA GB300 durante unos 5 días.

Los pesos upstream se distribuyen en formato FP8-GPTQ fusionado. La cuantización de Xylolabs mantiene en mayor precisión las capas sensibles (atención, embeddings, `lm_head`, expertos compartidos, capas densas iniciales, tower de visión y routers) y aplica 4 bits únicamente a los expertos MoE enrutados, lo que explica que el tamaño final sea de 182 GB frente a los 328 GB del original. Incluye tokenizer, chat template y procesador de visión del modelo upstream.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo configurables (`low`, `high`, `max`).
- Capacidad multimodal de entrada: imagen y texto (`image-text-to-text`).
- Investigación web agéntica: búsqueda web y ejecución de código en sandbox JavaScript.
- Coordinación multiagente: varios pares comparten pesos de política, se comunican de forma asíncrona mediante un tablero de mensajes y generalizan zero-shot a K=8 y K=16 pares.
- Soporte de tool calling y uso de herramientas externas (el harness de evaluación de Vals AI emplea herramientas de recuperación externas).
- Razonamiento multi-paso orientado a tareas de investigación legal y financiera.
- Capacidades multilingües: la evaluación del autor cubre inglés y coreano; no hay lista oficial de idiomas.

## Casos de uso

- Investigación web automatizada: el modelo está entrenado específicamente para búsqueda web y ejecución de código en sandbox, por lo que puede resolver consultas complejas con múltiples pasos de recuperación y verificación en un Mac Studio con 256 GB de memoria unificada.
- Investigación legal asistida: en Legal Research Bench v2 de Vals AI alcanza el 55,77 % con un coste de 0,09 USD por tarea, el mejor modelo de pesos abiertos en el momento de la evaluación, lo que lo hace adecuado para pipelines de revisión documental con presupuesto acotado.
- Análisis financiero agéntico: en Finance Agent v2.1 obtiene 63,52 % a 0,06 USD, por encima del modelo base, lo que permite desplegar agentes de análisis de informes financieros con herramientas de recuperación.
- Despliegue local en Apple Silicon: la cuantización de 4 bits cabe en un Mac Studio de 256 GB o 512 GB con `mlx-vlm`, útil para equipos que necesitan inferencia privada sin GPU de centro de datos.
- Orquestación multiagente: escalar de K=1 a K=4 pares a esfuerzo `high` eleva la recompensa media en WANDR de 65,5 % a 80,6 % y reduce la latencia modelada de 97 a 69,3 minutos, por lo que es adecuado para pipelines de investigación paralela.
- Procesamiento de documentos con imagen: al aceptar imagen y texto, puede extraer información de capturas, gráficos o PDF renderizado dentro de flujos de investigación.
- Evaluación de calidad de cuantización: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` permiten comparar KL y top-1 entre las variantes de 3, 4, 6 y 8 bits antes de fijar una versión en producción.

## Benchmarks y rendimiento

Evaluación de la cuantización frente al checkpoint FP8 upstream dequantizado a BF16, sobre WikiText-2, transcripciones de chat formateadas y texto retenido en inglés y coreano (ventanas de 512 tokens):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 334,24 GB | 0,016711 | 0,155292 | 0,024539 | 0,065514 | 95,59 % | 94,27 % | 7/7 |
| MLX-6bit | 258,14 GB | 0,021682 | 0,170458 | 0,026800 | 0,072980 | 94,86 % | 94,46 % | 6/7 |
| **MLX-4bit** | 182,03 GB | 0,075158 | 0,251295 | 0,058282 | 0,128245 | 90,99 % | 91,46 % | 7/7 |
| MLX-3bit | 143,98 GB | 0,185194 | 0,377262 | 0,115682 | 0,226046 | 85,68 % | 87,54 % | 6/7 |

Resultados del modelo base (Hydra 1 Flash, no de esta cuantización):

| Benchmark | Resultado |
|---|---|
| WANDR, agente único K=1 | Mejora de más de 35 puntos porcentuales sobre GLM-5.3-Flash a esfuerzo equivalente; supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste por tarea |
| WANDR, escalado K=1 a K=4 (`high`) | Recompensa media de 65,5 % a 80,6 %; latencia modelada de 97 a 69,3 minutos |
| Vals AI Legal Research Bench v2 | 55,77 % a 0,09 USD (GLM-5.3-Flash: 47,60 % a 0,23 USD); mejor modelo de pesos abiertos a 16 de diciembre de 2026 |
| Vals AI Finance Agent v2.1 | 63,52 % a 0,06 USD (GLM-5.3-Flash: 60,59 % a 0,07 USD) |

No se han publicado resultados de benchmarks del modelo original en MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 182,03 GB de pesos en disco; la carga completa requiere memoria unificada de 256 GB o 512 GB en Mac Studio según el autor. No se dispone de estimación de pico de memoria en inferencia.
- GPU recomendadas: Apple Silicon con memoria unificada de 256 GB o 512 GB (Mac Studio). No cabe en GPU de consumo (RTX 4090, 24 GB) ni en A100/H100 de 80 GB en una sola unidad.
- Opciones de despliegue: `mlx-vlm` desde `main` con soporte `glm5_next`; el harness y CLI de referencia es `perplexityai/hydra` (Rust). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles para esta cuantización. Como referencia del modelo base, el escalado multiagente reduce la latencia modelada de 97 a 69,3 minutos al pasar de K=1 a K=4.
- Formatos alternativos del mismo autor: NVFP4, MLX-8bit, MLX-6bit y MLX-3bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra 1 Flash MLX-4bit (esta ficha) | 321B MoE (8/288 activos) | no disponible | Mean KL 0,128245; Wiki Top-1 90,99 % | MIT | Hugging Face, formato MLX |
| Hydra 1 Flash (upstream FP8) | 321B MoE (8/288 activos) | no disponible | Referencia BF16 de la evaluación; 55,77 % en Legal Research Bench v2 | MIT | Hugging Face, 328,37 GB |
| GLM-5.3-Flash | 321B MoE (8/288 activos) | no disponible | 47,60 % en Legal Research Bench v2; 60,59 % en Finance Agent v2.1 | no disponible | Hugging Face (`zai-org/GLM-5.3-Flash`) |
| Hydra 1 Flash MLX-8bit | 321B MoE (8/288 activos) | no disponible | Mean KL 0,065514; Wiki Top-1 95,59 % | MIT | Hugging Face, 334,24 GB |
| Hydra 1 Flash MLX-3bit | 321B MoE (8/288 activos) | no disponible | Mean KL 0,226046; Wiki Top-1 85,68 % | MIT | Hugging Face, 143,98 GB |

## Limitaciones y advertencias

- La cuantización de 4 bits degrada la fidelidad respecto al checkpoint FP8: el Mean KL pasa de 0,065514 (8 bits) a 0,128245, y el Wiki Top-1 baja de 95,59 % a 90,99 %. El autor advierte que por debajo de 4,5 bpw se verifiquen los prompts propios antes de usar en producción.
- El tamaño de 182 GB exige hardware con memoria unificada de al menos 256 GB; no es desplegable en GPU de consumo ni en aceleradores de 80 GB.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar cargas con ventanas largas.
- No hay lista oficial de idiomas soportados; la evaluación solo cubre inglés y coreano.
- Riesgo de alucinación en tareas de investigación web: el modelo depende de herramientas de búsqueda y sandbox, y su rendimiento en producción dependerá de la calidad del harness y de las fuentes recuperadas.
- El entrenamiento se realizó sin supervisión sobre los mensajes entre agentes, por lo que el comportamiento multiagente puede ser menos predecible que el de un agente único.
- Los resultados de WANDR, Legal Research Bench v2 y Finance Agent v2.1 corresponden al modelo base, no a esta cuantización de 4 bits; no hay evaluación de la cuantización en esas tareas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- Requiere `mlx-vlm` desde `main` con soporte `glm5_next`; versiones publicadas anteriores de la librería pueden no cargar el modelo.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base del upstream: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-8bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Harness y CLI: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Benchmark Legal Research Bench v2 (Vals AI): https://www.vals.ai/benchmarks/legal_research
- Benchmark Finance Agent v2.1 (Vals AI): https://www.vals.ai/benchmarks/fabv2-1
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

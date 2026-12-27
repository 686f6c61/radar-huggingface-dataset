# Xylolabs/hydra-1-flash-MLX-6bit

## Resumen
hydra-1-flash-MLX-6bit es la cuantización a 6 bits en formato MLX de perplexity-ai/hydra-1-flash, un modelo MoE multimodal (image-text-to-text) de 321B parámetros totales post-entrenado a partir de GLM-5.3-Flash mediante RL asíncrono a gran escala orientado a investigación web con agentes. Lo publica Xylolabs, que reduce el checkpoint FP8 original de 328,37 GB a 258,14 GB repartidos en 47 shards safetensors con el layout nativo `glm5_next` de `mlx-vlm`.

El modelo está diseñado para ejecutar tareas de búsqueda e investigación en las que el mismo modelo actúa como agente único o como equipo de agentes (policy weights compartidos, coordinación asíncrona mediante un tablón de mensajes y ejecución de código en sandbox JavaScript). Su relevancia radica en que combina capacidades multimodales (torre de visión) con un esquema de inferencia pensado para Apple Silicon y para despliegues con memoria unificada muy grande.

La ficha corresponde a la variante cuantizada, no al modelo upstream: las especificaciones de contexto y rendimiento agéntico provienen de la model card de Perplexity, mientras que los datos de tamaño de archivo, cuantización y fidelidad respecto al checkpoint original son propios de Xylolabs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), base GLM-5.3-Flash; layout `glm5_next` de mlx-vlm; 288 expertos por capa y 8 activos por token |
| Parámetros totales | 321B |
| Parámetros activos | 8 de 288 expertos por token (número absoluto de parámetros activos: no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 6 bits affine (`group_size=64`, escalas float16) en expertos enrutados del MoE; 8 bits (`group_size=64`) en embeddings, `lm_head`, bloques de atención, expertos compartidos y capas densas 0-2; BF16/F32 en torre de visión, normas, hyper-connections y routers. Otras variantes de cuantización de Xylolabs: MLX-8bit, 4bit, 3bit, GGUF y NVFP4 |
| Idiomas soportados | no disponibles en los metadatos; la evaluación de cuantización usa texto en inglés y coreano |
| Licencia | MIT (con atribución en NOTICE), coincidente con perplexity-ai/hydra-1-flash |
| Formato de pesos | safetensors, 47 shards, librería `mlx`, tamaño del repo 258,2 GB |

## Arquitectura y entrenamiento
El modelo upstream es un MoE de 321B parámetros con 288 expertos por capa y 8 expertos activos por token, derivado de GLM-5.3-Flash. Los pesos que distribuye la orginal son FP8-GPTQ fusionados. El post-entrenamiento se hizo exclusivamente por refuerzo (RL puro), sin supervisión sobre los mensajes entre agentes: LoRA de rango 32, CISPO con centrado top-k de scores, entrenamiento con esfuerzo variable (low/high/max reasoning effort) y modelado de coste que penaliza la latencia del camino crítico y el coste de herramientas. El alcance fue de unos 212B tokens entrenados en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante aproximadamente 5 días.

La cuantización de Xylolabs mantiene en mayor precisión las partes críticas para el rendimiento: solo los expertos enrutados bajan a 6 bits, mientras que atención, expertos compartidos, capas densas 0-2 y embeddings se quedan en 8 bits, y la torre de visión, las normas, las hyper-connections y los routers se mantienen en BF16/F32. Ese reparto busca acotar la divergencia KL respecto al checkpoint FP8 de referencia sin renunciar a la reducción de peso.

## Capacidades
- Generación de texto y razonamiento con niveles de esfuerzo configurables (low, high, max en Hydra; low/medium/high para modelos Claude en las comparaciones).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión incluida en el checkpoint.
- Agente único y multiagente: los pares comparten pesos de política, ejecutan búsquedas web y código en un sandbox JavaScript y se coordinan de forma asíncrona mediante un tablón de mensajes compartido.
- Escalado del equipo de agentes de K=1 a K=4, con generalización zero-shot a K=8 y K=16 según la model card upstream.
- Tool calling y ejecución de código dentro del harness de Perplexity (github.com/perplexityai/hydra).
- Investigación web y legal/financiera evaluada por Vals AI con harnesses externos.
- Soporte multilingüe: no disponible como lista explícita; la evaluación de cuantización emplea inglés y coreano.

## Casos de uso
- Investigación web automatizada con agentes: desplegar el modelo con el harness de Perplexity para crear equipos de agentes que compartan pesos, busquen en la web y coordinen hallazgos; la mejora de K=1 a K=4 en WANDR (65,5% a 80,6% de recompensa media a esfuerzo alto) indica cuándo compensa escalar.
- Investigación legal asistida: alimentar el modelo con documentos y herramientas de recuperación, como en las evaluaciones de Vals AI Legal Research Bench v2, para reducir el tiempo de búsqueda y síntesis de fuentes.
- Agentes financieros: análisis de datos con código en sandbox JavaScript y herramientas de recuperación, siguiendo el patrón de Finance Agent v2.1.
- Análisis de documentos con imagen: capturas, PDF escaneados y tablas extraídas de imágenes combinados con razonamiento textual, aprovechando la torre de visión integrada.
- Inferencia local en Apple Silicon de gran memoria: uso con `mlx-vlm` en un Mac con 512 GB de memoria unificada o mediante tensor parallel sobre dos Macs de 192 GB o 256 GB, para entornos donde no hay GPU NVIDIA.
- Evaluación de fidelidad de cuantizaciones: servir como referencia 6-bit frente a las variantes MLX-8bit, 4bit y 3bit de Xylolabs para decidir el compromiso memoria/calidad (Mean KL de 0,073 frente a 0,066 en 8 bits y 0,128 en 4 bits).
- Prototipado de pipelines multimodal con tool calling: integrar el modelo en flujos de agentes de código que necesiten alternar texto, imagen y ejecución de herramientas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de evaluación estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card upstream solo presenta resultados en WANDR (recompensa media frente a modelos Claude) y evaluaciones de Vals AI en forma de gráficos, sin cifras tabuladas más allá de las citadas.

Los únicos datos numéricos disponibles son los de fidelidad de la cuantización de Xylolabs frente al checkpoint FP8 desnormalizado a BF16:

| Cuantización | Tamaño | Wiki KL | Chat KL | Held KL | Mean KL | Wiki Top-1 | Held Top-1 | Question Check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 334,24 GB | 0,016711 | 0,155292 | 0,024539 | 0,065514 | 95,59% | 94,27% | 7/7 |
| Xylolabs MLX-6bit | 258,14 GB | 0,021682 | 0,170458 | 0,026800 | 0,072980 | 94,86% | 94,46% | 6/7 |
| Xylolabs MLX-4bit | 182,03 GB | 0,075158 | 0,251295 | 0,058282 | 0,128245 | 90,99% | 91,46% | 7/7 |
| Xylolabs MLX-3bit | 143,98 GB | 0,185194 | 0,377262 | 0,115682 | 0,226046 | 85,68% | 87,54% | 6/7 |

## Requisitos de hardware
- Memoria: el checkpoint ocupa 258,14 GB en disco, por lo que la inferencia requiere al menos ese volumen en memoria unificada o repartido; la model card recomienda un Mac con 512 GB de memoria unificada o dos Macs de 192 GB o 256 GB cada uno.
- GPU NVIDIA: no es el objetivo de esta variante MLX; para entornos NVIDIA existen las variantes GGUF y NVFP4 del mismo autor.
- GPU de consumo: no cabe en RTX 4090 ni en ninguna GPU de consumo individual (258 GB de pesos).
- Opciones de despliegue: `mlx-vlm` desde `main` con soporte `glm5_next` para esta variante; GGUF y NVFP4 para otros backends. vLLM, Ollama o TGI no están documentados para este formato.
- Latencia y throughput: no disponibles. Como referencia de la carga de trabajo, la model card upstream cita una latencia modelada de 97 minutos con K=1 y 69,3 minutos con K=4 en tareas WANDR de esfuerzo alto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| perplexity-ai/hydra-1-flash (FP8) | 321B (MoE, 8/288 expertos) | no disponible | Referencia de las cuantizaciones; WANDR y Vals AI | MIT | Hugging Face |
| Xylolabs MLX-8bit | 321B | no disponible | Mean KL 0,0655; Wiki Top-1 95,59%; 7/7 question check | MIT | Hugging Face |
| Xylolabs MLX-6bit (este) | 321B | no disponible | Mean KL 0,0730; Wiki Top-1 94,86%; 6/7 question check | MIT | Hugging Face |
| Xylolabs MLX-4bit | 321B | no disponible | Mean KL 0,1282; Wiki Top-1 90,99%; 7/7 question check | MIT | Hugging Face |
| zai-org/GLM-5.3-Flash (base) | 321B (MoE, 8/288 expertos) | no disponible | Referencia base de Hydra; Hydra la supera en más de 35 puntos porcentuales de recompensa en WANDR a igual esfuerzo | no disponible | Hugging Face |

Frente a otros modelos de agente de Perplexity/Anthropic citados en la model card (Claude Sonnet 5.5, Claude Opus 5.5, GPT-6.2 Sol), Hydra-1-Flash supera a Sonnet 5.5 y empata con Opus 5.5 a menor coste por tarea en WANDR, según el autor; no se dispone de cifras desglosadas.

## Limitaciones y advertencias
- Es una cuantización agresiva a 6 bits: la KL media sube de 0,0655 a 0,0730 respecto a 8 bits y el question check baja de 7/7 a 6/7. La diferencia es pequeña pero no nula; para entornos sensibles a la fidelidad conviene usar la variante 8bit.
- El tamaño de 258 GB limita el despliegue a Macs de memoria unificada muy alta o nodos multi-Mac; no es viable en GPU de consumo ni en servidores modestos.
- La evaluación de cuantización se hizo sobre WikiText-2, transcripciones de chat y texto en inglés y coreano con ventanas de 512 tokens; no cubre tareas agénticas o multimodales, por lo que el impacto de la cuantización en esos escenarios está sin medir.
- El modelo se entrenó con RL puro centrado en investigación web y agentes: el rendimiento en tareas de código general, matemáticas o conversación abierta no está documentado.
- La longitud de contexto y el listado de idiomas no aparecen en la información disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Los routers y las hyper-connections se mantienen en BF16/F32 por sensibilidad, pero la cuantización de los expertos enrutados puede afectar a la coherencia en prompts largos o de dominio especializado.
- Se recomienda consultar el NOTICE para cumplir la atribución exigida por la licencia MIT.
- Riesgo de alucinación en tareas de investigación web: aunque el entrenamiento con herramientas busca mitigarlo, el uso en producción requiere verificación de fuentes externas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo base del upstream: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-8bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/hydra-1-flash-mlx-6bit/
- mlx-vlm (fork de Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Harness y CLI de Hydra: https://github.com/perplexityai/hydra
- Informe técnico de Hydra: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit/blob/main/NOTICE

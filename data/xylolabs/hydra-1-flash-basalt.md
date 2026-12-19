# Xylolabs/hydra-1-flash-Basalt

## Resumen

hydra-1-flash-Basalt es una cuantización en formato Basalt v8 del modelo perplexity-ai/hydra-1-flash, publicada por Xylolabs para estaciones de trabajo con GPU NVIDIA Blackwell (sm_120/sm_121). El modelo base es un MoE de 321.000 millones de parámetros totales con 8 de 288 expertos activos por token, post-entrenado mediante RL puro a partir de GLM-5.3-Flash para investigación web en modo agente único y multiagente.

Los paquetes Basalt empaquetan cada variante en un único fichero que incluye el drafter MTP de la capa 45 en cuantización IQ4_XS y el codificador de visión en BF16 (mmproj-BF16.gguf), de modo que el despliegue cubre texto, imagen y decodificación especulativa sin ficheros adicionales. El pipeline declarado es image-text-to-text y la licencia es MIT, igual que el modelo base.

Su relevancia radica en que ofrece el modelo en tamaños manejables (desde 107,66 GB en IQ2_XXS hasta 186,35 GB en NVFP4) con métricas de divergencia KL frente al checkpoint FP8 original, lo que permite elegir el compromiso precisión/memoria con datos medidos en lugar de estimaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (288 expertos por capa, 8 activos por token), derivada de GLM-5.3-Flash |
| Parametros totales | 321B |
| Parametros activos | 8 de 288 expertos por token (número absoluto de parámetros activos no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Basalt v8 (NVFP4, IQ3_XXS, IQ2_XXS); otros formatos publicados: GGUF, NVFP4, MLX 8/6/4/3-bit, Strata |
| Idiomas soportados | No disponible |
| Licencia | MIT (con atribución en NOTICE) |
| Formato de pesos | Basalt v8 (.basalt, fichero único); pesos base en FP8-GPTQ fusionados |
| Modelo base | perplexity-ai/hydra-1-flash (commit 0932da0b0130) |
| Pipeline | image-text-to-text |
| Tamano del repo | 835,4 GB |
| Hardware objetivo | NVIDIA Blackwell sm_120/sm_121 |

## Arquitectura y entrenamiento

El modelo base es un MoE de 321B parámetros con 288 expertos por capa y 8 activos por token, post-entrenado desde zai-org/GLM-5.3-Flash. El post-entrenamiento es RL puro: LoRA de rango 32, CISPO con centrado top-k de scores, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica más coste de herramientas. No hay supervisión sobre los mensajes entre agentes. El entrenamiento abarcó unos 212.000 millones de tokens en 12.000 sandboxes sobre 1.000 GPU NVIDIA GB300 durante aproximadamente 5 días.

Los pesos del modelo base están en FP8-GPTQ fusionado. La variante Basalt v8 los reempaqueta en un único fichero con ensanchamiento sin pérdida a FP32 de los tensores de pool en BF16, e incorpora el drafter MTP de la capa 45 en IQ4_XS y el codificador de visión en BF16. El servidor `basalt serve` permite activar la decodificación especulativa con `--spec 2` y la entrada de imagen con `--vision`.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Investigación web en modo agente único y multiagente: los peers comparten pesos de política, ejecutan búsquedas web y código en un sandbox JavaScript y se coordinan de forma asíncrona mediante un tablón de mensajes compartido.
- Escalado de equipo de K=1 a K=4 con generalización zero-shot a K=8 y K=16.
- Entrada de imagen mediante el codificador de visión BF16 incluido en el paquete.
- Decodificación especulativa con drafter MTP de la capa 45 (aceptación de borrador del 79,9% en las pruebas publicadas).
- Ejecución de código en sandbox JavaScript y uso de herramientas de búsqueda.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación legal automatizada: el modelo alcanza el 55,77% en Legal Research Bench v2 de Vals AI con un coste de 0,09 USD por tarea, el mejor modelo de pesos abiertos en ese benchmark a 16 de diciembre de 2026, por lo que es adecuado para pipelines de revisión documental y búsqueda jurídica con recuperación externa.
- Análisis financiero con agentes: en Finance Agent v2.1 obtiene 63,52% a 0,06 USD por tarea frente al 60,59% a 0,07 USD del modelo base, lo que lo hace apto para flujos de extracción y verificación de datos financieros con herramientas.
- Investigación web multiagente: el entrenamiento con K=4 peers eleva la recompensa media del 65,5% al 80,6% y reduce la latencia modelada de 97 a 69,3 minutos, útil para tareas de recopilación y síntesis de información distribuida en paralelo.
- Despliegue en estación de trabajo Blackwell: con `Hydra-1-Flash-IQ2_XXS.basalt` (107,66 GB) el modelo cabe en una DGX Spark GB10 y rinde 14,7 tok/s en modo simple y 19,1 tok/s con `--spec 2`, adecuado para prototipado local con memoria limitada.
- Asistente multimodal con imagen: el paquete incluye el codificador de visión BF16 y el flag `--vision`, por lo que puede procesar capturas, documentos escaneados o gráficos junto con texto en un único fichero servido por `basalt serve`.
- Evaluación de compromiso precisión/memoria: las métricas KL por variante (0,132640 de media en NVFP4 frente a 0,443458 en IQ2_XXS) permiten seleccionar el checkpoint según la VRAM disponible en producción sin reentrenar.

## Benchmarks y rendimiento

Métricas de divergencia KL de los expertos enrutados frente al checkpoint FP8 original, medidas en WikiText-2, chat y texto reservado con ventanas de 512 tokens:

| Fichero | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| `Hydra-1-Flash-NVFP4.basalt` | 186,35 GB | 0,071948 | 0,270599 | 0,055372 | 0,132640 | 6/7 (7/7 W4A4) |
| `Hydra-1-Flash-IQ3_XXS.basalt` | 126,17 GB | 0,283040 | 0,526847 | 0,175156 | 0,328347 | 7/7 |
| `Hydra-1-Flash-IQ2_XXS.basalt` | 107,66 GB | 0,447519 | 0,608439 | 0,274416 | 0,443458 | 7/7 |

Rendimiento en NVIDIA DGX Spark (Blackwell GB10, sm_121): 7/7 prompts greedy correctos con `Hydra-1-Flash-IQ2_XXS.basalt`, 14,7 tok/s en modo simple y 19,1 tok/s con `--spec 2` (drafter MTP de la capa 45, 79,9% de aceptación de borrador).

Resultados del modelo base: en WANDR, Hydra (K=1) supera a GLM-5.3-Flash en más de 35 puntos porcentuales con el mismo esfuerzo, supera a Claude Sonnet 5.5 y empata con Claude Opus 5.5 a menor coste por tarea. En Legal Research Bench v2 de Vals AI obtiene 55,77% a 0,09 USD frente a 47,60% a 0,23 USD del modelo base; en Finance Agent v2.1, 63,52% a 0,06 USD frente a 60,59% a 0,07 USD.

## Requisitos de hardware

- VRAM estimada: entre 107,66 GB (IQ2_XXS) y 186,35 GB (NVFP4) para los pesos; el repo completo ocupa 835,4 GB.
- GPU recomendadas: NVIDIA Blackwell sm_120/sm_121 (DGX Spark GB10 validada con sm_121). No hay datos de funcionamiento en sm_90 ni en generaciones anteriores.
- GPU de consumo: no disponible; los tamaños mínimos publicados (107,66 GB) superan la VRAM de cualquier GPU de consumo actual.
- Despliegue: `basalt serve <fichero>.basalt`, con `--spec 2` para decodificación especulativa y `--vision` para imagen. Formatos alternativos publicados: GGUF, NVFP4, MLX 8/6/4/3-bit y Strata.
- Throughput: 14,7 tok/s simple y 19,1 tok/s con `--spec 2` en DGX Spark GB10 con IQ2_XXS. Latencia en otras configuraciones: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hydra-1-flash-Basalt | 321B MoE (8/288 activos) | No disponible | KL medio 0,133 (NVFP4) a 0,443 (IQ2_XXS) frente a FP8 | MIT | Hugging Face, formatos Basalt/GGUF/NVFP4/MLX/Strata |
| perplexity-ai/hydra-1-flash | 321B MoE (8/288 activos) | No disponible | 55,77% Legal Research Bench v2; 63,52% Finance Agent v2.1 | MIT | Hugging Face, FP8-GPTQ |
| zai-org/GLM-5.3-Flash | No disponible | No disponible | 47,60% Legal Research Bench v2; 60,59% Finance Agent v2.1 | No disponible | Hugging Face |
| Claude Opus 5.5 / Sonnet 5.5 | No disponible | No disponible | Hydra empata con Opus 5.5 a menor coste; supera a Sonnet 5.5 en WANDR | Propietaria | API |

## Limitaciones y advertencias

- Las variantes IQ3_XXS e IQ2_XXS están por debajo de 4,5 bits por peso y están declaradas para entornos con memoria limitada; el KL medio de IQ2_XXS (0,443) es más de tres veces el de NVFP4 (0,133).
- El formato Basalt requiere GPU NVIDIA Blackwell (sm_120/sm_121); no hay evidencia publicada de funcionamiento en otras arquitecturas.
- La variante NVFP4 obtuvo 6/7 respuestas correctas en las pruebas greedy, frente a 7/7 de las variantes IQ.
- El modelo está entrenado con RL para investigación web y coordinación multiagente; el rendimiento fuera de ese dominio no está documentado en la información disponible.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- Longitud de contexto e idiomas soportados no están documentados, lo que impide garantizar el comportamiento en conversaciones largas o en idiomas distintos del inglés.
- La licencia MIT permite uso comercial, pero exige mantener la atribución indicada en NOTICE.
- El tamaño del repo (835,4 GB) implica un coste de almacenamiento y descarga considerable si se quieren todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-Basalt
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Variante GGUF: https://huggingface.co/Xylolabs/hydra-1-flash-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/hydra-1-flash-NVFP4
- Variante MLX-8bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/hydra-1-flash-MLX-3bit
- Variante Strata: https://huggingface.co/Xylolabs/hydra-1-flash-Strata-tt-model
- Servidor basalt: https://github.com/jesdga95/basalt
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Harness y CLI de Hydra: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Benchmark Legal Research Bench v2 (Vals AI): https://www.vals.ai/benchmarks/legal_research
- Benchmark Finance Agent v2.1 (Vals AI): https://www.vals.ai/benchmarks/fabv2-1

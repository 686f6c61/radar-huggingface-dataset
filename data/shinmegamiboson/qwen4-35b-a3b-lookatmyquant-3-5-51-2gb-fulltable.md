# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-51.2GB-FullTable

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-3.5-51.2GB-FullTable es un checkpoint cuantizado y empaquetado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario shinmegamiboson bajo el marco de trabajo LookAtMyQuant. No se trata de un modelo nuevo entrenado desde cero, sino de una reempaquetación orientada a inferencia con huella de memoria extremadamente baja: el checkpoint permite ejecutar un modelo MoE de 35B parámetros totales con un pico de RAM de 3,5 GB, apoyándose en streaming desde disco flash. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) de Qwen, con 35B parámetros totales y aproximadamente 3B activos por token, según se deduce del sufijo A3B.

La propuesta técnica central es el particionado del checkpoint en pesos calientes residentes en memoria (2,79 GB), una caché LRU de 256 MB para expertos fríos y una tabla n-gram compartida de 40,96 GB en BF16 que se lee desde disco sin ocupar RAM adicional. El autor reporta métricas de calidad sobre el conjunto de evaluación `xhigh` de 1.419 completaciones, con un 84,41% de coincidencia respecto al checkpoint de referencia de 11,8 GB, y resultados como 96,33% en AIME 2025, 86,03% en GPQA Diamond y 70,86% en LiveCodeBench v6.

Es relevante ahora porque demuestra una vía práctica para desplegar modelos MoE de gran tamaño en hardware con memoria muy limitada, incluyendo Apple Silicon vía MLX y GPUs NVIDIA vía CUDA, a costa de un throughput bajo (2,0-2,5 tokens/s en H100) y de una dependencia fuerte de la herramienta lookatmyquant (versión >= 0.6.2). El repositorio tiene 13,0 GB, 0 descargas y 0 likes en el momento de la consulta, y la licencia no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), modelo base Qwen/Qwen4-35B-A3B |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (según sufijo A3B del modelo base; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Empaquetado propietario LookAtMyQuant con tablas dispersas en BF16 de 16 bits; modos de router `stock`, `balanced` y `fast` |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | Checkpoint empaquetado `qwen4-packed-1-split` para la librería `trellis` / `lookatmyquant`; tablas n-gram en BF16 |
| Tamano del repo | 13,0 GB |
| Tamano total en disco (con tabla n-gram) | 54,01 GB |
| Pico de RAM reportado | 3,50 GB (2,79 GB pesos calientes + 256 MB caché LRU + ~0,45 GB KV cache y overhead) |
| Libreria requerida | lookatmyquant >= 0.6.2 |
| Backends | MLX (Apple Silicon) y CUDA (NVIDIA) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parámetros totales y aproximadamente 3B activos por token. Esta ficha no cubre el entrenamiento original de Qwen4-35B-A3B, sino el proceso de cuantización y empaquetado realizado por shinmegamiboson. El checkpoint se construye a partir de los pesos verificados de LookAtMyQuant v3 11.8 GB FullTable, manteniendo ambas tablas dispersas intactas en BF16 de 16 bits sobre disco: una tabla de embedding de tokens de entrada de 1,02 GB que se transmite con 0 MB de RAM, y una tabla n-gram compartida de capa 1 de 40,96 GB alojada en el repositorio auxiliar Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16.

La innovación técnica principal es la división del checkpoint en tres niveles: pesos calientes residentes (capas densas, cabeza de salida, routers conmutables y los 644 expertos enrutados más solicitados, 2,79 GB), una caché LRU de 256 MB para expertos fríos, y streaming desde disco flash para el resto. El autor ofrece tres modos de router con distinto equilibrio entre tasa de acierto en RAM+LRU, lectura de flash por token y divergencia KL respecto al modelo de referencia: `stock` (38,9% de acierto, 195,4 MB/token, KL 0,0176), `balanced` (60,5%, 128,0 MB/token, KL 0,0400) y `fast` (76,4%, 78,1 MB/token, KL 0,0470). No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento matemático de competición: el autor reporta 96,33% en AIME 2025 sobre el conjunto `xhigh`.
- Razonamiento científico de nivel graduado: 86,03% en GPQA Diamond según el autor.
- Generación de código: 70,86% en LiveCodeBench v6 según el autor.
- Conocimiento factual de entidades raras: 25,56% en PopQA y KL factual de cola larga de 0,7426 en held-out, según el autor.
- Ejecución en Apple Silicon (MLX) y NVIDIA CUDA mediante la CLI `lamq`.
- Modos de router conmutables (`stock`, `balanced`, `fast`) para ajustar el equilibrio precisión/velocidad.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Inferencia de un MoE de 35B en equipos con poca RAM: el checkpoint permite ejecutar el modelo con un pico de 3,5 GB de RAM en Apple Silicon o en una GPU NVIDIA con 3,28 GB de VRAM asignada, leyendo el resto desde disco flash. Adecuado para estaciones de trabajo con SSD rápido y memoria limitada.
- Prototipado y evaluación de razonamiento matemático: con 96,33% reportado en AIME 2025 en modo `stock`, sirve para probar pipelines de resolución de problemas paso a paso sin necesidad de hardware de datacenter.
- Investigación sobre cuantización y streaming de pesos: el repositorio documenta tasas de acierto de caché, lecturas de flash por token y divergencia KL por modo de router, lo que lo convierte en un banco de pruebas para estudiar el compromiso precisión/memoria en MoE.
- Despliegue en portátiles Apple Silicon: la integración con MLX permite ejecutar el modelo en un Mac con memoria unificada, usando el modo `fast` para priorizar velocidad (2,5 tokens/s en H100, previsiblemente menor en portátil).
- Generación de código asistida en entornos con GPU de gama consumer: con 70,86% en LiveCodeBench v6, puede usarse para autocompletado o revisión de código, aceptando el coste de latencia del streaming desde disco.
- Evaluación comparativa de checkpoints cuantizados: al existir variantes de 11,8 GB, 17,1 GB y 51,2 GB del mismo modelo base, permite medir el impacto de la compresión en tareas concretas (PopQA, GPQA, AIME) antes de elegir una variante para producción.
- Docencia y demostraciones de arquitecturas MoE: el bajo requisito de memoria facilita mostrar el funcionamiento interno de routers y expertos en un aula o laboratorio con hardware modesto.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto `xhigh` de 1.419 completaciones, en modo `stock`, comparados con el checkpoint de referencia LookAtMyQuant-11.8GB-FullTable (coincidencia global del 84,41%):

| Benchmark | Resultado reportado |
|---|---|
| AIME 2025 | 96,33% |
| GPQA Diamond | 86,03% |
| LiveCodeBench v6 | 70,86% |
| PopQA (entidades raras) | 25,56% |
| KL factual de cola larga (held-out) | 0,7426 |

Rendimiento de inferencia verificado en NVIDIA H100 con lookatmyquant v0.6.2:

| Modo de router | Acierto RAM+LRU (%) | Lectura flash por token (MB) | KL thinking (nats/tok) | VRAM pico H100 (GB) | Decode H100 (tokens/s) |
|---|---:|---:|---:|---:|---:|
| `stock` | 38,9 | 195,4 | 0,0176 | 3,28 | 2,0 |
| `balanced` | 60,5 | 128,0 | 0,0400 | 3,28 | 2,4 |
| `fast` | 76,4 | 78,1 | 0,0470 | 3,28 | 2,5 |

No se han publicado resultados de benchmarks independientes del autor en la información disponible.

## Requisitos de hardware

- VRAM/RAM pico: 3,50 GB de RAM en total (2,79 GB de pesos calientes + 256 MB de caché LRU + ~0,45 GB de KV cache y overhead). En H100, el autor reporta 3,28 GB de VRAM asignada.
- Almacenamiento: 54,01 GB en disco (13,0 GB del repo principal más la tabla n-gram compartida de 40,96 GB, descargada y cacheada una sola vez).
- GPU recomendadas: NVIDIA H100 (mediciones oficiales del autor); cualquier GPU CUDA compatible con lookatmyquant >= 0.6.2. En Apple Silicon, se usa la ruta MLX.
- GPU consumer: cabe en GPUs con al menos ~3,5 GB de memoria disponible, aunque el rendimiento dependerá de la velocidad del SSD y del ancho de banda de memoria. No se han publicado mediciones en RTX 4090 ni en GPUs de gama media.
- Opciones de despliegue: CLI `lamq` (lookatmyquant) en modos MLX y CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,0 tokens/s en modo `stock`, 2,4 en `balanced` y 2,5 en `fast`, medidos en H100. El cuello de botella es la lectura de flash por token (78-195 MB/token según modo), por lo que un SSD más rápido mejora el throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Memoria de inferencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Qwen4-35B-A3B LookAtMyQuant 51.2GB) | 35B totales, ~3B activos | no disponible | no disponible | 3,5 GB RAM + 51,2 GB flash | Requiere lookatmyquant >= 0.6.2; 2,0-2,5 tokens/s en H100 |
| Qwen4-35B-A3B-LookAtMyQuant-11.8GB-FullTable | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Referencia de calidad del autor; base del empaquetado |
| Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB | 35B totales, ~3B activos | no disponible | no disponible | 3,5 GB RAM | Variante compacta de 19,93 GB de descarga |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, ~3B activos | no disponible | no disponible | no disponible | Pesos originales sin empaquetar |

No se dispone de datos de benchmarks independientes ni de especificaciones del modelo base (contexto, licencia) en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo autor.

## Limitaciones y advertencias

- Dependencia estricta de la herramienta lookatmyquant >= 0.6.2; no es compatible con stacks estándar como vLLM, llama.cpp, Ollama o TGI.
- Throughput muy bajo: 2,0-2,5 tokens/s en H100, con lecturas de disco de 78-195 MB por token. No apto para aplicaciones interactivas de baja latencia ni para serving de alta concurrencia.
- Requiere almacenamiento flash rápido (SSD NVMe); un disco lento degradará aún más el rendimiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de las métricas reportadas por el autor.
- Idiomas soportados: solo inglés según la model card; no se documenta soporte multilingüe.
- Licencia no disponible: no se puede confirmar el uso comercial permitido. Verificar antes de cualquier despliegue en producción.
- Riesgo de alucinación inherente al modelo base; el modo `fast` incrementa la divergencia KL (0,0470 frente a 0,0176 en `stock`), lo que puede degradar la fidelidad factual.
- El rendimiento en PopQA es bajo (25,56%), lo que sugiere debilidad en conocimiento de entidades poco frecuentes.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no asumir su disponibilidad.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificar el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-51.2GB-FullTable
- Checkpoint de referencia 11.8 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.8GB-FullTable
- Tabla n-gram BF16 compartida: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16
- Variante compacta 17.1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-17.1GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la herramienta lookatmyquant: https://github.com/ShinMegamiBoson/lookatmyquant

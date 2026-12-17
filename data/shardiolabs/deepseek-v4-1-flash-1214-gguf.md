# shardiolabs/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-GGUF es una cuantización en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario shardiolabs en Hugging Face. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 763,2B parámetros totales: un backbone MoE de 384 expertos (551,9B parámetros) más 196,6B parámetros correspondientes a tablas de búsqueda n-gram denominadas Engram. La versión cuantizada está diseñada específicamente para ejecutarse en nodos con memoria unificada de 128 GB (1× NVIDIA GB10) y en configuraciones más pequeñas de 16–80 GiB mediante caché LRU de expertos MoE.

Esta ficha describe la cuantización GGUF, no el modelo original. El autor ofrece dos variantes principales: Spark-110G-v2 (110,45 GiB de backbone más 103,00 GiB de Engram en NVMe) y Spark-110G. La cuantización emplea una mezcla agresiva de formatos (IQ1_S, IQ2_XXS, Q4_K, Q5_K, Q6_K, BF16 y F32 según el tipo de tensor) calibrada con una matriz de importancia de 792 chunks bajo licencia MIT. El contexto nativo del modelo base es de 1M tokens y la licencia es MIT.

La relevancia de esta publicación radica en que permite ejecutar un modelo de 763B parámetros en hardware de consumo profesional (GB10 con 128 GB de memoria unificada) mediante técnicas de cuantización extrema de los expertos enrutados y streaming perezoso de las tablas Engram desde NVMe, manteniendo un rendimiento competitivo en tareas de razonamiento matemático, código y uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con backbone de 384 expertos y tablas Engram n-gram |
| Parametros totales | 763,2B (551,9B backbone MoE + 196,6B Engram); metadatos Hub: 196.613.849.600 |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens nativo (configurado a 131.072 en los ejemplos de uso) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, Q4_K, Q5_K, Q6_K, IQ4_NL (Engram), BF16, F32 (según tensor) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (multishard, 9 archivos) + shard Engram separado |
| Tamano del repo | 349,5 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Descargas | 24.772 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 384 expertos enrutados por capa, más expertos compartidos (shared experts). La innovación principal es la incorporación de tablas de búsqueda n-gram llamadas Engram, que constituyen 196,6B parámetros adicionales al backbone MoE. Estas tablas se almacenan en un shard GGUF independiente (DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL.gguf) y se cargan de forma perezosa desde NVMe mediante el flag `--ple` y `--lazy-mode on`, lo que permite reducir la huella en memoria unificada.

La cuantización se realizó con llama.cpp 1.1.1-dev (commit 0da2b84) a partir de pesos sin pérdida BF16+MXFP4, usando una matriz de importancia de calibración de 792 chunks con licencia MIT. La asignación de cuantización es granular: los pesos no-MoE (6,03 GiB en total) usan Q6_K para embeddings, output y engram_kv; Q6_K/Q5_K/Q4_K para atención según la capa; Q6_K/Q5_K para expertos compartidos; BF16 para indexer y compresor; y F32 para normas, routers, gates, biases y matrices de hiperconexión. Los 384 expertos enrutados (104,41 GiB) usan IQ2_XXS en las capas 19–39 y IQ1_S en el resto (99 tensores). El shard Engram usa IQ4_NL.

El autor no proporciona detalles sobre los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO), ya que esta ficha documenta la cuantización, no el entrenamiento del modelo base.

## Capacidades

- Generación de texto y razonamiento de propósito general con contexto nativo de 1M tokens.
- Razonamiento matemático avanzado: el autor reporta un 96,67% en AIME 2025 y un 93,94% en HMMT Feb 2026 con effort=50.
- Generación de código: 97,0% en HumanEval-164 (100% en casos no truncados).
- Uso de herramientas y function calling: 30/30 (100%) en Tools-30 con C4 y temperatura 0.
- Razonamiento multi-paso y modo de razonamiento configurable (`--reasoning-format auto`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo de decodificación especulativa mediante un draft model opcional (DSpark Q8_0, k=3).
- Caché LRU de expertos MoE para ejecución en nodos con menos de 128 GiB de memoria unificada.

## Casos de uso

- Inferencia local de un modelo de 763B parámetros en un nodo GB10 de 128 GB: el modelo cabe íntegramente en memoria unificada en configuración 4×32k Q8_0, con 3,5–4,1 GiB libres, lo que permite desplegar un modelo de frontera en hardware de escritorio profesional sin infraestructura de datacenter.
- Atención al cliente con contexto largo: el contexto nativo de 1M tokens (configurado a 131.072 en los ejemplos) permite gestionar conversaciones multi-turno con historiales extensos, documentos adjuntos o bases de conocimiento inyectadas sin truncamiento agresivo.
- Generación de código en pipelines de CI/CD: con un 97,0% en HumanEval y soporte de tool calling, el modelo puede integrarse como generador de parches, revisión de código o generación de tests en flujos automatizados.
- Razonamiento matemático en entornos de investigación: los resultados de 96,67% en AIME 2025 y 93,94% en HMMT Feb 2026 lo hacen adecuado para asistencia en demostraciones, verificación de cálculos y resolución de problemas competitivos en local.
- Agentes autónomos multi-paso: el soporte de tool calling (100% en Tools-30) y el modo de razonamiento configurable permiten construir agentes que planifican, invocan herramientas y verifican resultados en bucles multi-paso.
- Despliegue en nodos de 64 GB con caché LRU de expertos: la variante Spark-110G-v2 con `--moe-cache-mib 44000` y `--cpu-moe` permite ejecutar el modelo en nodos de 64 GiB con 14,42 tok/s en caliente, habilitando inferencia de un modelo de 763B en GPUs de gama alta de consumo.
- Decodificación especulativa para reducir latencia: con el draft model DSpark Q8_0 (k=3) se alcanzan 26,50 tok/s en caliente en 128 GB y 17,57 tok/s en 64 GB, útil en aplicaciones interactivas donde la latencia percibida es crítica.

## Benchmarks y rendimiento

Resultados reportados por el autor en 1× NVIDIA GB10 con llama.cpp 1.1.1-dev (0da2b84), comparando v1 y v2 de la cuantización Spark-110G:

| Metrica | Spark-110G v1 (110,54 GiB) | Spark-110G-v2 (110,45 GiB) |
|---|---:|---:|
| 128 GiB Full GPU (4×32k Q8_0), C1 | 18,0 tok/s | 22,74 (256t) / 19,34 (512t) tok/s |
| 128 GiB Full GPU, C4 agregado | 47,0 tok/s | 53,56 tok/s |
| 128 GiB + DSpark Q8_0 (k=3), warm/peak | 23,87 / 28,46 tok/s | 26,50 / 31,07 tok/s |
| 64 GiB + DSpark Q8_0 (k=3), warm/peak | 15,96 / 17,60 tok/s | 17,57 / 19,95 tok/s |
| 64 GiB Plain, warm | 12,78 tok/s | 14,42 tok/s |
| WikiText-2 PPL (64×512) | 5,0153 ± 0,0915 | 4,9244 ± 0,0889 |
| Tools-30 (C4, temp=0) | 30/30 (100,0%) | 30/30 (100,0%) |
| GSM8K-250 (C4, temp=0) | 243/250 (97,2%, 1 trunc) | 243/250 (97,2%, 0 trunc) |
| HumanEval-164 (C4, temp=0) | 154/164 (93,9%) | 159/164 (97,0%, 100% non-trunc) |
| AIME 2025 (30 items, effort=50) | 29/30 (96,67%) | 29/30 (96,67%, 0 trunc) |
| HMMT Feb 2026 (33 items, effort=50) | 28/33 (84,85%) | 31/33 (93,94%, 96,88% excl. 1 timeout) |

Tiempo de arranque en 128 GiB Full GPU: 17,8 s en v1 y 15,0 s en v2.

## Requisitos de hardware

- VRAM/memoria unificada para inferencia: 111,65 GiB en GPU en configuración 128 GiB Full GPU (4×32k Q8_0), con 3,5–4,1 GiB libres. Con DSpark Q8_0 (k=3) en 128 GiB: 101,34 GiB en GPU.
- En nodo de 64 GiB: 52,52 GiB en GPU con DSpark Q8_0 (k=3) y `--moe-cache-mib 36000`; 51,37 GiB en GPU en modo Plain con `--moe-cache-mib 44000`.
- Shard Engram: 103,00 GiB en NVMe, cargado de forma perezosa con `--lazy-mode on`.
- GPU recomendada: 1× NVIDIA GB10 con 128 GB de memoria unificada para la configuración completa. El autor menciona soporte para nodos de 64 GB y de 16–80 GiB mediante caché LRU de expertos MoE.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) por el tamaño del modelo; requiere memoria unificada o nodos con al menos 64 GiB.
- Opciones de despliegue: llama.cpp 1.1.1-dev (commit 0da2b84 o superior) con llama-server. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Throughput estimado: 22,74 tok/s C1 (256t) y 53,56 tok/s C4 agregado en 128 GiB Full GPU; 14,42 tok/s warm en 64 GiB Plain; hasta 31,07 tok/s peak con DSpark Q8_0 en 128 GiB.
- Advertencia del autor: nunca combinar `--cpu-moe --moe-cache-mib` con `--load-mode dio` en memoria unificada; usar siempre `LLAMA_MOE_CACHE_DIRECT_IO=1 --load-mode mmap --no-host --lazy-mode on --moe-cache-cpu-share 0`.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base DeepSeek-V4.1-Flash-1214 (763,2B parámetros, MoE con Engram, contexto 1M, licencia MIT) sería el comparable natural, pero no se ofrecen datos de benchmarks de otros modelos de la misma categoría en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-GGUF (esta ficha) | 763,2B (551,9B MoE + 196,6B Engram) | 1M | MIT | GGUF | Hugging Face |
| DeepSeek-V4.1-Flash-1214 (base) | 763,2B | 1M | MIT | BF16+MXFP4 | Hugging Face |
| Alternativas de misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización extrema de los expertos enrutados (IQ1_S en 99 tensores, IQ2_XXS en 21) introduce pérdida de calidad respecto al modelo base BF16+MXFP4; la perplejidad en WikiText-2 es 4,9244 frente a valores no disponibles del original.
- El shard Engram (103,00 GiB) debe residir en NVMe y se carga de forma perezosa; el rendimiento depende de la velocidad del almacenamiento y de la latencia de acceso.
- La configuración de memoria unificada tiene restricciones específicas: no combinar `--cpu-moe --moe-cache-mib` con `--load-mode dio`; usar `LLAMA_MOE_CACHE_DIRECT_IO=1 --load-mode mmap --no-host --lazy-mode on --moe-cache-cpu-share 0`.
- El modelo requiere llama.cpp 1.1.1-dev (commit 0da2b84 o superior); versiones anteriores pueden no soportar los flags `--ple`, `--lazy-mode`, `--moe-cache-mib` o `--spec-type draft-dspark`.
- En nodos de 64 GiB el throughput cae a 14,42 tok/s warm (Plain) o 17,57 tok/s warm con DSpark, lo que puede ser insuficiente para aplicaciones interactivas de baja latencia.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni restricciones de uso comercial más allá de la licencia MIT.
- El riesgo de alucinación no está cuantificado en la información proporcionada; los benchmarks reportados (GSM8K 97,2%, HumanEval 97,0%) muestran errores residuales que deben considerarse en producción.
- La licencia MIT del modelo base y de la cuantización permite uso comercial, pero el autor no detalla condiciones adicionales sobre la matriz de calibración ni sobre el draft model DSpark.
- Los likes del repositorio son 0 y las descargas 24.772 en el momento de la consulta; la madurez de la comunidad en torno a esta cuantización es limitada.

## Enlaces

- Hugging Face (cuantización): https://huggingface.co/shardiolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio llama.cpp (referenciado en la model card, commit 0da2b84): no se proporciona URL directa en la información disponible
- Paper, blog o demo adicionales: no disponibles en la información proporcionada

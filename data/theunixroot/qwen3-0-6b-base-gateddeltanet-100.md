# Theunixroot/Qwen3-0.6B-Base-GatedDeltaNet-100

## Resumen

Qwen3-0.6B-Base-GatedDeltaNet-100 (también identificado como `gdn_100`) es un artefacto de investigación publicado por Theunixroot que sustituye las 28 capas de atención softmax del modelo Qwen/Qwen3-0.6B-Base por mezcladores Gated DeltaNet (regla delta con compuerta, estado fijo de 128 x 128 por cabeza KV). El objetivo es una comparación controlada entre atención cuadrática clásica y mecanismos de atención lineal subcuadrática de estado fijo, manteniendo presupuesto de entrenamiento idéntico (40 millones de tokens) en todas las variantes del protocolo.

El modelo no está pensado como asistente conversacional ni de razonamiento: el propio autor lo declara "claramente peor que el original" y lo publica por reproducibilidad. Su interés técnico está en que demuestra empíricamente el coste de sustituir atención softmax por estado fijo: la perplejidad en evaluación sube de 17,0 a 34,7 a 1K, el rendimiento en tareas cortas cae entre 8 y 22 puntos y la recuperación de información en mitad del contexto (passkey/NIAH) se desploma al 0 %. A cambio, la caché a 128K se reduce de 14.340 MiB a 14 MiB y la decodificación a 128K se mantiene constante en 39,6 tok/s en una H100.

Con 596.509.120 parámetros, licencia Apache 2.0 y formato safetensors, es relevante ahora porque documenta con métricas medidas (no estimadas) el compromiso entre memoria de inferencia y capacidad de recuperación en arquitecturas lineales, un debate activo en el diseño de modelos de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con sustitución completa: 28 capas de atención softmax reemplazadas por Gated DeltaNet (atención lineal con estado fijo 128 x 128 por cabeza KV); MLP, embeddings y normas originales de Qwen3-0.6B-Base |
| Parametros totales | 596.509.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con ventanas de 8-16K; los últimos 244 pasos a 16K. Evaluado hasta 32K. En GTX 1050 de 2 GB soporta 64K con cuantización INT4 g128 + INT8 |
| Tipos de cuantizacion | INT4 g128 + INT8 (usado en las pruebas de memoria en GTX 1050); no se listan otras |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B-Base y reemplaza las 28 capas de atención softmax por Gated DeltaNet, un mecanismo de atención lineal que aplica la regla delta con compuerta sobre un estado fijo de 128 x 128 por cabeza KV. Se añaden dos proyecciones nuevas por capa (`a_proj`, `b_proj`) y se reutilizan las proyecciones de atención originales; el resto de componentes (MLP, embeddings, normas) se conservan intactos. El repo incluye el código de modelado y requiere un fork parcheado de `m-a-n-i-f-e-s-t/retention`, cuyos parches están en `retention_fork/`.

El entrenamiento sigue un protocolo idéntico para todas las variantes del estudio: destilación capa por capa de cada mezclador frente a la atención original sobre WikiText-2 con secuencias de 128 tokens, seguida de una fase llamada Metamorphosis con divergencia KL frente al modelo base congelado (profesor) más entropía cruzada, en bloques de 1.024 tokens. Se ejecutaron 1.221 pasos x 32.768 tokens = 40.009.728 tokens de longcrawl64 (shards 0-7), semilla 0, learning rate 3e-4 con decaimiento coseno (mínimo 0,1, warmup 50); los pasos 977-1221 se hicieron a contexto de 16K. El cómputo total fue de 1,17 GPU-horas (70 minutos) en una NVIDIA H100 PCIe de 80 GB. La perplejidad en held-out (shard 255 de longcrawl64, 8 secuencias) pasó de 108 a 24,1.

## Capacidades

- Generación de texto autoregresiva en inglés (el modelo base es Qwen3-0.6B-Base; no se declaran idiomas adicionales).
- Atención lineal con estado constante: la memoria de caché no crece con la longitud de contexto (14 MiB a 128K en H100).
- Decodificación con latencia estable a contexto largo: 39,6 tok/s tanto a 32K como a 128K en H100, frente a 56,2/31,6 tok/s del base.
- Capacidad de recuperación muy limitada: passkey y NIAH al 0 % en profundidades 0,25-0,75; solo acierta en profundidad 1,0 (recencia) con un 8 % en passkey y 0 % en NIAH.
- Razonamiento matemático prácticamente nulo: GSM8K estricto 0 %, flexible 3 % sobre los primeros 100 problemas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento.
- Comportamiento degradado con prompts cortos: en los primeros ~64 tokens de una secuencia la perplejidad es de 175 sobre WikiText-2 (1.024 tokens), frente a 26,8 en los tokens 512-1024; un prompt de 5 tokens puede producir texto degenerado.

## Casos de uso

- Investigación en arquitecturas de atención lineal: sirve como punto de control reproducible (mismo presupuesto de 40 M tokens, misma semilla) para comparar Gated DeltaNet al 100 % frente a PowerRetention al 100 % y frente a los híbridos 3:1 publicados por el mismo autor.
- Estudio del compromiso memoria-recuperación: permite medir directamente cuánta capacidad de retrieval se pierde al eliminar la atención softmax (passkey/NIAH de 100 % a 0 % en profundidades intermedias) manteniendo solo 14 MiB de caché a 128K.
- Validación de implementaciones de kernels: el repo incluye métricas crudas en `metrics/fase1_comparativa.json` y `metrics/short_context_check.json` que sirven para verificar backends portables en CPU y comparar tiempos de decodificación.
- Experimentos de inferencia en hardware muy limitado: con cuantización INT4 g128 + INT8 cabe en una GTX 1050 de 2 GB con contexto de 64K y 489 MiB de pico, a 3,15 tok/s, lo que lo hace útil para probar despliegues de contexto largo en GPUs de gama baja.
- Línea base negativa en evaluaciones de contexto largo: al fallar sistemáticamente en passkey y NIAH en profundidades intermedias, sirve para calibrar si un benchmark de retrieval detecta realmente fallos de estado fijo.
- Estudio de destilación de mezcladores: el protocolo de destilación capa por capa más Metamorphosis (KL al profesor congelado + CE) es replicable y está documentado paso a paso, útil para quien quiera sustituir capas de atención en otros modelos pequeños.
- No es adecuado para atención al cliente, generación de código en producción, agentes ni tareas matemáticas: los resultados en GSM8K (0 % estricto) y en tareas cortas (HellaSwag 33 %, ARC-Easy 48 %, PIQA 61 %) lo descartan para esos usos.

## Benchmarks y rendimiento

| Metrica | Qwen3-0.6B-Base | pr_100 | gdn_100 (este modelo) | pr_hybrid_3_1 | gdn_hybrid_3_1 |
|---|---:|---:|---:|---:|---:|
| PPL held-out durante entrenamiento, inicial -> final (longcrawl64 shard 255) | n/a | 920 -> 17,2 | 108 -> 24,1 | 40 -> 12,5 | 89 -> 12,8 |
| PPL de evaluación a 1K / 8K / 32K (sin caché) | 17,0 / 12,0 / 11,4 | 30,8 / 25,3 / 27,5 | 34,7 / 29,3 / 32,5 | 27,1 / 19,5 / 20,0 | 27,1 / 19,8 / 19,8 |
| Passkey / NIAH, media sobre 2K-32K | 100 % / 100 % | 20 % / 12 % | 2 % / 0 % | 42 % / 67 % | 93 % / 90 % |
| Passkey / NIAH en profundidades 0,25-0,75 (recuperación) | 100 % / 100 % | 0 % / 0 % | 0 % / 0 % | 50 % / 78 % | 89 % / 94 % |
| Passkey / NIAH en profundidad 1,0 (aguja justo antes de la pregunta) | 100 % / 100 % | 100 % / 58 % | 8 % / 0 % | 58 % / 100 % | 100 % / 100 % |
| HellaSwag acc_norm / ARC-Easy acc / PIQA acc_norm | 54 % / 66 % / 70 % | 34 % / 47 % / 62 % | 33 % / 48 % / 61 % | 35 % / 44 % / 60 % | 35 % / 48 % / 61 % |
| GSM8K (primeros 100), estricto / flexible | 52 % / 52 % | 0 % / 1 % | 0 % / 3 % | 0 % / 2 % | 0 % / 0 % |
| Decodificación en H100 a 32K / 128K (tok/s) | 56,2 / 31,6 | 31,0 / 30,8 | 39,6 / 39,6 | 32,6 / 32,9 | 42,4 / 41,4 |
| Caché en H100 a 128K | 14.340 MiB | 1.019 MiB | 14 MiB | 4.349 MiB | 3.595 MiB |
| Memoria pico en H100 a 128K (prefill en una llamada) | 18.899 MiB | 5.579 MiB | 13.072 MiB | 8.909 MiB | 16.137 MiB |
| GTX 1050 2 GB (INT4 g128 + INT8): contexto máximo / pico | OOM por encima de 4K (923 MiB a 4K) | 64K / 1.551 MiB | 64K / 489 MiB | OOM por encima de 4K (1.377 MiB a 4K) | OOM por encima de 16K (1.003 MiB a 16K) |
| GTX 1050 2 GB, decodificación a contexto máximo (tok/s) | 0,83 | 3,04 | 3,15 | 1,83 | 0,84 |

Notas de lectura: la columna en negrita del original es este modelo. La PPL de entrenamiento y la PPL de evaluación por longitud usan textos y longitudes distintos y no deben compararse entre sí. Las agujas se midieron con 5 profundidades x 3 claves a 2K, 8K, 16K y 32K (semilla 7 para passkey, 11 para NIAH).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base pesa 596,5 M parámetros (repo de 1,2 GB en safetensors). Con cuantización INT4 g128 + INT8 el pico medido a 64K en GTX 1050 es de 489 MiB; en H100 el pico a 128K con prefill en una sola llamada es de 13.072 MiB y la caché de 14 MiB.
- GPU recomendadas: H100 PCIe 80 GB para las mediciones de referencia (decodificación 39,6 tok/s a 32K y 128K). El entrenamiento se hizo en una H100 PCIe 80 GB (1,17 GPU-horas).
- Cabe en GPU de consumo: sí, en una GTX 1050 de 2 GB con cuantización INT4 g128 + INT8, alcanzando 64K de contexto a 489 MiB de pico y 3,15 tok/s. El modelo base, en cambio, sufre OOM por encima de 4K en esa misma GPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` y un fork parcheado de `m-a-n-i-f-e-s-t/retention` (parches en `retention_fork/`). No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 39,6 tok/s a 32K y 128K en H100; 3,15 tok/s a 64K en GTX 1050 con INT4 g128 + INT8. El autor indica que se omitieron deliberadamente optimizaciones de kernel conocidas (φ(Q)·S en Tensor Cores para PR, entradas BF16 y GQA nativo para fla, chunked prefill en el benchmark y CUDA Graphs para la decodificación limitada por lanzamiento), por lo que estas cifras son conservadoras y no comparables con despliegues optimizados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Passkey/NIAH (media 2K-32K) | PPL eval 1K | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Qwen3-0.6B-Base (original) | 596,5 M | hasta 32K evaluado | 100 % / 100 % | 17,0 | Apache 2.0 | Hugging Face |
| gdn_100 (este modelo) | 596,5 M | entrenado 8-16K, evaluado 32K | 2 % / 0 % | 34,7 | Apache 2.0 | Hugging Face |
| pr_100 (PowerRetention 100 %) | no disponible (mismo protocolo) | entrenado 8-16K, evaluado 32K | 20 % / 12 % | 30,8 | Apache 2.0 | Hugging Face |
| pr_hybrid_3_1 | no disponible (mismo protocolo) | entrenado 8-16K, evaluado 32K | 42 % / 67 % | 27,1 | Apache 2.0 | Hugging Face |
| gdn_hybrid_3_1 | no disponible (mismo protocolo) | entrenado 8-16K, evaluado 32K | 93 % / 90 % | 27,1 | Apache 2.0 | Hugging Face |

Los cuatro modelos del protocolo comparten presupuesto de entrenamiento (40 M tokens), semilla y hardware, por lo que la comparación es directa. La conclusión del autor es que los modelos 100 % de estado fijo solo aciertan por recencia (profundidad 1,0) y que los híbridos 3:1, que conservan 7 capas softmax, recuperan capacidad real de retrieval (gdn_hybrid_3_1 acierta en todas las profundidades hasta 16K y mantiene 73 % / 67 % a 32K).

## Limitaciones y advertencias

- El propio autor lo declara "claramente peor que el original" y lo publica como artefacto de investigación para reproducibilidad, no como modelo de chat ni de razonamiento.
- Recuperación de información casi nula en el centro del contexto: 0 % en passkey y NIAH en profundidades 0,25-0,75; solo hay aciertos por recencia en profundidad 1,0 (8 % passkey, 0 % NIAH).
- Tareas cortas muy degradadas: HellaSwag 33 %, ARC-Easy 48 %, PIQA 61 %, entre 8 y 22 puntos por debajo del base.
- Razonamiento matemático inexistente: GSM8K estricto 0 %, flexible 3 % sobre los primeros 100 problemas.
- Prompts cortos problemáticos: perplejidad de 175 en los primeros 64 tokens de WikiText-2 (1.024 tokens); un prompt de 5 tokens puede generar texto degenerado. Hay que darle contexto largo.
- Limitaciones metodológicas reconocidas: una sola semilla, 40 M tokens, 0,6 B parámetros, 8 secuencias held-out, 3 agujas por celda y GSM8K limitado a 100 problemas. La columna del base es el modelo original, no un control reentrenado con los mismos 40 M tokens.
- Optimizaciones de kernel omitidas deliberadamente para mantener comparabilidad: φ(Q)·S en Tensor Cores (TF32/BF16) para PR, entradas BF16 y GQA nativo para fla, chunked prefill en el benchmark (causa del pico de 13.072 MiB a 128K) y CUDA Graphs para la decodificación limitada por lanzamiento.
- Dependencia de código personalizado: requiere `trust_remote_code=True` y un fork parcheado de `m-a-n-i-f-e-s-t/retention`; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para producción por su calidad. No se declaran sesgos específicos ni idiomas soportados más allá del inglés implícito del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; dado el fallo de recuperación en contexto, la generación condicionada a información intermedia del prompt es poco fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-GatedDeltaNet-100
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Variante PowerRetention 100 %: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-PowerRetention-100
- Variante PowerRetention Hybrid 3:1: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-PowerRetention-Hybrid-3to1
- Variante GatedDeltaNet Hybrid 3:1: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-GatedDeltaNet-Hybrid-3to1
- Fork de retention requerido: https://github.com/m-a-n-i-f-e-s-t/retention
- Métricas crudas: `metrics/fase1_comparativa.json` y `metrics/short_context_check.json` dentro del repositorio del modelo
- Paper, blog o demo adicionales: no disponibles en la información proporcionada

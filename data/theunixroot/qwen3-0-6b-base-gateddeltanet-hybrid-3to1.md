# Theunixroot/Qwen3-0.6B-Base-GatedDeltaNet-Hybrid-3to1

## Resumen

Qwen3-0.6B-Base-GatedDeltaNet-Hybrid-3to1 es un artefacto de investigación publicado por Theunixroot que toma el modelo base Qwen3-0.6B-Base de Qwen y sustituye 21 de sus 28 capas de atención softmax por mezcladores Gated DeltaNet de estado fijo, manteniendo atención softmax con caché KV en las capas 3, 7, 11, 15, 19, 23 y 27 (proporción 3:1). El objetivo es comparar de forma controlada arquitecturas de atención lineal y subcuadrática frente a la atención softmax original bajo un mismo presupuesto de entrenamiento de 40 millones de tokens.

El modelo no pretende ser un asistente utilizable: el propio autor lo describe como un artefacto de reproducibilidad y advierte de que es claramente peor que el original en tareas cortas y de razonamiento. Su interés radica en los resultados de recuperación en contexto largo: el híbrido 3:1 conserva capacidades reales de retrieval (passkey 93 % y NIAH 90 % de media entre 2K y 32K) mientras reduce la caché KV a una cuarta parte de la del base, lo que lo convierte en una referencia útil para estudiar el compromiso entre memoria de inferencia y calidad.

Con 596 millones de parámetros, licencia Apache 2.0 y código de modelado propio que requiere `trust_remote_code=True` y un fork parcheado de la librería retention, está orientado a experimentación en investigación más que a despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 21 de 28 capas con Gated DeltaNet (atención lineal de estado fijo) y 7 capas con atención softmax y caché KV (capas 3, 7, 11, 15, 19, 23 y 27) |
| Parametros totales | 596.394.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con ventanas de 8K-16K; evaluado hasta 32K; en GTX 1050 de 2 GB en INT4 alcanza 16K antes de OOM |
| Tipos de cuantizacion | INT4 g128 + INT8 (usado en las pruebas de hardware del autor); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, con código de modelado propio en el repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base y reemplaza las proyecciones de atención de 21 capas por Gated DeltaNet, un mezclador de estado fijo de complejidad subcuadrática. Las capas restantes conservan atención softmax clásica con caché KV, lo que da una proporción 3:1 entre mezcladores lineales y atención cuadrática. Los MLP, embeddings y normalizaciones son los originales y las proyecciones de atención se reutilizan, añadiendo únicamente los pesos `a_proj` y `b_proj` para las capas Gated DeltaNet.

El protocolo de entrenamiento es idéntico para todas las variantes del estudio: destilación capa por capa de cada mezclador contra la atención original sobre WikiText-2 con secuencias de 128 tokens, seguida de una fase llamada Metamorphosis con divergencia KL hacia el modelo base congelado como profesor más entropía cruzada, en bloques de 1.024 tokens. Se ejecutaron 1.221 pasos de 32.768 tokens cada uno, un total de 40.009.728 tokens de longcrawl64 (shards 0-7), con semilla 0, tasa de aprendizaje 3e-4 con decaimiento coseno (mínimo 0,1, warmup de 50 pasos) y pasos 977-1221 a contexto de 16K. El entrenamiento consumió 1,18 horas de GPU en una NVIDIA H100 PCIe de 80 GB. La perplejidad retenida (shard 255 de longcrawl64, 8 secuencias) pasó de 89 a 12,8.

## Capacidades

- Generación de texto autoregresiva con la librería transformers y código de modelado propio (`trust_remote_code=True`).
- Recuperación de información en contexto largo: passkey 93 % y NIAH 90 % de media entre 2K y 32K, con 89 % / 94 % en profundidades intermedias (0,25-0,75) y 100 % / 100 % en profundidad 1,0.
- Mantenimiento de contexto hasta 32K (el doble del contexto de entrenamiento) con degradación moderada: 73 % / 67 % en passkey / NIAH a 32K.
- Inferencia con estado constante en las capas Gated DeltaNet y caché KV reducida a una cuarta parte de la del modelo base.
- No dispone de capacidades demostradas de razonamiento matemático (GSM8K estricto 0 %), tool calling, function calling, agentes, visión ni audio.
- El autor indica explícitamente que no es un modelo de chat ni de razonamiento utilizable.

## Casos de uso

- Estudio de arquitecturas de atención lineal: el modelo sirve como punto de comparación controlado frente a PowerRetention y a las variantes 100 % lineales del mismo protocolo, permitiendo medir el efecto de la proporción 3:1 sobre perplejidad y retrieval.
- Evaluación de recuperación en contexto largo: con 93 % de passkey y 90 % de NIAH de media entre 2K y 32K, es adecuado para reproducir experimentos de needle-in-a-haystack y analizar cómo se degrada la recuperación al duplicar el contexto de entrenamiento.
- Investigación sobre memoria de inferencia: la caché KV de 3.595 MiB a 128K frente a 14.340 MiB del base permite estudiar el ahorro de memoria en GPUs de gama alta y el compromiso con la calidad.
- Pruebas en hardware de gama baja: con cuantización INT4 g128 + INT8 cabe en una GTX 1050 de 2 GB hasta 16K de contexto (1.003 MiB de pico), lo que facilita experimentos de contexto largo en equipos domésticos.
- Reproducción de protocolos de destilación: el script de entrenamiento (destilación capa por capa más KL hacia el profesor congelado) es reutilizable para adaptar otros modelos pequeños a mezcladores lineales.
- Benchmarking de kernels y backends: el autor dejó fuera optimizaciones conocidas (Tensor Cores, BF16, GQA nativo, chunked prefill, CUDA Graphs) de forma deliberada, por lo que el modelo sirve como línea base para medir el impacto de esas optimizaciones.
- Docencia y divulgación: ilustra de forma cuantitativa por qué los modelos 100 % de estado fijo fallan en retrieval desde el centro del contexto y por qué los híbridos con unas pocas capas softmax recuperan esa capacidad.

## Benchmarks y rendimiento

| Metrica | Qwen3-0.6B-Base | pr_100 | gdn_100 | pr_hybrid_3_1 | gdn_hybrid_3_1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| PPL retenida durante entrenamiento, inicial -> final (longcrawl64 shard 255) | n/a | 920 -> 17,2 | 108 -> 24,1 | 40 -> 12,5 | 89 -> 12,8 |
| PPL de evaluación a 1K / 8K / 32K (sin caché) | 17,0 / 12,0 / 11,4 | 30,8 / 25,3 / 27,5 | 34,7 / 29,3 / 32,5 | 27,1 / 19,5 / 20,0 | 27,1 / 19,8 / 19,8 |
| Passkey / NIAH, media sobre 2K-32K | 100 % / 100 % | 20 % / 12 % | 2 % / 0 % | 42 % / 67 % | 93 % / 90 % |
| Passkey / NIAH en profundidades 0,25-0,75 | 100 % / 100 % | 0 % / 0 % | 0 % / 0 % | 50 % / 78 % | 89 % / 94 % |
| Passkey / NIAH en profundidad 1,0 | 100 % / 100 % | 100 % / 58 % | 8 % / 0 % | 58 % / 100 % | 100 % / 100 % |
| HellaSwag acc_norm / ARC-Easy acc / PIQA acc_norm | 54 % / 66 % / 70 % | 34 % / 47 % / 62 % | 33 % / 48 % / 61 % | 35 % / 44 % / 60 % | 35 % / 48 % / 61 % |
| GSM8K (primeros 100), estricto / flexible | 52 % / 52 % | 0 % / 1 % | 0 % / 3 % | 0 % / 2 % | 0 % / 0 % |
| Decodificación en H100 a 32K / 128K (tok/s) | 56,2 / 31,6 | 31,0 / 30,8 | 39,6 / 39,6 | 32,6 / 32,9 | 42,4 / 41,4 |
| Caché en H100 a 128K | 14.340 MiB | 1.019 MiB | 14 MiB | 4.349 MiB | 3.595 MiB |
| Memoria pico en H100 a 128K (prefill en una llamada) | 18.899 MiB | 5.579 MiB | 13.072 MiB | 8.909 MiB | 16.137 MiB |
| GTX 1050 2 GB (INT4 g128 + INT8): contexto máximo / pico | OOM por encima de 4K (923 MiB a 4K) | 64K / 1.551 MiB | 64K / 489 MiB | OOM por encima de 4K (1.377 MiB a 4K) | OOM por encima de 16K (1.003 MiB a 16K) |
| Decodificación en GTX 1050 2 GB al contexto máximo (tok/s) | 0,83 | 3,04 | 3,15 | 1,83 | 0,84 |

La columna en negrita corresponde a este modelo. Las agujas se midieron con 5 profundidades por 3 claves a 2K, 8K, 16K y 32K (semilla 7 para passkey, 11 para NIAH). El autor advierte de que la PPL retenida durante entrenamiento y la PPL de evaluación por longitud usan textos y longitudes distintos y no deben compararse entre sí.

## Requisitos de hardware

- VRAM estimada: 3.595 MiB de caché KV a 128K en H100 y 16.137 MiB de pico en prefill de una sola llamada a 128K; a 16K en una GTX 1050 de 2 GB con INT4 g128 + INT8 el pico es de 1.003 MiB.
- GPU recomendadas: NVIDIA H100 PCIe de 80 GB es la usada por el autor para entrenamiento y benchmarks; para inferencia en contexto largo conviene una GPU con al menos 16-24 GB si se usan pesos en BF16/FP16.
- GPU de consumo: cabe en una GTX 1050 de 2 GB con cuantización INT4 g128 + INT8 hasta 16K de contexto, con 0,84 tok/s de decodificación; no se documentan pruebas en RTX 4090 ni en otras GPU de consumo.
- Opciones de despliegue: transformers con `trust_remote_code=True` y el fork parcheado de m-a-n-i-f-e-s-t/retention (parches en `retention_fork/`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 42,4 tok/s a 32K y 41,4 tok/s a 128K en H100; 0,84 tok/s en GTX 1050 a 16K. El autor señala que las optimizaciones de kernel conocidas se omitieron deliberadamente, por lo que estas cifras son una línea base conservadora.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Passkey / NIAH (2K-32K) | PPL eval 1K / 8K / 32K | Licencia |
| --- | ---: | --- | --- | --- | --- |
| Qwen3-0.6B-Base (original) | 596 M | no disponible | 100 % / 100 % | 17,0 / 12,0 / 11,4 | Apache 2.0 |
| gdn_hybrid_3_1 (este modelo) | 596 M | entrenado 8K-16K, evaluado a 32K | 93 % / 90 % | 27,1 / 19,8 / 19,8 | Apache 2.0 |
| pr_hybrid_3_1 | 596 M | entrenado 8K-16K, evaluado a 32K | 42 % / 67 % | 27,1 / 19,5 / 20,0 | Apache 2.0 |
| gdn_100 | 596 M | entrenado 8K-16K, evaluado a 32K | 2 % / 0 % | 34,7 / 29,3 / 32,5 | Apache 2.0 |
| pr_100 | 596 M | entrenado 8K-16K, evaluado a 32K | 20 % / 12 % | 30,8 / 25,3 / 27,5 | Apache 2.0 |

Frente al base, este modelo pierde entre 8 y 22 puntos en HellaSwag, ARC-Easy y PIQA y cae del 52 % al 0 % en GSM8K estricto, pero conserva la mayor parte de la capacidad de retrieval en contexto largo con una caché KV cuatro veces menor. Frente a las variantes 100 % lineales, el híbrido 3:1 recupera la recuperación desde el centro del contexto, donde gdn_100 y pr_100 obtienen 0 %.

## Limitaciones y advertencias

- El autor lo declara explícitamente un artefacto de investigación y no un modelo de chat ni de razonamiento utilizable.
- Rendimiento muy inferior al base en tareas cortas: HellaSwag 35 % frente a 54 %, ARC-Easy 48 % frente a 66 %, PIQA 61 % frente a 70 %.
- GSM8K estricto 0 % (frente al 52 % del base): no es fiable para matemáticas ni razonamiento aritmético.
- Comportamiento degradado en prompts cortos: entrenado en ventanas de 8K-16K, con PPL de 175-197 en los primeros 64 tokens de WikiText-2 frente a 22,5-26,8 en los tokens 512-1024; un prompt de 5 tokens puede producir texto degenerado.
- Evaluación limitada: una sola semilla, 40 millones de tokens, 8 secuencias retenidas, 3 agujas por celda y GSM8K restringido a 100 problemas.
- La columna del base no es un control reentrenado con los mismos 40 millones de tokens, por lo que la comparación no aísla por completo el efecto de la arquitectura.
- Idiomas soportados no disponibles en la información del repositorio.
- Requiere código de modelado propio y un fork parcheado de la librería retention, lo que complica el despliegue estándar y la integración con servidores de inferencia habituales.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, aunque al ser un modelo base destilado con 40 millones de tokens su fiabilidad factual es baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-GatedDeltaNet-Hybrid-3to1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Variante PowerRetention 100 %: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-PowerRetention-100
- Variante Gated DeltaNet 100 %: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-GatedDeltaNet-100
- Variante PowerRetention híbrida 3:1: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-PowerRetention-Hybrid-3to1
- Fork de la librería retention: https://github.com/m-a-n-i-f-e-s-t/retention
- Métricas del estudio: carpeta `metrics/` del repositorio (`fase1_comparativa.json`, `short_context_check.json`)

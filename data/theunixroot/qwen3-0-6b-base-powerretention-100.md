# Theunixroot/Qwen3-0.6B-Base-PowerRetention-100

## Resumen

Qwen3-0.6B-Base-PowerRetention-100 es un artefacto de investigación publicado por el usuario Theunixroot que toma el modelo base Qwen/Qwen3-0.6B-Base (596.279.520 parámetros) y sustituye sus 28 capas de atención softmax por un mixer de estado fijo denominado Power Retention (atención de potencia de grado 2 con puerta aprendida). El objetivo es un experimento controlado de destilación con un presupuesto fijo de 40.009.728 tokens sobre longcrawl64, no la publicación de un modelo utilizable en producción.

El autor lo declara explícitamente como un research artifact: la calidad es claramente inferior a la del modelo original (PPL de evaluación de 30,8 / 25,3 / 27,5 frente a 17,0 / 12,0 / 11,4 a 1K / 8K / 32K) y no debe emplearse como modelo de chat o razonamiento. Su interés reside en la comparación reproducible frente a su hermano gdn_100 (GatedDeltaNet) y en las métricas de coste de inferencia: el estado fijo reduce la caché a 128K de 14.340 MiB en el base a 1.019 MiB, y el pico de memoria en prefill a 128K pasa de 18.899 MiB a 5.579 MiB.

La relevancia actual es metodológica: permite evaluar empíricamente el compromiso entre memoria de contexto, velocidad de decodificación y capacidad de recuperación a larga distancia en mezcladores subcuadráticos de estado fijo aplicados a un transformer preentrenado de 0,6 B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-0.6B-Base con las 28 capas de atención softmax sustituidas por Power Retention (atención de potencia de grado 2 con puerta aprendida) |
| Parametros totales | 596.279.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con pasos finales a 16K; evaluado hasta 32K y, en GTX 1050 con cuantización INT4 g128 + INT8, hasta 64K |
| Tipos de cuantizacion | BF16 (pesos publicados); cuantización INT4 g128 + INT8 empleada en la prueba con GTX 1050 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, lm_head atado) |

## Arquitectura y entrenamiento

Cada capa de atención del Qwen3-0.6B-Base original se reemplaza por Power Retention: atención de potencia de grado 2 con una puerta aprendida, estado de 9.216 x 128 por cabeza KV y una proyección nueva (`g_proj`). Los MLP, embeddings y normalizaciones son los originales y las proyecciones de atención se reutilizan. El código de modelado reside en el propio repositorio y requiere `trust_remote_code=True` junto con un fork parcheado de m-a-n-i-f-e-s-t/retention (parches en `retention_fork/`).

El protocolo de entrenamiento es idéntico al de gdn_100: destilación capa por capa de cada mixer contra la atención original (WikiText-2, secuencias de 128 tokens) y después una fase de "Metamorphosis" con KL contra el modelo base congelado más entropía cruzada, en bloques de 1.024 tokens. Se ejecutaron 1.221 pasos x 32.768 tokens = 40.009.728 tokens de longcrawl64 (shards 0-7), semilla 0, learning rate 3e-4 coseno (mínimo 0,1, warmup 50), con los pasos 977-1.221 a contexto de 16K. El coste fue de 2,17 GPU-horas (130 minutos) en una NVIDIA H100 PCIe de 80 GB. La PPL held-out (shard 255 de longcrawl64, 8 secuencias) evolucionó de 920 a 17,2.

## Capacidades

- Generación de texto autoregresiva en BF16 mediante `transformers` con `trust_remote_code=True`.
- Inferencia con estado fijo de 1.019 MiB a 128K en H100, frente a 14.340 MiB del modelo base, lo que habilita contextos largos en hardware muy limitado.
- Decodificación a 31,0 tok/s a 32K y 30,8 tok/s a 128K en H100, prácticamente plana gracias al estado de tamaño constante.
- Ejecución en GPU consumer antigua: 64K de contexto y 1.551 MiB de pico en una GTX 1050 de 2 GB con INT4 g128 + INT8, a 3,04 tok/s.
- Backends seleccionables por variable de entorno: `triton` (sm_80+, usado en entrenamiento y en las cifras de H100), `cuda_cpp` (sm_61+, requiere `nvcc` y `ninja`) y `pytorch` (referencia portable).
- No soporta de forma fiable razonamiento, matemáticas, tool calling, agentes ni recuperación a larga distancia; el autor lo desaconseja explícitamente como modelo de chat.

## Casos de uso

- Reproducción de experimentos de destilación: el repositorio incluye el protocolo, la semilla y el JSON de métricas (`metrics/fase1_comparativa.json`), de modo que un investigador puede replicar los 40 M tokens de entrenamiento en una sola H100 en unas 2,17 GPU-horas.
- Comparación de mezcladores de estado fijo: sirve como brazo "Power Retention" frente a gdn_100 (GatedDeltaNet) bajo presupuesto y datos idénticos, permitiendo aislar el efecto del mixer en calidad y coste.
- Estudio de memoria en contexto largo: sus cifras de caché (1.019 MiB a 128K) y de pico en prefill (5.579 MiB a 128K) son un punto de referencia para validar implementaciones de atención subcuadrática.
- Análisis de recuperación a larga distancia: los resultados de passkey (20 %) y NIAH (12 %) permiten estudiar por qué el modelo solo acierta en profundidad 1.0, es decir, por recencia y no por recuperación real.
- Docencia y divulgación sobre atención lineal: el modelo ilustra de forma medible el coste en calidad de sustituir softmax por un mixer de estado fijo (caída de 8 a 20 puntos en HellaSwag, ARC-Easy y PIQA, y GSM8K a ~0 %).
- Pruebas de despliegue en hardware restringido: con `cuda_cpp` y cuantización INT4/INT8 puede ejecutarse en una GTX 1050 de 2 GB con 64K de contexto, útil para validar pipelines de inferencia de bajo consumo, no para tareas de calidad.

## Benchmarks y rendimiento

| Metrica | Qwen3-0.6B-Base | pr_100 (este modelo) | gdn_100 |
|---|---:|---:|---:|
| PPL held-out durante entrenamiento, inicial -> final (longcrawl64 shard 255) | n/a | 920 -> 17,2 | 108 -> 24,1 |
| PPL de evaluación a 1K / 8K / 32K (sin caché) | 17,0 / 12,0 / 11,4 | 30,8 / 25,3 / 27,5 | 34,7 / 29,3 / 32,5 |
| Passkey, media sobre 2K-32K | 100 % | 20 % | 2 % |
| NIAH, media sobre 2K-32K | 100 % | 12 % | 0 % |
| HellaSwag acc_norm / ARC-Easy acc / PIQA acc_norm | 54 % / 66 % / 70 % | 34 % / 47 % / 62 % | 33 % / 48 % / 61 % |
| GSM8K (primeros 100), strict / flexible | 52 % / 52 % | 0 % / 1 % | 0 % / 3 % |
| Decodificación en H100 a 32K / 128K (tok/s) | 56,2 / 31,6 | 31,0 / 30,8 | 39,6 / 39,6 |
| Caché en H100 a 128K | 14.340 MiB | 1.019 MiB | 14 MiB |
| Pico de memoria en H100 a 128K (prefill en una llamada) | 18.899 MiB | 5.579 MiB | 13.072 MiB |
| GTX 1050 2 GB (INT4 g128 + INT8): contexto máximo / pico | OOM a 8193 (923 MiB a 4K) | 64K / 1.551 MiB | 64K / 489 MiB |
| GTX 1050 2 GB: decodificación en contexto máximo (tok/s) | 0,83 | 3,04 | 3,15 |

Todas las cifras son medidas por el autor; el JSON bruto está en `metrics/`. La PPL held-out de entrenamiento y la PPL de evaluación por longitud usan textos y longitudes distintos y no deben compararse entre sí. En passkey y NIAH, todos los aciertos de pr_100 se producen en profundidad 1.0 (aguja justo antes de la pregunta); en profundidades 0-0.75 la puntuación es 0 a cualquier longitud.

## Requisitos de hardware

- VRAM en BF16: el repositorio ocupa 1,2 GB y los pesos son 596.279.520 parámetros en BF16; el pico medido a 128K en H100 es de 5.579 MiB en prefill de una sola llamada.
- VRAM con cuantización INT4 g128 + INT8: 1.551 MiB de pico a 64K de contexto, medido en una GTX 1050 de 2 GB.
- GPU recomendadas: NVIDIA H100 PCIe 80 GB para las cifras publicadas de entrenamiento e inferencia; cualquier GPU sm_80+ con el backend `triton`; cualquier GPU sm_61+ con `cuda_cpp`.
- GPU consumer: cabe en una GTX 1050 de 2 GB con cuantización (64K de contexto, 3,04 tok/s). No hay datos publicados para RTX 4090, A100 u otras consumer.
- Despliegue: `transformers` 5.26.0 con `trust_remote_code=True`, `torch` 2.14.1 y `flash-linear-attention` 0.6.1 (la prueba en GTX 1050 usó `transformers` 5.20.2). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 31,0 tok/s a 32K y 30,8 tok/s a 128K en H100; 3,04 tok/s a 64K en GTX 1050. El modelo base rinde 56,2 y 31,6 tok/s en H100 y 0,83 tok/s en GTX 1050.
- Nota de entorno: al cargar con `transformers` 5.x aparece un mensaje `[ERROR] ... is part of ...forward's signature, but not documented` que el autor califica de lint de docstring inofensivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (PPL eval 8K/32K) | Memoria a 128K (H100) | Licencia | Disponibilidad |
|---|---:|---|---|---:|---|---|
| Qwen3-0.6B-Base (original) | 596.279.520 | 32K evaluado | 12,0 / 11,4 | 14.340 MiB de cache | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-Base-PowerRetention-100 (este) | 596.279.520 | 32K evaluado, 64K en GTX 1050 cuantizado | 25,3 / 27,5 | 1.019 MiB de cache | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3-0.6B-Base-GatedDeltaNet-100 (gdn_100) | no disponible | 32K evaluado, 64K en GTX 1050 cuantizado | 29,3 / 32,5 | 14 MiB de estado | Apache 2.0 | Hugging Face |

Frente al base, pr_100 empeora la calidad de forma sustancial (PPL de 12,0 a 25,3 a 8K; passkey de 100 % a 20 %; GSM8K de 52 % a ~0 %) a cambio de reducir la caché un orden de magnitud y de mantener la decodificación plana hasta 128K. Frente a gdn_100, pr_100 es mejor en calidad (17,2 frente a 24,1 en PPL held-out) pero peor en coste de memoria (1.019 MiB frente a 14 MiB de estado) y ligeramente peor en velocidad a 128K (30,8 frente a 39,6 tok/s).

## Limitaciones y advertencias

- El autor lo declara research artifact y advierte de que no es un modelo de chat ni de razonamiento utilizable.
- Calidad muy inferior al base: caída de 8 a 20 puntos en HellaSwag, ARC-Easy y PIQA, y GSM8K colapsado a 0-1 %.
- La recuperación a larga distancia es inexistente más allá de la recencia: passkey 20 % y NIAH 12 %, con todos los aciertos en profundidad 1.0 y 0 % en profundidades 0-0.75.
- Presupuesto de entrenamiento muy limitado (40 M tokens) y una sola semilla, lo que impide generalizar las conclusiones.
- Evaluación con solo 8 secuencias held-out, 3 agujas por celda y GSM8K limitado a 100 problemas.
- La columna del base corresponde al modelo original, no a un control reentrenado con los mismos 40 M tokens.
- Se omitieron deliberadamente optimizaciones de kernel conocidas (φ(Q)·S en Tensor Cores para PR, entradas BF16 y GQA nativo para fla, chunked prefill en el benchmark y CUDA Graphs en decodificación), por lo que las cifras no representan el mejor rendimiento alcanzable.
- Dependencia de código remoto (`trust_remote_code=True`) y de un fork parcheado de m-a-n-i-f-e-s-t/retention; sin ese fork el modelo no carga.
- Idiomas soportados no disponibles en la información; no hay evaluación multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo lo desaconseja para producción.
- Riesgo alto de alucinación en cualquier tarea que requiera contexto largo o razonamiento, dado el colapso de GSM8K y de las pruebas de recuperación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-PowerRetention-100
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Modelo hermano (GatedDeltaNet): https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-GatedDeltaNet-100
- Fork de retention requerido: https://github.com/m-a-n-i-f-e-s-t/retention

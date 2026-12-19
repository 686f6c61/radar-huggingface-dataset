# Theunixroot/Qwen3-0.6B-Base-PowerRetention-100

## Resumen
Qwen3-0.6B-Base-PowerRetention-100 es un artefacto de investigación publicado por el usuario Theunixroot que toma el modelo base Qwen/Qwen3-0.6B-Base y sustituye sus 28 capas de atención softmax por mecanismos de Power Retention (atención de potencia de grado 2 con puerta aprendida), un mixer de estado fijo de complejidad subcuadrática. El objetivo no es ofrecer un modelo utilizable, sino servir de punto de comparación controlado dentro de un protocolo que entrena variantes con el mismo presupuesto de 40 millones de tokens para medir el coste real de eliminar la atención softmax.

El modelo tiene 596 millones de parámetros, reutiliza los MLPs, embeddings y normalizaciones del original y conserva las proyecciones de atención, añadiendo únicamente los pesos de la puerta (`g_proj`). El autor advierte explícitamente de que el resultado es claramente peor que el modelo base y que se publica por reproducibilidad, no como modelo de chat ni de razonamiento. Su interés radica en documentar de forma medible el compromiso entre memoria constante en contexto largo y capacidad de recuperación de información.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con las 28 capas de atención softmax sustituidas por Power Retention (atención de potencia de grado 2 con puerta aprendida, estado fijo) |
| Parametros totales | 596.279.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado en ventanas de 8K-16K; evaluado hasta 32K y con soporte de estado constante hasta 128K en inferencia |
| Tipos de cuantizacion | No especificados por el autor; en los benchmarks se usan INT4 g128 + INT8 en GPU de 2 GB |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento
La arquitectura parte de Qwen3-0.6B-Base y reemplaza las 28 capas de atención softmax por Power Retention, un mixer de estado fijo con estado de 9.216 x 128 por cabeza KV y una nueva proyección de puerta (`g_proj`). Las proyecciones de atención originales se reutilizan, igual que los MLPs, embeddings y normas. El resultado es un modelo de complejidad subcuadrática cuyo estado de caché no crece con la longitud del contexto.

El entrenamiento sigue un protocolo idéntico para todas las variantes: destilación capa por capa de cada mixer contra la atención original sobre WikiText-2 con secuencias de 128 tokens, seguida de una fase llamada Metamorphosis con KL hacia el modelo base congelado más entropía cruzada en bloques de 1.024 tokens. Se realizaron 1.221 pasos de 32.768 tokens, es decir, 40.009.728 tokens de longcrawl64 (shards 0-7), semilla 0, learning rate 3e-4 con decaimiento coseno (mínimo 0,1, warmup 50) y pasos 977-1221 a contexto de 16K. El coste fue de 2,17 GPU-horas en una NVIDIA H100 PCIe de 80 GB. La perplejidad held-out pasó de 920 a 17,2.

## Capacidades
- Generación de texto autoregresiva básica, con calidad degradada respecto al modelo base.
- Recuperación de información solo por recencia: acierta passkey y NIAH al 100 % / 58 % cuando la aguja está inmediatamente antes de la pregunta (profundidad 1.0), pero cae a 0 % / 0 % en profundidades intermedias (0,25-0,75).
- Memoria de inferencia constante: caché de 1.019 MiB a 128K en H100, frente a 14.340 MiB del modelo base.
- Capacidad de ejecución en contexto largo con poca VRAM: alcanza 64K de contexto en una GTX 1050 de 2 GB con cuantización INT4 g128 + INT8.
- No dispone de tool calling, function calling, modo thinking, visión ni audio documentados.
- Capacidades multilingües no documentadas; los idiomas soportados figuran como no disponibles.
- Razonamiento matemático prácticamente nulo: 0 % estricto y 1 % flexible en GSM8K (primeros 100 problemas).

## Casos de uso
- Estudio de ablación sobre mecanismos de atención: el modelo sirve como punto de referencia para medir cuánto rendimiento se pierde al sustituir softmax por un mixer de estado fijo con el mismo presupuesto de entrenamiento.
- Reproducción de experimentos de destilación capa por capa: el protocolo y los pesos permiten replicar la destilación contra la atención original y comparar con las variantes hermanas (gdn_100, pr_hybrid_3_1, gdn_hybrid_3_1).
- Evaluación de memoria en contexto largo: útil para validar implementaciones de inferencia que aprovechan el estado constante de 1.019 MiB a 128K en H100.
- Investigación sobre recuperación en contexto largo: los resultados de passkey y NIAH a distintas profundidades documentan el fallo de recuperación en el centro del contexto, relevante para diseñar híbridos.
- Pruebas de despliegue en hardware muy limitado: con cuantización INT4 g128 + INT8 cabe en una GTX 1050 de 2 GB a 64K de contexto, con 3,04 tok/s de decodificación, útil como banco de pruebas de backends portables.
- Validación de kernels de atención lineal: el autor dejó fuera optimizaciones conocidas (φ(Q)·S en Tensor Cores, BF16, GQA nativo, chunked prefill, CUDA Graphs), por lo que el modelo sirve para medir el impacto de añadirlas.
- No es adecuado para atención al cliente, generación de código en producción, agentes ni tareas de razonamiento, según el propio autor.

## Benchmarks y rendimiento

| Metrica | Qwen3-0.6B-Base | pr_100 (este modelo) | gdn_100 | pr_hybrid_3_1 | gdn_hybrid_3_1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| PPL held-out durante entrenamiento (inicial -> final) | n/a | 920 -> 17,2 | 108 -> 24,1 | 40 -> 12,5 | 89 -> 12,8 |
| PPL eval a 1K / 8K / 32K (sin caché) | 17,0 / 12,0 / 11,4 | 30,8 / 25,3 / 27,5 | 34,7 / 29,3 / 32,5 | 27,1 / 19,5 / 20,0 | 27,1 / 19,8 / 19,8 |
| Passkey / NIAH, media 2K-32K | 100 % / 100 % | 20 % / 12 % | 2 % / 0 % | 42 % / 67 % | 93 % / 90 % |
| Passkey / NIAH en profundidades 0,25-0,75 | 100 % / 100 % | 0 % / 0 % | 0 % / 0 % | 50 % / 78 % | 89 % / 94 % |
| Passkey / NIAH en profundidad 1,0 | 100 % / 100 % | 100 % / 58 % | 8 % / 0 % | 58 % / 100 % | 100 % / 100 % |
| HellaSwag acc_norm / ARC-Easy acc / PIQA acc_norm | 54 % / 66 % / 70 % | 34 % / 47 % / 62 % | 33 % / 48 % / 61 % | 35 % / 44 % / 60 % | 35 % / 48 % / 61 % |
| GSM8K (primeros 100), estricto / flexible | 52 % / 52 % | 0 % / 1 % | 0 % / 3 % | 0 % / 2 % | 0 % / 0 % |
| Decodificación H100 a 32K / 128K (tok/s) | 56,2 / 31,6 | 31,0 / 30,8 | 39,6 / 39,6 | 32,6 / 32,9 | 42,4 / 41,4 |
| Caché H100 a 128K | 14.340 MiB | 1.019 MiB | 14 MiB | 4.349 MiB | 3.595 MiB |
| Memoria pico H100 a 128K (prefill en una llamada) | 18.899 MiB | 5.579 MiB | 13.072 MiB | 8.909 MiB | 16.137 MiB |
| GTX 1050 2 GB (INT4 g128 + INT8): contexto máximo / pico | OOM por encima de 4K (923 MiB a 4K) | 64K / 1.551 MiB | 64K / 489 MiB | OOM por encima de 4K (1.377 MiB a 4K) | OOM por encima de 16K (1.003 MiB a 16K) |
| Decodificación GTX 1050 a contexto máximo (tok/s) | 0,83 | 3,04 | 3,15 | 1,83 | 0,84 |

Las agujas se evaluaron con 5 profundidades x 3 claves a 2K, 8K, 16K y 32K (passkey semilla 7, NIAH semilla 11). El JSON en bruto está en `metrics/` (`fase1_comparativa.json`). En prompts cortos (1.024 tokens de WikiText-2), `pr_100` obtiene PPL 175 en los tokens 0-64 y 26,8 en los tokens 512-1.024, según `metrics/short_context_check.json`.

## Requisitos de hardware
- VRAM en H100 a 128K: 1.019 MiB de caché y 5.579 MiB de pico en prefill de una sola llamada.
- VRAM en GPU de 2 GB (GTX 1050, INT4 g128 + INT8): contexto máximo de 64K con pico de 1.551 MiB.
- GPU recomendadas: H100 PCIe 80 GB para entrenamiento (2,17 GPU-horas) y evaluación; GTX 1050 de 2 GB como caso extremo de inferencia cuantizada.
- Cabe en GPU consumer con cuantización INT4/INT8; con precisión completa el modelo base de 0,6B ocupa alrededor de 1,2 GB de pesos.
- Opciones de despliegue: transformers con `trust_remote_code=True` y un fork parcheado de `m-a-n-i-f-e-s-t/retention` (los parches están en `retention_fork/`). No se documentan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento en H100: 31,0 tok/s a 32K y 30,8 tok/s a 128K, prácticamente constante gracias al estado fijo. En GTX 1050 a 64K: 3,04 tok/s.
- El autor dejó fuera optimizaciones conocidas (φ(Q)·S en Tensor Cores TF32/BF16, BF16 nativo, GQA nativo en fla, chunked prefill y CUDA Graphs), por lo que el throughput medido es inferior al alcanzable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL eval 32K | Passkey/NIAH medio | Caché 128K (H100) | Licencia |
| --- | ---: | --- | ---: | --- | ---: | --- |
| Qwen3-0.6B-Base | 596 M | 32K+ | 11,4 | 100 % / 100 % | 14.340 MiB | apache-2.0 |
| pr_100 (este modelo) | 596 M | 32K evaluado | 27,5 | 20 % / 12 % | 1.019 MiB | apache-2.0 |
| gdn_100 | 596 M | 32K evaluado | 32,5 | 2 % / 0 % | 14 MiB | apache-2.0 |
| pr_hybrid_3_1 | 596 M | 32K evaluado | 20,0 | 42 % / 67 % | 4.349 MiB | apache-2.0 |
| gdn_hybrid_3_1 | 596 M | 32K evaluado | 19,8 | 93 % / 90 % | 3.595 MiB | apache-2.0 |

Dentro de la familia, pr_100 supera a gdn_100 en perplejidad (17,2 frente a 24,1 tras el mismo presupuesto) pero ambos fallan la recuperación en el centro del contexto. Los híbridos 3:1 conservan 7 capas softmax y recuperan la recuperación real, a costa de un caché mayor. Frente al modelo base, todas las variantes pierden entre 8 y 22 puntos en tareas cortas (HellaSwag, ARC-Easy, PIQA) y quedan en 0 % en GSM8K estricto.

## Limitaciones y advertencias
- El propio autor lo declara un artefacto de investigación claramente peor que el modelo base, no apto como modelo de chat ni de razonamiento.
- Recuperación nula en profundidades intermedias del contexto (0 % en passkey y NIAH entre 0,25 y 0,75); solo acierta por recencia en profundidad 1,0.
- Rendimiento pobre en los primeros ~64 tokens de la secuencia (PPL 175 en tokens 0-64 frente a 26,8 en 512-1.024); un prompt de 5 tokens puede generar texto degenerado.
- Razonamiento matemático prácticamente inexistente (0 % estricto en GSM8K).
- Un solo seed, 40 millones de tokens, 0,6B de parámetros, 8 secuencias held-out y 3 agujas por celda: los resultados tienen alta varianza estadística.
- La columna del modelo base no es un control reentrenado con los mismos 40 millones de tokens, por lo que la comparación no aísla por completo el efecto de la arquitectura.
- Requiere `trust_remote_code=True` y un fork parcheado de la librería de retention; no hay soporte documentado en backends estándar de producción.
- Riesgo de alucinación alto en tareas de recuperación y razonamiento, dado el bajo rendimiento en benchmarks.
- Licencia apache-2.0: permite uso comercial, pero el modelo no es funcionalmente apto para producción.
- Idiomas soportados no disponibles; no hay garantía multilingüe.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-PowerRetention-100
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Variante gdn_100: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-GatedDeltaNet-100
- Variante pr_hybrid_3_1: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-PowerRetention-Hybrid-3to1
- Variante gdn_hybrid_3_1: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-GatedDeltaNet-Hybrid-3to1
- Fork de retention: https://github.com/m-a-n-i-f-e-s-t/retention

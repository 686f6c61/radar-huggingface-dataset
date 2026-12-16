# Theunixroot/Qwen3-0.6B-Base-GatedDeltaNet-100

## Resumen

Qwen3-0.6B-Base-GatedDeltaNet-100 (etiquetado como `gdn_100`) es un artefacto de investigación publicado por el usuario Theunixroot sobre el modelo base Qwen/Qwen3-0.6B-Base. Se trata de un experimento controlado en el que las 28 capas de atención softmax del transformer original se sustituyen por un mixer de estado fijo basado en Gated DeltaNet (regla delta con compuertas), manteniendo los MLP, embeddings y normalizaciones originales y reutilizando las proyecciones de atención. El modelo se reentrena con un presupuesto de 40 millones de tokens mediante destilación capa por capa y una fase posterior de destilación KL contra el modelo base congelado.

El objetivo no es ofrecer un modelo utilizable, sino servir de referencia reproducible para comparar mecanismos de atención lineal subcuadrática frente a atención softmax en un mismo protocolo de entrenamiento. El propio autor lo declara explícitamente: es "mucho peor" que el modelo original en calidad y se publica por reproducibilidad, no como modelo de chat o razonamiento. Su interés técnico radica en el coste de inferencia: un estado de solo 14 MiB a 128K de contexto, decodificación plana de 39,6 tok/s hasta 128K y capacidad de ejecutar 64K de contexto en una GPU GTX 1050 de 2 GB, donde el modelo base agota la memoria a 8K.

Con 596.509.120 parámetros (0,6B), licencia Apache 2.0 y pesos en safetensors BF16, el modelo está pensado para investigadores que trabajen en mecanismos de atención lineal, retención y destilación de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con las 28 capas de atención softmax sustituidas por Gated DeltaNet (mixer de estado fijo, estado de 128 x 128 por cabeza KV); nuevas matrices `a_proj` y `b_proj` |
| Parametros totales | 596.509.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con secuencias de hasta 16K en los pasos finales; evaluado hasta 32K y con decodificación medida hasta 128K |
| Tipos de cuantizacion | No se documentan cuantizaciones oficiales; los benchmarks en GTX 1050 usan INT4 g128 + INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, `lm_head` atado a `embed_tokens`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B-Base y reemplaza cada capa de atención softmax por Gated DeltaNet, un mecanismo de atención lineal con regla delta y compuertas que mantiene un estado recurrente de tamaño fijo (128 x 128 por cabeza KV). Las proyecciones de atención originales se reutilizan y se añaden dos proyecciones nuevas (`a_proj`, `b_proj`); los MLP, embeddings y normas no se modifican. El código de modelado reside en el propio repositorio (`modeling_brumby.py`) y requiere `trust_remote_code=True`, además de un fork parcheado de `m-a-n-i-f-e-s-t/retention` (parches incluidos en `retention_fork/`). Hay dos backends: `fla` (flash-linear-attention, sm_80+, usado en entrenamiento y en las mediciones con H100) y `pytorch` (referencia portable por chunks, usada en la GTX 1050).

El protocolo de entrenamiento es idéntico al del modelo hermano `pr_100` (PowerRetention): destilación capa por capa de cada mixer contra la atención original con WikiText-2 y secuencias de 128 tokens, seguida de una fase de "Metamorphosis" con pérdida KL contra el modelo base congelado más entropía cruzada en fragmentos de 1024 tokens. Se entrenó durante 1221 pasos x 32768 tokens = 40.009.728 tokens de longcrawl64 (shards 0-7), semilla 0, learning rate 3e-4 coseno con mínimo 0,1 y warmup de 50 pasos; los pasos 977-1221 se hicieron con contexto de 16K. El coste fue de 1,17 GPU-horas (70 minutos) en una NVIDIA H100 PCIe de 80 GB. La perplejidad de validación (longcrawl64 shard 255, 8 secuencias) pasó de 108 a 24,1 durante el entrenamiento.

## Capacidades

- Generación de texto autoregresiva básica (pipeline `text-generation`), con calidad muy degradada respecto al modelo base.
- Razonamiento y matemáticas: colapso práctico; GSM8K (primeros 100 problemas) da 0 % estricto y 3 % flexible.
- Comprensión de lenguaje corta: HellaSwag 33 % (acc_norm), ARC-Easy 48 % (acc), PIQA 61 % (acc_norm), entre 8 y 20 puntos por debajo del base.
- Recuperación de contexto largo: prácticamente nula; Passkey 2 % de media entre 2K y 32K y NIAH 0 % de media, con un único acierto de 3 claves a 32K en profundidad 1.0.
- Tool calling / function calling: no documentado ni esperado en un artefacto de investigación sin ajuste de instrucciones.
- Agentes y razonamiento multi-paso: no soportado de forma fiable por la degradación de calidad.
- Capacidades multilingües: no disponibles; no se documentan idiomas.
- Capacidad especial: estado recurrente de tamaño fijo (14 MiB a 128K) que permite decodificación plana de 39,6 tok/s hasta 128K y contexto de 64K en GPUs de 2 GB.

## Casos de uso

- Investigación en mecanismos de atención lineal: el modelo sirve como referencia reproducible para comparar Gated DeltaNet frente a atención softmax y frente a PowerRetention bajo el mismo protocolo de 40M tokens, con los JSON de métricas en `metrics/`.
- Estudio de destilación de mixers: permite analizar cómo se comporta la destilación capa por capa de atención softmax a Gated DeltaNet y qué se pierde en la fase de Metamorphosis con KL contra el profesor.
- Evaluación de coste de memoria en contexto largo: su estado de 14 MiB a 128K lo convierte en un banco de pruebas para medir el ahorro de caché KV frente a los 14.340 MiB del modelo base.
- Experimentos en hardware de gama baja: con cuantización INT4 g128 + INT8 cabe en una GTX 1050 de 2 GB con 64K de contexto y 489 MiB de pico, útil para validar kernels portables (`pytorch`) en GPUs antiguas.
- Benchmarking de kernels de atención lineal: permite comparar los backends `fla` y `pytorch` y medir el efecto de optimizaciones deliberadamente excluidas (Tensor Cores, BF16 nativo, GQA nativo, chunked prefill, CUDA Graphs).
- Reproducción de resultados académicos: los scripts, parches de `retention_fork/` y el fichero `env_freeze.txt` permiten replicar el entrenamiento en una sola H100 en poco más de una hora.

## Benchmarks y rendimiento

| Metrica | Qwen3-0.6B-Base | pr_100 | gdn_100 |
|---|---:|---:|---:|
| PPL de validación durante entrenamiento, inicial -> final (longcrawl64 shard 255) | n/a | 920 -> 17,2 | 108 -> 24,1 |
| PPL de evaluación a 1K / 8K / 32K (sin caché) | 17,0 / 12,0 / 11,4 | 30,8 / 25,3 / 27,5 | 34,7 / 29,3 / 32,5 |
| Passkey, media entre 2K y 32K | 100 % | 20 % | 2 % |
| NIAH, media entre 2K y 32K | 100 % | 12 % | 0 % |
| HellaSwag acc_norm / ARC-Easy acc / PIQA acc_norm | 54 % / 66 % / 70 % | 34 % / 47 % / 62 % | 33 % / 48 % / 61 % |
| GSM8K (primeros 100), estricto / flexible | 52 % / 52 % | 0 % / 1 % | 0 % / 3 % |
| Decodificación en H100 a 32K / 128K (tok/s) | 56,2 / 31,6 | 31,0 / 30,8 | 39,6 / 39,6 |
| Caché en H100 a 128K | 14.340 MiB | 1.019 MiB | 14 MiB |
| Memoria pico en H100 a 128K (prefill en una llamada) | 18.899 MiB | 5.579 MiB | 13.072 MiB |
| GTX 1050 2 GB (INT4 g128 + INT8): contexto máximo / pico | OOM a 8193 (923 MiB a 4K) | 64K / 1.551 MiB | 64K / 489 MiB |
| GTX 1050 2 GB, decodificación a contexto máximo (tok/s) | 0,83 | 3,04 | 3,15 |

La columna en negrita del original corresponde a este modelo. Todas las cifras son medidas; los JSON en bruto están en `metrics/` (`fase1_comparativa.json` reúne los tres modelos). La PPL de validación durante entrenamiento y la PPL de evaluación por longitud usan textos y longitudes distintos y no deben compararse entre sí.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos BF16 de unos 1,2 GB; en H100 la memoria pico a 128K con prefill en una sola llamada es de 13.072 MiB, y la caché/estado a 128K es de 14 MiB.
- GPU recomendadas: NVIDIA H100 PCIe 80 GB para reproducir las mediciones de entrenamiento e inferencia; GPUs sm_80+ para el backend `fla`.
- Cabe en GPU de consumo: sí, con cuantización INT4 g128 + INT8 cabe en una GTX 1050 de 2 GB con 64K de contexto y 489 MiB de pico; decodifica a 3,15 tok/s en ese contexto máximo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y el fork parcheado de `retention`; backends `RETENTION_GDN_BACKEND=fla` o `pytorch`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en H100, 39,6 tok/s de decodificación tanto a 32K como a 128K (plano gracias al estado fijo), frente a 56,2/31,6 tok/s del base; en GTX 1050 a contexto máximo, 3,15 tok/s frente a 0,83 tok/s del base.
- Entorno de referencia: `transformers` 5.26.0, `torch` 2.14.1 y `flash-linear-attention` 0.6.1 (la ejecución en GTX 1050 usó `transformers` 5.20.2). Con `transformers` 5.x aparece en la carga un mensaje `[ERROR]` de lint de docstring que es inocuo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (PPL eval 8K / 32K) | Recuperacion (Passkey media) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Qwen3-0.6B-Base (original) | 0,6B | 32K+ | 12,0 / 11,4 | 100 % | Apache 2.0 | Hugging Face |
| Theunixroot/Qwen3-0.6B-Base-PowerRetention-100 (`pr_100`) | 0,6B | 64K en 2 GB | 25,3 / 27,5 | 20 % | Apache 2.0 | Hugging Face |
| Theunixroot/Qwen3-0.6B-Base-GatedDeltaNet-100 (`gdn_100`) | 0,6B | 64K en 2 GB; medido a 128K | 29,3 / 32,5 | 2 % | Apache 2.0 | Hugging Face |

Frente a `pr_100`, `gdn_100` es peor en calidad (PPL de validación 24,1 frente a 17,2; PPL de evaluación 29,3/32,5 frente a 25,3/27,5 a 8K/32K) y en recuperación de contexto largo (2 % frente a 20 % de Passkey), pero mejor en coste de inferencia: estado de 14 MiB frente a 1.019 MiB a 128K, 39,6 tok/s planos frente a 31,0/30,8, y 489 MiB frente a 1.551 MiB de pico en la GTX 1050. Ambos quedan muy por debajo del base original en tareas cortas y colapsan en GSM8K.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo declara explícitamente no apto como modelo de chat o razonamiento; la calidad está muy degradada respecto al base.
- Colapso en matemáticas (GSM8K 0 % estricto / 3 % flexible) y caída de 8 a 20 puntos en HellaSwag, ARC-Easy y PIQA.
- Recuperación de contexto largo prácticamente nula: Passkey 2 % y NIAH 0 % de media entre 2K y 32K; el único acierto es 1 de 3 claves a 32K en profundidad 1.0.
- Riesgo alto de alucinación y respuestas incoherentes por la degradación de calidad y la ausencia de ajuste de instrucciones o RLHF.
- Sesgos conocidos: no documentados; al derivar de Qwen3-0.6B-Base hereda los del modelo base, pero no se han evaluado.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es funcionalmente adecuado para producción.
- Limitaciones experimentales: una sola semilla, 40M tokens, 0,6B parámetros, 8 secuencias de validación, 3 needles por celda y GSM8K limitado a 100 problemas; la columna base es el modelo original, no un control reentrenado con los mismos 40M tokens.
- Optimizaciones deliberadamente excluidas para mantener comparabilidad: φ(Q)·S en Tensor Cores (TF32/BF16) para PR, entradas BF16 y GQA nativo para `fla`, chunked prefill en el benchmark (causa del pico de 13.072 MiB a 128K en GDN) y CUDA Graphs para la decodificación.
- Dependencia de código externo: requiere `trust_remote_code=True` y un fork parcheado de `m-a-n-i-f-e-s-t/retention`; el `modeling_brumby.py` compartido importa `retention` aunque se use el backend `pytorch`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-GatedDeltaNet-100
- Modelo hermano `pr_100`: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-PowerRetention-100
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorio `retention` (fork parcheado): https://github.com/m-a-n-i-f-e-s-t/retention

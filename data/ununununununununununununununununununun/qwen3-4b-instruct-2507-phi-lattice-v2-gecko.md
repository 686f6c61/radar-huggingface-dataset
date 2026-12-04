# ununununununununununununununununununun/qwen3-4b-instruct-2507-phi-lattice-v2-gecko

## Resumen

qwen3-4b-instruct-2507-phi-lattice-v2-gecko es un archivo de pesos cuantizados a 4 bits del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario ununununununununununununununununununun. No es un modelo entrenado desde cero, sino una reempaquetación del checkpoint oficial de Qwen (4B parámetros, arquitectura transformer densa) mediante una técnica propia de cuantización denominada «phi-lattice», en su variante v2 con el pase espectral «Gecko». El objetivo es reducir el tamaño del modelo de 7.671,6 MiB en bfloat16 a 2.583,2 MiB (2,97 veces menor) manteniendo la fidelidad de pesos y el rendimiento en tareas downstream.

La relevancia de esta ficha es doble. Por un lado, documenta un formato de cuantización alternativo a los estándares GGUF/AWQ/GPTQ, con métricas de fidelidad de pesos (SQNR) y evaluaciones lm-eval completas frente a la línea base BF16 y frente al cuantizador Q4_K_M de llama.cpp. Por otro, el autor publica un A/B sobre tokens de parada que muestra cómo una configuración incorrecta de `generation_config` puede hundir los resultados de GSM8K de 85,33 a 16,00 sin cambiar los pesos, una advertencia metodológica relevante para cualquiera que replique benchmarks.

El repositorio incluye además una variante por defecto (v3) con «cashback embeddings»: dos flujos de 4 bits cuya suma reconstruye el embedding BF16 con 39,28 dB de SQNR, reduciendo el archivo a 2.235 MiB. El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4B parámetros con licencia Apache 2.0, orientado a generación de texto, razonamiento, código y matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 36 bloques, 252 capas lineales cuantizadas |
| Parametros totales | 4B (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits empaquetado (nibbles uint8) con escalas fp16 por grupo, group_size=64; embeddings y RMSNorm en bfloat16 (variante v3: embeddings en dos flujos de 4 bits con residuo cashback) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | `.pt` empaquetado propio (no safetensors ni GGUF); carga via transformers con `strict=True` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer denso de 36 bloques publicado por el equipo Qwen. Sobre él, esta ficha describe exclusivamente el proceso de cuantización: las 252 capas lineales se empaquetan como nibbles de 4 bits (`uint8`) con escalas `fp16` por grupo de 64 elementos, mientras que los embeddings y las RMSNorm permanecen en `bfloat16`. El archivo original `qwen3_4b_phi_gecko_v2_packed_4bit.pt` ocupa 2.583,2 MiB y contiene 398 tensores que cargan con `strict=True` y 0 claves ausentes; el 12,52% de los pesos lineales cuantizados son ceros exactos.

La innovación declarada es el «pase Gecko» (block=64, métrica espectral alpha=0.5), que frente al control plano phi-lattice v2 reduce la penalización de perplejidad de la cuantización un 26,3% (de 14,72 a 14,05 sobre una línea base BF16 de 12,17 en 6 textos retenidos), con una SQNR de pesos de 19,25 dB frente a 19,63 dB del control. El autor advierte que seis textos son una comprobación de sanidad y que la diferencia cae dentro del ruido de ejecución (±20%), por lo que la tabla lm-eval es la referencia fiable. La variante v3 (descarga por defecto) añade embeddings cashback: dos flujos de 4 bits que reconstruyen el embedding BF16 a 39,28 dB de SQNR, con `lm_head` atado; un único flujo de 4 bits sin el residuo rompe el modelo (PPL de 6 textos 7,395 → 7,712). No se documenta entrenamiento adicional, RLHF ni DPO en esta información.

## Capacidades

- Generación de texto conversacional: el modelo base es un instruct de Qwen3, orientado a diálogo multi-turno.
- Razonamiento y matemáticas: el modelo base reporta 85,90% en GSM8K (BF16) según la tabla del autor.
- Conocimiento general: 70,63% en MMLU (BF16) en la misma tabla.
- Seguimiento de instrucciones: evaluado con IFEval (541 prompts), con 46,58% en `prompt_level_strict_acc` para BF16.
- Comprensión de lenguaje: HellaSwag con 52,56% `acc` y 69,05% `acc_norm` en BF16.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de gama media con memoria limitada: el archivo de 2.583,2 MiB (o 2.235 MiB en la variante v3) permite cargar un modelo de 4B en GPUs consumer de 8 GB o menos, donde el checkpoint BF16 de 7.671,6 MiB no cabría junto con el contexto y el runtime.
- Evaluación de técnicas de cuantización: el repositorio publica SQNR de pesos, perplejidad en 6 textos y resultados lm-eval completos (MMLU, GSM8K, HellaSwag, IFEval), lo que lo convierte en un punto de comparación reproducible frente a Q4_K_M de llama.cpp con el mismo motor de evaluación.
- Investigación sobre formatos de pesos alternativos: el empaquetado `.pt` con nibbles y escalas por grupo sirve como banco de pruebas para estudiar el efecto del tamaño de bloque (64) y de la métrica espectral en la fidelidad del modelo.
- Generación de texto y asistentes conversacionales en entornos con presupuesto de VRAM ajustado: al conservar el 69,02% de MMLU y el 85,06% de GSM8K del original, es adecuado para prototipos de chat y resumen donde no se requiere el checkpoint completo.
- Reproducción de benchmarks con control de tokens de parada: el A/B publicado sobre `generation_config` (GSM8K de 85,33 a 16,00) es material útil para validar pipelines de evaluación antes de publicar resultados.
- Estudio de compresión de embeddings: la variante cashback (742 → 394 MiB de embedding, 39,28 dB de SQNR) permite analizar cuánta calidad se conserva al comprimir la tabla de tokens con dos flujos de 4 bits y un residuo.

## Benchmarks y rendimiento

Resultados lm-eval publicados por el autor, todos con el mismo motor de evaluación en BF16:

| Tarea | Metrica | BF16 base | phi-lattice v2 (plano) | v2-gecko (este repo) | Q4_K_M (llama.cpp) |
|---|---|---:|---:|---:|---:|
| MMLU (14.042 items) | acc (micro-avg) | 70,63% | 68,06% | 69,02% | 69,40% |
| GSM8K (1.319 items) | exact_match strict | 85,90% | 83,93% | 85,06% | 84,84% |
| HellaSwag (10.042 items) | acc | 52,56% | 50,64% | 51,04% | 52,23% |
| HellaSwag (10.042 items) | acc_norm | 69,05% | 67,19% | 67,36% | 68,39% |
| IFEval (541 prompts) | prompt_level_strict_acc | 46,58%† | 45,47% | 46,95% | — |
| IFEval (541 prompts) | inst_level_strict_acc | 60,31%† | 60,07% | 61,03% | — |
| IFEval (541 prompts) | prompt_level_loose_acc | 54,53%† | 51,39% | 55,64% | — |
| IFEval (541 prompts) | inst_level_loose_acc | 66,67%† | 64,87% | 67,87% | — |

† Las celdas BF16 de IFEval son una remedición con la lista de tokens de parada de los modelos reconstruidos (`<|im_end|>` solo), no con la del checkpoint del hub (`<|im_end|>` y `<|endoftext|>`).

Perplejidad y fidelidad de pesos (6 textos retenidos, BF16):

| Checkpoint | SQNR de pesos vs BF16 | PPL 6 textos | Archivo |
|---|---:|---:|---|
| BF16 Qwen3-4B-Instruct-2507 | — | 12,17 | base |
| phi-lattice v2 (control) | 19,63 dB | 14,72 | 4 bits empaquetado |
| v2-gecko (este repo) | 19,25 dB | 14,05 | 4 bits empaquetado (2.583,2 MiB) |

Variante v3 (cashback embeddings, descarga por defecto): HellaSwag `acc` 51,10%, `acc_norm` 67,39%, MMLU 68,92% ± 0,37; GSM8K e IFEval no se volvieron a ejecutar.

## Requisitos de hardware

- VRAM estimada: unos 2,5 GB para los pesos empaquetados en 4 bits (2.583,2 MiB) más overhead de activaciones, KV cache y runtime; la variante v3 baja a 2.235 MiB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para contexto moderado; A100, H100 y RTX 4090 ofrecen margen amplio para lotes mayores y contextos largos.
- GPU consumer: sí, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en tarjetas de 8 GB requiere contexto y lote reducidos.
- Opciones de despliegue: el archivo `.pt` empaquetado se carga con transformers (librería declarada en la model card); para GGUF habría que convertir a ese formato, no incluido en el repo. vLLM, llama.cpp, Ollama y TGI no están documentados para este empaquetado concreto en la información disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|
| qwen3-4b-instruct-2507-phi-lattice-v2-gecko | 4B | no disponible | 69,02% | 85,06% | apache-2.0 | `.pt` 4 bits empaquetado |
| Qwen3-4B-Instruct-2507 (BF16) | 4B | no disponible | 70,63% | 85,90% | apache-2.0 | safetensors BF16 |
| Qwen3-4B-Instruct-2507 Q4_K_M (llama.cpp) | 4B | no disponible | 69,40% | 84,84% | apache-2.0 | GGUF Q4_K_M |
| phi-lattice v2 plano (control) | 4B | no disponible | 68,06% | 83,93% | apache-2.0 | `.pt` 4 bits empaquetado |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye otros modelos de 4B comparables. Frente a Q4_K_M, el formato phi-lattice v2-gecko queda ligeramente por debajo en MMLU (69,02% vs 69,40%) y HellaSwag, y ligeramente por encima en GSM8K (85,06% vs 84,84%) e IFEval, siempre dentro de márgenes estrechos.

## Limitaciones y advertencias

- La evaluación de perplejidad se basa en solo 6 textos; el propio autor reconoce que la mejora del 26,3% es indicativa y cae dentro del ruido de ejecución (±20%).
- El A/B de tokens de parada muestra que la configuración de `generation_config` altera drásticamente los resultados de generación: GSM8K `flexible-extract` pasó de 85,33 a 16,00 en 150 problemas e IFEval `prompt_strict` de 58,33 a 45,83 en 48 prompts con los mismos pesos. Cualquier comparación entre checkpoints debe fijar la lista de tokens de parada.
- El formato `.pt` empaquetado no es un estándar de la comunidad; requiere el código de carga del autor y no es directamente compatible con llama.cpp, vLLM u Ollama sin conversión.
- La variante v3 (cashback) no volvió a ejecutar GSM8K ni IFEval; sus resultados en esas tareas son una extrapolación del autor, no una medición.
- Un único flujo de embedding de 4 bits sin el residuo cashback degrada el modelo de forma medible (PPL 7,395 → 7,712 en 6 textos), por lo que la compresión de embeddings no es trivial.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplica el comportamiento del modelo base Qwen3-4B-Instruct-2507.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero el autor del empaquetado no ofrece garantías sobre la fidelidad del proceso de cuantización en dominios no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-phi-lattice-v2-gecko
- Variante cashback (v3): https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-phi-lattice-v2-cashback
- Benchmark Q4_K_M y procedencia: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-q4km-bench
- A/B de tokens de parada (BF16): https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-q4km-bench/blob/main/evals/eos_ab_bf16_qwen.json
- IFEval BF16 con lista de parada del config: https://huggingface.co/ununununununununununununununununununun/qwen3-4b-instruct-2507-q4km-bench/blob/main/evals/lm_eval_qwen_bf16_eos_fromconfig/ifeval.json
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507

# Xylolabs/Ornith-1.5-9B-MLX-3bit

## Resumen

Ornith-1.5-9B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo denso Ornith-1.5-9B, publicada por Xylolabs. El modelo original lo desarrolla ornith-ai y se presenta como el miembro más ligero de la familia Ornith-1.5, pensado para despliegue en una sola GPU y en dispositivos de borde. Esta variante reduce el peso a 4,126 GB para uso en entornos con memoria limitada, a costa de una pérdida de precisión medible frente a las cuantizaciones de 4, 6 y 8 bits del mismo autor.

El modelo base pertenece a la arquitectura qwen3_5 e incorpora capas de atención lineal GatedDeltaNet junto con atención estándar, según se deduce del mapa de precisión de la model card. El pipeline es text-generation con formato conversacional. La cuantización emplea GPTQ con pesos OBS y un mapa de precisión mixto con grupos de 64 y 128 elementos, más pesos de normalización en BF16/FP32. Su relevancia actual radica en que permite ejecutar un modelo de 9B en Mac con Apple Silicon con un consumo de memoria muy reducido y con decodificación especulativa MTP opcional.

No hay información sobre idiomas soportados, longitud de contexto ni número exacto de parámetros activos en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 con atención lineal GatedDeltaNet y atención estándar; densa |
| Parametros totales | 9B en el modelo base (Ornith-1.5-9B); número exacto no disponible |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine con mapa de precisión mixto: 3-bit (group_size 64 y 128), 4-bit (group_size 128), 8-bit (group_size 64), BF16/FP32 para normas y parámetros de GatedDeltaNet; GPTQ con OBS |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors; incluye un drafter MTP en 8-bit (`model-mtp.safetensors`, 290 MB) |
| Tamaño del repo | 4,1 GB |
| Tamaño de los pesos | 4,126 GB |
| Librería | mlx |
| Modelo base | ornith-ai/Ornith-1.5-9B (commit `489cb97981b8`) |

## Arquitectura y entrenamiento

La model card del modelo base describe Ornith-1.5 como una evolución de Ornith-1.0, que se desarrolló sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, entrenamiento intermedio y postentrenamiento adicionales. La innovación principal de la versión 1.5 es la ampliación del bucle de auto-mejora: en lugar de depender de un conjunto fijo de tareas curadas por humanos y de scaffolds diseñados manualmente, el sistema genera de forma continua nuevas tareas de entrenamiento, descubre estrategias para resolverlas y mejora la política mediante aprendizaje por refuerzo. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO.

En cuanto a esta cuantización, Xylolabs convierte y cuantiza los pesos originales con GPTQ y OBS y aplica un mapa de precisión por capas: el `lm_head` sin atar se mantiene en 4 bits con grupo de 128; los embeddings en 3 bits con grupo de 128; las proyecciones `in_proj_a` e `in_proj_b` de la atención lineal en 8 bits con grupo de 64; las proyecciones de atención (incluidas `in_proj_qkv`, `in_proj_z` y `out_proj`) en 3 bits con grupo de 64; las proyecciones MLP (`gate`, `up`, `down`) en 3 bits con grupo de 128; y las normas junto con `A_log`, `dt_bias` y `conv1d` de GatedDeltaNet en BF16/FP32. La decodificación especulativa MTP está disponible como drafter independiente en `oMLX >= 0.8.6rc1`.

## Capacidades

- Generación de texto y conversación en modo chat, con pipeline text-generation.
- Razonamiento y resolución de problemas, reforzado por el bucle de auto-mejora por RL del modelo base.
- Generación de código y matemáticas, inferida de la naturaleza del postentrenamiento y de los benchmarks publicados del modelo base.
- Decodificación especulativa MTP opcional para reducir latencia en inferencia.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx-lm` sobre Apple Silicon y ocupa 4,126 GB de pesos, lo que permite mantener sesiones de chat multirregla en equipos con 8-16 GB de memoria unificada sin depender de la nube.
- Prototipado de agentes sobre dispositivos de escritorio: la disponibilidad de un drafter MTP en 8-bit permite activar decodificación especulativa para reducir la latencia en bucles de varios pasos, útil para pruebas rápidas antes de migrar a infraestructura mayor.
- Evaluación de cuantizaciones y selección de precisión: la model card publica métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en tres corpus, lo que permite comparar objetivamente el compromiso entre calidad y memoria antes de elegir entre 3, 4, 6 u 8 bits.
- Investigación sobre auto-mejora y RL aplicada a modelos de lenguaje: al ser el miembro más ligero de la familia Ornith-1.5, sirve como referencia reproducible en experimentos de bajo coste sobre generación de tareas y optimización de políticas.
- Despliegue en dispositivos de borde: el tamaño reducido del repositorio (4,1 GB) y la existencia de una variante Mobile del modelo base facilitan su uso en entornos con restricciones estrictas de almacenamiento y VRAM.
- Generación de texto en pipelines de datos: integrable mediante `mlx_lm.generate` o `omlx serve` para tareas batch de generación cortas, como etiquetado, resúmenes o reescritura de texto, donde la fidelidad exacta al modelo BF16 es menos crítica.
- Educación e inspección de cuantizaciones GPTQ: el mapa de precisión por capas documentado sirve como ejemplo práctico de cómo distribuir bits entre componentes de atención lineal, atención estándar, MLP y embeddings.

## Benchmarks y rendimiento

La model card reporta la fidelidad de cada cuantización frente a la referencia PyTorch BF16 (evaluada en `fp16` a 8 bits) sobre WikiText-2 (80x512), chat de texto plano (37x512) y prosa reservada (40x512). La verificación de respuestas se realizó con decodificación greedy en `mlx-lm` (BF16 = 6/7).

| Cuantización | Tamaño (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,126 | 0,171576 | 81,87% | 0,137884 | 85,07% | 0,176864 | 82,12% | 6/7 |
| Xylolabs MLX 8-bit | 9,805 | 0,002737 | 97,41% | 0,001107 | 98,42% | 0,001484 | 98,12% | - |
| Xylolabs MLX 6-bit | 7,566 | 0,005471 | 96,83% | 0,003193 | 97,86% | 0,004809 | 97,25% | 6/7 |
| Xylolabs MLX 4-bit | 5,431 | 0,046265 | 90,18% | 0,032751 | 92,47% | 0,046145 | 90,61% | 6/7 |

No se incluyen resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información proporcionada; la model card enlaza a una imagen de resultados del modelo base, pero los valores numéricos no están disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB para los pesos en 3 bits, más overhead de contexto y activaciones; el consumo real depende de la longitud de contexto, que no está documentada.
- GPU recomendadas: hardware de Apple Silicon con soporte MLX (chips de la serie M); no se indica soporte para GPUs NVIDIA, AMD o CUDA en la información disponible.
- Cabe en GPUs de consumo: sí, en Mac con memoria unificada de 8 GB o superior; no hay datos para GPUs de consumo con CUDA.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`) y `oMLX` (versión 0.8.6rc1 o superior para MTP) mediante `omlx serve --model-dir ./models`.
- Latencia y throughput: no disponibles; el drafter MTP reduce latencia pero no se publican cifras concretas.
- Almacenamiento: repositorio de 4,1 GB, más 290 MB del drafter MTP en 8-bit.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Precisión / tamaño |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MLX-3bit (Xylolabs) | 9B base (denso) | no disponible | MIT | Hugging Face, MLX | 3-bit, 4,126 GB, KL WikiText-2 0,1716 |
| Ornith-1.5-9B-MLX-4bit (Xylolabs) | 9B base (denso) | no disponible | MIT | Hugging Face, MLX | 4-bit, 5,431 GB, KL 0,0463, top-1 90,18% |
| Ornith-1.5-9B-MLX-6bit (Xylolabs) | 9B base (denso) | no disponible | MIT | Hugging Face, MLX | 6-bit, 7,566 GB, KL 0,0055, top-1 96,83% |
| Ornith-1.5-9B-MLX-8bit (Xylolabs) | 9B base (denso) | no disponible | MIT | Hugging Face, MLX | 8-bit, 9,805 GB, KL 0,0027, top-1 97,41% |
| ornith-ai/Ornith-1.5-9B (original) | 9B denso | no disponible | no confirmada en esta ficha (el derivado declara MIT) | Hugging Face | BF16 de referencia |

No se dispone de datos comparativos frente a otros modelos de 9B de terceros en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 3 bits degrada notablemente la fidelidad: el acuerdo top-1 baja al 81,87-85,07% frente al 97-98% de las variantes de 6 y 8 bits, y la KL es aproximadamente 3,7 veces mayor que en 4 bits. No es adecuada para tareas que exijan alta exactitud factual.
- La longitud de contexto y los idiomas soportados no están documentados, por lo que no se puede garantizar comportamiento multilingüe ni ventanas largas.
- Riesgo de alucinación incrementado por la agresiva cuantización, especialmente en tareas de razonamiento matemático o factual.
- No hay datos sobre sesgos del modelo base ni sobre su evaluación en tareas de seguridad.
- La licencia MIT del derivado permite uso comercial, pero se recomienda revisar la licencia del modelo base ornith-ai/Ornith-1.5-9B antes de desplegarlo en producción.
- El formato MLX solo es utilizable en hardware Apple Silicon; no hay pesos GGUF, safetensors estándar ni integración directa con vLLM o TGI.
- La versión mínima requerida para la decodificación especulativa MTP es `oMLX >= 0.8.6rc1`, lo que restringe su uso en versiones anteriores.
- El alcance del recuento de parámetros del repositorio no está verificado; no deben inferirse tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Guía de Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit/blob/main/BENCHMARKS.md

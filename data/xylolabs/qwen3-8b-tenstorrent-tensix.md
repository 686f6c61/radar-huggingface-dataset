# Xylolabs/Qwen3-8B-Tenstorrent-Tensix

## Resumen

Qwen3-8B-Tenstorrent-Tensix es una exportación cuantizada de Qwen/Qwen3-8B en formato block-floating-point empaquetado por tiles, publicada por Xylolabs para su ejecución en NPUs Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El proyecto es comunitario e independiente: no está afiliado ni respaldado por Tenstorrent Inc. Su propósito es hacer viable la inferencia de un modelo denso de 8.200 millones de parámetros sobre aceleradores Tenstorrent mediante el runtime tensix-runner y el stack tt-metal/ttnn/tt-forge.

El modelo base Qwen3-8B es un transformer causal denso de 36 capas con atención GQA (32 cabezas de consulta y 8 de clave/valor), 32.768 tokens de contexto nativo y hasta 131.072 con extensión YaRN. Esta exportación ofrece dos variantes: `bfp4-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`) de 7,164 GB y `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en `bf16`) de 9,881 GB.

Es relevante porque demuestra que es posible servir un modelo de razonamiento de 8B en hardware Tenstorrent con pérdidas de calidad medidas (KL media de 0,0342 en la variante 4 bits y 0,0010 en la de 8 bits), con tasas de generación de 68,86 tok/s en una sola chip Blackhole p300c y 109,79 tok/s en configuración TP2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parametros totales | 8.200 millones (6.950 millones sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativo; 131.072 con YaRN |
| Tipos de cuantizacion | Block-floating-point empaquetado por tiles Tensix: `bfloat4_b` (MLP) + `bfloat8_b` (atención) en `bfp4-packed/`; `bfloat8_b` (atención y MLP) en `bfp8-packed/`; resto en `bf16` |
| Idiomas soportados | El modelo base Qwen3 declara soporte de más de 100 idiomas y dialectos; la model card de esta exportación no lista idiomas específicos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados por tiles Tensix (no directamente cargables en Transformers sin desempaquetar a `bf16`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer causal denso con normalización y atención de tipo GQA, entrenado en dos fases (pretraining y post-training) por el equipo Qwen. La model card del modelo base menciona mejoras en razonamiento, seguimiento de instrucciones, capacidades de agente y multilingüismo, así como un modo de razonamiento conmutables mediante etiquetas think dentro de un mismo modelo. No se proporcionan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni los detalles de RLHF/DPO.

La contribución específica de esta exportación es la cuantización block-floating-point con empaquetado por tiles para el formato de datos nativo de Tensix. Los pesos se reorganizan en tiles compatibles con ttnn y se almacenan en `bfloat4_b` o `bfloat8_b` según la carpeta. La pérdida de calidad se cuantifica mediante divergencia KL sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano): 0,0342 para `bfp4-packed/` y 0,0010 para `bfp8-packed/`. El runtime requerido es tensix-runner en el commit `e4361257` o posterior, y las herramientas de desempaquetado a `bf16` están en el repositorio tensix-bfp-gptq.

## Capacidades

- Generación de texto en modo conversacional y en modo de razonamiento, con conmutación entre ambos mediante etiquetas think.
- Razonamiento matemático y lógico, con mejoras declaradas por Qwen frente a QwQ en modo pensamiento y frente a Qwen2.5 instruct en modo no pensamiento.
- Generación de código y tareas de programación.
- Soporte de tool calling y function calling en ambos modos (pensamiento y no pensamiento).
- Capacidades de agente y razonamiento multi-paso con integración de herramientas externas.
- Multilingüismo: el modelo base declara más de 100 idiomas y dialectos, con seguimiento de instrucciones y traducción; la exportación no restringe ni amplía ese conjunto.
- Contexto largo de hasta 131.072 tokens mediante configuración YaRN.
- No se declaran capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Atención al cliente automatizada: con 32.768 tokens de contexto nativo (131.072 con YaRN), el modelo puede mantener conversaciones multi-turno largas con historial extenso y documentación de soporte adjunta, ejecutándose en NPUs Tenstorrent de bajo consumo (80,8 W en una Blackhole p300c).
- Asistente de código en entornos con hardware Tenstorrent: el soporte de tool calling y el modo de razonamiento permiten integrar el modelo en pipelines de revisión de código o generación de parches donde el despliegue se haga sobre TT-QuietBox en lugar de GPUs.
- Despliegue en infraestructura de bajo consumo energético: la variante `bfp4-packed/` consume 1,109 J/token en una chip y 1,266 J/token en TP2, lo que la hace adecuada para entornos con presupuesto térmico o eléctrico restringido (180 W TDP por chip).
- Razonamiento matemático y análisis técnico por lotes: el modo de razonamiento con etiquetas think permite resolver problemas de varios pasos en tareas offline donde la latencia no es crítica y prima la precisión.
- Traducción y procesamiento multilingüe: el soporte declarado de más de 100 idiomas del modelo base lo habilita para tareas de traducción y generación multilingüe, aunque la validación de calidad de esta exportación solo se midió en inglés y coreano.
- Agentes autónomos con herramientas: el modelo puede orquestar llamadas a funciones externas en modo pensamiento y no pensamiento, útil para automatización de flujos internos con verificación de resultados.
- Evaluación e investigación en cuantización block-floating-point: las dos variantes con KL medida permiten estudiar el compromiso entre precisión y tamaño (7,164 GB frente a 9,881 GB) en hardware Tensix.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, `--kernels` trazados, ttnn 0.83.0; paridad greedy 32/32 en 1 chip y TP2):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 |
| `bfp4-packed/` | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 |
| `bfp4-packed/` | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 |
| `bfp8-packed/` | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 |

Calidad de cuantización (divergencia KL sobre 16.240 posiciones en inglés y coreano, WikiText-2 y Wikipedia en coreano):

| Carpeta | Precisión | Tamaño (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atención `bfloat8_b`; resto `bf16` | 7,164 | 0,0342 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 9,881 | 0,0010 |

No se han publicado en la información disponible resultados de benchmarks estándar del modelo base (MMLU, HumanEval, GSM8K) para esta exportación; la model card remite a la documentación de Qwen3 para las evaluaciones del modelo original.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c y arquitecturas compatibles con tt-metal/ttnn). No está pensado para GPU NVIDIA/AMD ni para CPU.
- Tamaño en disco: 7,164 GB para `bfp4-packed/` y 9,881 GB para `bfp8-packed/`; el repositorio completo ocupa 14,5 GB.
- Configuraciones medidas: 1 chip, 2 chips en tensor parallel (TP2) y 4 chips en TP4 sobre Blackhole p300c (TT-QuietBox 2, 180 W TDP por chip).
- Consumo: 80,8 W (1 chip, `bfp4-packed/`), 147,9 W (TP2) y 207,8 W (TP4).
- Runtime: tensix-runner en el commit `e4361257` o posterior; ttnn 0.83.0 en las mediciones.
- Despliegue en GPU de consumo: no aplica en el formato empaquetado. Es posible desempaquetar a `bf16` con `python -m tensix_bfp.packed unpack` del repositorio tensix-bfp-gptq para cargar en Transformers, pero la información disponible no detalla requisitos de VRAM para ese camino.
- Latencia y throughput: ver la tabla de benchmarks; el mejor rendimiento de generación medido es 109,79 tok/s con TP2 en `bfp4-packed/`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Tenstorrent-Tensix (`bfp4-packed/`) | 8,2B | 32.768 (131.072 con YaRN) | Block-floating-point empaquetado para Tensix; 7,164 GB | Apache 2.0 | Hugging Face, 64 descargas |
| Qwen3-8B-Tenstorrent-Tensix (`bfp8-packed/`) | 8,2B | 32.768 (131.072 con YaRN) | Block-floating-point empaquetado para Tensix; 9,881 GB | Apache 2.0 | Hugging Face, 64 descargas |
| Qwen/Qwen3-8B (base) | 8,2B | 32.768 (131.072 con YaRN) | safetensors `bf16` para GPU/CPU | Apache 2.0 | Hugging Face, modelo oficial |
| Otras cuantizaciones de Qwen3-8B (GGUF, AWQ, GPTQ) | 8,2B | 32.768 (131.072 con YaRN) | Formatos para llama.cpp, vLLM y GPUs | Apache 2.0 | Ecosistema comunitario |

La comparativa relevante es frente al modelo base y a sus cuantizaciones para GPU: esta exportación sacrifica portabilidad (requiere tensix-runner y hardware Tensix) a cambio de ejecución nativa en NPUs Tenstorrent con consumo medido y pérdida de calidad cuantificada. No se dispone de datos de benchmarks comparativos directos con otras cuantizaciones en la información proporcionada.

## Limitaciones y advertencias

- Requiere hardware Tenstorrent Tensix y el runtime tensix-runner (commit `e4361257` o posterior); no es ejecutable directamente en GPUs ni en llama.cpp/Ollama sin desempaquetar a `bf16`.
- Los pesos están empaquetados por tiles: cargarlos en Transformers exige el proceso de desempaquetado de tensix-bfp-gptq.
- La cuantización introduce pérdida de calidad: KL media de 0,0342 en `bfp4-packed/` frente a 0,0010 en `bfp8-packed/`; la variante de 4 bits es más rápida y pequeña pero menos fiel.
- La evaluación de calidad de la cuantización solo cubre inglés y coreano (16.240 posiciones); no hay validación publicada en otros idiomas ni en tareas de código o matemáticas.
- Riesgo de alucinación inherente al modelo base Qwen3-8B; no se han publicado evaluaciones específicas de esta exportación.
- El proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base se documentan en el fichero NOTICE del repositorio.
- El rendimiento medido es con batch 1 y decodificación simple; no hay datos publicados de throughput con batching mayor.
- La model card no lista los idiomas soportados por la exportación; la cifra de más de 100 idiomas proviene del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arxiv:2309.00071): https://arxiv.org/abs/2309.00071
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388

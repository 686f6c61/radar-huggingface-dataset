# Xylolabs/Qwen3-8B-Tensix-BFP4

## Resumen

Qwen3-8B-Tensix-BFP4 es una exportación cuantizada en block floating point (BFP) del modelo Qwen/Qwen3-8B, publicada por Xylolabs para ejecutarse sobre aceleradores NPU Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole) mediante el runtime `tensix-runner` y la pila `tt-metal`/`ttnn`. El modelo base es un transformer denso causal de 8.200 millones de parámetros (6.950 millones sin embeddings), 36 capas y atención con GQA (32 cabezas de consulta y 8 de clave/valor), con una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN.

El problema que resuelve es llevar un LLM de 8B a hardware Tensix con pérdida de calidad controlada: el repositorio ofrece dos carpetas empaquetadas en tiles, `bfp4-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`; 7,164 GB, KL media de 0,0342) y `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en `bf16`; 9,881 GB, KL media de 0,0010). La KL se midió sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano).

Es relevante para desarrolladores que evalúan alternativas de inferencia fuera de GPU: el autor publica mediciones en Blackhole p300c (TT-QuietBox 2) con decodificación trazada, alcanzando hasta 7.859 tok/s de prefill (pp512) con TP4 y 109,79 tok/s de generación (tg128, d0) con TP2 en `bfp4-packed/`. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA 32Q/8KV |
| Parametros totales | 8,2B (6,95B sin embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | Block floating point Tensix: `bfloat4_b` (MLP en `bfp4-packed`), `bfloat8_b` (atención y MLP en `bfp8-packed`), `bf16` en el resto |
| Idiomas soportados | 100+ idiomas y dialectos segun la model card de Qwen3; el campo `language` del repo no esta poblado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); se pueden desempaquetar a `bf16` para Transformers con `python -m tensix_bfp.packed unpack` |
| Tamano del repo | 14,5 GB (carpetas `bfp4-packed/` 7,164 GB y `bfp8-packed/` 9,881 GB) |
| Modelo base | Qwen/Qwen3-8B |
| Libreria | transformers (formato desempaquetado); tensix-runner para ejecucion nativa |
| Hardware objetivo | Tenstorrent Tensix (Blackhole p300c, Wormhole) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer causal denso con 36 capas, normalización RMSNorm, atención con GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto nativa de 32.768 tokens que se extiende a 131.072 mediante interpolación YaRN. El modelo base se entrenó en dos fases (pretraining y post-training) por el equipo Qwen; la model card original destaca el entrenamiento con modos de razonamiento y sin razonamiento conmutables dentro del mismo modelo, y mejoras en alineación con preferencias humanas. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset del modelo base.

La innovación específica de esta ficha es la cuantización en block floating point empaquetada en tiles Tensix: los pesos de atención y MLP se almacenan en formatos `bfloat8_b` y `bfloat4_b` compatibles con las unidades de cómputo Tensix, mientras que el resto de pesos permanece en `bf16`. El autor reporta una pérdida de calidad medida como divergencia KL media frente al modelo en `bf16` sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano: 0,0342 para `bfp4-packed/` y 0,0010 para `bfp8-packed/`. La cuantización se generó con la herramienta `tensix-bfp-gptq` de Xylolabs. El runtime `tensix-runner` (commit `e4361257` o posterior) es requisito para cargar las carpetas empaquetadas.

## Capacidades

- Generación de texto en modo conversacional y de razonamiento, con conmutación entre modo con etiquetas think y modo sin razonamiento dentro del mismo modelo.
- Razonamiento lógico, matemáticas y generación de código, con mejoras declaradas por Qwen frente a QwQ en modo razonamiento y frente a Qwen2.5 instruct en modo sin razonamiento.
- Soporte de agentes e integración con herramientas externas (tool calling / function calling) en ambos modos.
- Seguimiento de instrucciones multilingüe y traducción en más de 100 idiomas y dialectos.
- Escritura creativa, role-playing y diálogos multiturno con alineación con preferencias humanas.
- Contexto largo: 32.768 tokens nativos y hasta 131.072 con YaRN.
- Ejecución en NPU Tensix con paralelismo tensorial (TP2 y TP4) y kernels trazados.

## Casos de uso

- Inferencia en servidores con NPU Tenstorrent: sustituir GPUs por aceleradores Tensix en despliegues de generación de texto, usando `bfp4-packed/` para maximizar throughput (109,79 tok/s en tg128 con TP2 en Blackhole p300c) o `bfp8-packed/` cuando la fidelidad es prioritaria (KL de 0,0010).
- Atención al cliente automatizada: conversaciones multiturno con contexto largo gracias a los 32.768 tokens nativos (ampliables a 131.072 con YaRN), con coste energético medido de 1,109 J/token en configuración de un chip `bfp4-packed/`.
- Asistentes de código en pipelines de CI/CD: el modelo base soporta tool calling y razonamiento multietapa; la variante cuantizada permite ejecutarlo en nodos con NPU Tensix sin GPU dedicada.
- Procesamiento de documentos largos en coreano e inglés: la cuantización se validó específicamente sobre WikiText-2 y Wikipedia en coreano, lo que la hace adecuada para tareas de resumen y extracción en esos idiomas.
- Razonamiento matemático y resolución de problemas con modo razonamiento activado (etiquetas think), útil en entornos educativos o de análisis donde se requiere traza de pensamiento.
- Evaluación comparativa de cuantizaciones: usar `bfp4-packed/` y `bfp8-packed/` como referencia para medir el impacto de BFP4 frente a BFP8 en tareas propias antes de fijar una configuración de producción.
- Despliegue en clústeres multi-chip: con TP2 en `bfp4-packed/` se obtienen 5.554 tok/s de prefill y 109,79 tok/s de generación con 147,9 W, útil para servicios de baja latencia con presupuesto energético ajustado.

## Benchmarks y rendimiento

Benchmarks medidos por el autor en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`; paridad greedy 32/32 en 1 chip, TP2 y `bfp8-packed/` TP4):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.864 | 68,86 | 60,61 | 80,8 | 1,109 |
| `bfp4-packed/` | 2 (TP2) | 5.554 | 109,79 | 94,84 | 147,9 | 1,266 |
| `bfp4-packed/` | 4 (TP4) | 7.859 | 86,46 | 93,51 | 207,8 | 2,106 |
| `bfp8-packed/` | 1 | 3.594 | 53,64 | 48,27 | 81,9 | 1,503 |
| `bfp8-packed/` | 2 (TP2) | 4.992 | 84,28 | 75,05 | 147,8 | 1,646 |
| `bfp8-packed/` | 4 (TP4) | 6.974 | 95,41 | 85,83 | 239,1 | 2,343 |

Calidad de cuantización (KL media frente a `bf16`, 16.240 posiciones en WikiText-2 y Wikipedia en coreano):

| Carpeta | Precision | Tamano (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atencion `bfloat8_b`; resto `bf16` | 7,164 | 0,0342 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto `bf16` | 9,881 | 0,0010 |

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible; la model card remite al blog y la documentación de Qwen3 para las evaluaciones del modelo base.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c en las mediciones; se menciona Wormhole en las marcas registradas). No es un modelo para inferencia en GPU estándar sin desempaquetar a `bf16`.
- Tamaño en disco: 7,164 GB (`bfp4-packed/`) y 9,881 GB (`bfp8-packed/`); el repositorio completo ocupa 14,5 GB.
- Configuraciones validadas: 1 chip, 2 chips con TP2 y 4 chips con TP4 sobre Blackhole p300c.
- Consumo medido: 80,8 W con un chip (`bfp4-packed/`) hasta 239,1 W con TP4 (`bfp8-packed/`).
- Eficiencia energética: 1,109 J/token en el mejor caso (`bfp4-packed/`, 1 chip) y 2,343 J/token en el peor (`bfp8-packed/`, TP4).
- Despliegue: `tensix-runner` (commit `e4361257` o posterior) con `tt-metal`/`ttnn` 0.83.0 y `tt-forge`; para Transformers hay que desempaquetar a `bf16` con `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- VRAM en GPU: no disponible; el modelo está orientado a NPU Tensix y no se publican requisitos de VRAM para GPU.
- Latencia y throughput: ver tabla de benchmarks (hasta 7.859 tok/s de prefill y 109,79 tok/s de generación).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-Tensix-BFP4 (este) | 8,2B (6,95B sin embeddings) | 32.768 (131.072 con YaRN) | BFP Tensix (`bfloat4_b`/`bfloat8_b`), NPU Tenstorrent | Apache 2.0 | Hugging Face, 29 descargas |
| Qwen/Qwen3-8B (base) | 8,2B (6,95B sin embeddings) | 32.768 (131.072 con YaRN) | safetensors `bf16`, GPU/CPU | Apache 2.0 | Hugging Face, modelo oficial |
| Qwen3-8B en cuantizacion GGUF (p. ej. Q4_K_M) | 8,2B | 32.768 (131.072 con YaRN) | GGUF, llama.cpp/Ollama en GPU y CPU | Apache 2.0 | multiples repos comunitarios |
| Qwen3-8B en cuantizacion AWQ/GPTQ | 8,2B | 32.768 (131.072 con YaRN) | safetensors cuantizado, GPU con vLLM/TGI | Apache 2.0 | multiples repos comunitarios |

La diferencia principal frente a las alternativas es el backend de ejecución: esta variante solo es práctica sobre NPU Tensix con `tensix-runner`, mientras que las cuantizaciones GGUF, AWQ y GPTQ apuntan a GPU y CPU convencionales. La calidad de cuantización publicada (KL de 0,0342 en BFP4 y 0,0010 en BFP8) no tiene equivalente directo publicado en la información disponible para las otras variantes.

## Limitaciones y advertencias

- Dependencia fuerte de hardware y software: requiere Tenstorrent Tensix y `tensix-runner` `e4361257` o posterior; no se puede ejecutar directamente en GPU sin desempaquetar a `bf16`.
- La cuantización BFP4 introduce una divergencia KL media de 0,0342, notablemente superior a la de BFP8 (0,0010); para tareas sensibles a la fidelidad conviene usar `bfp8-packed/`.
- La evaluación de calidad de la cuantización se limitó a 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano); no hay datos publicados para otros idiomas ni para tareas de código o matemáticas.
- No se han publicado benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) para esta variante cuantizada.
- El modelo base puede alucinar y presenta sesgos heredados de sus datos de entrenamiento; no hay análisis específico de sesgos para la versión cuantizada.
- El campo de idiomas del repositorio no está poblado; el soporte de 100+ idiomas proviene de la model card de Qwen3-8B y no se ha verificado tras la cuantización.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto es comunitario e independiente, sin afiliación ni respaldo de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El repositorio tiene muy poca tracción (29 descargas, 0 likes) y se actualizó por última vez en diciembre de 2026; conviene verificar el estado del runtime antes de usarlo en producción.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-8b-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (block floating point): https://arxiv.org/abs/2309.00071
- Paper referenciado (Qwen3): https://arxiv.org/abs/2505.09388

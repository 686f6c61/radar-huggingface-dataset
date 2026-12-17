# Xylolabs/Qwen3-8B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3-8B-Tensix-BFP4 es una exportación cuantizada en punto flotante por bloques (BFP) de Qwen/Qwen3-8B, empaquetada en tiles para su ejecución sobre las NPU Tensix de Tenstorrent (Wormhole/Blackhole) mediante el runtime `tensix-runner`. El modelo conserva la arquitectura del Qwen3-8B original (transformer causal denso, 8.2B parámetros totales, 6.95B no-embedding, 36 capas, GQA con 32 cabezas Q y 8 KV, contexto nativo de 32 768 tokens ampliable a 131 072 con YaRN) y sustituye parte de los pesos por formatos `bfloat4_b` y `bfloat8_b` propios de los bloques Tensix.

El objetivo es reducir el espacio de pesos y el consumo de energía para inferencia en hardware de Tenstorrent, no para GPU convencionales. Se distribuyen dos variantes: `bfp4-packed/` (7.164 GB, MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`, KL media de 0.0342) y `bfp8-packed/` (9.881 GB, atención y MLP en `bfloat8_b`, KL media de 0.0010). Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), empaquetado en tiles Tensix con BFP |
| Parametros totales | 8.2B (6.95B no-embedding) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 32 768 tokens nativos; 131 072 con YaRN |
| Tipos de cuantizacion | `bfloat4_b` (MLP en bfp4), `bfloat8_b` (atención/MLP), `bf16` para el resto; cuantización BFP por bloques |
| Idiomas soportados | Más de 100 idiomas y dialectos según el modelo base Qwen3; la model card no detalla lista |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desembalables a `bf16` para Transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer causal denso Qwen3-8B: 36 capas, GQA con 32 cabezas de consulta y 8 de clave/valor, contexto nativo de 32 768 tokens ampliable a 131 072 mediante YaRN. Qwen3 se entrenó en dos fases (preentrenamiento y post-entrenamiento) con soporte de modo thinking y non-thinking conmutables dentro del mismo modelo, y con alineación de preferencias orientada a instrucciones, agentes y multilingüismo. La model card no proporciona el número de tokens de entrenamiento ni la composición del dataset.

La contribución específica de esta ficha es la cuantización BFP por bloques con empaquetado en tiles para Tensix (`tt-metal`, `ttnn`, `tt-forge`). El pipeline, disponible en `XylolabsInc/tensix-bfp-gptq`, permite desempaquetar a `bf16` para su uso en Transformers. Las métricas de fidelidad reportadas son KL media de 0.0342 para `bfp4-packed/` y 0.0010 para `bfp8-packed/`, calculadas sobre 16 240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano).

## Capacidades

- Generación de texto y razonamiento en modo thinking y non-thinking conmutables.
- Razonamiento matemático y generación de código, según las mejoras declaradas para la familia Qwen3.
- Instrucciones multi-turno, escritura creativa, role-play y seguimiento de instrucciones.
- Capacidades de agente: integración con herramientas externas y razonamiento multi-paso.
- Soporte multilingüe (más de 100 idiomas y dialectos según Qwen3).
- Ejecución en NPU Tensix mediante `tensix-runner` (paridad greedy 32/32 en 1 chip y TP2 según la model card).
- Capacidad de visión y audio: no disponible en esta variante.

## Casos de uso

- Inferencia en NPU Tenstorrent Blackhole/Wormhole: despliegue del modelo en TT-QuietBox 2 o tarjetas Tensix para obtener decodificación a 68.86 tok/s (un chip, `bfp4-packed/`) con 80.8 W de consumo, útil en entornos con restricciones energéticas.
- Servicio de chat multi-turno en producción: el contexto nativo de 32 768 tokens permite mantener conversaciones largas con historial extenso sin truncar; ampliable a 131 072 con YaRN para documentos largos.
- Asistente de razonamiento y matemáticas: el modo thinking del Qwen3 base está pensado para problemas lógicos y matemáticos; útil en entornos educativos o de análisis interno siempre que se ejecute en hardware Tensix.
- Generación de código asistida: el modelo base rinde bien en generación de código y puede integrarse en pipelines de desarrollo internos que ya usen NPU Tensix como backend.
- Agentes con tool calling: Qwen3 soporta integración con herramientas; el modelo cuantizado puede servir como cerebro de agentes en despliegues on-premise sobre Tenstorrent.
- Traducción y procesamiento multilingüe: con más de 100 idiomas en el modelo base, es adecuado para traducción automática y atención al cliente multilingüe en entornos con NPU dedicada.
- Evaluación de cuantización BFP: útil para investigadores que quieran medir el impacto de `bfloat4_b`/`bfloat8_b` frente a `bf16` en tareas reales, aprovechando las métricas KL publicadas.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3 864 | 68.86 | 60.61 | 80.8 | 1.109 |
| `bfp4-packed/` | 2 (TP2) | 5 554 | 109.79 | 94.84 | 147.9 | 1.266 |
| `bfp4-packed/` | 4 (TP4) | 7 859 | 86.46 | 93.51 | 207.8 | 2.106 |
| `bfp8-packed/` | 1 | 3 594 | 53.64 | 48.27 | 81.9 | 1.503 |

Fidelidad respecto al modelo base:

| Carpeta | Precisión | Tamaño (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`, atención `bfloat8_b`, resto `bf16` | 7.164 | 0.0342 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`, resto `bf16` | 9.881 | 0.0010 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta variante cuantizada; las tablas completas están en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c y, presumiblemente, Wormhole) con `tensix-runner` `e4361257` o posterior. No está pensado para GPU convencionales.
- Tamaño en disco: 7.164 GB (`bfp4-packed/`) y 9.881 GB (`bfp8-packed/`); el repo completo ocupa 14.5 GB.
- No se especifica VRAM ni memoria de dispositivo requerida; el dato no está disponible.
- Para ejecución en Transformers es necesario desempaquetar a `bf16` (aproximadamente 16 GB de pesos en `bf16`), lo que exige GPU con al menos ~17 GB de VRAM o descarga en CPU.
- Opciones de despliegue: `tensix-runner` (recomendado en NPU) y `tensix_bfp.packed unpack` para Transformers.
- Throughput y latencia: ver tabla de benchmarks (hasta 109.79 tok/s en TP2 con `bfp4-packed/`, 1.109 J/tok en 1 chip).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---:|---:|---|---|---|
| Qwen3-8B (original) | 8.2B | 32 768 / 131 072 YaRN | Apache 2.0 | GPU/CPU | Pesos `bf16`, referencia de calidad |
| Xylolabs/Qwen3-8B-Tensix-BFP4 | 8.2B | 32 768 / 131 072 YaRN | Apache 2.0 | NPU Tensix | Cuantización BFP, 7.16–9.88 GB |
| Xylolabs/Qwen3-8B-Tensix-BFP8 (variante en el mismo repo) | 8.2B | 32 768 / 131 072 YaRN | Apache 2.0 | NPU Tensix | `bfloat8_b`, KL 0.0010 |

No se dispone de comparativas con cuantizaciones GGUF/AWQ/GPTQ de Qwen3-8B en la información proporcionada.

## Limitaciones y advertencias

- El modelo está empaquetado en tiles Tensix y no se carga directamente en Transformers sin desempaquetar a `bf16`; el flujo de uso en GPU no es directo.
- Depende de una versión concreta de `tensix-runner` (`e4361257` o posterior) y de `ttnn 0.83.0` para los benchmarks publicados.
- La cuantización `bfloat4_b` introduce una KL media de 0.0342 frente al base, mayor que la de `bfp8-packed/` (0.0010); puede degradar tareas sensibles.
- El modelo base Qwen3 puede alucinar y presenta sesgos heredados del entrenamiento; no hay evaluación específica de sesgos en esta variante.
- La model card no detalla la lista de idiomas soportados ni el rendimiento multilingüe tras la cuantización.
- Proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.; el soporte y las actualizaciones dependen del autor.
- El recuento de parámetros no está verificado; el tamaño de pesos y los requisitos de memoria deben inferirse del tamaño de las carpetas, no del número de parámetros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime Tensix: https://github.com/XylolabsInc/tensix-runner
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentación Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Benchmarks completos: `BENCHMARKS.md` en el repositorio de Hugging Face
- Papers referenciados en tags: arxiv:2309.00071, arxiv:2505.09388

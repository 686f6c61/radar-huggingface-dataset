# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4` es una exportación cuantizada en formato `bfloat4_b` (block floating point) del modelo multimodal `Qwen/Qwen3.6-35B-A3B`, empaquetada en teselas (tiles) para su ejecución en NPUs Tensix de Tenstorrent (Blackhole y Wormhole). El modelo base tiene una arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, y esta variante está optimizada para el stack `tt-metal`/`ttnn`/`tt-forge` mediante el runtime `tensix-runner`.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar modelos MoE grandes y multimodales sobre aceleradores no-GPU de bajo consumo: en una única Blackhole p300c (180 W TDP) el modelo llega a 80,31 tok/s en decodificación y 1.958 tok/s en prefill de 512 tokens. El repositorio ocupa 23,6 GB y se distribuye bajo licencia Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text); el modelo base incluye atención, DeltaNet y expertos enrutados/compartidos |
| Parametros totales | 35B (según nombre del modelo base); recuento sin verificar |
| Parametros activos | ~3B (según nombre del modelo base); recuento sin verificar |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point) en atención, DeltaNet, expertos enrutados y compartidos; resto en `bf16` |
| Idiomas soportados | no disponible (la evaluación de KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en teselas Tensix (`bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen3.6-35B-A3B` es un transformer Mixture-of-Experts multimodal con atención estándar, capas DeltaNet y expertos enrutados y compartidos. Esta variante no añade entrenamiento nuevo: es una cuantización post-entrenamiento con block floating point de 4 bits (`bfloat4_b`) aplicada selectivamente a atención, DeltaNet y expertos, dejando el resto de capas en `bfloat16`. Los pesos se reorganizan en teselas compatibles con el formato nativo de Tensix.

La calidad de la cuantización se mide con una divergencia KL media de 0,05013 sobre 8.188 posiciones de texto plano en inglés y coreano (WikiText-2 y Wikipedia en coreano). El proceso de cuantización y desempaquetado está implementado en el repositorio `tensix-bfp-gptq`. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre técnicas de alineación (RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen3.6-35B-A3B.
- Capacidad multimodal declarada (pipeline `image-text-to-text`), aunque la torre de visión **no se ejecuta en dispositivo** según la model card: solo se han validado prompts de texto.
- Ejecución en NPUs Tenstorrent Tensix mediante `tensix-runner` (requiere la revisión `e4361257` o posterior).
- Soporte de paralelismo tensorial en 4 chips (TP4) para mayor throughput.
- Desempaquetado a `bf16` para uso con Transformers mediante `python -m tensix_bfp.packed unpack`.
- Capacidades de tool calling, agentes, thinking mode y multilingüismo: no disponibles en la información proporcionada para esta variante.

## Casos de uso

- Inferencia de bajo consumo en edge y servidores compactos: ejecutar un MoE de 35B en una sola Blackhole p300c con 54,8 W de consumo medido y 0,606 J/token, adecuado para despliegues donde la eficiencia energética es crítica.
- Procesamiento de prompts largos en prefill: 1.958 tok/s en pp512 con un chip y 2.947 tok/s con TP4, útil para aplicaciones de resumen o análisis de documentos donde el coste dominante es el prefill.
- Decodificación interactiva en tiempo real: 80,31 tok/s con batch 1 y contexto corto, y 81,43 tok/s con contexto de 4.096 tokens, suficiente para asistentes conversacionales en hardware Tensix.
- Escalado horizontal con TP4: 97,86 tok/s en tg128 d0 y 96,02 tok/s en d4096 usando 4 chips, orientado a servicios con múltiples usuarios concurrentes sobre TT-QuietBox 2.
- Investigación en cuantización block floating point: el par KL media de 0,05013 sobre 8.188 posiciones permite evaluar el impacto de `bfloat4_b` frente a `bf16` en tareas de modelado de lenguaje.
- Integración en pipelines de Transformers tras desempaquetado: usar `tensix_bfp.packed unpack` para recuperar pesos `bf16` y validar el modelo en GPU antes de desplegarlo en Tensix.
- Prototipado de aplicaciones multimodales en el modelo base: aunque la torre de visión no corre en dispositivo en esta variante, el modelo base soporta `image-text-to-text` y puede usarse en GPU tras desempaquetar.

## Benchmarks y rendimiento

Mediciones en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, kernels trazados, batch 1, decodificación simple, `ttnn 0.83.0`). Solo prompts de texto.

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 54,8 | 0,606 |
| `bfp4-packed/` | 4 (TP4) | 2.947 | 97,86 | 96,02 | 167,2 | 1,712 |

Calidad de cuantización: KL media de 0,05013 sobre 8.188 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c validado; Wormhole mencionado en marcas registradas pero sin benchmarks).
- VRAM: no aplica; el modelo se ejecuta en memoria de los chips Tensix. El repositorio pesa 23,6 GB en disco.
- Configuración mínima validada: 1 chip Blackhole p300c, 54,8 W medidos.
- Configuración escalada: 4 chips en TP4 (TT-QuietBox 2), 167,2 W medidos.
- No se ha validado en GPU consumer (RTX 4090, etc.); el desempaquetado a `bf16` permitiría inferencia en GPU con Transformers, pero no hay datos de rendimiento.
- Opciones de despliegue: `tensix-runner` (revisión `e4361257` o posterior) para Tensix; Transformers tras desempaquetado con `tensix_bfp.packed unpack`.
- Latencia y throughput: ver tabla de benchmarks (80,31–97,86 tok/s en decodificación; 1.958–2.947 tok/s en prefill).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4 | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, requiere Tensix |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, uso general |
| Otras cuantizaciones de Qwen3.6-35B-A3B (GGUF, AWQ, etc.) | 35B totales / ~3B activos | no disponible | Apache 2.0 (heredada) | Hugging Face, GPU/CPU |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en dispositivo: solo se han validado prompts de texto pese a la etiqueta `image-text-to-text`.
- La cuantización `bfloat4_b` introduce una divergencia KL media de 0,05013; puede degradar tareas sensibles a precisión numérica.
- Los benchmarks son de batch 1 y decodificación simple; el throughput con concurrencia alta no está medido.
- Requiere `tensix-runner` en una revisión concreta (`e4361257` o posterior) y `ttnn 0.83.0`; versiones distintas pueden no ser compatibles.
- Proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo base deben reflejarse en `NOTICE`.
- Riesgo de alucinación y sesgos del modelo base: no hay información específica en la documentación proporcionada.
- Idiomas soportados no declarados; la evaluación de cuantización solo cubre inglés y coreano.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `./BENCHMARKS.md` en el repositorio del modelo

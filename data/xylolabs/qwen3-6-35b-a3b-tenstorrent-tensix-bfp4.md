# Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4 es una exportación cuantizada en `bfloat4_b` (block floating point de 4 bits) del modelo Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (Blackhole/Wormhole) mediante `tensix-runner`. El objetivo es reducir el peso del modelo a unos 23,6 GB y habilitar inferencia de un modelo de tipo MoE de 35B parámetros totales y aproximadamente 3B activos sobre NPUs Tensix, con empaquetado en tiles específico para el formato Tensix.

La ficha se centra en el artefacto de cuantización y su despliegue en hardware Tenstorrent, no en el modelo base. La model card reporta métricas de calidad de cuantización (KL medio de 0,05013 sobre 8.188 posiciones de texto en inglés y coreano) y benchmarks de rendimiento en Blackhole p300c con 1, 2 y 4 chips.

Es relevante ahora porque demuestra una ruta de despliegue de modelos MoE grandes sobre hardware de IA no-GPU con formatos de cuantización propietarios de bajo bit-width y kernels trazados, un nicho en crecimiento para inferencia de bajo consumo energético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen3.6-35B-A3B); exportación empaquetada en tiles Tensix |
| Parametros totales | 35B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | A3B (aprox. 3B activos, según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point 4 bits) en atención, DeltaNet y expertos enrutados/compartidos; resto en `bf16` |
| Idiomas soportados | no disponible (la evaluación de KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`); desempaquetable a `bf16` para Transformers |
| Tamano del repo | 23,6 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers (post-desempaquetado) |
| Requiere | `tensix-runner` v0.2.0 o superior |

## Arquitectura y entrenamiento

El artefacto es una cuantización post-entrenamiento (GPTQ, según el nombre del repositorio `tensix-bfp-gptq`) del modelo base Qwen3.6-35B-A3B. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) y capas DeltaNet, según se deduce de la descripción de las carpetas ("Attention, DeltaNet, routed and shared experts `bfloat4_b`; rest `bf16`"). La cuantización aplica `bfloat4_b` a atención, DeltaNet y a los expertos enrutados y compartidos, manteniendo el resto en `bf16`, todo empaquetado en tiles Tensix para su ejecución en NPU.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, ni si el modelo base empleó RLHF o DPO. La model card solo documenta el proceso de cuantización y la metodología de evaluación: KL medio de 0,05013 sobre 8.188 posiciones de texto plano (WikiText-2 y Wikipedia en coreano). La innovación técnica destacable es el empaquetado en tiles Tensix con formato `bfloat4_b` y el soporte de kernels trazados (`--trace --kernels`) en `tensix-runner`.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Qwen3.6-35B-A3B.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), con soporte de entrada `--image` en `tensix-runner` v0.2.0 o superior.
- Ejecución sobre NPUs Tenstorrent Tensix (Blackhole y Wormhole) con escalado por tensor parallelism (TP2, TP4).
- Soporte de decodificación con kernels trazados (`--trace --kernels`) y modo eager.
- Capacidades multilingües: no detalladas; la evaluación de cuantización cubre inglés y coreano.
- Tool calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de bajo consumo en NPUs Tenstorrent: desplegar un MoE de 35B en Blackhole p300c con 54,8 W de consumo a 1 chip y 90,53 tok/s en régimen estable, adecuado para entornos con restricciones energéticas.
- Servicio de chat multimodal en hardware no-GPU: usar la entrada `--image` para consultas sobre imágenes en despliegues con NPU Tensix, evitando GPUs dedicadas.
- Escalado horizontal con tensor parallelism: repartir el modelo en 2 o 4 chips (TP2/TP4) para alcanzar hasta 116,97 tok/s en régimen estable con 4 chips.
- Investigación en cuantización block floating point: evaluar el impacto de `bfloat4_b` frente a `bf16` usando la métrica KL publicada (0,05013) como referencia.
- Prototipado de pipelines de inferencia en `tensix-runner`: validar flujos con kernels trazados y comparar con modo eager (coincidencia 32/32 en 1c, 2c y 4c).
- Conversión y desempaquetado a Transformers: usar `python -m tensix_bfp.packed unpack` para obtener pesos `bf16` y ejecutar el modelo en entornos estándar con Transformers para validación o fine-tuning.

## Benchmarks y rendimiento

Métricas de calidad de cuantización (KL medio sobre 8.188 posiciones de inglés y coreano):

| Carpeta | Precisión | Tamaño (GB) | KL medio |
|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b` en atención, DeltaNet y expertos; resto `bf16` | 23,586 | 0,05013 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, kernels trazados, batch 1, decodificación plana, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Estable (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.958 | 80,31 | 81,43 | 90,53 | 54,8 | 0,606 |
| `bfp4-packed/` | 2 (TP2) | 2.521 | 97,85 | 95,80 | 108,28 | 103,1 | 0,952 |
| `bfp4-packed/` | 4 (TP4) | 2.906 | 104,99 | 101,87 | 116,97 | 183,9 | 1,573 |

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c y Wormhole). No está diseñado para ejecución directa en GPU.
- Tamaño en disco: 23,6 GB para `bfp4-packed/`; el desempaquetado a `bf16` para Transformers requiere más espacio (no especificado).
- Escalado: 1, 2 (TP2) o 4 (TP4) chips Tensix; los benchmarks se midieron en TT-QuietBox 2 (180 W TDP).
- Consumo: 54,8 W (1 chip), 103,1 W (2 chips) y 183,9 W (4 chips) en las condiciones de benchmark.
- Despliegue: `tensix-runner` v0.2.0 o superior; para Transformers, desempaquetar con `tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- vLLM, llama.cpp, Ollama o TGI: no disponible para este artefacto.
- Latencia y throughput: ver tabla de benchmarks (hasta 116,97 tok/s en régimen estable con 4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4 | 35B totales / ~3B activos (según nombre) | no disponible | Hasta 116,97 tok/s en 4 chips Blackhole; KL 0,05013 | Apache 2.0 | Hugging Face (102 descargas, 1 like) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3B activos (según nombre) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (p. ej. GGUF, AWQ) | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

La comparativa con alternativas cuantizadas para GPU no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Artefacto específico para NPUs Tenstorrent Tensix: no es ejecutable directamente en GPU ni en CPU sin desempaquetar a `bf16`.
- Requiere `tensix-runner` v0.2.0 o superior; versiones anteriores no soportan la entrada de imagen (`--image`).
- La cuantización `bfloat4_b` introduce una pérdida medida de KL 0,05013 sobre texto en inglés y coreano; el impacto en otras tareas (código, matemáticas, visión) no está documentado.
- Los benchmarks de rendimiento se midieron en condiciones concretas (batch 1, decodificación plana, kernels trazados, `ttnn 0.83.0`); el rendimiento real puede variar.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- Recuento de parámetros no verificado; no inferir tamaño de pesos ni VRAM a partir del nombre del modelo.
- El modelo base Qwen3.6-35B-A3B no está documentado en la información disponible; las capacidades heredadas (tool calling, agentes, thinking) no están confirmadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md

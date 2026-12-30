# Xylolabs/gemma-4-E4B-Tensix-BFP8

## Resumen
`Xylolabs/gemma-4-E4B-Tensix-BFP8` es una exportación cuantizada de `google/gemma-4-E4B` preparada por Xylolabs para aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole). El modelo conserva la arquitectura y las capacidades del Gemma 4 E4B original, pero reorganiza los pesos en "tiles" Tensix y aplica cuantización de bloque en punto flotante (`bfloat8_b`) en las capas de atención y MLP, manteniendo el resto en `bf16`. Se distribuye en dos carpetas: `bfp8-packed/` (13,720 GB, KL media frente a BF16 de 0,00186) y `bfp4-packed/` (11,775 GB, KL de 0,05101).

La relevancia de esta ficha radica en que demuestra un flujo de cuantización y empaquetado específico para hardware NPU no-GPU, con métricas de fidelidad (KL divergence sobre WikiText-2 y Wikipedia en coreano) y de rendimiento reales sobre Blackhole p300c (TT-QuietBox 2). El pipeline declarado es `any-to-any`, lo que sugiere soporte multimodal (texto, imagen y audio) heredado del modelo base, aunque la model card no detalla las capacidades concretas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-E4B`; pesos empaquetados en tiles Tensix) |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) en atención y MLP; resto en `bf16`; block-floating-point |
| Idiomas soportados | no disponible (los benchmarks de KL cubren inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp8-packed/`, `bfp4-packed/`), desempaquetables a `bf16` con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento
El modelo es una cuantización post-entrenamiento (relación `quantized` respecto a `google/gemma-4-E4B`) orientada a NPUs Tenstorrent. Xylolabs aplica cuantización de bloque en punto flotante (`bfloat8_b` o `bfloat4_b`) únicamente a las capas de atención y MLP, dejando el resto de los tensores en `bf16`, y empaqueta los pesos en el formato de tiles que esperan los kernels Tensix (`tt-metal`, `ttnn`, `tt-forge`). No se documenta en la información disponible el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) ni innovaciones de arquitectura del Gemma 4 E4B.

La innovación destacable de esta exportación es la cuantización selectiva con métricas de fidelidad publicadas: KL media frente a BF16 de 0,00186 para BFP8 y 0,05101 para BFP4, medidas sobre 8.176 posiciones de texto plano en inglés (WikiText-2 test) y coreano (Wikipedia). El autor indica que `bfp4-packed/` ahorra 1,9 GB y decodifica entre un 7 % y un 16 % más rápido en un solo chip, a costa de una KL 27 veces mayor.

## Capacidades
- Generación de texto en modo decodificación autoregresiva (verificado con coincidencia 32/32 tokens greedy frente a `transformers`).
- Pipeline `any-to-any`: la model card menciona ejecución de imagen y audio (`--image`, `--audio`) en Blackhole con `tensix-runner` v0.4.0 o posterior.
- Ejecución en NPUs Tenstorrent Tensix mediante `tensix-runner`, con kernels compilados la primera vez (`tensix-kernels` v0.4.0).
- Soporte de trazado (`--trace`) y despliegue multi-chip con tensor parallelism (TP2, TP4).
- Compatibilidad con el ecosistema `oTensix` bajo el nombre `gemma4:e4b`.
- Capacidades de tool calling, agentes, razonamiento o multilingüismo específicas: no disponibles en la información proporcionada.

## Casos de uso
- Inferencia en NPUs Tenstorrent: despliegue de un modelo Gemma 4 E4B en Blackhole p300c (TT-QuietBox 2) usando `tensix-runner` y los pesos `bfp8-packed/`, aprovechando el throughput medido de hasta 3.961 tok/s en prefill (pp512) con TP4.
- Servicio de bajo consumo energético: el modo 1 chip trazado con `bfp8-packed/` consume 64,4 W y 1,091 J/token, adecuado para entornos con restricciones térmicas o de potencia donde una GPU no es viable.
- Evaluación de fidelidad de cuantización: usar las métricas KL publicadas (0,00186 para BFP8 frente a 0,05101 para BFP4) para decidir entre la variante de mayor calidad y la de menor huella (1,9 GB de ahorro) según la tolerancia del caso de uso.
- Despliegue multi-chip escalable: con TP4 se alcanzan 3.961 tok/s en pp512 y 72,93 tok/s en tg128, útil para servir cargas de prefill intensivo en un TT-QuietBox 2.
- Prototipado multimodal en hardware alternativo: el pipeline `any-to-any` y las opciones `--image`/`--audio` permiten experimentar con entradas de imagen y audio en Blackhole sin depender de GPUs.
- Integración en flujos de agentes de código: la model card incluye un prompt para que un agente de programación ejecute el modelo en `tensix-runner`, lo que facilita la automatización de pruebas y benchmarking en CI.

## Benchmarks y rendimiento
Rendimiento en Blackhole p300c (TT-QuietBox 2, batch 1, decodificación simple, trazado, `ttnn 0.83.0`; todas las filas coinciden con `transformers` en 32/32 tokens greedy):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c trazado | 2.028 | 58,83 | 63,24 | 67,0 | 0,870 |
| `bfp4-packed/` | 2c TP2 | 3.449 | 74,98 | 71,49 | 106,6 | 1,212 |
| `bfp4-packed/` | 4c TP4 | 3.812 | 76,81 | 66,96 | 193,8 | 2,173 |
| `bfp8-packed/` | 1c trazado | 3.174 | 54,84 | 54,40 | 64,4 | 1,091 |
| `bfp8-packed/` | 2c TP2 | 2.833 | 62,05 | 64,45 | 116,2 | 1,506 |
| `bfp8-packed/` | 4c TP4 | 3.961 | 72,93 | 71,22 | 202,8 | 2,439 |

Fidelidad de cuantización (KL media frente a BF16 sobre 8.176 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formato | Tamaño (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto `bf16` | 11,775 | 0,05101 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 13,720 | 0,00186 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2; también se menciona Wormhole en las marcas registradas). No es un modelo para GPU convencional sin desempaquetado previo a `bf16`.
- Tamaño en disco: 13,720 GB (`bfp8-packed/`) y 11,775 GB (`bfp4-packed/`); el repositorio completo ocupa 16,0 GB.
- Memoria por chip: no disponible de forma explícita; las configuraciones 1c, 2c TP2 y 4c TP4 implican reparto de pesos entre 1, 2 y 4 chips respectivamente.
- Software requerido: `tensix-runner` v0.4.0 o posterior y `tensix-kernels` v0.4.0 (compilación de kernels en la primera ejecución); `ttnn 0.83.0` para los benchmarks.
- Despliegue: `tensix-runner run <carpeta> --raw "..." --trace --kernels tensix-kernels`; descarga con `hf download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 2.028–3.961 tok/s en pp512 y 54,40–76,81 tok/s en tg128 según carpeta y número de chips.
- Consumo: 64,4–202,8 W según configuración; energía entre 0,870 y 2,439 J/token.

## Comparativa con modelos similares

| Modelo | Formato / hardware | Tamaño | Fidelidad (KL a BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E4B-Tensix-BFP8` (`bfp8-packed/`) | Tensix BFP8 | 13,720 GB | 0,00186 | Apache 2.0 | Hugging Face |
| `Xylolabs/gemma-4-E4B-Tensix-BFP8` (`bfp4-packed/`) | Tensix BFP4 | 11,775 GB | 0,05101 | Apache 2.0 | Hugging Face |
| `google/gemma-4-E4B` (modelo base) | BF16 original | no disponible | referencia | no disponible en la información | Hugging Face |

No se dispone de datos de otros modelos comparables (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias
- La cuantización BFP4 degrada la fidelidad de forma notable: KL de 0,05101 frente a 0,00186 en BFP8, lo que puede afectar a tareas sensibles a la precisión numérica.
- El modelo está empaquetado para Tensix; no es ejecutable directamente en GPU o CPU sin desempaquetar a `bf16` con `tensix_bfp.packed unpack`.
- Requiere `tensix-runner` v0.4.0 o posterior y compilación de kernels en la primera ejecución, lo que añade fricción operativa.
- Las métricas de fidelidad solo cubren inglés y coreano; no hay evaluación publicada en castellano ni en otros idiomas.
- No se han publicado benchmarks de tareas (razonamiento, código, matemáticas) que permitan comparar la calidad frente al modelo base.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los cambios respecto al modelo base se documentan en el archivo `NOTICE`, pero su contenido no está incluido en la información disponible.
- Riesgo de alucinación y sesgos del modelo base: no evaluados en la información proporcionada.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/gemma-4-e4b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix

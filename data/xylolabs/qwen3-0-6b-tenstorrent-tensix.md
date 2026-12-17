# Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix

## Resumen

Qwen3-0.6B-Tenstorrent-Tensix es una exportación cuantizada del modelo Qwen/Qwen3-0.6B de Alibaba, publicada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El modelo emplea cuantización de bloque en punto flotante (`bfloat4_b`) empaquetada en tiles nativos de Tensix, con atención y capas MLP en 4 bits y el resto en `bf16`. El repositorio ocupa 0,882 GB y requiere `tensix-runner` (commit `e4361257` o posterior) para la inferencia.

Su relevancia radica en que demuestra la viabilidad de ejecutar un LLM de 0,6B parámetros en hardware NPU no convencional con un formato de cuantización específico para la arquitectura Tensix, alcanzando 6.951 tok/s en prefill (pp512) y hasta 250,23 tok/s en decodificación (tg128, d0) sobre una única chip Blackhole p300c con 54,1 W de consumo. Es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: Qwen3-0.6B), cuantizado en formato block-floating-point `bfloat4_b` empaquetado en tiles Tensix |
| Parametros totales | 0,6B (heredados del modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (atención y MLP) + `bf16` (resto), empaquetado en tiles Tensix; unpack a `bf16` disponible |
| Idiomas soportados | no disponible en la información proporcionada (evaluado en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors tile-packed (`bfp4-packed/`), 0,882 GB |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del Qwen3-0.6B original, no un entrenamiento nuevo. La innovación principal reside en el esquema de cuantización: block-floating-point `bfloat4_b` aplicado a las capas de atención y MLP, mientras que el resto de parámetros permanecen en `bf16`. Los pesos se empaquetan en tiles específicos de la arquitectura Tensix, lo que permite que el hardware NPU los consuma directamente sin reformateo en tiempo de ejecución.

No se dispone de información sobre los datos de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en Qwen3-0.6B. La evaluación de la cuantización se realizó sobre 16.240 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano), obteniendo un KL medio de 0,135 y un Top-1 del 79,74 % frente al modelo original en `bf16`. Se verificó paridad greedy 32/32 con Transformers en la chip Blackhole p300c.

## Capacidades

- Generación de texto en inglés y coreano (idiomas evaluados; no se confirma soporte multilingüe amplio).
- Inferencia en aceleradores Tenstorrent Tensix mediante `tensix-runner`.
- Ejecución con decodificación trazada (`--kernels`) para maximizar throughput.
- Compatibilidad con el ecosistema `ttnn` (versión 0.83.0 en los benchmarks) y `tt-metal`.
- Conversión a `bf16` para su uso en Transformers mediante `tensix_bfp.packed unpack`.
- Razonamiento básico y generación de código heredados del modelo base Qwen3-0.6B (no se detallan capacidades específicas en la información disponible).
- No se menciona soporte de tool calling, agentes, visión ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Inferencia de bajo consumo en edge con NPU Tenstorrent: el modelo cabe en 0,882 GB y consume 54,1 W en Blackhole p300c, adecuado para despliegues en dispositivos con presupuesto energético restringido (0,176 J/token en modo trazado).
- Servicio de generación de texto en clústeres Tenstorrent: con 6.951 tok/s en prefill y 250,23 tok/s en decode (d0), puede atender cargas de baja latencia en entornos con TT-QuietBox 2.
- Evaluación de cuantización block-floating-point: sirve como referencia reproducible para investigar el impacto de `bfloat4_b` en calidad (KL 0,135, Top-1 79,74 %) frente a `bf16`.
- Prototipado de pipelines `ttnn`/`tt-metal`: útil para desarrolladores que validan kernels o modelos en Tensix antes de escalar a modelos mayores.
- Asistente conversacional ligero en inglés o coreano: el modelo base Qwen3-0.6B permite respuestas cortas con contexto moderado, aunque la longitud de contexto no está documentada.
- Benchmarking de hardware Tenstorrent: los datos publicados (pp512, tg128 d0/d4096, energía por token) permiten comparar configuraciones de chip y modos de ejecución (trazado vs. stock).

## Benchmarks y rendimiento

Calidad de la cuantización (16.240 posiciones, WikiText-2 + Wikipedia coreano):

| Carpeta | Precisión | Tamaño (GB) | KL medio | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto `bf16` | 0,882 | 0,135 | 79,74 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decode simple, `ttnn 0.83.0`, paridad greedy 32/32 con Transformers):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c traced (`--kernels`) | 6.951 | 250,23 | 192,24 | 54,1 | 0,176 |
| `bfp4-packed/` | 1c traced (stock) | 23.761 | 115,6 | 99,8 | 47,2 | 0,400 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 0,882 GB para los pesos empaquetados en `bfp4-packed/`; el unpack a `bf16` requiere aproximadamente el doble (no se especifica cifra exacta).
- GPU/NPU recomendadas: Tenstorrent Blackhole p300c (benchmarks publicados); compatible con Tensix en general (Wormhole mencionado en avisos legales, sin datos de rendimiento).
- No está diseñado para GPU consumer (RTX 4090, etc.) en su formato empaquetado; requiere unpack a `bf16` para ejecutarse en Transformers.
- Despliegue: `tensix-runner` (commit `e4361257` o posterior) para ejecución nativa; `tensix_bfp.packed unpack` para conversión a `bf16` y uso con Transformers.
- Throughput: 6.951 tok/s (pp512) y 250,23 tok/s (tg128 d0) en modo trazado con `--kernels`; 23.761 tok/s (pp512) y 115,6 tok/s (tg128 d0) en modo stock.
- Latencia: no disponible explícitamente; se puede inferir de los tok/s anteriores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Tenstorrent-Tensix | 0,6B | no disponible | Apache 2.0 | Tenstorrent Tensix (Blackhole p300c) | Hugging Face, 0 descargas |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible | Apache 2.0 | GPU/CPU genéricos | Hugging Face |
| Otros modelos 0,5-1B cuantizados (p. ej. Qwen3-0.6B GGUF) | 0,6B | no disponible | Apache 2.0 | CPU, GPU consumer, edge | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks que permitan comparar con alternativas de otros fabricantes en el mismo hardware.

## Limitaciones y advertencias

- Requiere hardware Tenstorrent Tensix y `tensix-runner` (commit `e4361257` o posterior); no es ejecutable directamente en GPU o CPU sin unpack a `bf16`.
- La cuantización `bfloat4_b` introduce degradación medible: KL medio de 0,135 y Top-1 del 79,74 % frente al modelo original, lo que puede afectar tareas sensibles a precisión.
- La longitud de contexto no está documentada en la información proporcionada; no se debe asumir el contexto del modelo base sin verificar.
- Idiomas soportados no documentados; la evaluación se limita a inglés y coreano, por lo que el rendimiento en castellano no está verificado.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; el soporte y mantenimiento dependen de Xylolabs.
- Riesgo de alucinación inherente a un modelo de 0,6B parámetros; no se han publicado evaluaciones de sesgo ni de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero se debe consultar `NOTICE` para los cambios respecto al modelo base.
- Los benchmarks publicados corresponden a una única configuración de hardware (Blackhole p300c, batch 1); el rendimiento en otras configuraciones puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-0.6B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md

# Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8` es una exportación cuantizada de `google/gemma-4-E4B` preparada por Xylolabs para ejecutarse en aceleradores Tensix de Tenstorrent (arquitectura Blackhole y Wormhole) mediante el runtime `tensix-runner`. No es un modelo nuevo: es un artefacto de despliegue que empaqueta los pesos originales en el formato de bloques de coma flotante propietario de Tensix (`bfloat8_b` y `bfloat4_b`) con tiles alineados a la arquitectura del NPU.

El problema que resuelve es la brecha entre un modelo multimodal de Google y el hardware de Tenstorrent: el repo ofrece dos variantes empaquetadas (`bfp8-packed/`, 13,720 GB, y `bfp4-packed/`, 11,775 GB) que reducen el peso del checkpoint y permiten inferencia con kernels optimizados, con métricas de divergencia KL frente a BF16 y benchmarks de throughput y energía medidos en chips Blackhole p300c. Es relevante ahora porque demuestra un flujo de cuantización block-floating-point específico para NPU, con verificación de coincidencia greedy token a token contra `transformers`.

La ficha cubre el artefacto de Xylolabs; las características del modelo subyacente (arquitectura, contexto, idiomas) no están documentadas en la información disponible y se marcan como tales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `google/gemma-4-E4B`; el artefacto es una exportación cuantizada tile-packed para Tensix) |
| Parámetros totales | No disponible (el recuento del repo no está verificado; no se infiere tamaño a partir de él) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `bfloat8_b` y `bfloat4_b` (block floating point de Tensix) en atención y MLP; resto en `bf16`; empaquetado en tiles Tensix |
| Idiomas soportados | No disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp8-packed/`, `bfp4-packed/`); desempaquetables a `bf16` |

Datos adicionales del artefacto:

| Dato | Valor |
|---|---|
| Tamaño del repo | 16,0 GB |
| Tamaño `bfp4-packed/` | 11,775 GB |
| Tamaño `bfp8-packed/` | 13,720 GB |
| KL media a BF16 (`bfp4-packed/`) | 0,05101 |
| KL media a BF16 (`bfp8-packed/`) | 0,00186 |
| Conjunto de evaluación KL | 8.176 posiciones de texto plano en inglés y coreano (WikiText-2 test, Wikipedia en coreano) |
| Pipeline | any-to-any |
| Librería | transformers |
| Runtime requerido | `tensix-runner` `e4361257`+ (imagen y audio desde `75a66da`+) |
| Descargas / likes | 66 / 1 |

## Arquitectura y entrenamiento

El artefacto no documenta la arquitectura interna del modelo base. Lo que sí describe es el proceso de transformación aplicado: los pesos de `google/gemma-4-E4B` se convierten a bloques de coma flotante de Tensix (`bfloat8_b` para atención y MLP en la variante BFP8; `bfloat4_b` en la variante BFP4), dejando el resto de tensores en `bf16`, y se empaquetan en tiles compatibles con el formato de datos de Tensix. El repositorio asociado `XylolabsInc/tensix-bfp-gptq` implementa el pipeline de cuantización y el comando de desempaquetado `python -m tensix_bfp.packed unpack`.

La evaluación de la cuantización se hace por divergencia KL frente al modelo en BF16 sobre 8.176 posiciones de texto plano en inglés y coreano: 0,05101 para BFP4 y 0,00186 para BFP8, lo que cuantifica la pérdida de fidelidad de la variante de 4 bits. Además, los benchmarks reportados indican que todas las filas medidas coinciden con `transformers` en 32 de 32 tokens greedy, lo que sirve como comprobación de corrección numérica del kernel. No hay información sobre datos de entrenamiento, RLHF/DPO ni innovaciones de atención del modelo base.

## Capacidades

- Generación de texto multimodal: el pipeline declarado es `any-to-any` y el runtime soporta flags `--image` y `--audio` en Blackhole, lo que indica entrada de imagen y audio además de texto.
- Inferencia en decodificación autoregresiva con coincidencia exacta frente a `transformers` en 32/32 tokens greedy.
- Ejecución en NPU Tensix con kernels optimizados (`--kernels`) y modo traced.
- Paralelismo tensorial: modos 1 chip (1c), 2 chips (TP2) y 4 chips (TP4) documentados.
- Desempaquetado a `bf16` para inspección o reutilización fuera de Tensix.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni capacidades multilingües más allá de la evaluación en inglés y coreano.

## Casos de uso

- Despliegue de inferencia multimodal en hardware Tenstorrent: cargar `bfp8-packed/` con `tensix-runner` en un Blackhole p300c para servir preguntas de texto e imagen con la menor divergencia posible respecto a BF16 (KL 0,00186).
- Servicio de bajo consumo energético en el borde: la variante `bfp4-packed/` en 1 chip reporta 0,870 J/token a 58,83 tok/s de generación, adecuada para despliegues con presupuesto térmico y eléctrico ajustado.
- Evaluación de cuantización block-floating-point: usar las dos variantes para medir el compromiso entre tamaño (11,775 GB frente a 13,720 GB) y fidelidad (KL 0,05101 frente a 0,00186) antes de fijar una configuración de producción.
- Escalado horizontal con TP2/TP4: en `bfp8-packed/` con 4 chips se alcanzan 3.961 tok/s de prefill y 72,93 tok/s de generación, útil para lotes de prompts largos en un TT-QuietBox 2.
- Integración en pipelines de CI que validen kernels: la comprobación de 32/32 tokens greedy contra `transformers` permite usar el artefacto como test de regresión numérica de `tt-metal`/`ttnn`.
- Prototipado de aplicaciones any-to-any (texto, imagen, audio) sobre NPU: el soporte de `--image` y `--audio` con `tensix-runner` `75a66da`+ permite construir demos multimodales sin GPU.
- Archivado y portabilidad de pesos: desempaquetar a `bf16` con `tensix_bfp.packed unpack` para reutilizar el checkpoint en otros runtimes.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decodificación simple, traced, `ttnn 0.83.0`):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c traced (`--kernels`, `fc5416c`) | 2.028 | 58,83 | 63,24 | 67,0 | 0,870 |
| `bfp4-packed/` | 2c TP2 (`--kernels`, `f80b900`) | 3.449 | 74,98 | 71,49 | 106,6 | 1,212 |
| `bfp4-packed/` | 4c TP4 (`--kernels`, `f80b900`) | 3.812 | 76,81 | 66,96 | 193,8 | 2,173 |
| `bfp8-packed/` | 1c traced (`--kernels`, `fc5416c`) | 3.174 | 54,84 | 54,40 | 64,4 | 1,091 |
| `bfp8-packed/` | 2c TP2 (`--kernels`, `61c7a31`) | 2.833 | 62,05 | 64,45 | 116,2 | 1,506 |
| `bfp8-packed/` | 4c TP4 (`--kernels`, `61c7a31`) | 3.961 | 72,93 | 71,22 | 202,8 | 2,439 |
| `bfp4-packed/` | 1c traced (stock, `5fd3503`) | 4.776 | 26,8 | 26,4 | 55,4 | 2,09 |
| `bfp8-packed/` | 1c traced (stock, `5fd3503`) | 4.865 | 26,0 | 25,4 | 54,5 | 2,13 |

Fidelidad de la cuantización:

| Carpeta | Formatos | Tamaño (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto `bf16` | 11,775 | 0,05101 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 13,720 | 0,00186 |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c medido; Wormhole mencionado como marca en el aviso legal, sin benchmarks).
- Memoria: el repo ocupa 16,0 GB; `bfp4-packed/` pesa 11,775 GB y `bfp8-packed/` 13,720 GB, por lo que el checkpoint completo debe residir en la memoria del dispositivo o repartirse entre chips.
- Configuraciones de ejecución: 1 chip (1c), 2 chips con TP2 y 4 chips con TP4; el entorno de medida es un TT-QuietBox 2.
- No cabe en GPU consumer (RTX 4090, etc.): los pesos están empaquetados en tiles Tensix y el runtime es específico de Tenstorrent. No hay ruta documentada para GPU.
- Despliegue: `tensix-runner` (`e4361257`+; imagen y audio desde `75a66da`+) y descarga con `hf download Xylolabs/gemma-4-E4B-Tenstorrent-Tensix --include "bfp4-packed/*"`. Desempaquetado a `bf16` con `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- Throughput y latencia: ver tabla de benchmarks. En 1 chip, `bfp4-packed/` con kernels alcanza 58,83 tok/s de generación a 67,0 W; `bfp8-packed/` alcanza 54,84 tok/s a 64,4 W. El modo stock (`5fd3503`) muestra prefill más alto (4.776–4.865 tok/s) pero generación mucho más lenta (25,4–26,8 tok/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8` | No disponible | No disponible | KL 0,00186 a BF16; 54,84–72,93 tok/s en Blackhole p300c | Apache 2.0 | Hugging Face, requiere `tensix-runner` |
| `google/gemma-4-E4B` (base) | No disponible | No disponible | Referencia BF16 del artefacto cuantizado | No disponible en esta ficha | Hugging Face |
| Variante `bfp4-packed/` del mismo repo | No disponible | No disponible | KL 0,05101 a BF16; 58,83–76,81 tok/s; 0,870 J/tok en 1c | Apache 2.0 | Mismo repo |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El artefacto está atado a hardware Tenstorrent Tensix y a `tensix-runner` `e4361257`+ (imagen y audio desde `75a66da`+); no es portable a GPU ni a CPU sin desempaquetar a `bf16`.
- La variante `bfp4-packed/` introduce una divergencia KL media de 0,05101 frente a BF16, más de 27 veces superior a la de `bfp8-packed/` (0,00186); para tareas sensibles a la precisión conviene BFP8.
- La evaluación de fidelidad se limita a 8.176 posiciones de texto plano en inglés y coreano; no cubre imagen, audio, código ni otros idiomas.
- La coincidencia con `transformers` se verificó solo en 32 tokens greedy; no hay garantía documentada para muestreo estocástico ni para secuencias largas.
- Los benchmarks corresponden a batch 1 con decodificación simple y modo traced; el rendimiento con lotes mayores no está documentado.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Licencia Apache 2.0 en el artefacto, con cambios listados en `NOTICE`; las condiciones del modelo base `google/gemma-4-E4B` no se detallan en la información disponible y deben verificarse antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No hay documentación sobre sesgos, riesgo de alucinación ni límites de contexto del modelo subyacente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Pipeline de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` (en el repositorio del modelo)

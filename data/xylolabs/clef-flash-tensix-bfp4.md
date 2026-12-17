# Xylolabs/clef-flash-Tensix-BFP4

## Resumen

Clef-Flash Tensix BFP4 es una cuantización comunitaria del modelo Cloudflare/clef-flash, publicada por Xylolabs, que convierte los pesos del modelo original a tiles `bfloat4_b` (block floating point de 4 bits) compatibles con la arquitectura Tensix de Tenstorrent. El objetivo es ejecutar el modelo sobre aceleradores Tenstorrent (Blackhole y Wormhole) mediante el stack `tt-metal`/`ttnn` y el runner `tensix-runner`, en lugar de sobre GPUs convencionales.

El paquete ocupa 9,14 GB empaquetados y mantiene una divergencia media de KL de 0,008462 frente a BF16, medida sobre las distribuciones de opciones permitidas en 44 registros y 55 preguntas. La model card reporta rendimiento medido en Blackhole `p300c` con 1, 2 y 4 chips, alcanzando hasta 131,99 tok/s de decodificación sostenida con 4 chips.

El modelo base se etiqueta como `text-classification` y "decision-model", con soporte declarado de inglés y coreano, licencia Apache 2.0 y relación `quantized` respecto a Cloudflare/clef-flash. No se dispone de información sobre la arquitectura interna del modelo original en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base Cloudflare/clef-flash no describe su arquitectura en la información disponible; la cuantización actúa sobre capas Attention, DeltaNet y MLP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas de KL cubren de 152 a 16.384 tokens) |
| Tipos de cuantizacion | `bfloat4_b` (block floating point de 4 bits) en Attention, DeltaNet y MLP; tensores restantes en BF16; almacenamiento en tiles Tensix |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base Cloudflare/clef-flash ni su proceso de entrenamiento. Lo que sí se detalla es el procedimiento de cuantización: los pesos de las capas de atención, DeltaNet y MLP se convierten a tiles `bfloat4_b` mediante el pipeline `tensix-bfp-gptq`, mientras que el resto de tensores permanecen en BF16. El resultado se almacena en formato de tiles Tensix dentro de `bfp4-packed/`.

La fidelidad de la cuantización se evalúa con la divergencia KL media entre las distribuciones de opciones permitidas del modelo cuantizado y las del modelo en BF16, sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de 152 a 16.384 tokens. El valor reportado es 0,008462. Además, se verifica la correlación de Pearson (PCC) en las capas 0, 16 y 31, que alcanza valores `>= 0,999951`, y la coincidencia de la decodificación greedy con Transformers (32/32 con 1 chip, 31+1/32 con 2 y 4 chips).

## Capacidades

- Clasificación de texto y toma de decisiones, según la etiqueta `pipeline_tag: text-classification` y el tag `decision-model`.
- Generación de texto en decodificación greedy y trazada sobre Tensix, con coincidencia verificada frente a Transformers.
- Ejecución en aceleradores Tenstorrent Blackhole (probado en `p300c`) con paralelismo tensor de 1, 2 y 4 chips.
- Soporte de dos idiomas: inglés y coreano.
- Inferencia con contexto largo: las pruebas de fidelidad cubren hasta 16.384 tokens.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de texto en producción sobre hardware Tenstorrent: el modelo se etiqueta como `text-classification` y puede desplegarse en Blackhole mediante `tensix-runner`, aprovechando el bajo consumo (69,9 W con 1 chip) frente a GPUs equivalentes.
- Toma de decisiones automatizada en flujos de negocio: el tag `decision-model` sugiere uso en sistemas que eligen entre opciones; las pruebas de KL se realizan precisamente sobre distribuciones de opciones permitidas, lo que encaja con este escenario.
- Evaluación de hardware alternativo a GPU: sirve para validar el rendimiento real de Tensix en cargas de LLM, con métricas de throughput y energía por token ya publicadas (1,090 J/tok con 1 chip).
- Investigación en cuantización de bajo bit: el paquete y su pipeline `tensix-bfp-gptq` permiten reproducir y comparar esquemas `bfloat4_b` frente a BF16 con métricas de KL y PCC.
- Despliegue con restricciones energéticas: con 64,13 tok/s sostenidos a 69,9 W en un solo chip, es adecuado para entornos con límites de potencia estrictos.
- Procesamiento multilingüe inglés-coreano: para tareas de clasificación o decisión en esos dos idiomas, el modelo declara soporte nativo.
- Escalado horizontal con TP: el rendimiento medido con 2 y 4 chips (94,83 y 131,99 tok/s sostenidos) permite planificar despliegues según el throughput requerido.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de stock, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 3.032,29 | 60,01 | 59,52 | 64,13 | 69,9 | 1,090 |
| 2 | 4.326,19 | 88,19 | 86,32 | 94,83 | 134,1 | 1,414 |
| 4 | 5.112,71 | 118,95 | 109,09 | 131,99 | 236,9 | 1,794 |

Fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,008462 |
| PCC capas 0, 16, 31 | >= 0,999951 |
| Coincidencia greedy vs. Transformers | 32/32 (1 chip), 31+1/32 (2 y 4 chips) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix, probado en Blackhole `p300c` (TT-QuietBox 2) con 1, 2 y 4 chips.
- Tamaño del paquete: 9,14 GB empaquetados en `bfp4-packed/`; el repositorio completo ocupa 9,1 GB.
- VRAM en GPU: no aplica; el formato de tiles Tensix no está pensado para ejecutarse en GPUs convencionales. No se proporciona estimación de VRAM.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) con `ttnn 0.83.0`; desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks (hasta 131,99 tok/s sostenidos con 4 chips y 1,090 J/tok con 1 chip).
- No hay datos sobre ejecución en llama.cpp, vLLM, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tensix-BFP4 | no disponible | no disponible (probado hasta 16.384 tokens) | 64,13 tok/s sostenidos (1 chip Blackhole), KL 0,008462 vs BF16 | Apache 2.0 | Hugging Face, 114 descargas |
| Cloudflare/clef-flash | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de información sobre otros modelos comparables en la misma categoría (cuantizaciones para Tensix o modelos de decisión de Cloudflare) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a `bfloat4_b` introduce una divergencia medible frente a BF16 (KL media de 0,008462); no es una copia exacta del modelo original.
- La decodificación greedy con 2 y 4 chips no coincide al 100 % con Transformers (31+1/32), a diferencia del caso de 1 chip (32/32).
- El formato de pesos es específico de Tenstorrent Tensix; no es directamente ejecutable en GPUs sin desempaquetar a BF16.
- El modelo base se etiqueta como `text-classification`/`decision-model`, pero la model card incluye ejemplos de generación de texto; la información disponible no aclara el alcance exacto de sus capacidades generativas.
- Solo se declaran inglés y coreano; no hay datos sobre otros idiomas.
- No se han publicado benchmarks estándar de calidad (MMLU, HumanEval, etc.), por lo que no es posible comparar su rendimiento de tarea con otros modelos.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.
- Licencia Apache 2.0: permite uso comercial, pero deben mantenerse los avisos de licencia (`LICENSE`, `NOTICE`, `CODE_LICENSE`) y citar Cloudflare/clef-flash.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-flash-Tensix-BFP4/blob/main/BENCHMARKS.md

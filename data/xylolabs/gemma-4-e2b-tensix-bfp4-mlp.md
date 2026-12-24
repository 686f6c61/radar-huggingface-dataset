# Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP

## Resumen

Gemma-4-E2B-Tensix-BFP4-MLP es una exportación cuantizada en formato block floating point (BFP) del modelo google/gemma-4-E2B, publicada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (chips Blackhole y Wormhole). El modelo no es una nueva arquitectura: es el modelo base de Google reempaquetado en bloques (tiles) de 32x32 con formatos `bfloat4_b` y `bfloat8_b`, de modo que las capas MLP y de atención consumen operandos nativos de las unidades Tensix.

La relevancia de esta ficha está en que el repositorio distribuye dos variantes empaquetadas: `bfp4-packed/` (MLP en 4 bits, atención en 8 bits, resto en bf16, 8,585 GB) y `bfp8-packed/` (atención y MLP en 8 bits, resto en bf16, 9,364 GB). Ambas requieren `tensix-runner` v0.2.0 o superior y no se ejecutan con `transformers` estándar, aunque sí se pueden desempaquetar a bf16 mediante `tensix_bfp.packed unpack`.

El interés práctico es doble: por un lado, sirve como referencia de cuantización de bajo nivel para hardware Tenstorrent con métricas de divergencia KL frente a BF16 (0,03708 para BFP4 y 0,00151 para BFP8 sobre 8.176 posiciones de texto en inglés y coreano); por otro, publica mediciones de rendimiento y eficiencia energética en Blackhole p300c con decodificación trazada, tensor paralelismo TP2/TP4 y potencias medidas entre 48,6 W y 186,0 W.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base transformer de google/gemma-4-E2B; exportación empaquetada en tiles Tensix) |
| Parametros totales | No disponible (el recuento del repositorio es sin verificar; no se infiere tamaño a partir del repo de 10,6 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los benchmarks de longitud de prompt incluyen d0 y d4096) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP en `bfp4-packed`) y `bfloat8_b` (atención y MLP en `bfp8-packed`); resto de capas en `bf16`; empaquetado en tiles Tensix |
| Idiomas soportados | No disponibles (la evaluación de KL cubre inglés y coreano: WikiText-2 test y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a `bf16` |

## Arquitectura y entrenamiento

Esta publicación no entrena ningún modelo: es una cuantización post-entrenamiento (el autor la etiqueta como relacionada con GPTQ en la herramienta `tensix-bfp-gptq`) de google/gemma-4-E2B. El proceso convierte las matrices de peso de atención y MLP en bloques de punto flotante compartido de 4 u 8 bits (`bfloat4_b` y `bfloat8_b`), con exponente compartido por bloque, y las reordena en tiles de 32x32 que son el formato de operando que consumen las unidades Tensix. El resto de parámetros (embeddings, normalizaciones, cabezas) permanecen en `bf16`.

No se especifican en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones de decodificación especulativa. Sí se documenta la fidelidad de la cuantización: la divergencia KL media frente a BF16 es 0,03708 para `bfp4-packed/` y 0,00151 para `bfp8-packed/`, calculada sobre 8.176 posiciones de texto plano en inglés y coreano; además, las filas de rendimiento reportadas coinciden con `transformers` en 32/32 tokens greedy, con un PCC mínimo por capa de 0,999972.

## Capacidades

- Inferencia de lenguaje natural en modo decodificación autoregresiva sobre hardware Tensix; el pipeline declarado es `any-to-any` en la metadata del repositorio, aunque la model card solo documenta generación de texto en modo "plain decode".
- Ejecución en `tensix-runner` con kernels trazados (`--kernels`) y sin ellos (modo stock), con soporte de tensor paralelismo TP2 y TP4 sobre topología `FABRIC_1D_RING`.
- Coincidencia de salida verificada con `transformers`: 32/32 tokens greedy idénticos en las configuraciones medidas.
- Desempaquetado a `bf16` para inspección o validación fuera del acelerador mediante `python -m tensix_bfp.packed unpack`.
- Evaluación de calidad de cuantización mediante KL frente a BF16 en inglés y coreano.
- No se documentan en la información disponible capacidades de tool calling, uso de agentes, visión, audio, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Despliegue de inferencia en aceleradores Tenstorrent: usar `bfp4-packed/` o `bfp8-packed/` con `tensix-runner` v0.2.0 en chips Blackhole p300c permite servir generación de texto con consumo medido de 48,6-186,0 W según el número de chips y el modo, lo que resulta adecuado para entornos con restricciones de potencia en lugar de VRAM.
- Selección de precisión según tolerancia de error: comparar las curvas de KL (0,03708 en BFP4 frente a 0,00151 en BFP8 sobre 8.176 posiciones) para decidir cuándo el ahorro de casi 0,8 GB merece el coste de fidelidad.
- Servicio en borde con NPU dedicada: al ejecutarse en TT-QuietBox 2 con 60,8 W en 1 chip (bfp4 traced con kernels), encaja en despliegues embebidos o de borde donde una GPU no es viable por consumo y refrigeración.
- Escalado horizontal con tensor paralelismo: las configuraciones TP2 y TP4 con anillo `FABRIC_1D_RING` permiten repartir el modelo entre 2 y 4 chips, pasando de 86,74 tok/s (1 chip) a 98,48 tok/s (TP2) en tg128 d0 con `bfp4-packed`.
- Benchmark de referencia para pipelines de cuantización: el repositorio publica KL, throughput, potencia y energía por token, lo que lo convierte en punto de comparación para otros métodos de cuantización sobre el mismo modelo base.
- Validación de integridad numérica: la coincidencia 32/32 en tokens greedy y un PCC mínimo por capa de 0,999972 permiten usar el export como test de regresión al actualizar `tensix-runner` o los kernels.
- Investigación en formatos block floating point: los bloques `bfloat4_b` y `bfloat8_b` empaquetados en tiles sirven para estudiar el impacto del exponente compartido por bloque en modelos reales.

## Benchmarks y rendimiento

Mediciones en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decodificación plana, trazada, `ttnn 0.83.0`; `tensix-runner` con fecha de código 2026-12-17/18 para TP2/TP4):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c traced (`--kernels`) | 3.572 | 86,74 | 88,40 | 60,8 | 0,566 |
| `bfp4-packed/` | 2c TP2 traced (`--kernels`) | 4.726 | 98,48 | 96,24 | 99,6 | 0,833 |
| `bfp4-packed/` | 4c TP4 traced (`--kernels`) | 4.285 | 98,05 | 97,92 | 174,1 | 1,447 |
| `bfp8-packed/` | 1c traced (`--kernels`) | 5.122 | 85,16 | 82,19 | 55,6 | 0,556 |
| `bfp8-packed/` | 2c TP2 traced (`--kernels`) | 5.045 | 97,95 | 92,62 | 105,1 | 0,937 |
| `bfp8-packed/` | 4c TP4 traced (`--kernels`) | 5.229 | 101,80 | 98,01 | 186,0 | 1,573 |
| `bfp4-packed/` | 1c traced (stock) | 8.024 | 45,1 | 43,9 | 48,6 | 1,08 |
| `bfp8-packed/` | 1c traced (stock) | 7.747 | 42,4 | 41,4 | 54,0 | 1,27 |

Calidad de cuantización (KL media frente a BF16 sobre 8.176 posiciones de inglés y coreano):

| Carpeta | Formatos | Tamaño (GB) | KL media vs BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atención `bfloat8_b`; resto `bf16` | 8,585 | 0,03708 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 9,364 | 0,00151 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c medido en TT-QuietBox 2; se citan también Wormhole en los avisos de marcas).
- No hay requisitos de VRAM en el sentido habitual: el modelo no está pensado para GPU convencional; se ejecuta sobre la memoria y la rejilla de cómputo de la NPU.
- Tamaño de almacenamiento: 8,585 GB (`bfp4-packed/`) y 9,364 GB (`bfp8-packed/`); el repositorio completo ocupa 10,6 GB.
- Escalado multi-chip: TP2 y TP4 con `FABRIC_1D_RING` (requiere `tensix-runner` con el código del 2026-12-18 o posterior).
- Software: `tensix-runner` v0.2.0 o superior; `ttnn 0.83.0` para las mediciones; `tt-metal` y `tt-forge` figuren entre las etiquetas del repositorio.
- Rendimiento observado: entre 3.572 y 8.024 tok/s en pp512 y entre 41,4 y 101,80 tok/s en tg128 según carpeta, modo y paralelismo.
- Eficiencia energética: de 0,556 a 1,573 J/tok; potencia entre 48,6 y 186,0 W.
- Desempaquetado a bf16: herramienta `tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP | No disponible | No disponible | BFP4/BFP8 empaquetado en tiles Tensix | Apache 2.0 | Tenstorrent Tensix |
| google/gemma-4-E2B (modelo base) | No disponible | No disponible | Original de Google (no detallado) | No disponible | GPU/CPU genéricos |
| `bfp8-packed/` (misma familia) | No disponible | No disponible | BFP8 + bf16 | Apache 2.0 | Tenstorrent Tensix |

No hay datos suficientes en la información proporcionada para comparar rendimiento con modelos de la misma categoría fuera del propio repositorio; las únicas referencias cuantitativas son la variante `bfp8-packed/` del mismo export y las métricas de KL del modelo base en BF16.

## Limitaciones y advertencias

- Modelo acoplado al hardware: no funciona con `transformers` estándar ni GPU convencional; requiere `tensix-runner` v0.2.0 o superior y un chip Tensix.
- La cuantización BFP4 introduce una divergencia medible: KL media de 0,03708 frente a BF16, unas 24 veces mayor que la de `bfp8-packed/` (0,00151).
- El repositorio declara el recuento de parámetros como sin verificar; no deben inferirse tamaños de pesos ni requisitos de memoria a partir de los 10,6 GB del repo.
- La metadata declara `any-to-any` y `pipeline_tag: any-to-any`, pero la model card solo documenta decodificación de texto plano; no se describen capacidades multimodales verificadas.
- La evaluación de calidad se limita a texto en inglés y coreano; no hay datos para castellano ni para otros idiomas.
- No se documentan sesgos, tasa de alucinación ni evaluaciones de seguridad del modelo base, por lo que los riesgos habituales de un modelo cuantizado de 4/8 bits (deriva numérica acumulada en secuencias largas) no están cuantificados más allá de la KL reportada.
- Las mediciones de rendimiento dependen de versiones muy concretas de `tensix-runner` y `ttnn` (fechas de código 2026-12-12, 2026-12-15 y 2026-12-18); cambiar de versión puede alterar los resultados.
- Las cifras de potencia y energía son de un TT-QuietBox 2 concreto y no deben extrapolarse a otras plataformas.
- Licencia Apache 2.0, que permite uso comercial; los cambios del export se listan en el archivo `NOTICE`.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de dicha empresa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: archivo `BENCHMARKS.md` del repositorio
- Repositorio alternativo citado en el comando de descarga: `Xylolabs/gemma-4-E2B-Tenstorrent-Tensix`

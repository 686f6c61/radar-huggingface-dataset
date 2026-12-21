# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix

## Resumen

Gemma-4-E2B-Tenstorrent-Tensix es una exportación cuantizada del modelo google/gemma-4-E2B, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (NPU). El paquete redistribuye los pesos en formato block-floating-point (`bfloat4_b` y `bfloat8_b`) empaquetado en tiles compatibles con el stack `tt-metal`/`ttnn`, de modo que el modelo pueda desplegarse en hardware Tenstorrent (Blackhole p300c, Wormhole) sin pasar por GPUs convencionales.

El modelo resuelve el problema de llevar un modelo base multimodal "any-to-any" a un acelerador NPU con requisitos de memoria y layout específicos, ofreciendo dos variantes: `bfp4-packed` (MLP en 4 bits, atención en 8 bits) y `bfp8-packed` (atención y MLP en 8 bits). La relevancia actual radica en que permite inferencia local de bajo consumo energético (del orden de 0,55–1,57 J/token según configuración) sobre hardware abierto de Tenstorrent.

El repositorio ocupa 10,6 GB e incluye dos carpetas de pesos empaquetados (8,585 GB y 9,364 GB). No se proporcionan en la información disponible los parámetros totales, la longitud de contexto ni la lista de idiomas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E2B; exportación en tiles Tensix) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (MLP en bfp4-packed), `bfloat8_b` (atención y MLP en bfp8-packed), `bf16` para el resto; block-floating-point empaquetado en tiles Tensix |
| Idiomas soportados | no disponible (el cálculo de KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo es una exportación cuantizada del modelo base google/gemma-4-E2B, que la model card etiqueta como `pipeline_tag: any-to-any`. La cuantización emplea block-floating-point (BFP) con formatos `bfloat4_b` y `bfloat8_b`, empaquetados en tiles Tensix para su ejecución mediante el stack `ttnn`/`tt-metal` y el runner `tensix-runner`.

Se ofrecen dos configuraciones: `bfp4-packed` (MLP en 4 bits, atención en 8 bits, resto en bf16) con una divergencia KL media de 0,03708 frente a BF16, y `bfp8-packed` (atención y MLP en 8 bits, resto en bf16) con KL media de 0,00151. La métrica KL se calcula sobre 8.176 posiciones de texto plano en inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se detallan en la información disponible datos de entrenamiento (tokens, composición del dataset) ni técnicas de alineación como RLHF o DPO del modelo base.

## Capacidades

- El modelo base está etiquetado como `any-to-any`, lo que sugiere soporte multimodal de entrada y salida, aunque no se especifican las modalidades concretas en la información disponible.
- Generación de texto en inglés y coreano verificada en el cálculo de KL (no se confirma la lista completa de idiomas).
- Ejecución verificada en modo decodificación greedy: coincidencia 32/32 tokens con `transformers` en las pruebas reportadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local de bajo consumo en hardware Tenstorrent: el modelo permite ejecutar generación de texto en NPUs Blackhole p300c con un consumo medido de 48,6–186,0 W según configuración y de 0,556–1,573 J/token, adecuado para entornos con restricciones energéticas.
- Despliegue en borde con TT-QuietBox 2: la variante `bfp4-packed` de 8,585 GB cabe en configuraciones de una sola chip (1c) y ofrece 86,74 tok/s en tg128 d0, útil para asistentes locales en estaciones de trabajo.
- Evaluación de cuantización BFP: los datos de KL (0,03708 para bfp4 vs 0,00151 para bfp8) permiten a investigadores comparar el impacto de la cuantización de 4 y 8 bits en la calidad de salida.
- Procesamiento multilingüe inglés-coreano: el modelo ha sido validado en posiciones de WikiText-2 y Wikipedia en coreano, por lo que es apto para tareas de generación de texto en esos dos idiomas.
- Escalado con tensor parallelism: las configuraciones TP2 y TP4 (FABRIC_1D_RING) alcanzan hasta 101,80 tok/s en tg128 d0 con `bfp8-packed`, útil para servir múltiples peticiones en un clúster Tenstorrent.
- Integración en pipelines de inferencia personalizados: mediante `tensix-runner` y el comando `hf download ... --include "bfp4-packed/*"`, se puede automatizar la descarga y ejecución del modelo en flujos de CI o scripts de despliegue.
- Conversión y análisis de pesos: la herramienta `tensix_bfp.packed unpack` permite desempaquetar los pesos a `bf16` para inspección, validación numérica o reempaquetado.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decodificación plana, trazado, `ttnn 0.83.0`):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `bfp4-packed/` | 1c traced (`--kernels`, `fc5416c`) | 3.572 | 86,74 | 88,40 | 60,8 | 0,566 |
| `bfp4-packed/` | 2c TP2 traced (`--kernels`, `61c7a31`) | 4.726 | 98,48 | 96,24 | 99,6 | 0,833 |
| `bfp4-packed/` | 4c TP4 traced (`--kernels`, `61c7a31`) | 4.285 | 98,05 | 97,92 | 174,1 | 1,447 |
| `bfp8-packed/` | 1c traced (`--kernels`, `fc5416c`) | 5.122 | 85,16 | 82,19 | 55,6 | 0,556 |
| `bfp8-packed/` | 2c TP2 traced (`--kernels`, `61c7a31`) | 5.045 | 97,95 | 92,62 | 105,1 | 0,937 |
| `bfp8-packed/` | 4c TP4 traced (`--kernels`, `61c7a31`) | 5.229 | 101,80 | 98,01 | 186,0 | 1,573 |
| `bfp4-packed/` | 1c traced (stock, `5fd3503`) | 8.024 | 45,1 | 43,9 | 48,6 | 1,08 |
| `bfp8-packed/` | 1c traced (stock, `5fd3503`) | 7.747 | 42,4 | 41,4 | 54,0 | 1,27 |

Calidad numérica frente a BF16:

| Carpeta | Formato | Tamaño (GB) | KL media a BF16 |
| --- | --- | ---: | ---: |
| `bfp4-packed/` | MLP `bfloat4_b`; atención `bfloat8_b`; resto `bf16` | 8,585 | 0,03708 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 9,364 | 0,00151 |

La KL se calcula sobre 8.176 posiciones de texto plano en inglés y coreano (WikiText-2 test y Wikipedia en coreano). Todas las filas coinciden con `transformers` en 32/32 tokens greedy, con un PCC mínimo por capa ≥ 0,999972.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c, Wormhole), no GPUs convencionales.
- Memoria: `bfp4-packed` ocupa 8,585 GB y `bfp8-packed` 9,364 GB en disco; no se especifica la VRAM/DRAM de dispositivo necesaria.
- Configuraciones validadas: 1 chip (1c), 2 chips con TP2 y 4 chips con TP4 (TT-QuietBox 2, `FABRIC_1D_RING`).
- Consumo medido: 48,6–186,0 W según configuración; energía de 0,556 a 1,573 J/token.
- Latencia/throughput: pp512 entre 3.572 y 8.024 tok/s; tg128 d0 entre 42,4 y 101,80 tok/s; tg128 d4096 entre 41,4 y 98,01 tok/s.
- Software: requiere `tensix-runner` `e4361257` o superior, `ttnn 0.83.0` y commits específicos (`fc5416c`, `61c7a31`, `5fd3503`).
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Xylolabs/gemma-4-E2B-Tenstorrent-Tensix | no disponible | no disponible | Tenstorrent Tensix | Apache 2.0 | Hugging Face (58 descargas) |
| google/gemma-4-E2B | no disponible | no disponible | GPU/CPU genéricos | no disponible | Hugging Face (modelo base) |

No se dispone de información sobre otros modelos comparables en la misma categoría (exportaciones cuantizadas para NPU Tensix) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización `bfloat4_b` introduce una divergencia KL media de 0,03708 frente a BF16, notablemente superior a la de `bfloat8_b` (0,00151); para tareas sensibles a la precisión conviene usar `bfp8-packed`.
- El modelo está empaquetado en tiles Tensix y requiere `tensix-runner` y `ttnn`; no es directamente ejecutable en GPUs convencionales sin desempaquetar a `bf16`.
- La validación de calidad solo cubre inglés y coreano; el rendimiento en otros idiomas no está verificado.
- No se especifican sesgos conocidos, riesgo de alucinación ni limitaciones de contexto del modelo base en la información disponible.
- La licencia es Apache 2.0, pero el modelo base google/gemma-4-E2B puede tener condiciones adicionales no detalladas aquí; conviene revisar la licencia del modelo base antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Los benchmarks se han medido en configuraciones concretas (batch 1, decodificación plana, trazado); el rendimiento en otros escenarios (batch mayor, decodificación especulativa) no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e2b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md

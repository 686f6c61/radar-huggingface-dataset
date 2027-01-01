# Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix

## Resumen

Gemma-4-E2B-it-Tenstorrent-Tensix es una exportación cuantizada del modelo google/gemma-4-E2B-it, publicada por Xylolabs y empaquetada específicamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El problema que resuelve es la falta de formatos nativos de pesos compatibles con el stack tt-metal/ttnn: los tensores se reorganizan en teselas («tiles») y se almacenan en formatos de coma flotante por bloques `bfloat4_b` y `bfloat8_b`, de modo que la NPU pueda ejecutar la inferencia sin conversiones en tiempo de ejecución.

El directorio `bfp8-packed/` (9,364 GB) mantiene atención y MLP en `bfloat8_b` con una divergencia media de KL de 0,00239 frente al modelo base; `bfp4-mlp-packed/` (8,585 GB) baja el MLP a `bfloat4_b` y ahorra 0,8 GB a cambio de una KL de 0,12669. Ambos preservan en `bf16` la cabeza de salida, los embeddings y las torres de audio y visión.

Es relevante ahora porque ofrece un punto de entrada reproducible a la inferencia multimillonaria de modelos Gemma 4 sobre hardware NPU no-GPU, con el runner `tensix-runner` v0.4.0 o posterior y benchmarks medidos en Blackhole p300c (TT-QuietBox 2, batch 1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers derivada de google/gemma-4-E2B-it (arquitectura interna no detallada en la model card); pesos empaquetados en teselas Tensix |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (MLP) y `bfloat8_b` (atención/MLP), block floating point; `bf16` para cabeza, embeddings, audio y visión |
| Idiomas soportados | No disponible en la model card; los benchmarks cubren posiciones en inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors organizados en teselas Tensix (`bfp4-mlp-packed/`, `bfp8-packed/`), descomprimibles a `bf16` mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

No se documenta en la información disponible la arquitectura concreta (tipo de transformer, atención, uso de MoE o número de parámetros) del modelo base google/gemma-4-E2B-it. Lo que sí se documenta es el proceso de cuantización aplicado por Xylolabs: los tensores de atención y MLP se cuantizan en coma flotante por bloques con formatos `bfloat8_b` y `bfloat4_b`, mientras que la cabeza de salida, los embeddings y las torres de audio y visión permanecen en `bf16`. Los formatos usan el empaquetado por teselas propio de Tenstorrent (Tensix tiles), integrable con tt-metal, ttnn y tt-forge.

No hay información sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Tampoco se describe alguna innovación técnica adicional del modelo base, salvo que la cuantización produce loss medido en KL y top-1 frente al modelo original (ver benchmarks).

## Capacidades

- Generación de texto multimodal («any-to-any») al heredar el pipeline del modelo base, con torres de visión y audio mantenidas en `bf16`.
- Soporte de razonamiento y generación de código presumiblemente, si bien no se detalla explícitamente en la model card.
- Capacidades multilingües limitadas a lo que ocurra en el modelo base; no se especifican idiomas.
- Ejecución en aceleradores Tenstorrent Blackhole (p300c/Wormhole con `tensix-runner` v0.4.0+) con inferencia de imagen y audio mediante `--image` y `--audio`.
- Compatibilidad con `transformers` tras desempaquetar a `bf16` (`python -m tensix_bfp.packed unpack`).
- Soporte en oTensix con el nombre corto `gemma4-it:e2b`.

## Casos de uso

- Inferencia de modelos de lenguaje en infraestructura Tenstorrent no-GPU: integrar el checkpoint en `tensix-runner` v0.4.0+ para servir Gemma 4 E2B-it sobre tarjetas Tensix con throughput de 73–103 tok/s de generación y 4,1–5,5k tok/s de prefill por chip.
- Despliegue de bajo consumo energético en borde: con 51–55 W por chip y 0,516–0,597 J/tok en un solo Blackhole p300c, el modelo encaja en despliegues donde la potencia térmica es crítica.
- Investigación de cuantización: comparar `bfloat4_b` frente a `bfloat8_b` usando las tablas KL/top-1 incluidas (KL 0,127 vs 0,0024) para validar técnicas de compresión en nuevos modelos.
- Aplicaciones multimodales con imagen y audio en hardware Tenstorrent: usar `--image` y `--audio` del runner para prototipos de asistentes multimodal sin GPU Nvidia.
- Evaluación de stack tt-metal/ttnn/tt-forge: usar el checkpoint como banco de pruebas para comprobar compatibilidad de operadores y rendimiento del stack sobre Blackhole p300c.
- Fine-tuning de pipelines de cuantización para Gemma 4: emplear el empaquetado como referencia para producir formatos `bfloat4_b`/`bfloat8_b` de otros modelos del zoo.

## Benchmarks y rendimiento

### Calidad frente al modelo base (los datos disponibles)

| Pliegue | Precisión | Tamaño (GB) | Mean KL | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-mlp-packed/` | MLP `bfloat4_b`; atención `bfloat8_b`; resto `bf16` | 8,585 | 0,12669 | 86,22 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 9,364 | 0,00239 | 98,29 |

Las métricas KL y top-1 se calcularon sobre 7.968 posiciones de chat en inglés y coreano (WikiText-2 y Wikipedia en coreano).

### Rendimiento en Blackhole p300c (TT-QuietBox 2, batch 1, traced, ttnn 0.83.0)

| Pliegue | Chips | pp512 tok/s | tg128 d0 tok/s | d4096 tok/s | Steady tok/s | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-mlp-packed/` | 1 | 4.676 | 89,95 | 91,79 | 99,00 | 51,0 | 0,516 |
| `bfp4-mlp-packed/` | 2 | 5.142 | 99,42 | 89,32 | 117,97 | 101,2 | 0,858 |
| `bfp4-mlp-packed/` | 4 | 5.129 | 103,04 | 97,69 | 106,04 | 176,0 | 1,660 |
| `bfp8-packed/` | 1 | 4.527 | 73,05 | 71,25 | 92,22 | 55,0 | 0,597 |
| `bfp8-packed/` | 2 | 4.146 | 93,77 | 91,87 | 113,21 | 101,1 | 0,893 |
| `bfp8-packed/` | 4 | 5.500 | 103,48 | 98,88 | 118,90 | 179,4 | 1,509 |

Todas las filas coinciden con `transformers` en 32/32 tokens greedy. No se reportan MMLU, HumanEval ni GSM8K para este checkpoint cuantizado.

## Requisitos de hardware

- Inferencia en NPU Tenstorrent Tensix (Blackhole p300c/Wormhole), no en GPU convencional ni CPU, según la model card.
- Tamaño del repositorio: 10,6 GB; el pliegue `bfp8-packed/` ocupa 9,364 GB y `bfp4-mlp-packed/` 8,585 GB (necesario liberar espacio equivalente al descomprimir a `bf16`).
- Configuraciones probadas: 1, 2 y 4 chips Blackhole p300c en TT-QuietBox 2, con consumo de 51–179 W según chips.
- Software: `tensix-runner` v0.4.0 o posterior, `tensix-kernels` (rama v0.4.0), tt-metal, ttnn 0.83.0, tt-forge; para inspección con `transformers`, `tensix_bfp` de tensix-bfp-gptq.
- No hay datos de despliegue en GPU (A100/H100/RTX 4090) ni de inferencia en CPU; no obstante, el checkpoint descomprimido a `bf16` puede abrir la puerta a `transformers` en GPU si el modelo base lo permite (VRAM no documentada).
- Latencia/throughput medidos: 89,95–103,48 tok/s (tg128) y hasta 118,9 tok/s steady en 4 chips; la primera ejecución compila kernels y tarda más.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/硬件 | Licencia |
|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix (`bfp8`) | no disponible | no disponible | Tensix `bfloat8_b`/`bfloat4_b` | Apache 2.0 |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | `bf16` safetensors (transformers) | Apache 2.0 (según este checkpoint) |
| Otras exportaciones Tensix de Gemma family | no disponible en la información | no disponible | Tenstorrent | — |

Solo se dispone del modelo base y de este derivado; no se documentan alternativas comparables con datos verificables, por lo que la comparativa numérica queda limitada a la diferencia entre los pliegues `bfp4-mlp-packed` y `bfp8-packed` mostrada arriba.

## Limitaciones y advertencias

- Solo está destinado a ejecutarse en aceleradores Tenstorrent Tensix; no hay evidencia de soporte directo en CUDA/ROCm.
- La cuantización `bfloat4_b` en el MLP es agresiva: KL 0,12669 y top-1 86,22 % frente a 0,00239 y 98,29 % con `bfloat8_b`. Si se necesita fidelidad alta, usar `bfp8-packed`.
- La model card no detalla idiomas, sesgos, datos de entrenamiento ni riesgo de alucinación; debe asumirse el comportamiento del modelo base Gemma 4 E2B-it, no verificado aquí.
- La licencia Apache 2.0 se declara en este checkpoint, pero no consta confirmación de que el modelo base google/gemma-4-E2B-it comparta exactamente esa licencia; conviene revisar la licencia del modelo base antes de uso comercial.
- La ejecución con imagen/audio requiere `tensix-runner` v0.4.0 o posterior; la latencia y precisión de esas modalidades no están documentadas con tablas.
- Es un proyecto comunitario no afiliado a Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- 0 descargas y 0 likes en Hugging Face en el momento de la consulta: no hay evidencia pública de uso amplio ni soporte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Tablas completas de benchmarks: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix/blob/main/BENCHMARKS.md

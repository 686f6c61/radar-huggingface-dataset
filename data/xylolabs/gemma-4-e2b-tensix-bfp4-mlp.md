# Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP

## Resumen

`Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP` es una exportación cuantizada de `google/gemma-4-E2B` preparada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole). El modelo emplea formatos de coma flotante por bloques (`bfloat4_b` y `bfloat8_b`) empaquetados en tiles Tensix, de modo que los pesos pueden cargarse directamente en el hardware mediante `tt-metal`/`ttnn` sin conversiones en tiempo de ejecución.

El repositorio incluye dos variantes: `bfp4-packed/`, que cuantiza el MLP a 4 bits y la atención a 8 bits (8,585 GB), y `bfp8-packed/`, que cuantiza atención y MLP a 8 bits (9,364 GB). La variante BFP4 reduce el tamaño a costa de una divergencia media de 0,03708 KL frente a BF16, mientras que BFP8 baja a 0,00151 KL. La relevancia actual radica en que permite ejecutar un modelo multimodal de Gemma 4 sobre aceleradores Tenstorrent con decodificación trazada y un consumo medido de entre 48 y 61 W.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E2B); empaquetado en tiles Tensix |
| Parametros totales | No disponible (el recuento del Hub no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (MLP en bfp4-packed), `bfloat8_b` (atención y MLP en bfp8-packed), `bf16` para el resto |
| Idiomas soportados | No disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |
| Modelo base | google/gemma-4-E2B |
| Pipeline | any-to-any |
| Tamaño del repositorio | 10,6 GB |
| Runtime requerido | tensix-runner `e4361257`+ y `ttnn 0.83.0` |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (GPTQ con formatos de bloque) del checkpoint `google/gemma-4-E2B`. No se ha entrenado desde cero: los pesos originales en BF16 se han convertido a `bfloat4_b` y `bfloat8_b` y se han empaquetado en tiles Tensix para su carga directa en `tt-metal`. La cuantización se aplica de forma selectiva: en `bfp4-packed/` solo el MLP usa 4 bits, mientras que la atención permanece en 8 bits y el resto en BF16; en `bfp8-packed/` tanto atención como MLP usan 8 bits.

La evaluación de fidelidad se realizó sobre 8.176 posiciones de texto plano en inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se dispone de información sobre el dataset de entrenamiento original ni sobre si hubo RLHF/DPO, ya que el repositorio solo documenta el proceso de cuantización y los benchmarks de inferencia en Blackhole p300c.

## Capacidades

- Generación de texto y decodificación autoregresiva (validada con coincidencia 32/32 tokens greedy frente a `transformers`).
- Capacidad multimodal heredada del modelo base (`pipeline_tag: any-to-any`), aunque la torre de visión no se ejecuta todavía en el dispositivo.
- Razonamiento y comprensión multilingüe (evaluación KL en inglés y coreano).
- Ejecución en NPU Tensix con decodificación trazada y kernels optimizados (`--kernels`, commit `fc5416c`).
- Desempaquetado a BF16 mediante `python -m tensix_bfp.packed unpack` para inspección o reutilización fuera del hardware.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia de bajo consumo en edge: el modelo se ejecuta en una Blackhole p300c con 48-61 W medidos, lo que lo hace adecuado para despliegues en entornos con presupuesto energético restringido (0,556-1,27 J/token según configuración).
- Servicio de generación de texto en inglés y coreano: la evaluación KL cubre ambos idiomas, por lo que es una opción razonable para asistentes de texto en esos mercados sobre hardware Tenstorrent.
- Prototipado en TT-QuietBox 2: con `tensix-runner run` se puede lanzar el modelo en un solo comando, útil para validar pipelines antes de pasar a producción.
- Evaluación comparativa de cuantizaciones: las dos variantes (BFP4 y BFP8) permiten medir el compromiso entre tamaño (8,585 vs 9,364 GB), fidelidad KL (0,03708 vs 0,00151) y throughput (hasta 88,4 tok/s en BFP4 con kernels frente a 82,19 tok/s en BFP8 a d4096).
- Investigación sobre formatos de bloque en NPU: el repositorio y `tensix-bfp-gptq` sirven como referencia reproducible para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en modelos Gemma.
- Integración en pipelines `tt-forge`: los tags incluyen `tt-forge`, lo que facilita su uso como componente en flujos de compilación de modelos para Tenstorrent.
- Recuperación de pesos en BF16: el comando `unpack` permite obtener una versión BF16 del checkpoint para análisis offline o para reexportar a otros formatos.

## Benchmarks y rendimiento

Medidos en una Blackhole p300c (TT-QuietBox 2, batch 1, decodificación simple, trazada, `ttnn 0.83.0`). Todas las filas coinciden con `transformers` en 32/32 tokens greedy.

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) | KL medio vs BF16 |
|---|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c traced (`--kernels`, `fc5416c`) | 3.572 | 86,74 | 88,40 | 60,8 | 0,566 | 0,03708 |
| `bfp8-packed/` | 1c traced (`--kernels`, `fc5416c`) | 5.122 | 85,16 | 82,19 | 55,6 | 0,556 | 0,00151 |
| `bfp4-packed/` | 1c traced (stock, `5fd3503`) | 8.024 | 45,1 | 43,9 | 48,6 | 1,08 | 0,03708 |
| `bfp8-packed/` | 1c traced (stock, `5fd3503`) | 7.747 | 42,4 | 41,4 | 54,0 | 1,27 | 0,00151 |

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c validado; Wormhole mencionado en las marcas registradas del autor).
- VRAM/espacio de pesos: 8,585 GB para `bfp4-packed/` y 9,364 GB para `bfp8-packed/`; el repositorio completo ocupa 10,6 GB.
- No es ejecutable en GPU consumer (RTX 4090, etc.) tal cual: los pesos están empaquetados en tiles Tensix y requieren `tensix-runner` y `ttnn`.
- Despliegue: `tensix-runner run <carpeta> "<prompt>"`; descarga con `hf download Xylolabs/gemma-4-E2B-Tenstorrent-Tensix --include "bfp4-packed/*"`.
- Throughput medido: hasta 8.024 tok/s en prefill (pp512, stock) y hasta 88,40 tok/s en decodificación (tg128 d4096, BFP4 con kernels).
- Consumo: 48,6-60,8 W según variante y modo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP` | No disponible | No disponible | Apache 2.0 | Tensix NPU | Cuantización BFP4/BFP8 empaquetada en tiles |
| `google/gemma-4-E2B` | No disponible | No disponible | No disponible | GPU/CPU | Modelo base en BF16; referencia de fidelidad |
| Otras cuantizaciones de Gemma 4 (GGUF, AWQ) | No disponible | No disponible | Variable | GPU consumer | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- La torre de visión no se ejecuta en el dispositivo: solo se han validado prompts de texto, pese a que el pipeline declarado es `any-to-any`.
- La cuantización BFP4 introduce una divergencia KL media de 0,03708 frente a BF16, notablemente superior a la de BFP8 (0,00151); para tareas sensibles a la fidelidad conviene usar `bfp8-packed/`.
- Los benchmarks se han medido con batch 1 y decodificación simple; no hay datos de batch mayor ni de concurrencia.
- Dependencia estricta de versiones: `tensix-runner` `e4361257`+ y `ttnn 0.83.0`; los kernels optimizados corresponden al commit `fc5416c`.
- Los pesos no son directamente utilizables en `transformers`, vLLM, llama.cpp u Ollama sin desempaquetar a BF16.
- El autor declara ser un proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.
- No se dispone de información sobre sesgos, idiomas oficialmente soportados ni restricciones adicionales más allá de la licencia Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `BENCHMARKS.md` en el repositorio del modelo

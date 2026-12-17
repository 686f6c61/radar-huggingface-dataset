# Xylolabs/gemma-4-E4B-Tensix-BFP8

## Resumen

`Xylolabs/gemma-4-E4B-Tensix-BFP8` es una exportación cuantizada y empaquetada en tiles para aceleradores Tenstorrent Tensix del modelo base `google/gemma-4-E4B`. El trabajo lo firma Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su objetivo es hacer que Gemma 4 E4B pueda ejecutarse de forma nativa sobre NPUs Tensix (Blackhole y Wormhole) con el runtime `tensix-runner`, en lugar de depender únicamente de GPU.

La particularidad técnica es el uso de formatos de coma flotante por bloques (`bfloat8_b` y `bfloat4_b`) aplicados a las capas de atención y MLP, mientras el resto de pesos permanece en `bf16`. El repositorio ofrece dos variantes: `bfp8-packed/` (13,720 GB, KL media de 0,00186 frente a BF16) y `bfp4-packed/` (11,775 GB, KL media de 0,05101). Ambas mantienen coincidencia con `transformers` en 32 de 32 tokens greedy según el autor.

Es relevante ahora porque demuestra una ruta viable de despliegue de modelos multimodales (pipeline `any-to-any`, con soporte de imagen y audio) sobre hardware alternativo a NVIDIA, con métricas de rendimiento y consumo energético publicadas sobre Blackhole p300c. El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `google/gemma-4-E4B`); no se detalla la arquitectura interna en la información disponible |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat8_b` y `bfloat4_b` (block floating point, tiles Tensix) en atención y MLP; resto en `bf16` |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |
| Tamano del repo | 16,0 GB |
| Modelo base | `google/gemma-4-E4B` |
| Pipeline | `any-to-any` |
| Runtime requerido | `tensix-runner` (commit `e4361257`+; imagen y audio desde `75a66da`+) |

## Arquitectura y entrenamiento

Esta ficha describe una exportación cuantizada, no un modelo entrenado desde cero. El modelo subyacente es `google/gemma-4-E4B`, del que no se proporcionan en la información disponible detalles sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de esta versión es el esquema de cuantización por bloques en formato `bfloat8_b`/`bfloat4_b` con empaquetado en tiles Tensix, aplicado selectivamente a las capas de atención y MLP. El autor reporta la divergencia respecto a BF16 en términos de KL media sobre 8.176 posiciones de texto plano en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,00186 para la variante `bfp8-packed/` y 0,05101 para `bfp4-packed/`. Los pesos pueden desempaquetarse a `bf16` mediante `python -m tensix_bfp.packed unpack` de la herramienta `tensix-bfp-gptq`.

## Capacidades

- Generación de texto y decodificación autoregresiva (modo `plain decode`, trazado).
- Pipeline `any-to-any`: el autor indica que las rutas de imagen y audio (`--image`, `--audio`) funcionan en Blackhole con `tensix-runner` `75a66da`+.
- Coincidencia con la implementación de referencia `transformers` en 32 de 32 tokens greedy en las pruebas publicadas.
- Capacidades multilingües: la evaluación de cuantización cubre inglés y coreano; no se detalla la lista completa de idiomas.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia de texto en NPUs Tenstorrent: desplegar Gemma 4 E4B sobre Blackhole p300c o Wormhole usando `tensix-runner`, aprovechando el formato empaquetado en tiles para evitar reconversiones en tiempo de ejecución.
- Evaluación de hardware alternativo a GPU: comparar throughput y consumo energético de un modelo multimodal real frente a un despliegue en GPU, con las métricas por vatio publicadas (por ejemplo, 58,83 tok/s de generación con 67,0 W en un solo chip).
- Despliegue con restricciones de memoria: la variante `bfp4-packed/` reduce el tamaño a 11,775 GB frente a los 13,720 GB de `bfp8-packed/`, útil en nodos con presupuesto de memoria limitado, a cambio de una KL mayor (0,05101 frente a 0,00186).
- Prototipado multimodal en entornos de investigación: al exponer rutas de imagen y audio, sirve para validar pipelines `any-to-any` sobre NPU antes de llevar la carga a producción.
- Servicio de generación de texto en modo batch 1 con baja latencia energética: el modo `1c traced` con kernels alcanza 0,870 J/tok en `bfp4-packed/`, adecuado para cargas interactivas donde el consumo importa.
- Escalado multi-chip: el autor publica configuraciones TP2 y TP4 (hasta 3.812 tok/s de prefill y 76,81 tok/s de generación en `bfp4-packed/` con 4 chips), útil para servir varios usuarios concurrentes sobre un TT-QuietBox 2.
- Fine-tuning posterior o análisis de pesos: los checkpoints pueden desempaquetarse a `bf16` con `tensix-bfp-gptq`, lo que permite inspeccionar o reutilizar los pesos fuera del runtime Tensix.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decodificación simple, trazado, `ttnn 0.83.0`):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c traced (`--kernels`, `fc5416c`) | 2.028 | 58,83 | 63,24 | 67,0 | 0,870 |
| `bfp4-packed/` | 2c TP2 (`--kernels`, `f80b900`) | 3.449 | 74,98 | 71,49 | 106,6 | 1,212 |
| `bfp4-packed/` | 4c TP4 (`--kernels`, `f80b900`) | 3.812 | 76,81 | 66,96 | 193,8 | 2,173 |
| `bfp8-packed/` | 1c traced (`--kernels`, `fc5416c`) | 3.174 | 54,84 | 54,40 | 64,4 | 1,091 |
| `bfp4-packed/` | 1c traced (stock, `5fd3503`) | 4.776 | 26,8 | 26,4 | 55,4 | 2,09 |
| `bfp8-packed/` | 1c traced (stock, `5fd3503`) | 4.865 | 26,0 | 25,4 | 54,5 | 2,13 |

Fidelidad respecto a BF16 (KL media sobre 8.176 posiciones de texto en inglés y coreano):

| Carpeta | Formato | Tamano (GB) | KL media vs BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP en `bfloat4_b`, resto `bf16` | 11,775 | 0,05101 |
| `bfp8-packed/` | Atención y MLP en `bfloat8_b`, resto `bf16` | 13,720 | 0,00186 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c y Wormhole). Requiere `tensix-runner` en el commit `e4361257` o posterior; imagen y audio requieren `75a66da` o posterior.
- VRAM: no aplica en el sentido de GPU NVIDIA; el despliegue es sobre memoria del NPU Tensix. El tamaño en disco del checkpoint es de 11,775 GB (`bfp4-packed/`) y 13,720 GB (`bfp8-packed/`), y el repositorio completo ocupa 16,0 GB.
- GPU recomendadas: no disponible; este export está orientado a NPUs Tensix, no a GPU.
- Compatibilidad con GPU de consumo: no disponible; el formato de tiles Tensix no es directamente consumible por `llama.cpp`, Ollama o vLLM sin desempaquetado previo a `bf16`.
- Opciones de despliegue: `tensix-runner` (comando `tensix-runner run <carpeta> "<prompt>"`), con soporte de ejecución en 1 chip, TP2 y TP4; `transformers` como referencia para validación; `tensix-bfp-gptq` para desempaquetar a `bf16`.
- Latencia y throughput: ver tabla de benchmarks. En configuración de un chip con kernels, `bfp4-packed/` entrega 58,83 tok/s de generación a contexto 0 y 63,24 tok/s a contexto 4096; `bfp8-packed/` entrega 54,84 y 54,40 tok/s respectivamente. El prefill pp512 va de 2.028 a 4.865 tok/s según configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E4B-Tensix-BFP8` | no disponible | no disponible | 54,84-76,81 tok/s tg128 en Blackhole p300c; KL 0,00186-0,05101 vs BF16 | Apache 2.0 | Hugging Face, requiere `tensix-runner` |
| `google/gemma-4-E4B` (modelo base) | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face |
| Otras cuantizaciones de Gemma 4 E4B (GGUF, AWQ, GPTQ) | no disponible | no disponible | no disponible | dependiente del autor | no disponible en la información |

La comparativa con alternativas de la misma categoría (exportaciones cuantizadas de Gemma 4 E4B para otros backends) no está disponible en la información proporcionada. La diferencia clave frente al modelo base es el formato: tiles Tensix con `bfloat8_b`/`bfloat4_b` en lugar de pesos `bf16` estándar, lo que implica dependencia del runtime `tensix-runner`.

## Limitaciones y advertencias

- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo ni los requisitos de memoria a partir de él.
- La cuantización `bfloat4_b` introduce una divergencia notable frente a BF16 (KL media 0,05101), aproximadamente 27 veces mayor que la de `bfloat8_b` (0,00186); para tareas sensibles a la fidelidad conviene usar `bfp8-packed/`.
- La evaluación de fidelidad se limita a 8.176 posiciones de texto plano en inglés y coreano; no hay cobertura publicada de otros idiomas ni de modalidades de imagen o audio.
- El formato de pesos está empaquetado en tiles Tensix y requiere `tensix-runner` en una versión mínima concreta; no es un checkpoint estándar cargable directamente por vLLM, TGI, llama.cpp u Ollama sin desempaquetado previo.
- El soporte de imagen y audio depende de una versión posterior del runtime (`75a66da`+) y no cuenta con benchmarks publicados en la información disponible.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia Apache 2.0 aplica a este export; las condiciones del modelo base `google/gemma-4-E4B` deben verificarse por separado antes de uso comercial.
- No hay información publicada sobre sesgos, tasas de alucinación ni comportamiento en contextos largos más allá de los 4.096 tokens medidos en `tg128 d4096`.
- Los benchmarks corresponden a batch 1 en decodificación simple y trazada; el rendimiento en cargas concurrentes o con decodificación especulativa no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización y desempaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` dentro del repositorio de Hugging Face

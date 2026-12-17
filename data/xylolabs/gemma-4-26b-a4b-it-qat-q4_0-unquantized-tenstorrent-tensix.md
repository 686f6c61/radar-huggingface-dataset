# Xylolabs/gemma-4-26B-A4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

Xylolabs/gemma-4-26B-A4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix es una conversión de pesos del modelo google/gemma-4-26B-A4B-it-qat-q4_0-unquantized, adaptada para ejecutarse sobre aceleradores Tenstorrent de arquitectura Tensix. El resultado son tiles en formato block-floating-point (`bfloat4_b` y `bfloat8_b`) que encajan con el flujo de compilación y ejecución de `tt-metal`/`ttnn`/`tt-forge`, en lugar de los formatos habituales de GPU (GGUF, AWQ, GPTQ).

La relevancia de esta ficha es acotada: no es un modelo nuevo, sino una reempaquetado de cuantización para hardware específico. Su interés radica en que demuestra una ruta viable para servir un modelo MoE multimodal de ~26B parámetros totales (A4B indica ~4B activos por token) sobre una única chip Blackhole en un TT-QuietBox 2, con métricas publicadas de calidad (KL frente a BF16 y top-1) y de rendimiento (pp512, tg128, consumo y energía por token).

El repositorio ocupa 44,5 GB e incluye dos carpetas: `bfp4-mlp-packed/` (18,481 GB empaquetados) y `bfp8-packed/` (30,168 GB empaquetados). La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 26B (según el nombre del modelo base) |
| Parámetros activos | ~4B (sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `bfloat4_b` y `bfloat8_b` (block-floating-point, tiles Tensix); router, escalas, embeddings, norms y torre de visión en BF16 |
| Idiomas soportados | no disponible (la evaluación de calidad cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas (`bfp4-mlp-packed/`, `bfp8-packed/`); desempaquetables a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, un modelo de la familia Gemma 4 con arquitectura Mixture-of-Experts (26B totales, ~4B activos) y pipeline `image-text-to-text`, es decir, con torre de visión. El sufijo `qat-q4_0` del modelo base indica que procede de un proceso de quantisation-aware training con cuantización q4_0; los detalles concretos de dataset, número de tokens, composición y etapas de alineación (RLHF/DPO) no están disponibles en la información proporcionada.

La aportación de esta versión es la cuantización a tiles `bfloat4_b` y `bfloat8_b` propios de Tensix, con dos configuraciones: `bfp4-mlp-packed/` (MLP y expertos enrutados en `bfloat4_b`, atención en `bfloat8_b`) y `bfp8-packed/` (atención, MLP y expertos en `bfloat8_b`). El router, las escalas, los embeddings, las normas y la torre de visión permanecen en BF16. La calidad se mide con KL medio frente a BF16 y top-1 sobre 8.048 posiciones de plantilla de chat en inglés y coreano: 0,06233 de KL y 90,87 % top-1 para `bfp4-mlp-packed`, y 0,00567 de KL y 97,39 % top-1 para `bfp8-packed`. En hardware Blackhole `p300c`, las capas 0, 15 y 29 alcanzan PCC ≥ 0,999935 y la decodificación greedy coincide con Transformers en 32/32 tokens.

## Capacidades

- Generación de texto y razonamiento conversacional en formato instruct (sufijo `-it` del modelo base).
- Entrada multimodal imagen-texto según el pipeline declarado (`image-text-to-text`); no obstante, la torre de visión no se ejecuta en dispositivo en la medición publicada.
- Soporte multilingüe: no disponible como lista oficial; la evaluación de calidad cubre inglés y coreano.
- Capacidades de código, matemáticas, tool calling o agentes: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Ejecución en aceleradores Tenstorrent Tensix mediante `tensix-runner` o `ttnn`/`tt-forge`.

## Casos de uso

- Inferencia local sobre Tenstorrent Blackhole: desplegar un MoE multimodal de 26B en una única chip `p300c` (180 W TDP) usando `tensix-runner run` con la carpeta `bfp4-mlp-packed/`, adecuado para entornos con hardware Tenstorrent y restricciones de consumo.
- Servicio de chat en inglés y coreano: la evaluación de calidad se realizó sobre posiciones de plantilla de chat en ambos idiomas, por lo que es un escenario directamente validado (KL 0,06233 y top-1 90,87 % en la variante bfp4).
- Evaluación de cuantización en producción: comparar `bfp4-mlp-packed/` frente a `bfp8-packed/` para elegir el punto de equilibrio entre huella (18,481 GB frente a 30,168 GB empaquetados) y fidelidad frente a BF16.
- Investigación en formatos block-floating-point: usar el repositorio y `tensix-bfp-gptq` para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en MLP y expertos enrutados manteniendo atención en `bfloat8_b`.
- Integración en pipelines de compilación `tt-metal`/`ttnn`: los pesos están preparados para el flujo de `tt-forge` y `tensix-runner`, lo que facilita pruebas de regresión de kernels (PCC por capa, coincidencia greedy).
- Benchmarking energético: las métricas publicadas (63,3 W, 0,716 J/token en decodificación sostenida, 88,35 tok/s) permiten usar el modelo como referencia para comparar eficiencia de despliegues en hardware Tenstorrent.
- Validación de despliegues multimodales en el futuro: aunque la torre de visión no corre en dispositivo todavía, los pesos de visión se conservan en BF16, lo que permite preparar la integración cuando el soporte esté disponible.

## Benchmarks y rendimiento

Calidad de cuantización frente a BF16 (8.048 posiciones de plantilla de chat en inglés y coreano):

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL medio a BF16 | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-mlp-packed/` | MLP y expertos enrutados `bfloat4_b`; atención `bfloat8_b`; router, escalas, embeddings, norms y visión BF16 | 18,481 | 0,06233 | 90,87 |
| `bfp8-packed/` | Atención, MLP y expertos enrutados `bfloat8_b`; router, escalas, embeddings, norms y visión BF16 | 30,168 | 0,00567 | 97,39 |

Rendimiento en una chip Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación de texto trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner ce67aea`, `--kernels` en `02d7470`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-mlp-packed/` | 1 | 2.323,85 | 80,96 | 73,83 | 88,35 | 63,3 | 0,716 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole `p300c`; se mencionan también Wormhole y TT-QuietBox 2 en el ecosistema del proyecto).
- VRAM: no aplica en el sentido de GPU; el peso empaquetado ocupa 18,481 GB (`bfp4-mlp-packed/`) o 30,168 GB (`bfp8-packed/`), más las capas en BF16 (router, escalas, embeddings, norms, visión).
- GPU recomendadas: no disponibles; el repositorio está orientado a Tenstorrent, no a CUDA.
- ¿Cabe en GPU de consumo? No disponible; los formatos `bfloat4_b`/`bfloat8_b` son específicos de Tensix y no son directamente cargables en GPUs convencionales sin desempaquetar a BF16.
- Opciones de despliegue: `tensix-runner` (commit `ce67aea` o posterior) y `ttnn`/`tt-forge`; desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Latencia y throughput: 2.323,85 tok/s en pp512, 80,96 tok/s en tg128 con d=0, 73,83 tok/s con d=4096 y 88,35 tok/s en decodificación sostenida, con 63,3 W y 0,716 J/token en la configuración `bfp4-mlp-packed` sobre una chip `p300c`.
- Comportamiento numérico: PCC ≥ 0,999935 en las capas 0, 15 y 29; coincidencia greedy con Transformers en 32/32 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix | 26B totales, ~4B activos | no disponible | safetensors Tensix (`bfloat4_b`/`bfloat8_b`) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized (modelo base) | 26B totales, ~4B activos | no disponible | safetensors (q4_0 QAT, no cuantizado en disco) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 26B totales, ~4B activos | no disponible | GGUF / AWQ / GPTQ para GPU | Apache 2.0 (heredada) | no disponible en la información proporcionada |

La comparación se limita al modelo base y a formatos alternativos del mismo base; no se dispone de datos de rendimiento de terceros para contrastar.

## Limitaciones y advertencias

- Es una conversión de cuantización, no un modelo entrenado desde cero; la calidad depende íntegramente del modelo base `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`.
- La torre de visión no se ejecuta en dispositivo en las mediciones publicadas: el soporte multimodal real está pendiente, pese al pipeline `image-text-to-text`.
- Los formatos `bfloat4_b`/`bfloat8_b` son específicos de Tensix; no son portables a GPUs sin desempaquetar a BF16, lo que cambia la huella y el rendimiento.
- La variante `bfp4-mlp-packed/` pierde fidelidad frente a BF16 (KL 0,06233, top-1 90,87 %), mientras que `bfp8-packed/` es notablemente más fiel (KL 0,00567, top-1 97,39 %) a costa de 30,168 GB frente a 18,481 GB.
- La evaluación de calidad cubre solo inglés y coreano (8.048 posiciones); no hay datos para castellano ni para otros idiomas.
- No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K), tool calling, agentes ni contexto largo.
- La decodificación medida es de texto y con MTP desactivado; no se reportan métricas de multimodal ni de batch > 1.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base; conviene revisar `LICENSE` y `NOTICE` del repositorio para cambios respecto al original.
- Repositorio sin tracción pública (0 descargas, 0 likes) y fechas de creación/actualización de 2026; verificar la vigencia de los commits de `tensix-runner` y `ttnn` antes de desplegar.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; son los heredados del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- `BENCHMARKS.md` (referenciado en la model card, dentro del repositorio): https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix/blob/main/BENCHMARKS.md

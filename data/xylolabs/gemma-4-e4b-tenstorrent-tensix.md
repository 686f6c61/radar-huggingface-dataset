# Xylolabs/gemma-4-E4B-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-E4B-Tenstorrent-Tensix` es una exportación cuantizada de `google/gemma-4-E4B` empaquetada en tiles para las NPU Tensix de Tenstorrent. El modelo base es un modelo multimodal de tipo any-to-any (texto, imagen y audio) de Google, y esta variante aplica cuantización en formato block-floating-point (`bfloat4_b` y `bfloat8_b`) sobre las capas de atención y MLP, manteniendo el resto en `bf16`.

El paquete lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent, y requiere el runtime `tensix-runner` para ejecutarse sobre hardware Blackhole. Se distribuye en dos carpetas: `bfp4-packed/` (11,775 GB, KL medio de 0,05101 frente a BF16) y `bfp8-packed/` (13,720 GB, KL medio de 0,00186), con el repositorio completo ocupando 16,0 GB.

Su relevancia radica en que permite ejecutar un modelo multimodal de la familia Gemma 4 sobre aceleradores Tensix con un consumo medido de entre 54 y 194 W según la configuración, ofreciendo una alternativa de despliegue fuera del ecosistema GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `google/gemma-4-E4B`; exportación en tiles Tensix) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks evalúan hasta 4.096 tokens de prefill) |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` en atención y MLP; resto en `bf16` |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base `google/gemma-4-E4B` en la documentación proporcionada. Lo que sí se detalla es el proceso de cuantización posterior: las capas de atención y MLP se convierten a formatos block-floating-point (`bfloat4_b` o `bfloat8_b`) y se empaquetan en tiles compatibles con la NPU Tensix, mientras que el resto de pesos permanece en `bf16`.

La fidelidad de la cuantización se mide mediante divergencia KL frente a la versión BF16 sobre 8.176 posiciones de texto plano en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,05101 para la variante de 4 bits y 0,00186 para la de 8 bits. Los pesos empaquetados pueden desempaquetarse a `bf16` con `python -m tensix_bfp.packed unpack` desde el repositorio `tensix-bfp-gptq`. No se indica si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento.

## Capacidades

- Generación de texto multimodal de tipo any-to-any, según el `pipeline_tag` del repositorio.
- Procesamiento de imagen y audio: los benchmarks indican que los modos `--image` y `--audio` funcionan en Blackhole con `tensix-runner` `75a66da` o superior.
- Coincidencia con `transformers` en 32 de 32 tokens greedy, lo que sugiere comportamiento de decodificación equivalente al modelo de referencia en las pruebas realizadas.
- Soporte multilingüe parcialmente verificado en inglés y coreano mediante la evaluación de divergencia KL.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: ejecutar el modelo sobre NPU Blackhole p300c mediante `tensix-runner`, aprovechando el consumo medido de 67 W en configuración de un chip y 193,8 W en TP4.
- Despliegue con restricciones energéticas: la variante `bfp4-packed/` en un solo chip consume 0,870 J/token, adecuada para entornos donde la eficiencia energética por token es el criterio principal.
- Servicio de generación de texto en inglés y coreano: la evaluación KL sobre WikiText-2 y Wikipedia coreana respalda el uso en tareas de texto plano en ambos idiomas con pérdida controlada (0,00186 en bfp8).
- Evaluación comparativa de cuantización: el par bfp4/bfp8 con métricas KL publicadas permite estudiar el compromiso entre tamaño (11,775 GB frente a 13,720 GB) y fidelidad numérica.
- Escalado multi-chip con tensor parallelism: las configuraciones TP2 y TP4 alcanzan 74,98 y 76,81 tok/s en generación (tg128 d0), útiles para maximizar throughput cuando hay varios chips disponibles.
- Integración en pipelines de investigación con `transformers`: al coincidir en 32/32 tokens greedy con la implementación de referencia, sirve como banco de pruebas para validar kernels Tensix frente a la ejecución estándar.
- Aplicaciones de imagen y audio en Blackhole: los modos `--image` y `--audio` permiten incorporar entradas multimodales en despliegues sobre esta plataforma.

## Benchmarks y rendimiento

Mediciones en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decodificación simple, trazado, `ttnn 0.83.0`):

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c traced (`--kernels`, `fc5416c`) | 2.028 | 58,83 | 63,24 | 67,0 | 0,870 |
| `bfp4-packed/` | 2c TP2 (`--kernels`, `f80b900`) | 3.449 | 74,98 | 71,49 | 106,6 | 1,212 |
| `bfp4-packed/` | 4c TP4 (`--kernels`, `f80b900`) | 3.812 | 76,81 | 66,96 | 193,8 | 2,173 |
| `bfp8-packed/` | 1c traced (`--kernels`, `fc5416c`) | 3.174 | 54,84 | 54,40 | 64,4 | 1,091 |
| `bfp4-packed/` | 1c traced (stock, `5fd3503`) | 4.776 | 26,8 | 26,4 | 55,4 | 2,09 |
| `bfp8-packed/` | 1c traced (stock, `5fd3503`) | 4.865 | 26,0 | 25,4 | 54,5 | 2,13 |

Fidelidad de cuantización (KL medio frente a BF16 sobre 8.176 posiciones en inglés y coreano):

| Carpeta | Formato | Tamaño (GB) | KL medio |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto `bf16` | 11,775 | 0,05101 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 13,720 | 0,00186 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: NPU Tenstorrent Tensix; los benchmarks se midieron en chips Blackhole p300c (TT-QuietBox 2).
- Runtime: `tensix-runner` versión `e4361257` o superior; imagen y audio requieren `75a66da` o superior.
- Tamaño en disco: 11,775 GB (`bfp4-packed/`) y 13,720 GB (`bfp8-packed/`); repositorio completo de 16,0 GB.
- Configuraciones soportadas: un chip (1c), dos chips con tensor parallelism (TP2) y cuatro chips (TP4).
- VRAM en GPU: no aplica; no se documenta despliegue en GPU ni en consumer GPU.
- Opciones de despliegue: `tensix-runner` sobre Tensix; el modelo puede desempaquetarse a `bf16` con `tensix_bfp.packed unpack`, pero no se documenta su ejecución con vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: hasta 4.865 tok/s en prefill (pp512) y 76,81 tok/s en generación (tg128 d0, TP4).
- Consumo: entre 54,5 W y 193,8 W según configuración; energía entre 0,870 y 2,173 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E4B-Tenstorrent-Tensix` | no disponible | no disponible | Tiles Tensix (`bfloat4_b`/`bfloat8_b` + `bf16`) | Apache 2.0 | Hugging Face, 116 descargas |
| `google/gemma-4-E4B` | no disponible | no disponible | Pesos originales del modelo base | no disponible en la información proporcionada | Hugging Face |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con modelos alternativos.

## Limitaciones y advertencias

- Dependencia exclusiva de hardware Tenstorrent Tensix y del runtime `tensix-runner`; no hay soporte documentado para GPU ni CPU.
- La variante `bfp4-packed/` introduce una divergencia KL media de 0,05101 frente a BF16, notablemente superior a la de `bfp8-packed/` (0,00186); puede degradar la calidad en tareas sensibles.
- La evaluación de fidelidad se limita a 8.176 posiciones de texto plano en inglés y coreano; no cubre otros idiomas ni entradas de imagen o audio.
- Los benchmarks se midieron con batch 1 y decodificación simple; el rendimiento con lotes mayores o decodificación especulativa no está documentado.
- No se documentan sesgos conocidos, tasas de alucinación ni límites de contexto del modelo base.
- El proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 se aplica a esta exportación; no se detallan en la información disponible las condiciones de la licencia del modelo base `google/gemma-4-E4B`.
- Los cambios respecto al modelo base se listan en el archivo `NOTICE` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/desempaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` en el repositorio de Hugging Face

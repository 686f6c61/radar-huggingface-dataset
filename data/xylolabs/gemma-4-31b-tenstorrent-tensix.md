# Xylolabs/gemma-4-31B-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-31B-Tenstorrent-Tensix` es una conversión cuantizada y empaquetada en *tiles* de `google/gemma-4-31B` para su ejecución en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el runtime `tensix-runner` y la pila `tt-metal`/`ttnn`. El modelo base es un Gemma 4 de 31B de parámetros con pipeline `image-text-to-text`, y esta versión conserva la licencia Apache 2.0 del original.

La relevancia de esta ficha es que demuestra una vía práctica de llevar un modelo multimodal de 31B a hardware no-GPU mediante cuantización en *block floating point* (BFP8 y BFP4) y un formato de pesos específico para el formato de datos de Tensix. Con BFP8 el repo ocupa 37,9 GB y con BFP4 27,5 GB, lo que permite ejecutar el modelo en una o dos chips Blackhole con un consumo de 71,7-128,7 W en decodificación, según los datos del autor.

La model card indica explícitamente que se trata de un modelo preentrenado (continúa texto y no tiene plantilla de chat) y que la torre de visión todavía no se ejecuta en dispositivo, por lo que las cifras publicadas corresponden únicamente a prompts de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del base `google/gemma-4-31B`; detalles no disponibles en la información proporcionada) |
| Parametros totales | 31B (según nomenclatura del modelo base; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: BFP8 (atención y MLP en `bfloat8_b`, resto en bf16) y BFP4 (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en bf16) |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors tile-packed para Tensix (`bfp4-packed/`, `bfp8-packed/`); conversión a rejilla BF16 para Transformers mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

La ficha corresponde a una adaptación de pesos, no a un entrenamiento nuevo. El modelo base `google/gemma-4-31B` se describe en el informe técnico `arXiv:2607.02770` (Gemma Team, 2026); en la información disponible no se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La arquitectura del base es de tipo transformer, con pipeline multimodal `image-text-to-text`, aunque en esta conversión la torre de visión no está operativa en dispositivo.

La innovación técnica de este repo es el empaquetado en *tiles* Tensix con cuantización en *block floating point* (formatos `bfloat8_b` y `bfloat4_b`), aplicada de forma selectiva: en BFP8 se cuantizan atención y MLP; en BFP4 se cuantiza el MLP a 4 bits y la atención permanece en 8 bits, dejando el resto en bf16. El autor reporta la divergencia respecto al modelo BF16 mediante KL media sobre 8.184 posiciones de texto en inglés (WikiText-2 test) y coreano (Wikipedia coreana): 0,02813 para BFP4 y 0,00154 para BFP8. Los pesos están preparados para `tensix-runner` (commit `e4361257` o posterior) sobre Wormhole y Blackhole.

## Capacidades

- Generación de texto autorregresiva en modo preentrenado (continuación de texto); no incluye plantilla de chat.
- Capacidad multimodal declarada por el pipeline `image-text-to-text` del modelo base, pero la torre de visión no se ejecuta en dispositivo en esta conversión.
- Ejecución en NPU Tenstorrent Wormhole y Blackhole mediante `tt-metal`, `ttnn` y `tt-forge`.
- Soporte de cuantización BFP8 y BFP4 con empaquetado en tiles Tensix.
- Posibilidad de desempaquetar a rejilla BF16 en safetensors para su uso con Transformers.
- Soporte de tool calling, agentes, razonamiento multi-paso, matemáticas o código: no disponible en la información proporcionada para esta conversión.
- Idiomas: no disponible; la evaluación KL del autor cubre inglés y coreano.

## Casos de uso

- Inferencia de texto en NPU Tenstorrent: desplegar Gemma 4 31B en una placa Blackhole (por ejemplo TT-QuietBox 2) usando `tensix-runner` con los pesos `bfp8-packed/` o `bfp4-packed/`, aprovechando el bajo consumo (71,7-128,7 W en decodificación) frente a soluciones GPU.
- Evaluación de cuantización en hardware: comparar la fidelidad de BFP8 (KL 0,00154) y BFP4 (KL 0,02813) frente al BF16 original en tareas de continuación de texto, usando el script de desempaquetado a rejilla BF16.
- Prototipado de pipelines de generación de texto en entornos con restricciones de potencia: el perfil de 71,7 W en BFP4 y 9,8 tok/s de decodificación encaja en despliegues de borde o laboratorio con presupuesto térmico limitado.
- Investigación en formatos de bloque flotante: el repo sirve como referencia reproducible para estudiar el impacto de `bfloat8_b`/`bfloat4_b` en atención y MLP sobre un modelo de 31B.
- Integración en flujos de Transformers: desempaquetar los tiles a BF16 y cargar el modelo en Hugging Face Transformers para tareas de continuación de texto o evaluación offline.
- Benchmarking de hardware: utilizar las cifras publicadas (prefill pp512 de 1.079-1.232 tok/s, primer token en 415,5-474,5 ms) como línea base para comparar configuraciones de chips y versiones de `ttnn`.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c; BFP8 con dos chips en tensor parallel; batch 1; decodificación trazada sin MTP; relojes de fábrica; media de 3 ejecuciones):

| Cuantizacion | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) | KL media vs BF16 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs BFP4 | 1.079 | 474,5 | 9,8 | 9,4 | 71,7 | 0,02813 |
| Xylolabs BFP8 | 1.232 | 415,5 | 12,2 | 11,6 | 128,7 | 0,00154 |

Condiciones: `tensix-runner` commits `5fd3503` y `70287df`, TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0; solo prompts de texto. La KL se calcula sobre 8.184 posiciones de WikiText-2 test e Wikipedia en coreano. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en NPU Tenstorrent, no en GPU. Tamaño en disco: 27,537 GB (BFP4 empaquetado) y 37,941 GB (BFP8 empaquetado); el repo completo ocupa 58,7 GB.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (placas p300c, TT-QuietBox 2). BFP8 requiere dos chips en tensor parallel según la configuración medida; BFP4 se midió en un chip.
- GPU consumer: no aplica a esta conversión; para ejecutar el modelo base en GPU habría que usar `google/gemma-4-31B` en BF16 o cuantizaciones GGUF/AWQ no incluidas en este repo.
- Opciones de despliegue: `tensix-runner` (runtime del autor) sobre `tt-metal`/`ttnn` 0.83.0; para Transformers, desempaquetar a rejilla BF16 con `tensix_bfp.packed unpack`.
- Latencia y throughput: primer token en 415,5 ms (BFP8) y 474,5 ms (BFP4) para prompt de 512 tokens; decodificación de 12,2 tok/s (BFP8) y 9,8 tok/s (BFP4) a batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-Tenstorrent-Tensix (BFP8/BFP4) | 31B | no disponible | NPU Tenstorrent Wormhole/Blackhole | Apache 2.0 | Hugging Face (104 descargas) |
| google/gemma-4-31B (base) | 31B | no disponible | GPU/CPU genéricos | Apache 2.0 (según esta ficha) | Hugging Face |
| Otras cuantizaciones de Gemma 4 31B (GGUF, AWQ, etc.) | 31B | no disponible | GPU consumer, CPU | Apache 2.0 | no disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos frente a otras cuantizaciones del mismo modelo base en la información proporcionada.

## Limitaciones y advertencias

- Modelo preentrenado: continúa texto y no tiene plantilla de chat; no debe usarse directamente como asistente conversacional sin ajuste o envoltorio.
- La torre de visión no se ejecuta en dispositivo; las capacidades `image-text-to-text` del base no están operativas en esta conversión.
- Solo se han publicado métricas de fidelidad KL en inglés y coreano; el comportamiento en otros idiomas no está documentado.
- Las cifras de rendimiento dependen de una configuración concreta (versiones de `tensix-runner`, TT-NN, KMD y firmware); cambios de versión pueden alterar los resultados.
- Requiere hardware Tenstorrent específico; no es ejecutable en GPU o CPU sin desempaquetar a BF16 y perder las ventajas de la cuantización.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de seguridad o sesgos en la información disponible.
- Licencia Apache 2.0, con cambios listados en `NOTICE`; el proyecto es comunitario e independiente, no afiliado ni patrocinado por Tenstorrent Inc.
- El repo ocupa 58,7 GB en total; descargar solo la carpeta de cuantización deseada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks detallados: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md

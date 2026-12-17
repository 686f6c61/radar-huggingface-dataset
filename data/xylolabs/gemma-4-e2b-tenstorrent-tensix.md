# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix

## Resumen

`Xylolabs/gemma-4-E2B-Tenstorrent-Tensix` es una exportación cuantizada de `google/gemma-4-E2B` empaquetada en el formato de tiles nativo de los NPU Tensix de Tenstorrent. El modelo mantiene el pipeline `any-to-any` del original (texto y visión), pero los pesos se reorganizan y cuantizan con block floating point (`bfloat4_b` y `bfloat8_b`) para poder ejecutarse directamente sobre hardware Blackhole mediante el runtime `tensix-runner` de Xylolabs.

El repositorio ofrece dos variantes: `bfp4-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16`, 8,585 GB) y `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en `bf16`, 9,364 GB). La variante `bfp8` logra una divergencia media de KL de 0,00151 frente a BF16 sobre 8.176 posiciones de texto en inglés y coreano, mientras que `bfp4` sube a 0,03708, lo que permite elegir entre fidelidad y huella de memoria.

Su relevancia radica en que demuestra inferencia de un modelo Gemma 4 de 2B efectivos sobre un acelerador no-GPU (Blackhole p300c) con métricas publicadas de throughput, consumo y energía por token, algo poco habitual en el ecosistema open source.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base `google/gemma-4-E2B`), empaquetado en tiles Tensix |
| Parámetros totales | no disponible (modelo base de 2B efectivos según nomenclatura E2B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se evalúa hasta 4.096 tokens en `tg128 d4096`) |
| Tipos de cuantización | `bfloat4_b`, `bfloat8_b` (block floating point) y `bf16` para capas no cuantizadas |
| Idiomas soportados | no disponible (evaluación KL en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) del Gemma 4 E2B original de Google. No se ha reentrenado: los pesos se transforman al formato de bloque flotante que esperan los núcleos Tensix, con MLP y atención asignados a distintos niveles de precisión según la variante. El pipeline declarado es `any-to-any`, lo que implica que el modelo base conserva capacidad multimodal (texto y visión), aunque en esta exportación la torre de visión todavía no se ejecuta en dispositivo según la model card.

La técnica de cuantización es block floating point con exponente compartido por bloque (`bfloat4_b`, `bfloat8_b`), compatible con las unidades matriciales de Tensix. El repositorio incluye utilidades de desempaquetado a `bf16` (`python -m tensix_bfp.packed unpack`) desde el proyecto `tensix-bfp-gptq`. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto autoregresiva en modo decode plano (plain decode) con trazado (`traced`).
- Razonamiento y conversación multi-turno heredados del modelo base Gemma 4 E2B.
- Capacidad multimodal declarada por el pipeline `any-to-any`, aunque la torre de visión no está operativa en dispositivo en esta exportación.
- Ejecución sobre NPU Tenstorrent Tensix (Blackhole p300c) mediante `tensix-runner` `e4361257` o superior.
- Compatibilidad verificada con `transformers` en 32 de 32 tokens greedy, lo que permite usar el modelo como referencia de validación numérica.
- Soporte de tool calling, agentes o modos de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de borde en aceleradores Tenstorrent: despliegue de un modelo de 2B efectivos sobre Blackhole p300c con consumo medido de 55,6-60,8 W y 0,556-0,566 J/token en modo trazado con kernels optimizados, adecuado para entornos con restricciones energéticas.
- Validación numérica de cuantizaciones: usar la comparación KL frente a BF16 (0,00151 para `bfp8`, 0,03708 para `bfp4`) como referencia para calibrar otras exportaciones del mismo modelo base.
- Servicio de chat de baja latencia en hardware no-GPU: con 85-88 tok/s de generación en `tg128` y 3.572-5.122 tok/s de prefill (`pp512`), es viable para asistentes conversacionales con prompts cortos.
- Pipelines de CI/CD para modelos cuantizados: el repositorio incluye scripts de desempaquetado a `bf16` y comparación contra `transformers`, lo que facilita tests de regresión numérica antes de promover una versión.
- Investigación en formatos block floating point: sirve como caso práctico de cuantización `bfloat4_b`/`bfloat8_b` con métricas publicadas de calidad y rendimiento.
- Evaluación de despliegue multi-chip: los datos de TT-QuietBox 2 (batch 1) permiten estimar escalado en configuraciones multi-Blackhole para cargas de inferencia en producción.
- Prototipado de aplicaciones any-to-any en texto: aunque la visión no está activa en dispositivo, el pipeline permite experimentar con el flujo multimodal en host mientras se habilita la torre de visión.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, plain decode, traced, `ttnn 0.83.0`). Todas las filas coinciden con `transformers` en 32/32 tokens greedy.

| Carpeta | Modo | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1c traced (`--kernels`, `fc5416c`) | 3.572 | 86,74 | 88,40 | 60,8 | 0,566 |
| `bfp8-packed/` | 1c traced (`--kernels`, `fc5416c`) | 5.122 | 85,16 | 82,19 | 55,6 | 0,556 |
| `bfp4-packed/` | 1c traced (stock, `5fd3503`) | 8.024 | 45,1 | 43,9 | 48,6 | 1,08 |
| `bfp8-packed/` | 1c traced (stock, `5fd3503`) | 7.747 | 42,4 | 41,4 | 54,0 | 1,27 |

Calidad de cuantización (KL medio frente a BF16 sobre 8.176 posiciones de texto en inglés y coreano, WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formatos | Tamaño (GB) | KL medio a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atención `bfloat8_b`; resto `bf16` | 8,585 | 0,03708 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 9,364 | 0,00151 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU objetivo: Tenstorrent Blackhole p300c (probado en TT-QuietBox 2); Wormhole se menciona como marca registrada pero no se documenta compatibilidad.
- Runtime: `tensix-runner` versión `e4361257` o superior, con `ttnn 0.83.0` y kernels `fc5416c` para el modo optimizado.
- Memoria: 8,585 GB (`bfp4-packed`) o 9,364 GB (`bfp8-packed`) en disco; el modelo no está pensado para GPUs consumer, sino para NPU Tensix.
- Despliegue: `tensix-runner run gemma-4-E2B-Tenstorrent-Tensix/bfp4-packed "<prompt>"`; descarga vía `hf download` con `--include "bfp4-packed/*"`.
- Desempaquetado a `bf16` para inspección o ejecución en `transformers` mediante `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.
- Throughput observado: 3.572-8.024 tok/s en prefill (`pp512`) y 42,4-88,4 tok/s en generación (`tg128`), con consumo de 48,6-60,8 W y 0,556-1,27 J/token.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el único runtime indicado es `tensix-runner`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E2B-Tenstorrent-Tensix` | 2B efectivos (base) | no disponible | 85-88 tok/s en Blackhole p300c | Apache 2.0 | Hugging Face, requiere `tensix-runner` |
| `google/gemma-4-E2B` | 2B efectivos | no disponible | referencia BF16 | Apache 2.0 (según repo) | Hugging Face, `transformers` |
| Otras cuantizaciones GGUF de Gemma 4 E2B | 2B efectivos | no disponible | depende del backend | Apache 2.0 | Hugging Face, llama.cpp |

La comparativa con alternativas concretas de la misma categoría (mismo tamaño o misma tarea en NPU Tensix) no está disponible en la información proporcionada. Frente al modelo base, la exportación reduce el tamaño a 8,585-9,364 GB y habilita ejecución en Blackhole, con una divergencia KL medible respecto a BF16.

## Limitaciones y advertencias

- La torre de visión no se ejecuta en dispositivo todavía; el pipeline `any-to-any` solo es funcional para texto en esta exportación.
- La cuantización `bfloat4_b` introduce una divergencia KL de 0,03708 frente a BF16, notablemente mayor que la de `bfloat8_b` (0,00151); para tareas sensibles a precisión conviene usar `bfp8-packed`.
- Los benchmarks se han medido con batch 1 y prompts de texto; no hay datos de batch mayor, contextos superiores a 4.096 tokens ni cargas multimodales.
- El modelo depende de una versión concreta del runtime (`tensix-runner` `e4361257`+) y de `ttnn 0.83.0`; versiones distintas pueden alterar el rendimiento o la corrección numérica.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc., según la propia model card.
- Riesgo de alucinación y sesgos heredados del modelo base Gemma 4 E2B: no se documentan análisis específicos en la información disponible.
- Idiomas soportados no disponibles; la evaluación de calidad solo cubre inglés y coreano.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido en esta exportación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantización y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: `BENCHMARKS.md` en el repositorio de Hugging Face

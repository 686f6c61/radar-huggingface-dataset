# Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix

## Resumen

Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix es una cuantización en punto flotante por bloques (block floating point) de Qwen/Qwen2.5-14B-Instruct-1M, publicada por Xylolabs para su ejecución en NPUs de Tenstorrent (Wormhole y Blackhole) mediante el runtime `tensix-runner`. El trabajo no es un modelo nuevo: es un empaquetado de pesos en tiles con formatos `bfloat8_b` y `bfloat4_b` compatible con el stack `tt-metal`/`ttnn`/`tt-forge`, pensado para aprovechar la arquitectura Tensix de silicio dedicado en lugar de GPUs convencionales.

El modelo hereda las capacidades del Qwen2.5-14B-Instruct-1M original, incluida su ventana de contexto de 1 millón de tokens y el post-entrenamiento instruccional de Qwen. La relevancia actual reside en que facilita inferencia de un LLM de 14B con contexto masivo en hardware de bajo consumo: según datos del autor, la variante BFP4 alcanza 27,75 tok/s de decodificación en un solo chip Blackhole p300c con 78,1 W de consumo de placa (2,749 J/tok).

El repositorio ocupa 27,8 GB e incluye dos carpetas de pesos empaquetados (`bfp4-packed/` y `bfp8-packed/`) más documentación de benchmarks. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-14B-Instruct-1M), empaquetado tileado para Tensix |
| Parametros totales | ~14B (según modelo base Qwen2.5-14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1M tokens (heredada del modelo base) |
| Tipos de cuantizacion | BFP4 (MLP gate/up en `bfloat4_b`, atención y MLP down en `bfloat8_b`, resto bf16) y BFP8 (atención y MLP en `bfloat8_b`, resto bf16) |
| Idiomas soportados | Inglés (según model card y metadata); el modelo base declara cobertura multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles para Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de 14.000 millones de parámetros con ventana de contexto de 1M tokens y post-entrenamiento instruccional (SFT y RLHF/DPO según el modelo base de Qwen). Xylolabs no reentrena: cuantiza y empaqueta los pesos en tiles alineados a la arquitectura Tensix, usando formatos de punto flotante por bloques (`bfloat8_b` y `bfloat4_b`) y cuantización GPTQ-compatible (el repositorio asociado se denomina `tensix-bfp-gptq`).

Los dos niveles de compresión tienen como objetivo equilibrar huella de memoria y fidelidad numérica. La carpeta BFP4 (13,764 GB empaquetados) presenta una KL media a BF16 de 0,07850 sobre 16.184 posiciones de texto en inglés y coreano; la variante BFP8 (17,161 GB) reduce esa divergencia a 0,00197. Ambas están preparadas para `tensix-runner` v0.2.0 o superior, con soporte de Dual-Chunk Attention para contexto largo.

## Capacidades

- Generación de texto instructiva en inglés.
- Razonamiento multi-paso y matemáticas (heredadas del Qwen2.5-14B-Instruct-1M).
- Generación y edición de código, con soporte heredado de tool calling y function calling en el modelo base.
- Ventana de contexto de 1M tokens, adecuada para tareas de recuperación y análisis de documentos extensos.
- Despliegue en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- Perfiles BFP4 y BFP8 seleccionables según el compromiso calidad/memoria deseado.

## Casos de uso

- Análisis de documentación extensa: con 1M de tokens de contexto se pueden introducir repositorios completos o expedientes legales y obtener resúmenes o consultas cruzadas sin trocear el material.
- Inferencia en entornos con restricciones energéticas: con 2,749 J/tok en BFP4 sobre Blackhole p300c se puede operar el modelo en servidores de borde con presupuesto de 78 W de placa.
- Despliegue on-premise en hardware Tenstorrent: sustituye GPUs A100/H100 en bastidores ya invertidos en Wormhole o Blackhole, usando el modelo con `tensix-runner` y los pesos empaquetados.
- Asistentes de código con contexto masivo: generar, revisar y documentar código apoyándose en la ventana de 1M tokens y en las capacidades de tool calling del base.
- Prototipado rápido con agentes de código: la model card incluye un prompt de "Quickstart with agents" que permite delegar a un agente la descarga y ejecución del modelo con `tensix-runner`.
- Investigación sobre cuantización BFP: sirve como referencia reproducible para medir KL y throughput de BFP4/BFP8 sobre silicio Tenstorrent.

## Benchmarks y rendimiento

Datos medidos por el autor en un chip Blackhole p300c (`tensix-runner` 2026-12-21, decodificación trazada de usuario único, mediana de 3 ejecuciones, 32/32 coincidencias voraz exacto entre eager y trazado):

| Variante | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Potencia de placa | Energía |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.164,56 | 27,75 | 25,73 | 28,39 | 78,1 W | 2,749 J/tok |
| `bfp4-packed/` | 2 | 1.722,49 | 36,61 | 33,21 | – | – | – |

| Variante | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 13,764 | 0,07850 |
| `bfp8-packed/` | 17,161 | 0,00197 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPUs objetivo: Tenstorrent Wormhole y Blackhole (model card). Mediciones en un chip Blackhole p300c (QuietBox 2) y configuración de dos chips.
- Memoria: pesos empaquetados de 13,764 GB (BFP4) y 17,161 GB (BFP8); el repositorio completo ocupa 27,8 GB.
- Consumo: 78,1 W de placa para una config de un chip con BFP4.
- Throughput medido: 27,75 tok/s (d0) y 25,73 tok/s (d4096) en BFP4 con un chip; 36,61 tok/s (d0) con dos chips.
- Prefill medido: 2.164,56 tok/s (pp512, 1 chip) y 1.722,49 tok/s (2 chips).
- Runtime: `tensix-runner` v0.2.0 o superior (imprescindible por el Dual-Chunk Attention); stack `tt-metal`, `ttnn`, `tt-forge`.
- No se documentan requisitos para GPU, llama.cpp, vLLM, Ollama ni TGI en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-1M (base, BF16) | ~14B | 1M | GPU NVIDIA/AMD | Apache 2.0 | HF público |
| Xylolabs BFP8 (esta ficha) | ~14B | 1M | Wormhole/Blackhole (tt-metal) | Apache 2.0 | HF (Xylolabs) |
| Xylolabs BFP4 (esta ficha) | ~14B | 1M | Wormhole/Blackhole (tt-metal) | Apache 2.0 | HF (Xylolabs) |

No se dispone de comparación frente a otros modelos de la misma categoría (p. ej. Llama 3.1 8B/70B o Mistral 14B) en la información proporcionada; la ficha se limita a las tres variantes anteriores.

## Limitaciones y advertencias

- El modelo declara únicamente inglés en la model card; aunque el base es multilingüe, la metadata de esta publicación restringe el uso declarado a ese idioma.
- La variante BFP4 introduce una divergencia medible respecto a BF16 (KL 0,07850 frente a 0,00197 en BFP8); para tareas sensibles a la fidelidad numérica se recomienda BFP8.
- Riesgo de alucinación estándar de un modelo de 14B instruccional; el contexto de 1M no elimina ese comportamiento.
- Alta dependencia de una versión concreta de `tensix-runner` (v0.2.0+) y de los kernels `tensix-kernels` del 2026-12-21 para reproducir las cifras de rendimiento.
- El proyecto es una comunidad independiente y no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Con licencia Apache 2.0 se permite uso comercial; el repositorio incluye `LICENSE` y `NOTICE` con los cambios respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-tenstorrent-tensix/
- Benchmarks del repositorio: `./BENCHMARKS.md` (dentro del propio repo de HF)

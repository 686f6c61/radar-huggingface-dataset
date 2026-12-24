# Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix

## Resumen

Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix es una exportación cuantizada de google/gemma-4-E2B-it en formato de bloques empaquetados para aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El modelo mantiene la arquitectura y el pipeline any-to-any del original —visión, audio y texto— pero reorganiza las matrices en tiles compatibles con NPUs Tensix y las comprime con esquema de block floating point (`bfloat4_b` y `bfloat8_b`). Lo publica Xylolabs, proyecto comunitario independiente no afiliado a Tenstorrent.

Se distribuyen dos variantes: `bfp4-mlp-packed/` (MLP en `bfloat4_b`, atención en `bfloat8_b`, embeddings/cabeza/audio/visión en `bf16`) con 8,585 GB, y `bfp8-packed/` (atención y MLP en `bfloat8_b`) con 9,364 GB. La variante `bfp4-mlp-packed` alcanza una fidelidad de 86,22 % top-1 y KL media de 0,12669 frente al original en 7.968 posiciones de chat en inglés y coreano, mientras que `bfp8-packed` sube a 98,29 % top-1 y KL de 0,00239.

Su relevancia es práctica: permite ejecutar el modelo base sobre chips Blackhole p300c con `tensix-runner` v0.2.0 o posterior en configuraciones de 1, 2 o 4 chips, con rendimiento medido de generación en torno a 90-100 tokens/s en un solo chip y descodificación multimodal. Está pensado para despliegues edge/NPU fuera del ecosistema NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Exportación cuantizada del base `google/gemma-4-E2B-it` (arquitectura del base no detallada en la información disponible); paquetes en tiles Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b` en tiles; `bf16` para cabeza, embeddings, audio y visión |
| Idiomas soportados | no disponible (los benchmarks cubren inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix; requiere `tensix-runner` v0.2.0+ o desempaquetado a `bf16` con `tensix_bfp.packed unpack` para Transformers |

## Arquitectura y entrenamiento

Este repositorio no entrena el modelo: cuantiza y empaqueta el modelo base `google/gemma-4-E2B-it` en bloques *block floating point* compatibles con los tiles de los NPU Tensix (`tt-metal`, `ttnn`, `tt-forge`). La variante `bfp4-mlp-packed` usa `bfloat4_b` para las matrices MLP, `bfloat8_b` para atención y `bf16` para cabeza, embeddings y los módulos de audio y visión. La variante `bfp8-packed` usa `bfloat8_b` en atención y MLP, manteniendo `bf16` en el resto.

El repo ocupa 10,6 GB. Los datos de fidelidad proceden de 7.968 posiciones de chat en inglés y coreano (WikiText-2 y Wikipedia en coreano): `bfp4-mlp-packed` registra KL media de 0,12669 y 86,22 % top-1; `bfp8-packed`, KL 0,00239 y 98,29 % top-1. En Blackhole p300c con `ttnn 0.83.0`, todas las filas medidas coinciden con `transformers` en 32/32 tokens greedy.

## Capacidades

- Generación de texto y conversación multilingüe (inglés y coreano evaluados); idiomas del modelo base no detallados.
- Pipeline *any-to-any*: procesamiento de imagen y audio con `--image` y `--audio` en Blackhole con `tensix-runner` v0.2.0 o posterior.
- Cuantización de extremo a extremo del modelo base, manteniendo cabeza, embeddings y torres multimodales en `bf16`.
- Ejecución en Tenstorrent Blackhole p300c con `tensix-runner` v0.2.0+.
- Desempaquetado a `bf16` para ejecución con `transformers` mediante `python -m tensix_bfp.packed unpack`.
- Compatibilidad con la librería `transformers` y con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Despliegue on-device en NPUs Tenstorrent Blackhole: usar `tensix-runner run` con la carpeta `bfp4-mlp-packed/` en un TT-QuietBox 2 para el modelo de chat y multimodal en local.
- Prototipado multimodal en hardware no-NVIDIA: emplear `--image` y `--audio` para entrada visual y de audio en una configuración de 1 chip (4.676 pp512 para `bfp4-mlp-packed`).
- Servicios de chat de baja latencia: con 99 tok/s sostenidos en 1 chip (`bfp4-mlp-packed`), el modelo encaja en aplicaciones interactivas con trayectoria de decodificación predecible.
- Investigación sobre cuantización block floating point: repositorio con pares `bfp4`/`bfp8` y métricas KL y top-1 publicadas para estudiar la degradación frente al base.
- Pipelines de CI para evaluación de fidelidad: aprovechar la coincidencia exacta con `transformers` en 32/32 tokens greedy para validar conversiones y cambios de versión de `tensix-runner`.
- Despliegues con requisitos de licencia permisiva: Apache 2.0 del repositorio y del base permite integrar comercialmente, sujeto a la licencia del modelo base.

## Benchmarks y rendimiento

Fidelidad frente a `google/gemma-4-E2B-it` en 7.968 posiciones de chat (WikiText-2 + Wikipedia coreano):

| Carpeta | Precision | Tamano (GB) | Mean KL | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-mlp-packed/` | MLP `bfloat4_b`; attn `bfloat8_b`; resto `bf16` | 8,585 | 0,12669 | 86,22 |
| `bfp8-packed/` | Attn y MLP `bfloat8_b`; resto `bf16` | 9,364 | 0,00239 | 98,29 |

Mediciones Blackhole p300c (TT-QuietBox 2, batch 1, decode plain, traced, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-mlp-packed/` | 1 | 4.676 | 89,95 | 91,79 | 99,00 | 51,0 | 0,516 |
| `bfp4-mlp-packed/` | 2 | 5.142 | 99,42 | 89,32 | 117,97 | 101,2 | 0,858 |
| `bfp4-mlp-packed/` | 4 | 5.129 | 103,04 | 97,69 | 106,04 | 176,0 | 1,660 |
| `bfp8-packed/` | 1 | 4.527 | 73,05 | 71,25 | 92,22 | 55,0 | 0,597 |
| `bfp8-packed/` | 2 | 4.146 | 93,77 | 91,87 | 113,21 | 101,1 | 0,893 |
| `bfp8-packed/` | 4 | 5.500 | 103,48 | 98,88 | 118,90 | 179,4 | 1,509 |

No se reportan resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar de razonamiento en la información disponible.

## Requisitos de hardware

- Inferencia dirigida a NPUs Tensix: Tenstorrent Blackhole p300c (1, 2 o 4 chips en TT-QuietBox 2). Wormhole está mencionado en las marcas del autor; comportamiento no detallado.
- Tamaño de artefactos: 8,585 GB (`bfp4-mlp-packed/`) y 9,364 GB (`bfp8-packed/`).
- Consumo medido: 51,0 W a 1 chip con `bfp4-mlp-packed`; 101,2 W a 2 chips; 176,0 W a 4 chips. Eficiencia entre 0,516 y 1,660 J/tok.
- Throughput: decodificación sostenida de 92-99 tok/s (1 chip) y 106-119 tok/s (4 chips) según carpeta; pp512 en 4.146-5.500.
- `bfp4-mlp-packed` rinde más rápido y con mejor fidelidad en 1 chip que `bfp8-packed`, mientras que `bfp8-packed` gana en top-1 (98,29 % frente a 86,22 %).
- Despliegue: `tensix-runner` v0.2.0+; alternativa de ejecución en `transformers` tras desempaquetar a `bf16` con `tensix_bfp.packed unpack`.
- vLLM, llama.cpp, Ollama y TGI no están soportados en esta distribución; el repo usa pesos en tiles Tensix, no GGUF.

## Comparativa con modelos similares

| Modelo | Tipo | Precision | Tamano (GB) | Fidelidad frente al base | Licencia |
|---|---|---|---:|---|---|
| `Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix` (`bfp4-mlp-packed`) | Cuantización BFP para Tensix | `bfloat4_b`/`bfloat8_b` + `bf16` | 8,585 | KL 0,12669; top-1 86,22 % | Apache 2.0 |
| `Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix` (`bfp8-packed`) | Cuantización BFP para Tensix | `bfloat8_b` + `bf16` | 9,364 | KL 0,00239; top-1 98,29 % | Apache 2.0 |
| `google/gemma-4-E2B-it` | Modelo base | `bf16` (asumido) | no disponible | referencia | Apache 2.0 (según base) |

No hay disponibles otros modelos cuantizados equivalentes para NPU Tensix en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una cuantización; la fidelidad `bfp4-mlp-packed` cae a 86,22 % top-1, lo que implica degradación relevante frente al modelo base en posiciones de chat.
- Los dos paquetes usan formato de tiles Tensix propietario: no se ejecutan en GPU estándar sin desempaquetado a `bf16`.
- Requiere `tensix-runner` v0.2.0 o posterior; versiones anteriores no son compatibles.
- Idiomas del modelo base no documentados en la model card; los benchmarks solo cubren inglés y coreano.
- No hay información sobre longitud de contexto, sesgos ni riesgos de alucinación específicos en el repositorio.
- La licencia Apache 2.0 del repositorio y sus cambios se detallan en `LICENSE` y `NOTICE`; la licencia original del base es la declarada por `google/gemma-4-E2B-it`.
- Proyecto comunitario independiente: no está afiliado a Tenstorrent.
- No hay datos de benchmark estándar de razonamiento, código, matemáticas ni humanidades.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-tenstorrent-tensix/
- Motor de ejecución: https://github.com/XylolabsInc/tensix-runner
- Herramienta de empaquetado/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- `BENCHMARKS.md` del repositorio: disponible en el propio repo de Hugging Face

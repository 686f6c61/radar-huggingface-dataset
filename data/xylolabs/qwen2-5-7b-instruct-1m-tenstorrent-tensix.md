# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix

## Resumen

Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix es una cuantización de bloques de precisión reducida (BFP4 y BFP8, empaquetada en tiles de 32x32) del modelo Qwen/Qwen2.5-7B-Instruct-1M, distribuida por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el stack tt-metal/ttnn/tt-forge. El modelo base es un transformer denso de 7.5B parámetros con ventana de contexto de 1M de tokens e instrucciones afinadas; esta variante no añade capacidades nuevas, sino que reformatea y cuantiza los pesos para que puedan ejecutarse en NPUs Tensix.

La relevancia actual radica en que demuestra inferencia de un modelo de 7B con contexto de un millón de tokens sobre hardware no-GPU (una única tarjeta Blackhole p300c), con tasas de 4.309 tok/s de prefill y ~59 tok/s de decodificación en la variante BFP4, y un consumo de 1,273 J/tok. El repositorio ofrece dos carpetas: `bfp4-packed/` (6,269 GB) y `bfp8-packed/` (9,121 GB), con métricas de divergencia KL frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base: Qwen2.5-7B-Instruct-1M) |
| Parametros totales | ~7.6B (base Qwen2.5-7B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M, heredado del modelo base) |
| Tipos de cuantizacion | Block floating point: MLP en bfloat4_b + atención en bfloat8_b (BFP4); atención y MLP en bfloat8_b (BFP8); resto en bf16. Empaquetado en tiles 32x32 (`tensix_pack.json`, `quant4.json`) |
| Idiomas soportados | en (según metadata del repo; el modelo base Qwen2.5 es multilingüe, pero esta variante declara solo inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (BFP4/BFP8); definición de empaquetado en JSON |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-7B-Instruct-1M: transformer decoder-only denso con atención completa y ventana de contexto extendida a 1M de tokens mediante los mecanismos de Qwen2.5-1M (RoPE ajustado, etc.). Las instrucciones afinadas provienen del entrenamiento del modelo base de Alibaba (datos exactos de entrenamiento no disponibles en esta ficha).

La innovación de esta variante es la cuantización mediante bloques de coma flotante (block floating point) empaquetados como tiles 32x32 compatibles con las unidades de cómputo Tensix. Se aplica GPTQ sobre esos bloques (`tensix-bfp-gptq`) para compensar la pérdida de precisión, con dos configuraciones: BFP4 (MLP en 4 bits, atención en 8 bits) y BFP8 (todo en 8 bits). La divergencia KL frente a BF16 es de 0,03451 para BFP4 y 0,00154 para BFP8, medida sobre 16.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia coreana).

## Capacidades

- Generación de texto condicionada por instrucciones (chat), heredada de Qwen2.5-7B-Instruct-1M.
- Razonamiento de largo alcance gracias a la ventana de 1M de tokens del modelo base.
- Generación de código y matemáticas (capacidades estándar del modelo base Qwen2.5-7B-Instruct).
- Soporte de tool calling / function calling (heredado de Qwen2.5-Instruct; no verificado específicamente en esta cuantización).
- Capacidad multilingüe del modelo base, aunque el repositorio declara únicamente inglés.
- Ejecución sobre NPU Tensix vía `tensix-runner` ≥ v0.4.0 (Dual-Chunk Attention) y oTensix, con nombre corto `qwen2.5-1m:7b`.
- No se indica soporte de visión, audio ni pensamiento extendido (etiquetas think) específico en esta variante.

## Casos de uso

- **Inferencia en hardware Tenstorrent Blackhole/Wormhole**: desplegar un 7B con contexto de 1M en una o dos tarjetas p300c usando `tensix-runner`; útil cuando se necesita evitar GPUs NVIDIA en laboratorios o entornos de investigación con infraestructura Tenstorrent.
- **Análisis de documentos de largo recorrido en inglés**: ingerir manuales, normativas o papers completos en un solo prompt gracias a la ventana de 1M tokens; el prefill a 4.309 tok/s en una tarjeta hace viable procesar informes extensos.
- **Evaluación comparativa de cuantizaciones**: comparar BFP4 (6,27 GB, KL 0,0345) frente a BFP8 (9,12 GB, KL 0,00154) en tareas de generación reales antes de fijar una precisión para producción.
- **Asistentes conversacionales autónomos en entornos embebidos**: la decodificación a ~59 tok/s en Blackhole p300c con 75,9 W de consumo encaja en prototipos de bajo consumo.
- **Investigación en formatos block floating point**: usar los pesos empaquetados como referencia y el pipeline `tensix-bfp-gptq` para validar técnicas de GPTQ sobre BFP.
- **Generación de código offline en entornos aislados**: el modelo base Qwen2.5-7B-Instruct tiene buen rendimiento generando código; este formato permite ejecutarlo en hardware Tensix sin dependencias CUDA.
- **Prototipado en oTensix**: usar el nombre `qwen2.5-1m:7b` para experimentar con agentes multi-paso en la plataforma oTensix.

## Benchmarks y rendimiento

Rendimiento de inferencia medido en una Blackhole p300c (QuietBox 2, tensix-runner 2026-12-21, decodificación traceada a un usuario, mediana de 3 ejecuciones):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Consumo | Energía |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 4.309,19 | 59,07 | 54,72 | 59,61 | 75,9 W | 1,273 J/tok |
| bfp4-packed/ | 2 | 7.087,96 | 77,72 | 70,91 | - | - | - |

Calidad frente a BF16 (KL media sobre 16.184 posiciones de WikiText-2 y Wikipedia coreana):

| Carpeta | Formato | Tamaño empaquetado (GB) | Mean KL a BF16 |
|---|---|---:|---:|
| Xylolabs BFP4 | MLP bfloat4_b, atención bfloat8_b, resto bf16 | 6,269 | 0,03451 |
| Xylolabs BFP8 | Atención y MLP bfloat8_b, resto bf16 | 9,121 | 0,00154 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad académica para esta cuantización.

## Requisitos de hardware

- **VRAM / memoria**: no aplica VRAM (no es GPU); el peso empaquetado ocupa 6,269 GB (BFP4) o 9,121 GB (BFP8) en el repositorio.
- **Hardware objetivo**: Tenstorrent Tensix (Blackhole, como la p300c del QuietBox 2; también Wormhole por la nomenclatura del stack). Medidas oficiales solo sobre Blackhole p300c.
- **Número de chips**: 1 o 2 chips Blackhole p300c según tabla de rendimiento.
- **GPU consumer**: no compatible nativamente; los pesos son tiles 32x32 empaquetados para Tensix. Pueden desempaquetarse a BF16 con `tensix-bfp-gptq`, pero no se documenta su ejecución en GPU.
- **Opciones de despliegue**: `tensix-runner` ≥ v0.4.0 (Dual-Chunk Attention), oTensix (alias `qwen2.5-1m:7b`), kernels en `tensix-kernels` (rama v0.4.0).
- **Latencia / throughput**: 59,07 tok/s de decodificación en 1 chip (d0) y 77,72 tok/s en 2 chips; prefill pp512 de 4.309,19 tok/s (1 chip) y 7.087,96 tok/s (2 chips); 1,273 J/tok en 1 chip.
- **Nota operativa**: la primera ejecución compila kernels y tarda más.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Tamaño aproximado |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix (BFP4) | ~7,6B | 1M | Tenstorrent Tensix | Apache 2.0 | 6,27 GB |
| Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix (BFP8) | ~7,6B | 1M | Tenstorrent Tensix | Apache 2.0 | 9,12 GB |
| Qwen/Qwen2.5-7B-Instruct-1M (BF16, original) | ~7,6B | 1M | GPU (CUDA) / CPU | Apache 2.0 | ~15 GB |
| Otras cuantizaciones 4-bit de Qwen2.5-7B (GGUF Q4, AWQ, GPTQ) | ~7,6B | según implementación | GPU / CPU | Apache 2.0 | ~4-5 GB |

No hay en la información disponible benchmarks de calidad académica comparables con otras cuantizaciones del mismo modelo.

## Limitaciones y advertencias

- **Solo ejecutable en Tenstorrent Tensix**: los pesos no son safetensors estándar; requieren `tensix-runner` o desempaquetado previo a BF16 con `tensix-bfp-gptq`.
- **Idiomas declarados**: solo inglés en la metadata; el modelo base es multilingüe, pero el autor no garantiza cobertura multilingüe en esta variante.
- **Pérdida de calidad en BFP4**: la divergencia KL de 0,03451 frente a BF16 es ~22 veces mayor que en BFP8 (0,00154); para tareas sensibles a precisión puede ser preferible BFP8.
- **Riesgo de alucinación**: inherente al modelo base; la cuantización puede amplificarlo en tareas de razonamiento o contexto largo.
- **Contexto de 1M**: aunque el modelo base lo soporta, el rendimiento decodificando con d4096 cae de 59,07 a 54,72 tok/s; el comportamiento a longitudes cercanas a 1M no está documentado en la información disponible.
- **Licencia Apache 2.0**: permite uso comercial con atribución; los cambios respecto al modelo base están en `NOTICE`.
- **Marca**: proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.
- **Madurez**: solo 17 descargas y 0 likes en el momento de redactar; repo creado el 2026-11-12 y actualizado el 2026-12-29. No hay reportes de terceros que confirmen estabilidad en producción.
- **Compilación de kernels**: la primera ejecución es lenta por compilación JIT de kernels.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Runner: https://github.com/XylolabsInc/tensix-runner (versión v0.4.0 o posterior)
- Kernels: https://github.com/XylolabsInc/tensix-kernels (rama v0.4.0)
- Herramienta de cuantización/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Plataforma oTensix: https://github.com/XylolabsInc/oTensix
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-1m-tenstorrent-tensix/
- Benchmarks del repositorio: `./BENCHMARKS.md` (en el propio repo)

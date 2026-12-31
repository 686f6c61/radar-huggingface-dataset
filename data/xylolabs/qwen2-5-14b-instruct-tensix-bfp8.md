# Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8

## Resumen

Qwen2.5-14B-Instruct-Tensix-BFP8 es una cuantización de los pesos de Qwen/Qwen2.5-14B-Instruct empaquetados en formato de precisión adaptada para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El proyecto lo desarrolla Xylolabs como parte de su familia de pesos tensix-bfp-gptq, con un formato propio de bloques de coma flotante (BFP4 y BFP8) que combina capas en `bfloat4_b`, `bfloat8_b` y `bf16` según su sensibilidad.

La relevancia de esta versión radica en que permite ejecutar un modelo de 14.000 millones de parámetros sobre aceleradores Tensix con pérdida de calidad medida frente a la versión BF16 de origen: la variante BFP8 reporta una KL media de 0,00248 sobre 16.104 posiciones, mientras que BFP4 asciende a 0,10044. La cuantización empaquetada ocupa 17,161 GB (BFP8) y 13,764 GB (BFP4), lo que habilita despliegues en 1, 2 o 4 chips con consumos sostenidos entre 70 W y 220 W según configuración.

Este modelo no es una reimplementación del modelo base: mantiene la licencia Apache 2.0 del original y los idiomas originalmente declarados (inglés), y su valor añadido está en el empaquetado de pesos para el runtime `tensix-runner` y los kernels de Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-14B-Instruct base) con pesos cuantizados en bloques Tensix BFP |
| Parametros totales | 14.000.000.000 (nombre del modelo base); recuento sin verificar segun la metadata |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (`bfloat8_b` en attention y MLP; resto `bf16`) y BFP4 (`bfloat4_b` en MLP gate/up; `bfloat8_b` en attention y MLP down; resto `bf16`); formatos `bfloat8_b` y `bfloat4_b` |
| Idiomas soportados | inglés (tag de idioma: en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados como packed Tensix tiles (`bfp4-packed/`, `bfp8-packed/`), con opción de desempaquetado a BF16 |

## Arquitectura y entrenamiento

El modelo deriva de Qwen2.5-14B-Instruct, un transformer denso de aproximadamente 14.000 millones de parámetros. No se trata de un entrenamiento nuevo: Xylolabs aplica una cuantización de bloques de coma flotante (block floating point) orientada a los Tensor Cores/MXUs de Tensix, donde la precisión se elige por tipo de operación. En la variante BFP8 las operaciones de atención y MLP usan `bfloat8_b` y el resto queda en `bf16`; en la variante BFP4 se baja a `bfloat4_b` en las proyecciones gate/up del MLP y a `bfloat8_b` en atención y en la proyección down del MLP, manteniéndose `bf16` en el resto de capas.

La pérdida de calidad se mide contra la versión BF16 de referencia como divergencia KL media sobre 16.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). El entrenamiento y la calibración del modelo base no se detallan en la tarjeta: se remite a la documentación de Qwen2.5. El repo incluye los kernels y el runtime necesarios para ejecutar la inferencia mediante `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0, con coincidencia de decodificación greedy-32 frente a transformers (32/32 en 1 y 2 chips, 31+1/32 en 4 chips, PCC mínimo por capa ≥ 0,999957).

## Capacidades

- Generación de texto en inglés mediante el pipeline `text-generation` de transformers.
- Razonamiento y comprensión de instrucciones heredadas de Qwen2.5-14B-Instruct.
- Generación de código y matemáticas (capacidades del modelo base, no cuantificadas en la tarjeta).
- Soporte multilingüe limitado a lo declarado por el autor: inglés. La evaluación de KL incluye coreano como texto de calibración, pero no se declara soporte de coreano.
- No se documenta soporte de tool calling, function calling, agentes o modo de razonamiento extendido en la tarjeta.
- Ejecución en NPU Tensix Wormhole y Blackhole con precisión reducida por capa (`bf16`, `bfloat8_b`, `bfloat4_b`).
- Posibilidad de desempaquetar los pesos a BF16 con `tensix-bfp-gptq` para inspección o conversión.

## Casos de uso

- Inferencia de texto en inglés sobre TT-QuietBox 2 (Blackhole): el modelo está empaquetado para ejecutarse en 1, 2 o 4 chips, con un throughput de decodificación sostenida de hasta 44,84 tok/s en configuración BFP4 de 4 chips, lo que lo hace adecuado para servicios locales de generación.
- Despliegue en entornos de bajo consumo energético: con 78,3 W (1 chip, BFP4) y 2,809 J/token, es apto para instalaciones donde el consumo y la disipación sean la restricción principal.
- Prototipado de pipelines de generación en tensix-runner: la variante `bfp8-packed/` mantiene una KL media de 0,00248 frente a BF16, por lo que se recomienda para aplicaciones sensibles a la calidad.
- Evaluación comparativa de esquemas de cuantización BFP: las dos variantes permiten medir el compromiso calidad/tamaño (17,161 GB frente a 13,764 GB) en el mismo hardware.
- Integración enotenx/oTensix: el runtime expone el modelo como `qwen2.5:14b`, encajando en flujos que ya usan esa capa de abstracción.
- Investigación sobre formatos de bloque de coma flotante en NPUs: el repo publica kernels y benchmarks (BENCHMARKS.md) que sirven de referencia reproducible sobre TT-NN 0.83.0.
- Inferencia asistida de código en inglés: el modelo base Qwen2.5-14B-Instruct tiene capacidad de generación de código, aunque la tarjeta no aporta evaluaciones específicas tras la cuantización.

## Benchmarks y rendimiento

La tarjeta no publica MMLU, HumanEval ni GSM8K. Los datos disponibles son de calidad de cuantización y de rendimiento en Blackhole (TT-QuietBox 2, p300c a 180 W TDP, batch 1, decodificación sin MTP):

| Carpeta | Formato por capa | Tamaño (GB, empaquetado) | KL media vs BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP gate/up `bfloat4_b`; atención y MLP down `bfloat8_b`; resto `bf16` | 13,764 | 0,10044 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 17,161 | 0,00248 |

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Consumo (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.176,35 | 28,08 | 25,81 | 27,89 | 78,3 | 2,809 |
| `bfp4-packed/` | 2 | 656,57 | 36,57 | 33,09 | 37,40 | 123,1 | 3,291 |
| `bfp4-packed/` | 4 | 4.440,57 | 44,65 | 39,87 | 44,84 | 216,7 | 4,834 |
| `bfp8-packed/` | 1 | 1.881,53 | 22,55 | 21,73 | 23,46 | 70,3 | 2,996 |
| `bfp8-packed/` | 2 | 608,54 | 32,91 | 30,23 | 33,60 | 126,6 | 3,770 |
| `bfp8-packed/` | 4 | 3.709,43 | 42,06 | 37,90 | 43,41 | 219,7 | 5,061 |

La KL se calcula sobre 16.104 posiciones en inglés y coreano (WikiText-2 test y Wikipedia coreana).

## Requisitos de hardware

- Hardware objetivo: NPUs Tensix de Tenstorrent, familia Wormhole y Blackhole (probado en Blackhole p300c de 180 W TDP).
- VRAM/DRAM estimada: los pesos empaquetados ocupan 17,161 GB en `bfp8-packed/` y 13,764 GB en `bfp4-packed/` según la tarjeta; no se especifica memoria total requerida en la NPU.
- No cabe en GPU de consumo convencional (RTX 4090, etc.): el formato está empaquetado en tiles Tensix y la ejecución depende de `tensix-runner` y `tensix-kernels`, no de CUDA.
- Configuraciones soportadas: 1, 2 y 4 chips Blackhole. El repositorio total ocupa 27,8 GB.
- Opciones de despliegue: `tensix-runner` (v0.4.0 de `tensix-kernels`), TT-NN 0.83.0, oTensix bajo el nombre `qwen2.5:14b`; el desempaquetado a BF16 se hace con `tensix-bfp-gptq`.
- Rendimiento y latencia: prefill de 2.176 a 4.440 tok/s y decodificación sostenida de 23,5 a 44,8 tok/s según carpeta y número de chips; energía entre 2,809 y 5,061 J/token (ver tabla de benchmarks).
- Requisito de arranque: la primera ejecución compila los kernels.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct (base) | 14.000 M | no disponible en la informacion | safetensors BF16, transformers | apache-2.0 | Hugging Face |
| Qwen2.5-14B-Instruct-Tensix-BFP8 (este) | 14.000 M | no disponible en la informacion | `bfloat8_b` empaquetado Tensix | apache-2.0 | Hugging Face |
| Qwen2.5-14B-Instruct-Tensix-BFP4 | 14.000 M | no disponible en la informacion | `bfloat4_b`/`bfloat8_b` empaquetado Tensix (13,764 GB) | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo se declara inglés como idioma; aunque la evaluación de KL incluye coreano como texto de calibración, no hay garantía de calidad multilingüe.
- La versión BFP4 incrementa notablemente la divergencia respecto a BF16 (KL media 0,10044 frente a 0,00248), lo que puede degradar tareas sensibles al detalle como código o matemáticas.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible, por lo que no hay evidencia cuantitativa de rendimiento funcional tras la cuantización.
- La decodificación greedy-32 coincide con transformers en 32/32 en 1 y 2 chips, pero en 4 chips es 31+1/32; hay una discrepancia menor en configuración de 4 chips.
- Dependencia estricta de stacks específicos: `tensix-runner`, `tensix-kernels` v0.4.0 y TT-NN 0.83.0; la compilación inicial de kernels añade latencia de arranque y complejidad de mantenimiento.
- Requiere hardware Tenstorrent; no es directamente ejecutable en GPU NVIDIA o AMD con los artefactos de este repo.
- Proyecto comunitario independiente: no está afiliado, patrocinado ni respaldado por Tenstorrent Inc. (Tensix, Blackhole y Wormhole son marcas de Tenstorrent).
- El recuento de descargas (12) y likes (0) es muy bajo; el modelo tiene poca validación comunitaria.
- Licencia Apache 2.0 apta para uso comercial, pero se deben respetar las notas de modificación (`NOTICE`) y la atribución a Qwen2.5.
- Riesgo de alucinación heredado del modelo base Qwen2.5-14B-Instruct, no evaluado tras la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Kernels tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Benchmarks del repo: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8/blob/main/BENCHMARKS.md

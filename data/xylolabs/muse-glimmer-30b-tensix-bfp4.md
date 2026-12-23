# Xylolabs/Muse-Glimmer-30B-Tensix-BFP4

## Resumen

Muse-Glimmer-30B-Tensix-BFP4 es una cuantización de bloques en coma flotante (block floating point, BFP4) del modelo multimodal meta-models/Muse-Glimmer-30B, empaquetada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). La publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su objetivo es reducir el peso del modelo de ~50 GB a 23,4 GB manteniendo una fidelidad numérica verificada (KL media de 0,03407 frente a BF16 sobre 15.880 posiciones de texto en inglés y coreano).

El paquete no es un checkpoint estándar de Transformers, sino una colección de carpetas con pesos empaquetados en tiles (tile-packed) y un formato por carpeta: atención y MLP en `bfloat4_b`, el resto en `bf16`. Se ejecuta con el stack propio de Xylolabs (`tensix-runner` y `tensix-kernels`) sobre chips Tenstorrent, y puede desempaquetarse de vuelta a una rejilla BF16 de safetensors para usarse en Transformers. Es relevante porque demuestra una ruta de cuantización de 4 bits operativa fuera de las GPU convencionales, con métricas de rendimiento y consumo energético publicadas.

La licencia es Apache 2.0, heredada del modelo base, con una política de uso adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura interna no detallada en la información disponible |
| Parametros totales | 30B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8); resto en `bf16` |
| Idiomas soportados | No disponible (los benchmarks de fidelidad cubren inglés y coreano) |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` del modelo base) |
| Formato de pesos | Carpetas tile-packed (`bfp4-packed/`, `bfp8-packed/`); convertible a safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base es meta-models/Muse-Glimmer-30B, un modelo multimodal de tipo image-text-to-text de aproximadamente 30.000 millones de parámetros. Esta ficha corresponde a una versión cuantizada: no se ha entrenado un modelo nuevo, sino que se han transformado los pesos del modelo base mediante cuantización en bloques de coma flotante (block floating point). En la carpeta `bfp4-packed/`, las capas de atención y MLP usan el formato `bfloat4_b` y el resto de parámetros permanecen en `bf16`; en `bfp8-packed/`, esas mismas capas usan `bfloat8_b`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal. La innovación técnica destacable de este artefacto es el empaquetado en tiles alineado con el hardware Tensix y la validación de la degradación numérica mediante divergencia KL frente a BF16.

## Capacidades

- Generación de texto y conversación multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento y respuesta a preguntas en formato de chat, según se desprende del uso de plantilla de chat en las pruebas de fidelidad.
- Capacidad multilingüe parcial: las pruebas de fidelidad cubren inglés y coreano, aunque no se publica la lista oficial de idiomas.
- Ejecución en NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner`.
- Conversión a safetensors BF16 para inferencia en Transformers (`AutoModelForImageTextToText`, versión >= 5.22.1).
- Soporte de tool calling, agentes, modo de razonamiento extendido, audio o visión avanzada: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: desplegar el modelo en un TT-QuietBox 2 con cuatro chips Blackhole p300c para tareas de image-text-to-text, aprovechando el empaquetado tile-packed y el consumo medido de 274,2 W.
- Evaluación de cuantización BFP4 en producción: comparar la fidelidad del modelo cuantizado frente al base usando la métrica KL publicada (0,03407) antes de adoptar la versión de 4 bits.
- Despliegue con restricciones energéticas: escenarios donde el consumo importa más que la latencia, con 4,985 J/tok medidos y un límite de 180 W TDP por chip.
- Prototipado en Transformers: desempaquetar `bfp4-packed/` a una rejilla BF16 y cargar el modelo con `AutoModelForImageTextToText` para validar comportamiento antes de pasar a la NPU.
- Investigación en formatos block floating point: usar las dos variantes (BFP4 y BFP8) como referencia para estudiar el compromiso entre tamaño (23,4 GB frente a 36,0 GB) y error numérico.
- Integración en pipelines de inferencia con `tensix-runner`: ejecutar consultas de texto o imagen mediante la CLI del runner sobre un número configurable de chips (`--chips 4`).

## Benchmarks y rendimiento

Rendimiento medido en cuatro chips Blackhole p300c (TT-QuietBox 2, límite de 180 W TDP, `FABRIC_1D_RING`), batch 1, decodificación trazada simple (MTP desactivado), con `tensix-runner` del 2026-12-19 y `tensix-kernels` del 2026-12-17 (`eager==traced 32/32`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 4 | 2.159,54 | 51,01 | 49,92 | 55,00 | 274,2 | 4,985 |

Fidelidad numérica frente a BF16 (KL media sobre 15.880 posiciones de WikiText-2 test y Wikipedia en coreano, texto plano y con plantilla de chat):

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto `bf16` | 23,409 | 0,03407 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 35,991 | 0,00089 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica directamente; el modelo está orientado a NPU Tensix, no a GPU. El tamaño empaquetado es de 23,409 GB (BFP4) y 35,991 GB (BFP8).
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; el rendimiento publicado corresponde a cuatro chips Blackhole p300c en un TT-QuietBox 2.
- GPU consumer: no disponible; no se documenta ejecución en RTX 4090 ni similares.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre NPU Tenstorrent; alternativa de desempaquetado a safetensors BF16 para Transformers >= 5.22.1 con `AutoModelForImageTextToText`.
- Latencia y throughput: 2.159,54 tok/s en prefill (pp512) y 51,01 tok/s en generación a contexto 0 (tg128 d0), 49,92 tok/s a contexto 4096, 55,00 tok/s sostenido, con 274,2 W y 4,985 J/tok en cuatro chips.
- Límite térmico de referencia: 180 W TDP por chip.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Tensix-BFP4 (esta ficha) | 30B (no verificado) | No disponible | Tile-packed BFP4/BFP8 + safetensors BF16 | Apache 2.0 | Hugging Face, 37 descargas |
| Muse-Glimmer-30B-Tensix-BFP8 | 30B (no verificado) | No disponible | Tile-packed BFP8 + safetensors BF16 | Apache 2.0 | Misma familia, 35,991 GB |
| meta-models/Muse-Glimmer-30B (base) | 30B | No disponible | Safetensors BF16 | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes de la misma categoría (multimodales de ~30B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una degradación numérica medible: KL media de 0,03407 frente a BF16, aproximadamente 38 veces mayor que la variante BFP8 (0,00089).
- El paquete está empaquetado en tiles para Tensix; no es un checkpoint estándar y requiere desempaquetado previo para usarse en Transformers.
- Dependencia de versiones concretas del stack: `tensix-runner` del 2026-12-19, `tensix-kernels` del 2026-12-17 y Transformers >= 5.22.1 para el desempaquetado.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Idiomas oficiales no documentados; la validación de fidelidad solo cubre inglés y coreano.
- No hay datos publicados sobre sesgos, tasa de alucinación ni comportamiento en contextos largos más allá de 4096 tokens.
- La licencia Apache 2.0 incluye una política de uso (`USAGE_POLICY.md`) que debe revisarse antes de uso comercial.
- El recuento de parámetros de 30B procede del nombre del modelo y no está verificado; no debe inferirse VRAM a partir de él.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-30b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: ./BENCHMARKS.md (relativo al repositorio del modelo)

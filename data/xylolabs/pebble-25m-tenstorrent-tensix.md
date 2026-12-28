# Xylolabs/Pebble-25M-Tenstorrent-Tensix

## Resumen

Pebble-25M-Tenstorrent-Tensix es una exportación cuantizada en formato *tile-packed* para hardware Tenstorrent Tensix del modelo base `basically-ai/Pebble-25M`, publicada por Xylolabs. El modelo original es un LM autorregresivo híbrido Mamba2/Transformer de unos 24,5 millones de parámetros (etiquetado como 26M en la model card de la exportación), con 8 capas, dimensión oculta de 608 y una ventana de contexto de 2048 tokens. Su interés radica en desplegar un LLM de bolsillo en aceleradores Tensix (Wormhole/Blackhole) con pesos empaquetados en bloques de precisión `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4).

La exportación cuantiza las 14 matrices lineales alineadas a tiles de los bloques Mamba2 y de atención, dejando sin cuantizar embeddings (`wte`, `lm_head`), normas, pesos de `conv1d` y las capas `in_proj` de Mamba2 no alineadas a 32. Se ofrecen dos carpetas: `bfp8-packed/` (63,98 MB, PCC mínimo de 0,999926 y rel-L2 medio de 0,00770 frente al checkpoint original) y `bfp4-packed/` (57,32 MB, PCC mínimo de 0,992845 y rel-L2 medio de 0,11131).

Es relevante ahora porque muestra una vía práctica de cuantización con bloques de 8 y 4,5 bits orientada a matrices nativas de Tensix, con herramientas de verificación y desempaquetado en el repositorio `tensix-bfp-gptq`, y publicación bajo Apache-2.0 manteniendo la licencia del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón repetido 3 bloques Mamba2 : 1 bloque de atención) |
| Parametros totales | ~24,5 M en el modelo base (etiquetado como 26M en la exportación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | `bfloat8_b` (bfp8 tile-packed) y `bfloat4_b` (bfp4 tile-packed, ~4,5 bits); pesos no cuantizados para embeddings, normas, conv1d e `in_proj` no alineadas a 32 |
| Idiomas soportados | No disponible (vocabulario BPE a nivel de byte de 2048 tokens; el modelo base no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors empaquetados en tiles para Tensix (`bfp8-packed/`, `bfp4-packed/`); repo de 0,1 GB |

## Arquitectura y entrenamiento

El modelo base `basically-ai/Pebble-25M` es un LM autorregresivo híbrido con 8 capas (6 bloques Mamba2 y 2 bloques de atención) siguiendo el patrón 3:1, dimensión oculta de 608, vocabulario de 2048 tokens con BPE a nivel de byte propio y contexto de 2048 tokens. Se entrenó con ~25.000 millones de tokens mezclados de FineWeb-Edu (7,5B, 30%), DCLM (5B, 20%), Cosmopedia-v2 (3,75B, 15%), FineMath-4+ (3,75B, 15%), FinePhrase (3B, 12%) y NPset (2B, 8%). El optimizador es un reparto Muon (para pesos ocultos 2D) + AdamW (embeddings, normas y escalares), con pesos maestros en fp32 y autocast bf16.

La versión de Xylolabs aplica cuantización de bloques en formato Tensix (`bfloat8_b` y `bfloat4_b`) sobre las 14 matrices lineales alineadas a tiles que abarcan los subsistemas Mamba2 y de atención. El empaquetado se verifica y desempaqueta con `tensix-bfp-gptq`. La paridad en espacio de pesos se midió en CPU con PyTorch 2.15.0 frente al checkpoint original: bfp8 logra PCC mínimo de 0,999926, PCC medio de 0,999970 y rel-L2 medio de 0,00770; bfp4 logra PCC mínimo de 0,992845, PCC medio de 0,993770 y rel-L2 medio de 0,11131. También se publican comparaciones RTN en `BENCHMARKS.md` y `quant_report.json`.

## Capacidades

- Generación de texto autorregresiva en inglés y contenidos multilingües limitados por un vocabulario BPE de 2048 tokens (no se declaran idiomas oficiales).
- Modelado de secuencias de hasta 2048 tokens, adecuado para tareas cortas y de completado.
- Evaluación zero-shot en tareas de elección múltiple (PIQA, ARC-Easy, ARC-Challenge, HellaSwag) y aritmética (ArithMark-2.0 y 3.0).
- Inferencia con kernels Mamba2/conv1d (CUDA/Triton) usando código de arquitectura personalizado con `trust_remote_code=True`.
- Exportación cuantizada para aceleradores Tenstorrent Tensix mediante pesos empaquetados en tiles (bfp8 y bfp4).
- No incluye soporte declarado de vision, audio, tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Prototipado en hardware Tenstorrent: usar las carpetas `bfp8-packed/` o `bfp4-packed/` para validar el flujo de compilación y ejecución de un LM híbrido pequeño en Wormhole o Blackhole sin depender de GPU.
- Investigación en cuantización de bloques: comparar bfp8 y bfp4 frente al checkpoint original usando las métricas de PCC y rel-L2 y los informes publicados (`BENCHMARKS.md`, `quant_report.json`).
- Completado de texto de baja huella: generar continuaciones cortas con una ventana de 2048 tokens en entornos con presupuesto de memoria reducido (pesos de ~64 MB en bfp8).
- Docencia y experimentación en arquitecturas híbridas SSM/atención: inspeccionar el patrón 3:1 Mamba2/atención y su implementación con código personalizado.
- Validación de herramientas de empaquetado: probar comandos `verify` y `unpack` de `tensix-bfp-gptq` para integrar el flujo en pipelines de release internos.
- Banco de pruebas de generación con kernels CUDA/Triton (Ampere o posteriores), usando el modelo como referencia mínima para medir latencia y throughput de kernels Mamba2.

## Benchmarks y rendimiento

Datos del modelo base `basically-ai/Pebble-25M` (evaluación zero-shot de elección múltiple, sin fine-tuning específico; ArithMark-2.0 y 3.0 sobre el split de entrenamiento por falta de test):

| Benchmark | Pebble-25M | Pebble-25M Chat | Pebble-10M | BananaMind-2-Mini | Random |
|---|---:|---:|---:|---:|---:|
| PIQA | 59,25% | 53,37% | 58,43% | **59,63%** | 50,00% |
| ARC-Easy | 38,17% | 26,68% | 37,29% | **39,86%** | 25,00% |
| ARC-Challenge | 18,60% | 19,62% | 18,60% | **25,68%** | 25,00% |
| HellaSwag | 27,62% | 25,63% | 26,81% | **29,72%** | 25,00% |
| ArithMark-2.0 | 27,60% | 26,20% | **27,64%** | 27,52% | 25,00% |
| ArithMark-3.0 | 33,80% | 28,80% | 32,80% | **34,90%** | 25,00% |

No se han publicado resultados de benchmarks de tarea (p. ej. perplejidad o evaluaciones end-to-end) para la versión cuantizada bfp8/bfp4 en hardware Tensix; solo hay paridad en espacio de pesos (PCC y rel-L2) frente al checkpoint original.

## Requisitos de hardware

- Inferencia con el modelo base: la model card indica que la implementación Mamba2 depende de kernels CUDA/Triton y recomienda GPU CUDA de clase Ampere o posterior; requires `causal-conv1d` y `mamba-ssm`.
- VRAM estimada: ~49 MB en bf16 solo para pesos (24,5M parámetros); con caché y activaciones para contextos de 2048 tokens, el uso real será de unas décimas de GB, sin cifra oficial publicada.
- Exportación Tensix: las carpetas empaquetadas ocupan 63,98 MB (bfp8) y 57,32 MB (bfp4), pensadas para ejecución en aceleradores Tenstorrent Tensix (Wormhole/Blackhole) tras verificación y desempaquetado con `tensix-bfp-gptq`.
- Consumo en GPU de consumo: cabe en cualquier GPU con ≥1 GB de VRAM, incluidas GTX/RTX antiguas con soporte CUDA, siempre que se satisfagan los requisitos de los kernels mencionados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; para Tenstorrent, despliegue vía el flujo de Model Zoo y `tensix-bfp-gptq`. No se mencionan exportaciones GGUF, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Pebble-25M-Tenstorrent-Tensix (este) | ~24,5M (bfp8/bfp4) | 2048 | Apache-2.0 | Cuantización Tensix de Pebble-25M; sin benchmarks de tarea propios |
| Pebble-25M (base) | ~24,5M | 2048 | Apache-2.0 | Híbrido Mamba2/Transformer; referencia de calidad |
| Pebble-10M | ~10M (no confirmado) | no disponible | no disponible | Alternativa más pequeña con resultados algo inferiores en PIQA/ARC-Easy |
| BananaMind-2-Mini | no disponible | no disponible | no disponible | Mejor puntuación en la mayoría de benchmarks de la tabla del modelo base |

La comparativa se basa en los datos provistos por la model card del modelo base; para BananaMind-2-Mini y Pebble-10M no se dispone de parámetros, contexto ni licencia en la información disponible.

## Limitaciones y advertencias

- El modelo base es muy pequeño (24,5M parámetros) y sus resultados en benchmarks están cerca del azar en varias tareas (ARC-Challenge 18,60% frente a 25,00% de random; HellaSwag 27,62%).
- Riesgo alto de alucinación y de generar texto incoherente en tareas abiertas; no es adecuado para producción sin validación previa.
- El vocabulario de 2048 tokens con BPE a nivel de byte limita la eficiencia y la calidad multilingüe; no se declaran idiomas soportados.
- La ventana de contexto es de 2048 tokens; no se admite contexto largo.
- La exportación no incluye métricas de tareas en bfp8/bfp4; solo paridad de pesos, por lo que la pérdida de calidad de la cuantización en uso real debe medirse.
- bfp4 reduce notablemente la fidelidad de pesos (PCC mínimo 0,992845, rel-L2 medio 0,11131) frente a bfp8 (PCC mínimo 0,999926, rel-L2 0,00770).
- Requiere `trust_remote_code=True` y kernels CUDA/Triton (`causal-conv1d`, `mamba-ssm`); no hay soporte documentado para CPU.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache-2.0 compatible con uso comercial, sujeta a las obligaciones de atribución y NOTICE del repositorio.
- El repo tiene 0 descargas y 0 likes, lo que sugiere una validación externa muy limitada por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Pebble-25M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/basically-ai/Pebble-25M
- Revisión del modelo base citada: https://huggingface.co/basically-ai/Pebble-25M/tree/9abce57d0017d9eb2f344579edf7bd09a61e6b0f
- Herramienta de verificación y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de Model Zoo: https://modelzoo.xylolabs.com/m/pebble-25m-tenstorrent-tensix/
- Informe de benchmarks de cuantización: BENCHMARKS.md (incluido en el repositorio del modelo)
- Informe de cuantización: quant_report.json (incluido en el repositorio del modelo)
- Manifiesto: MANIFEST (incluido en el repositorio del modelo)
- Licencia: LICENSE (incluido en el repositorio del modelo)
- Aviso legal: NOTICE (incluido en el repositorio del modelo)

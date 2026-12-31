# Xylolabs/Pebble-10M-Tenstorrent-Tensix

## Resumen

Pebble-10M-Tenstorrent-Tensix es una exportación cuantizada del modelo base basically-ai/Pebble-10M, un modelo de lenguaje autorregresivo híbrido de aproximadamente 10 millones de parámetros que combina bloques Mamba2 con bloques de atención transformer en un patrón repetido 3:1. La publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y su propósito concreto es ofrecer los pesos empaquetados en formato de tiles `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4) compatibles con la arquitectura Tensix de Tenstorrent.

El modelo base tiene 8 capas (6 Mamba2 y 2 de atención), dimensión oculta de 384, vocabulario de 2.048 tokens con BPE a nivel de byte y una longitud de contexto de 512 tokens. Se entrenó con unos 25.000 millones de tokens procedentes de FineWeb-Edu, DCLM, Cosmopedia-v2, FineMath-4+, FinePhrase y NPset, usando un esquema de optimizadores Muon + AdamW.

La relevancia de esta ficha es doble: por un lado, documenta un caso poco habitual de cuantización orientada a hardware específico (tiles Tensix) con métricas de paridad en espacio de pesos publicadas; por otro, sirve de referencia sobre qué esperar de un modelo de 10M parámetros, cuyas capacidades reales son muy limitadas y cuyos benchmarks apenas superan la línea base aleatoria en la mayoría de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón 3 bloques Mamba2 : 1 bloque de atención, repetido) |
| Parametros totales | ~10M (~11M según la model card de la exportación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | bfp8 (bfloat8_b, tile-packed) y bfp4 (bfloat4_b, ~4,5 bits, tile-packed) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpetas `bfp8-packed/` y `bfp4-packed/`), más pesos sin cuantizar en el modelo base |

Detalles adicionales del modelo base: dimensión oculta 384, 8 capas (6 Mamba2, 2 de atención), vocabulario de 2.048 tokens (BPE a nivel de byte), precisión de entrenamiento fp32 con autocast bf16. La exportación cuantiza 14 matrices lineales alineadas a tiles (Mamba2 y atención); embeddings (`wte`, `lm_head`), normas, pesos de conv1d y las capas `in_proj` de Mamba2 no alineadas a 32 quedan sin cuantizar.

## Arquitectura y entrenamiento

La arquitectura es un híbrido secuencial de capas: seis bloques Mamba2 (modelo de espacio de estados) intercalados con dos bloques de atención estándar, siguiendo el patrón 3:1. Esta combinación busca reducir el coste de atención cuadrática en secuencias cortas mientras conserva la capacidad de recuperación de contexto que aportan las capas de atención. El modelo base se entrenó sobre ~25.000 millones de tokens con la siguiente distribución: FineWeb-Edu 7,50B (30%), DCLM 5,00B (20%), Cosmopedia-v2 3,75B (15%), FineMath-4+ 3,75B (15%), FinePhrase 3,00B (12%) y NPset 2,00B (8%). El optimizador fue Muon para pesos ocultos 2D y AdamW para embeddings, normas y escalares, con pesos maestros en fp32 y autocast en bf16.

La exportación de Xylolabs aplica una cuantización por bloques en el formato de tiles de Tenstorrent (`bfloat8_b` y `bfloat4_b`) sobre 14 matrices lineales, empaquetadas con la herramienta `tensix-bfp-gptq`. La model card reporta paridad en espacio de pesos medida en CPU con PyTorch 2.15.0: para bfp8, PCC mínimo 0,999928, PCC medio 0,999969 y rel-L2 medio 0,00774; para bfp4, PCC mínimo 0,992589, PCC medio 0,993578 y rel-L2 medio 0,11307. No se reportan métricas de perplejidad ni de benchmarks de tarea tras la cuantización.

## Capacidades

- Generación de texto autorregresiva con contexto máximo de 512 tokens.
- Razonamiento y sentido común muy limitados: en la mayoría de benchmarks publicados el modelo se sitúa en el entorno de la línea base aleatoria.
- Aritmética básica: ArithMark-2.0 27,64% y ArithMark-3.0 32,80% frente a un 25% de línea base.
- Capacidad multilingüe: no documentada; el vocabulario de 2.048 tokens con BPE a nivel de byte sugiere un alcance muy restringido.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ejecución en hardware Tenstorrent Tensix mediante pesos empaquetados en formato tile.

## Casos de uso

- Validación de toolchains de cuantización Tensix: el modelo sirve como banco de pruebas pequeño y rápido para verificar el pipeline `tensix-bfp-gptq` (verificar y desempaquetar tiles bfp8/bfp4) antes de aplicarlo a modelos mayores.
- Pruebas de integración en el Model Zoo de Xylolabs: permite comprobar el flujo de descarga, desempaquetado y carga en el runtime Tensix con un artefacto de menos de 30 MB.
- Investigación sobre arquitecturas híbridas Mamba2/atención a escala reducida: con 8 capas y 384 de dimensión oculta, es útil para estudiar el comportamiento de la proporción 3:1 en ablaciones de bajo coste.
- Educación y demostraciones de cuantización por bloques: las métricas de paridad en espacio de pesos (PCC y rel-L2) publicadas permiten ilustrar el compromiso entre bfp8 y bfp4 en un caso reproducible.
- Prototipado de pipelines de generación de texto con `transformers` y `trust_remote_code=True`: sirve para validar scripts de carga, tokenización y generación sin consumir recursos significativos.
- Referencia de línea base para modelos de 10M parámetros: útil como punto de comparación en estudios de escalado y en evaluaciones de modelos pequeños.

## Benchmarks y rendimiento

Resultados publicados para el modelo base Pebble-10M (evaluación zero-shot de opción múltiple, sin fine-tuning específico de tarea):

| Benchmark | Precisión | Línea base aleatoria |
|---|---:|---:|
| PIQA | 58,43% | 50,00% |
| ARC-Easy | 37,29% | 25,00% |
| ARC-Challenge | 18,60% | 25,00% |
| HellaSwag | 26,81% | 25,00% |
| ArithMark-2.0 | 27,64% | 25,00% |
| ArithMark-3.0 | 32,80% | 25,00% |

Notas de evaluación: PIQA, ARC-Easy, ARC-Challenge y HellaSwag se evaluaron en sus splits de test; ArithMark-2.0 y ArithMark-3.0 se evaluaron en el split de entrenamiento por falta de un test adecuado.

Paridad en espacio de pesos de la exportación cuantizada (medida en CPU con PyTorch 2.15.0 frente al checkpoint original, sobre las 14 matrices lineales empaquetadas):

| Carpeta | Tamano | Matrices empaquetadas | PCC minimo | PCC medio | rel-L2 medio |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8 `bfp8-packed/` | 28,82 MB | 14 | 0,999928 | 0,999969 | 0,00774 |
| Xylolabs BFP4 `bfp4-packed/` | 26,17 MB | 14 | 0,992589 | 0,993578 | 0,11307 |

No se han publicado resultados de benchmarks de tarea para las versiones cuantizadas bfp8 y bfp4.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base ocupa del orden de decenas de MB en bf16 (10M parámetros); las exportaciones empaquetadas ocupan 28,82 MB (bfp8) y 26,17 MB (bfp4). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: para el modelo base en PyTorch, la model card indica que la implementación Mamba2 depende de kernels CUDA/Triton y recomienda GPU Ampere o superior (por ejemplo, RTX 3090, RTX 4090, A100, H100). Para las exportaciones Tensix, el destino es hardware Tenstorrent (Tensix, Blackhole, Wormhole); no se detallan requisitos concretos de placa.
- Cabe en GPU consumer: sí, en cualquier GPU con soporte CUDA Ampere o posterior; el cuello de botella es el soporte de kernels, no la memoria.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, dependencias `causal-conv1d` y `mamba-ssm`; para los pesos empaquetados, la herramienta `tensix-bfp-gptq` (`python -m tensix_bfp.packed verify` y `unpack`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoría (modelos híbridos Mamba2/atención de ~10M parámetros con exportación a tiles Tensix) en la información proporcionada. Como referencia estructural, el propio modelo base basically-ai/Pebble-10M sería el punto de comparación natural frente a esta exportación cuantizada, con las diferencias ya detalladas en la tabla de paridad de pesos.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Pebble-10M-Tenstorrent-Tensix (bfp8) | ~10-11M | 512 | Apache-2.0 | safetensors tile-packed | Exportación cuantizada para Tensix |
| Pebble-10M-Tenstorrent-Tensix (bfp4) | ~10-11M | 512 | Apache-2.0 | safetensors tile-packed | ~4,5 bits, mayor error de cuantización |
| basically-ai/Pebble-10M | ~10M | 512 | Apache-2.0 | safetensors (bf16/fp32) | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Capacidad muy limitada: con 10M parámetros y 512 tokens de contexto, el modelo apenas supera la línea base aleatoria en HellaSwag, ARC-Challenge y ArithMark; no es apto para tareas de producción que requieran razonamiento fiable.
- Riesgo alto de alucinación y de texto incoherente en generaciones largas, dado el tamaño y la ventana de contexto.
- Idiomas soportados no documentados; el vocabulario de 2.048 tokens con BPE a nivel de byte limita seriamente la cobertura lingüística.
- La cuantización bfp4 introduce un error relativo L2 medio de 0,11307 frente a 0,00774 en bfp8; no hay evaluación de tarea que cuantifique el impacto en la calidad de generación.
- La exportación está orientada a hardware Tenstorrent Tensix; usarla en GPU requiere desempaquetar los tiles con `tensix-bfp-gptq` y reconstruir los pesos.
- El modelo base requiere `trust_remote_code=True` y kernels CUDA/Triton (`causal-conv1d`, `mamba-ssm`), lo que añade dependencias frágiles en producción.
- Licencia Apache-2.0, permisiva para uso comercial, pero el proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pebble-10M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/basically-ai/Pebble-10M
- Revisión concreta del modelo base: https://huggingface.co/basically-ai/Pebble-10M/tree/eebf5dadcf997917c35feb50b3052b3b9f44c0eb
- Herramienta de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/pebble-10m-tenstorrent-tensix/
- BENCHMARKS.md, quant_report.json y MANIFEST: referenciados en la model card dentro del repositorio de Hugging Face.

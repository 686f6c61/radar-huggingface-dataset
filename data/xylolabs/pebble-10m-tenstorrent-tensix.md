# Xylolabs/Pebble-10M-Tenstorrent-Tensix

## Resumen

Pebble-10M-Tenstorrent-Tensix es una exportación cuantizada en formato tile-packed para aceleradores Tenstorrent Tensix del modelo base basically-ai/Pebble-10M, un modelo de lenguaje autorregresivo híbrido Mamba2/Transformer de aproximadamente 10 millones de parámetros (11M según la model card del export). Lo desarrolla Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

El modelo original combina bloques de espacio de estados (Mamba2) con bloques de atención en un patrón 3:1, con dimensión oculta de 384, 8 capas (6 Mamba2 y 2 de atención), vocabulario de 2.048 tokens con BPE a nivel de byte y una longitud de contexto de 512 tokens. Se entrenó sobre unos 25.000 millones de tokens con un esquema de optimizadores Muon + AdamW.

La relevancia de esta variante concreta es que ofrece los pesos en dos formatos propietarios de Tenstorrent, `bfloat8_b` (bfp8-packed) y `bfloat4_b` (bfp4-packed), empaquetados en tiles para las 14 matrices lineales alineadas a tile del modelo (Mamba2 y atención). Las embeddings, normas, pesos conv1d y las capas `in_proj` de Mamba2 no alineadas a 32 quedan sin cuantizar. El repo ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer, patrón 3 bloques Mamba2 : 1 bloque de atención |
| Parametros totales | ~10M (la model card del export indica 11M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | BFP8 (`bfp8-packed`, 28,82 MB) y BFP4 (`bfp4-packed`, 26,17 MB), tile-packed para Tensix |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en carpetas tile-packed (`bfp8-packed/`, `bfp4-packed/`); se pueden desempaquetar a BF16 con `tensix_bfp` |

## Arquitectura y entrenamiento

El modelo base es un híbrido autoregresivo con 8 capas: 6 bloques Mamba2 (state-space) y 2 bloques de atención, con dimensión oculta 384 y vocabulario de 2.048 tokens mediante BPE a nivel de byte. Se entrenó con pesos maestros en fp32 y autocast en bf16, usando Muon para los pesos ocultos 2D y AdamW para embeddings, normas y escalares.

El entrenamiento consumió aproximadamente 25.000 millones de tokens extraídos de FineWeb-Edu (30%, 7,5B), DCLM (20%, 5B), Cosmopedia-v2 (15%, 3,75B), FineMath-4+ (15%, 3,75B), FinePhrase (12%, 3B) y NPset (8%, 2B). No se menciona RLHF ni DPO en la información disponible. La implementación de Mamba2 depende de kernels CUDA/Triton (`causal-conv1d`, `mamba-ssm`) y recomienda GPU Ampere o superior.

La variante de Xylolabs no reentrena el modelo: aplica cuantización GPTQ con empaquetado en tiles para Tensix sobre 14 matrices lineales alineadas a tile. El repo incluye utilidades `tensix_bfp.packed verify` y `unpack` para verificar y desempaquetar los pesos a BF16.

## Capacidades

- Generación de texto autorregresiva con contexto máximo de 512 tokens.
- Capacidad de modelado de lenguaje básico y razonamiento elemental; el modelo rinde por encima del azar en varias pruebas de sentido común y aritmética, aunque con márgenes pequeños.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües no disponibles; el tokenizador BPE a nivel de byte no implica cobertura lingüística garantizada.
- No se documentan modos especiales (thinking, visión, audio).
- La exportación Tensix está pensada para ejecutarse en hardware Tenstorrent o como fuente para desempaquetar a BF16 y usar en GPU.

## Casos de uso

- Prototipado de inferencia en hardware Tenstorrent: cargar los pesos tile-packed directamente en Tensix para validar el flujo de cuantización BFP8/BFP4 en aplicaciones de bajo consumo.
- Experimentos de cuantización y reproducibilidad: verificar paridad de pesos frente al checkpoint original (PCC mínima 0,999928 en BFP8, 0,992589 en BFP4) para validar pipelines de cuantización GPTQ.
- Evaluación comparativa de arquitecturas híbridas SSM+atención: usar este modelo de 10M como referencia de bajo coste para medir cómo se degrada el rendimiento al reducir a 4,5 bits.
- Generación de texto corto en entornos con presupuesto de memoria mínimo: 26-29 MB de pesos permiten desplegar en dispositivos embebidos o como componente de pruebas de CI.
- Benchmarking de kernels Mamba2: servir como carga ligera para medir throughput de kernels CUDA/Triton o de implementaciones para Tensix sin la complejidad de modelos mayores.
- Educación y formación técnica: el tamaño reducido (8 capas, hidden 384) y el contexto de 512 tokens lo hacen apto para demostrar arquitecturas híbridas y técnicas de cuantización en cursos o talleres.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo base (evaluación zero-shot de opción múltiple, sin fine-tuning):

| Benchmark | Precisión | Línea base aleatoria |
|---|---:|---:|
| PIQA | 58,43% | 50,00% |
| ARC-Easy | 37,29% | 25,00% |
| ARC-Challenge | 18,60% | 25,00% |
| HellaSwag | 26,81% | 25,00% |
| ArithMark-2.0 | 27,64% | 25,00% |
| ArithMark-3.0 | 32,80% | 25,00% |

Notas: ArithMark-2.0 y ArithMark-3.0 se evaluaron sobre el split de entrenamiento por falta de split de test adecuado. ARC-Challenge queda por debajo del azar.

Paridad de pesos de la cuantización frente al checkpoint original, medida en CPU con PyTorch 2.15.0 sobre las 14 matrices tile-packed:

| Carpeta | Tamaño | Matrices | PCC mínima | PCC media | Rel-L2 media |
|---|---:|---:|---:|---:|---:|
| BFP8 (`bfp8-packed/`) | 28,82 MB | 14 | 0,999928 | 0,999969 | 0,00774 |
| BFP4 (`bfp4-packed/`) | 26,17 MB | 14 | 0,992589 | 0,993578 | 0,11307 |

## Requisitos de hardware

- VRAM estimada: los pesos cuantizados ocupan entre 26 y 29 MB; en BF16 desempaquetados rondan los 20-25 MB. El modelo cabe holgadamente en cualquier GPU.
- GPU recomendadas: para ejecutar el modelo base se requiere CUDA con Ampere o superior por las dependencias `causal-conv1d` y `mamba-ssm`; se puede usar RTX 30/40, A100, H100 o similares.
- Hardware Tenstorrent: los formatos `bfloat8_b` y `bfloat4_b` son nativos de Tensix (Wormhole/Blackhole).
- Compatibilidad con GPU de consumo: sí, cualquier GPU con al menos ~1 GB de VRAM, si bien las dependencias CUDA de Mamba2 condicionan el entorno.
- Despliegue: `transformers` con `trust_remote_code=True` para el modelo base; para la exportación Tensix se usan las herramientas `tensix_bfp` (verify/unpack). No se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Pebble-10M (base) | ~10M | 512 | Mamba2/Transformer híbrida 3:1 | Apache-2.0 | Checkpoint original |
| Pebble-10M-Tenstorrent-Tensix | ~10M | 512 | Igual, cuantizado BFP8/BFP4 | Apache-2.0 | Exportación para Tensix, 14 matrices packed |
| Otros modelos pequeños tipo SmolLM/TinyLlama | 135M-1.1B | 2.048+ | Transformer denso | Apache-2.0 / MIT | Mucho mayores en parámetros y contexto |

No se dispone de otros modelos híbridos Mamba2 de ~10M en la información proporcionada para una comparación directa.

## Limitaciones y advertencias

- Rendimiento muy limitado: con 10M de parámetros y contexto de 512 tokens, la utilidad práctica en tareas abiertas es muy reducida; solo PIQA supera de forma clara al azar.
- Riesgo alto de alucinación y de generación incoherente en contextos largos o tareas complejas.
- El vocabulario de 2.048 tokens con BPE a nivel de byte penaliza la calidad en idiomas distintos del inglés; no se confirma qué idiomas soporta.
- La quantización BFP4 introduce un error relativo medio de ~11,3% en pesos, mayor que BFP8 (~0,77%); conviene validar tareas específicas antes de producción.
- El modelo base depende de kernels CUDA (`mamba-ssm`, `causal-conv1d`) y de código personalizado (`trust_remote_code=True`), lo que añade riesgo de seguridad y de compatibilidad.
- Las embeddings, normas, conv1d y ciertas `in_proj` no están cuantizadas, por lo que los archivos packed no son autosuficientes: hay que combinarlos con el modelo base o desempaquetarlos.
- Los benchmarks incluyen evaluaciones sobre split de entrenamiento (ArithMark), lo que puede sobreestimar el rendimiento real.
- Aviso legal: proyecto no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a sus titulares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Pebble-10M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/basically-ai/Pebble-10M
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/pebble-10m-tenstorrent-tensix/
- Otros enlaces (paper, demos): no disponibles.

# Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo Ornith-1.5-35B-A3B (desarrollado por ornith-ai) realizada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (Blackhole y Wormhole). Se trata de un modelo de texto de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (según la nomenclatura A3B, dato no verificado en la información disponible). El paquete redistribuye únicamente el decodificador de texto: los pesos de visión y de MTP (multi-token prediction) se han omitido y el drafting está desactivado.

La relevancia de esta publicación radica en que demuestra una vía de despliegue de un modelo MoE de gran tamaño sobre hardware NPU no-GPU mediante cuantización en bloques de punto flotante (block floating point): los expertos enrutados se almacenan en `bfloat4_b` (4 bits), mientras que la atención, los expertos compartidos y la LM head se mantienen en `bfloat8_b` (8 bits), y el resto de tensores en BF16. El resultado ocupa 21,242 GB empaquetados y mantiene una divergencia media de KL de 0,058006 frente al modelo BF16 sobre 8.188 posiciones de texto en inglés y coreano.

El modelo está etiquetado con licencia MIT (heredando componentes Qwen3.5 bajo Apache 2.0) y está pensado para inferencia local en chips Tenstorrent mediante el runtime `tensix-runner`, no para GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), decodificador de texto únicamente |
| Parametros totales | 35B (según nomenclatura del modelo base; no verificado) |
| Parametros activos | ~3B (según nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (expertos enrutados), `bfloat8_b` (atención, expertos compartidos, LM head), BF16 (resto); almacenado en tiles Tensix |
| Idiomas soportados | Inglés y coreano (según la model card y la evaluación KL) |
| Licencia | MIT (componentes heredados de Qwen3.5 bajo Apache 2.0) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`text-bfp4-packed/`) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B es un transformer de tipo Mixture-of-Experts con 35B de parámetros totales y ~3B activos por token. La model card indica que hereda componentes de Qwen3.5 (licencia Apache 2.0, Copyright 2026 Alibaba Cloud), lo que sugiere una arquitectura basada en Qwen3.5 con modificación del bloque MoE. El paquete publicado elimina los pesos de visión y de MTP (multi-token prediction) y desactiva el drafting especulativo; solo se conserva el decodificador de texto.

La cuantización aplicada por Xylolabs es un esquema de block floating point orientado al formato nativo de los núcleos Tensix: los expertos enrutados (la mayor parte del cómputo y del peso) usan `bfloat4_b`, mientras que las capas sensibles (atención, expertos compartidos y LM head) se mantienen en `bfloat8_b`, y los tensores residuales en BF16. Los pesos se almacenan como tiles Tensix empaquetados, lo que permite carga directa en el runtime `tensix-runner` o desempaquetado a BF16 mediante `python -m tensix_bfp.packed unpack`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés y coreano.
- Razonamiento y generación de código (capacidades heredadas del modelo base, no verificadas con benchmarks en esta ficha).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y coreano según la model card.
- Capacidades de visión: no disponibles (los pesos de visión se han omitido en esta cuantización).
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Decodificación especulativa / MTP: desactivada en esta publicación.

## Casos de uso

- Inferencia de texto en NPU Tenstorrent: el paquete está optimizado para ejecutarse en chips Blackhole (probado en `p300c`) y Wormhole mediante `tensix-runner`, ofreciendo 80,12 tok/s sostenidos en decodificación con 63,7 W de consumo (0,796 J/token). Es adecuado para despliegues en entornos donde no se dispone de GPU NVIDIA y se busca eficiencia energética.
- Servicio de generación de texto en inglés o coreano: el modelo mantiene una divergencia KL de 0,058 frente a BF16 sobre texto crudo en ambos idiomas, lo que lo hace viable para tareas de generación generalista en esos dos idiomas con pérdida de calidad controlada.
- Prototipado de pipelines de inferencia sobre hardware Tenstorrent: útil para desarrolladores que quieran evaluar el stack `tt-metal`/`ttnn` con un modelo MoE de 35B antes de comprometerse con despliegues mayores.
- Evaluación de cuantización block floating point: el paquete sirve como referencia reproducible para medir el impacto de `bfloat4_b` en expertos enrutados frente a BF16, con métricas KL publicadas.
- Despliegue en entornos de bajo consumo energético: con 63,7 W medidos y 0,796 J/token, encaja en escenarios de edge o centros de datos con restricciones de potencia donde el throughput de 80 tok/s es suficiente.
- Integración en aplicaciones de chat o asistentes textuales: el modelo puede gestionar conversaciones de texto en inglés y coreano, siempre que el contexto requerido no supere la ventana del modelo (longitud no disponible en la información proporcionada).

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner ce67aea`):

| Metrica | Valor |
|---|---|
| Chips | 1 |
| pp512 (tok/s) | 1.926,81 |
| tg128 d=0 (tok/s) | 73,79 |
| tg128 d=4096 (tok/s) | 71,62 |
| Decodificación sostenida (tok/s) | 80,12 |
| Consumo (W) | 63,7 |
| Energía (J/token) | 0,796 |
| KL media vs BF16 | 0,058006 (8.188 posiciones, inglés y coreano) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para NPUs Tenstorrent Tensix, no para GPU. El paquete empaquetado ocupa 21,242 GB en disco.
- GPU recomendadas: no aplica (no es un formato GGUF ni safetensors estándar; requiere `tensix-runner` o desempaquetado previo a BF16).
- Compatibilidad con GPU de consumo: no; el formato de tiles Tensix no es directamente cargable en GPU sin desempaquetado a BF16, lo que requeriría ~70 GB de memoria (no confirmado).
- Opciones de despliegue: `tensix-runner` (runtime oficial de Xylolabs, commit `ce67aea` o posterior); desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Latencia y throughput: 1.926,81 tok/s en prefill (pp512), 73,79 tok/s en decodificación con contexto 0 y 71,62 tok/s con contexto 4.096, en un solo chip Blackhole `p300c`.
- Hardware de referencia: Tenstorrent Blackhole `p300c` (TT-QuietBox 2); también compatible con Wormhole según las etiquetas del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4 | 35B totales / ~3B activos | no disponible | 80,12 tok/s sostenidos en Blackhole p300c; KL 0,058 vs BF16 | MIT | Hugging Face (94 descargas) |
| Ornith-1.5-35B-A3B (modelo base) | 35B totales / ~3B activos | no disponible | no disponible | MIT | Hugging Face |
| Qwen3.5 (componentes heredados) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas cuantizadas para otras plataformas (GGUF, AWQ, GPTQ en GPU).

## Limitaciones y advertencias

- Solo decodificador de texto: los pesos de visión y de MTP se han omitido; no hay capacidades multimodales ni decodificación especulativa.
- Idiomas limitados a inglés y coreano; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no especificada en la información disponible; no se puede asumir un valor concreto.
- La cuantización `bfloat4_b` en expertos enrutados introduce una divergencia KL media de 0,058 frente a BF16, lo que puede degradar tareas sensibles a precisión (matemáticas, código fino, razonamiento largo).
- El formato de tiles Tensix no es portable: requiere `tensix-runner` o desempaquetado a BF16, lo que incrementa el tamaño en disco y memoria.
- Licencia MIT con componentes heredados de Qwen3.5 bajo Apache 2.0; es necesario respetar ambas licencias y las atribuciones de `NOTICE` y `UPSTREAM_QWEN_LICENSE`.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación: no evaluado en la información disponible; como modelo generativo de texto, aplica el riesgo habitual.
- Sesgos conocidos: no documentados en la información disponible.
- Solo 94 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy reducido, con soporte limitado de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: `BENCHMARKS.md` en el repositorio de Hugging Face del modelo

# Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4

## Resumen

Ornith-1.5-35B-A3B-Tensix-BFP4 es una cuantización del modelo de texto ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitectura Blackhole). El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según indica su nomenclatura A3B. Esta variante elimina los pesos de visión y de Multi-Token Prediction (MTP), desactiva el drafting y empaqueta los pesos en formato de tiles Tensix con cuantización de bloque en punto flotante (block floating point): `bfloat4_b` para los expertos enrutados y `bfloat8_b` para atención, expertos compartidos y LM head.

La relevancia de esta ficha radica en que es un ejemplo de cuantización de precisión ultra-baja orientada a hardware alternativo a GPU: reduce el repositorio a 21,2 GB empaquetados con una divergencia media de KL de 0,058 frente a BF16 sobre 8.188 posiciones de texto en inglés y coreano. Las mediciones publicadas en un chip Blackhole p300c reportan 1.926,81 tok/s en prefill (pp512), 73,79 tok/s en decodificación con contexto vacío y 80,12 tok/s en decodificación sostenida, con un consumo de 63,7 W y 0,796 J/token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivado de componentes Qwen3.5 |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (expertos enrutados), `bfloat8_b` (atención, expertos compartidos, LM head), BF16 (tensores restantes) |
| Idiomas soportados | Inglés y coreano (según la model card y los tags) |
| Licencia | MIT (con componentes heredados de Qwen3.5 bajo Apache 2.0) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`text-bfp4-packed/`) |
| Tamano del repositorio | 21,2 GB |
| Hardware objetivo | Tenstorrent Tensix (Blackhole / TT-QuietBox 2) |
| Descargas / likes | 94 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, integrando componentes heredados de Qwen3.5 (licencia Apache 2.0, Copyright 2026 Alibaba Cloud). La cuantización de Xylolabs aplica block floating point en dos niveles: los expertos enrutados se almacenan en `bfloat4_b` (4 bits de mantisa compartida por bloque) y las capas de atención, expertos compartidos y LM head en `bfloat8_b`. El resto de tensores permanece en BF16. Los pesos se empaquetan como tiles Tensix, un formato nativo de las NPU de Tenstorrent que permite ejecutar la inferencia directamente con `tensix-runner`.

Esta variante está orientada exclusivamente a texto: se han omitido los pesos de visión y de Multi-Token Prediction, y el drafting especulativo está desactivado. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La fidelidad de la cuantización se evalúa con una divergencia media de KL de 0,058006 frente al modelo en BF16, medida sobre 8.188 posiciones de texto en bruto en inglés y coreano.

## Capacidades

- Generación de texto en inglés y coreano.
- Razonamiento y matemáticas (capacidades inferidas del modelo base; no se detallan en la model card).
- Generación de código (inferido del modelo base; no se detalla).
- Sin soporte de visión: los pesos de visión se omiten explícitamente.
- Sin decodificación especulativa: MTP y drafting están desactivados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y coreano según los tags y la evaluación de KL.

## Casos de uso

- Inferencia de texto en NPU Tenstorrent: el modelo está empaquetado como tiles Tensix y se ejecuta con `tensix-runner` sobre un chip Blackhole p300c, con 80,12 tok/s de decodificación sostenida y 63,7 W de consumo. Es adecuado para despliegues en hardware Tenstorrent donde no se dispone de GPU.
- Servicio de chat en inglés y coreano: el modelo cubre ambos idiomas según los tags y la evaluación de KL, por lo que puede atender conversaciones en esos dos mercados lingüísticos.
- Despliegue con restricciones energéticas: con 0,796 J/token y 63,7 W medidos, encaja en entornos con presupuesto de potencia ajustado, como edge o centros de datos con límites térmicos.
- Evaluación de cuantización de precisión ultra-baja: la métrica de KL (0,058) frente a BF16 permite usar este checkpoint como referencia para estudiar el impacto de `bfloat4_b`/`bfloat8_b` en modelos MoE.
- Integración en pipelines de generación de texto con `transformers`: el repositorio declara la librería `transformers` y formato safetensors, aunque la ejecución nativa requiere `tensix-runner` o desempaquetado previo a BF16.
- Prototipado de modelos MoE de 35B en hardware alternativo: permite validar flujos de trabajo con un MoE grande sin depender de GPU, usando el chip Blackhole como plataforma de desarrollo.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre un chip Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`, `tensix-runner ce67aea`):

| Metrica | Valor |
|---|---|
| Chips | 1 |
| pp512 (tok/s) | 1.926,81 |
| tg128 d=0 (tok/s) | 73,79 |
| tg128 d=4096 (tok/s) | 71,62 |
| Decodificación sostenida (tok/s) | 80,12 |
| Potencia (W) | 63,7 |
| Energía (J/tok) | 0,796 |
| KL media frente a BF16 | 0,058006 (8.188 posiciones, inglés y coreano) |
| Coincidencia trazada vs. eager | 32/32 tokens greedy |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para NPU Tensix de Tenstorrent, no para GPU.
- GPU recomendadas: no disponible; la model card no documenta ejecución en GPU.
- Hardware objetivo: un chip Tenstorrent Blackhole `p300c` (TT-QuietBox 2), con 180 W TDP y 63,7 W medidos en decodificación.
- Tamaño en disco: 21,2 GB empaquetados (`text-bfp4-packed/`).
- Opciones de despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa; desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Latencia y throughput: 1.926,81 tok/s en prefill (pp512), 73,79 tok/s en tg128 con contexto vacío, 71,62 tok/s en tg128 con contexto de 4.096 tokens y 80,12 tok/s en decodificación sostenida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-Tensix-BFP4 | 35B totales / ~3B activos | No disponible | MIT | Tenstorrent Blackhole | Hugging Face (94 descargas) |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B totales / ~3B activos | No disponible | MIT | GPU (no especificado) | Hugging Face |
| Qwen3.5 (componentes heredados) | No disponible | No disponible | Apache 2.0 | GPU | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y hardware objetivo.

## Limitaciones y advertencias

- Solo texto: los pesos de visión y de Multi-Token Prediction se han omitido, y el drafting está desactivado. No es apto para tareas multimodales ni para decodificación especulativa.
- Idiomas limitados: únicamente inglés y coreano según los tags y la evaluación de KL; el rendimiento en otros idiomas no está documentado.
- Divergencia de cuantización: la KL media de 0,058 frente a BF16 implica una degradación medible, aunque pequeña, en la distribución de salida.
- Hardware específico: la ejecución nativa requiere NPU Tensix de Tenstorrent y `tensix-runner`; no hay documentación de despliegue en GPU, vLLM, llama.cpp u Ollama.
- Recuento de parámetros sin verificar: el tamaño de 35B/A3B proviene de la nomenclatura del modelo base, no de un recuento verificado en este repositorio.
- Licencia: MIT para el modelo, pero los componentes heredados de Qwen3.5 mantienen Apache 2.0 y Copyright 2026 Alibaba Cloud; es necesario revisar `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- Proyecto comunitario: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinación: no documentado en la información disponible.
- Contexto máximo: no disponible; las mediciones de tg128 d=4096 sugieren soporte de al menos 4.096 tokens, pero no se declara la longitud máxima.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-Tensix-BFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo
- Licencia upstream Qwen: `UPSTREAM_QWEN_LICENSE` en el repositorio del modelo

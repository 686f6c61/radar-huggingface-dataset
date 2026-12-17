# Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix

## Resumen
Llama-3.1-8B-Instruct-Tenstorrent-Tensix es una exportación cuantizada de meta-llama/Llama-3.1-8B-Instruct preparada por Xylolabs para ejecutarse en aceleradores NPU Tenstorrent Tensix (Blackhole, Wormhole). Se distribuye en dos variantes empaquetadas en tiles con formato block-floating-point: `bfp4-packed` (MLP gate/up en bfloat4_b, atención y MLP down y LM head en bfloat8_b, resto en bf16) y `bfp8-packed` (atención y MLP en bfloat8_b, resto en bf16).

El objetivo es ofrecer inferencia de un modelo Llama 3.1 de 8 000 millones de parámetros sobre hardware Tenstorrent con bajo consumo energético (91,2 W en un único chip Blackhole p300c) y soporte de paralelismo tensorial (TP2 y TP4). Requiere el runtime `tensix-runner` (commit `e4361257` o posterior) y `ttnn 0.83.0`. La ficha es relevante para desarrolladores que evalúan alternativas de despliegue de Llama 3.1 fuera de GPU convencionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado en block-floating-point empaquetado en tiles Tensix |
| Parámetros totales | 8 000 millones (modelo base Llama-3.1-8B-Instruct) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama 3.1 soporta 128 000 tokens, pero la card no lo confirma para esta exportación) |
| Tipos de cuantización | bfloat4_b, bfloat8_b, bf16 (block-floating-point empaquetado en tiles Tensix) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/` (tiles Tensix); se pueden desempaquetar a bf16 para Transformers |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Llama 3.1 8B Instruct de Meta: transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU. El entrenamiento original (número de tokens, composición del dataset, fases de alineación) no está documentado en esta ficha; se remite al modelo base.

La innovación de esta exportación es la cuantización block-floating-point con empaquetado en tiles Tensix, orientada a los motores de cómputo de las NPU Tenstorrent. El proceso de cuantización se realizó con GPTQ, según el repositorio `tensix-bfp-gptq` de Xylolabs. La variante `bfp4-packed` reporta una divergencia media KL de 0,02282 frente al modelo original, medida sobre 16 056 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). La variante `bfp8-packed` reduce esa divergencia a 0,00085. Los detalles completos están en `BENCHMARKS.md` del repositorio.

## Capacidades
- Generación de texto en ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés).
- Razonamiento y respuesta a instrucciones, heredados de Llama 3.1 8B Instruct.
- Generación de código y matemáticas básicas, según las capacidades del modelo base.
- Soporte de tool calling y function calling, heredado de Llama 3.1 Instruct.
- Capacidad de ejecución en NPU Tenstorrent con paralelismo tensorial (TP2, TP4) y trazado de kernels (`--kernels`).
- Modo de decodificación simple (plain decode) con `tensix-runner`; no se documentan modos de razonamiento extendido ni visión.
- No se documentan capacidades de audio ni multimodalidad.

## Casos de uso
- Despliegue en infraestructura Tenstorrent: ejecutar Llama 3.1 8B Instruct sobre Blackhole p300c o TT-QuietBox 2 sin depender de GPU NVIDIA, aprovechando el bajo consumo (91,2 W por chip en `bfp4-packed`).
- Servicio de chat de bajo consumo energético: la variante `bfp4-packed` en un solo chip ofrece 60,67 tok/s en tg128 y 1,325 J/tok, adecuada para entornos con restricciones de potencia.
- Escalado con paralelismo tensorial: con TP4 en `bfp4-packed` se alcanzan 114,31 tok/s en tg128 y 8 335 tok/s en pp512, útil para servir varios usuarios concurrentes en un nodo de cuatro chips.
- Evaluación de cuantización GPTQ en NPU: comparar `bfp4-packed` (KL 0,02282) frente a `bfp8-packed` (KL 0,00085) para decidir el equilibrio precisión/rendimiento en producción.
- Integración en pipelines de Transformers: desempaquetar los pesos a bf16 con `python -m tensix_bfp.packed unpack` para validar el modelo en entorno estándar antes de portarlo a Tenstorrent.
- Investigación en hardware alternativo: usar el modelo como referencia para medir eficiencia energética y throughput de NPU Tensix frente a GPU en tareas de generación de texto.
- Asistente multilingüe en los ocho idiomas soportados, con especial interés en español, hindi y tailandés, donde el modelo base mantiene cobertura.

## Benchmarks y rendimiento

Mediciones en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernels trazados, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3 689 | 60,67 | 57,86 | 91,2 | 1,325 |
| `bfp4-packed/` | 2 (TP2) | 3 630 | 83,80 | 80,26 | 148,3 | 1,420 |
| `bfp4-packed/` | 4 (TP4) | 8 335 | 114,31 | 102,41 | 245,8 | 2,019 |
| `bfp8-packed/` | 1 | 3 153 | 49,35 | 49,31 | 88,7 | 1,568 |
| `bfp8-packed/` | 2 (TP2) | 3 848 | 77,30 | 66,96 | 150,6 | 1 710 |

| Carpeta | Precisión | Tamaño (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | MLP gate/up `bfloat4_b`; atención, MLP down y LM head `bfloat8_b`; resto `bf16` | 7,163 | 0,02282 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto `bf16` | 9,535 | 0,00085 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2; también se mencionan Wormhole como familia Tensix).
- Tamaño en disco: 7,163 GB para `bfp4-packed` y 9,535 GB para `bfp8-packed`; el repo completo ocupa 15,6 GB.
- Configuraciones validadas: 1 chip, 2 chips (TP2) y 4 chips (TP4) para `bfp4-packed`; 1 y 2 chips para `bfp8-packed`.
- No se indica compatibilidad con GPU consumer (RTX 4090, etc.); el formato empaquetado está pensado para Tensix y requiere desempaquetado a bf16 para Transformers.
- Despliegue: `tensix-runner` (commit `e4361257` o posterior) con `ttnn 0.83.0`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Consumo: 91,2 W (1 chip, `bfp4-packed`), 148,3 W (TP2) y 245,8 W (TP4); eficiencia de 1,325 a 2,019 J/tok.
- Throughput: hasta 114,31 tok/s en tg128 con TP4 y 8 335 tok/s en pp512 con TP4 (`bfp4-packed`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Rendimiento documentado |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-Tenstorrent-Tensix (`bfp4-packed`) | 8B | no disponible | Llama 3.1 Community | NPU Tenstorrent Tensix | 60,67 tok/s (1 chip), 114,31 tok/s (TP4), KL 0,02282 |
| meta-llama/Llama-3.1-8B-Instruct (bf16) | 8B | 128 000 tokens (según modelo base) | Llama 3.1 Community | GPU/CPU | no disponible en esta ficha |
| Llama-3.1-8B-Instruct cuantizado en GGUF (Q4_K_M, referencia externa) | 8B | 128 000 tokens | Llama 3.1 Community | CPU/GPU consumer | no disponible en esta ficha |

La comparativa directa con otras exportaciones cuantizadas de Llama 3.1 8B no está documentada en la información proporcionada; los datos de la tabla para alternativas son referencia general y no provienen de la card.

## Limitaciones y advertencias
- La cuantización `bfp4-packed` introduce una divergencia media KL de 0,02282, notablemente superior a la de `bfp8-packed` (0,00085); puede degradar tareas sensibles a precisión.
- El modelo está acoplado al runtime `tensix-runner` y a `ttnn 0.83.0`; no es directamente utilizable en GPU o CPU sin desempaquetar a bf16.
- No se documenta la longitud de contexto efectiva de esta exportación; asumir 128 000 tokens sin verificación es arriesgado.
- La evaluación de la cuantización se realizó sobre 16 056 posiciones en inglés y coreano; no hay cobertura reportada para el resto de idiomas soportados.
- Licencia Llama 3.1 Community: restricciones de uso comercial y política de uso aceptable aplicables; es obligatorio citar el modelo base.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación heredado del modelo base Llama 3.1 8B Instruct, no mitigado por la cuantización.
- Solo se han publicado benchmarks de rendimiento en Blackhole p300c; no hay datos de latencia en otras configuraciones ni de concurrencia con batch mayor que 1.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `BENCHMARKS.md` en el repositorio del modelo
- Licencia: `LICENSE` y `USE_POLICY.md` en el repositorio del modelo

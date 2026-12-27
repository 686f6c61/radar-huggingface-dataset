# Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8

## Resumen
Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8 es una cuantificación de pesos del modelo base Qwen/Qwen3.5-4B-Base, adaptada específicamente para acceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole) mediante la pila de software `tt-metal`, `ttnn` y `tt-forge`. El objetivo no es servir como un modelo original, sino ofrecer los mismos pesos en formatos de bloque bfloat4_b y bfloat8_b para ejecutar inferencia text-to-text e image-text-to-text sobre hardware Tenstorrent sin necesidad de recalcular la cuantificación en cada despliegue.

El modelo subyacente Qwen3.5-4B-Base es una foundation model de Qwen con arquitectura híbrida que combina Gated Delta Networks y Mixture-of-Experts disperso, con soporte multilingüe ampliado a 201 idiomas y entrenamiento multimodal de fusión temprana. Esta versión cuantizada mantiene la licencia Apache 2.0 del modelo base y se distribuye como un repositorio de 9.3 GB en safetensors con carpetas separadas para cada precisión.

La relevancia actual radica en que permite ejecutar un modelo de 4B en hardware especializado no-GPU con un coste energético medido (0.764 J/tok en una configuración de 1 chip con bfloat4_b), lo que lo convierte en una opción para despliegues en edge, laboratorios con TT-QuietBox 2 y proyectos de soberanía tecnológica fuera del ecosistema CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid: Gated Delta Networks (DeltaNet) + sparse Mixture-of-Experts (según model card de Qwen3.5) |
| Parametros totales | No disponible (el alcance del recuento está sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` en bloque (block-floating-point) mediante GPTQ para tiles Tensix |
| Idiomas soportados | 201 (heredado de Qwen3.5; no se detalla desglose en la model card de Xylolabs) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; carpetas `bfp4-packed/` (5.476 GB packed) y `bfp8-packed/` (7.258 GB packed); el resto de tensores en BF16/FP32 |
| Modelo base | Qwen/Qwen3.5-4B-Base |
| Pipeline | image-text-to-text |
| Libreria | transformers; runner específico `tensix-runner` v0.2.0+ |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura híbrida de Qwen3.5: Gated Delta Networks (DeltaNet) para eficiencia secuencial combinadas con Mixture-of-Experts disperso para alto rendimiento. Según la model card del modelo base, el entrenamiento incluye fusión temprana de tokens multimodales, RL escalado a entornos de millones de agentes y una cobertura lingüística de 201 idiomas y dialectos. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni el uso concreto de RLHF/DPO en el modelo base.

La aportación específica de Xylolabs es la cuantificación con GPTQ (proyecto `tensix-bfp-gptq`) a formatos de bloque `bfloat4_b` y `bfloat8_b` compatibles con tiles Tensix. En `bfp4-packed/` se cuantizan Attention, MLP y DeltaNet a `bfloat4_b` salvo los parámetros `a`/`b` de DeltaNet, que quedan en `bfloat8_b`; el resto de tensores permanecen en BF16/FP32. En `bfp8-packed/` Attention, DeltaNet y MLP van en `bfloat8_b`. La fidelidad respecto al modelo BF16 se evalúa con divergencia KL sobre 8.188 posiciones de texto en inglés y coreano: 0.03398 para `bfp4-packed/` y 0.00072 para `bfp8-packed/`.

## Capacidades
- Generación de texto en inglés y coreano como mínimo evaluado, con cobertura declarada de 201 idiomas según Qwen3.5.
- Comprensión multimodal image-text-to-text declarada en el pipeline y etiquetada en el repositorio.
- Razonamiento, código, matemáticas y agentes heredados de Qwen3.5-Base, con soporte de RL multiagente según la model card del modelo base.
- Modo de razonamiento con etiquetas think (documentado en la model card del modelo base).
- Capacidad de fine-tuning: los tokens de control del chat template se entrenaron para permitir PEFT tipo LoRA sin reentrenar embeddings.
- Decodificación greedy equivalente a Transformers: coincidencia 32/32 en TP2/TP4 y 1 chip `bfp4-packed`, 31+1/32 en 1 chip `bfp8-packed`, con PCC mínimo por capa >= 0.999962.
- Soporte multi-chip con Tensor Parallelism 2 y 4 sobre Blackhole con `FABRIC_1D_RING`.
- Compatibilidad con `tensix-runner` v0.2.0 y con la biblioteca `tensix_bfp` para desempaquetar tiles a BF16.

## Casos de uso
- Inferencia local en TT-QuietBox 2: ejecutar el modelo cuantizado en 1, 2 o 4 chips Blackhole p300c con 180 W TDP por chip, aprovechando el bajo consumo medido (72,5 W a 95,1 tok/s en `bfp4-packed` con 1 chip).
- Despliegue en edge industrial sin CUDA: usar `tensix-runner` en entornos con aceleradores Tenstorrent para tareas de generación de texto con requisitos de eficiencia energética (0,764 J/tok).
- Investigación en eficiencia energética de LLM: comparar `bfp4-packed` frente a `bfp8-packed` midiendo trade-off entre KL (0,03398 vs 0,00072) y throughput.
- Prototipado de asistentes de código en hardware no-NVIDIA: la fidelidad greedy 32/32 frente a Transformers permite usar el modelo como sustituto en flujos de desarrollo sin GPU.
- Base para fine-tuning LoRA: al conservar tokens de control del chat template, se puede especializar en PEFT sin tocar embeddings.
- Análisis de textos en inglés y coreano: la evaluación KL cubre 8.188 posiciones en ambos idiomas, y el modelo soporta multilingüismo amplio.
- Servicio de descripción de imágenes en entornos restringidos: el pipeline declarado image-text-to-text permite prototipar tareas de visión-lenguaje en hardware Tenstorrent.

## Benchmarks y rendimiento
Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, batch 1, text decode trazado, MTP off, ttnn 0.83.0):

| Folder | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.666,29 | 70,47 | 87,13 | 95,10 | 72,5 | 0,764 |
| `bfp4-packed/` | 2 | 3.908,79 | 116,80 | 115,53 | 127,38 | 117,2 | 0,920 |
| `bfp4-packed/` | 4 | 5.439,18 | 159,89 | 155,81 | 177,85 | 212,4 | 1,194 |
| `bfp8-packed/` | 1 | 3.022,34 | 69,03 | 67,80 | 69,34 | 73,2 | 1,056 |
| `bfp8-packed/` | 2 | 4.787,49 | 100,29 | 98,40 | 109,26 | 128,1 | 1,173 |
| `bfp8-packed/` | 4 | 4.614,22 | 139,96 | 135,85 | 153,21 | 227,9 | 1,488 |

Fidelidad frente a BF16 (KL media sobre 8.188 posiciones en inglés y coreano):

| Folder | Mean KL to BF16 |
|---|---:|
| `bfp4-packed/` | 0,03398 |
| `bfp8-packed/` | 0,00072 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible. Los datos de la tabla son de rendimiento y fidelidad, no de calidad de tareas.

## Requisitos de hardware
- Hardware objetivo: Tenstorrent Blackhole (TT-QuietBox 2) y, según tags, arquitecturas Tensix en general (Wormhole).
- VRAM: no aplica en el sentido CUDA; el despliegue es en memoria on-chip/DRAM de los chips Tenstorrent.
- Tamaño de pesos en disco: 5,476 GB para `bfp4-packed/` y 7,258 GB para `bfp8-packed/`, ambos empaquetados.
- Recomendación de cómputo: 1 chip para prototipado (95 tok/s en `bfp4-packed`), 4 chips para mayor rendimiento (177,85 tok/s steady en `bfp4-packed`).
- Despliegue con `tensix-runner` v0.2.0 o superior; soporte de TP2 y TP4 con `FABRIC_1D_RING`.
- No cabe en GPU consumer: el formato de tile `bfloat4_b`/`bfloat8_b` está ligado a Tensix y no es un GGUF ejecutable en RTX 4090.
- Desempaquetado a BF16 con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq` para otros backends.
- Latencia implícita en tg128: 70,47 tok/s en 1 chip `bfp4-packed` frente a 159,89 tok/s en 4 chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo | Rendimiento comparado |
|---|---:|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8 | No disponible | No disponible | bfloat4_b/bfloat8_b GPTQ | Apache 2.0 | Tenstorrent Tensix | 95,10 tok/s steady (1 chip bfp4); KL 0,03398 |
| Qwen/Qwen3.5-4B-Base (BF16) | No disponible | No disponible | Sin cuantizar | Apache 2.0 | GPU/CPU con transformers, vLLM, SGLang | Referencia de fidelidad; throughput no comparable |
| `bfp8-packed` de este repo | No disponible | No disponible | bfloat8_b GPTQ | Apache 2.0 | Tenstorrent Tensix | 69,34 tok/s steady (1 chip bfp8); KL 0,00072 |

No se dispone de datos de otros modelos cuantizados para Tensix en la información proporcionada.

## Limitaciones y advertencias
- Es una cuantización de bloque específica para Tensix; fuera de `tensix-runner` o del desempaquetado a BF16 no es ejecutable directamente en vLLM, SGLang o llama.cpp.
- La cuantización a `bfloat4_b` introduce una divergencia KL de 0,03398 frente al BF16, frente a 0,00072 de `bfloat8_b`; para tareas sensibles a precisión se recomienda `bfp4` solo tras validación.
- El pipeline declarado es image-text-to-text, pero las mediciones de rendimiento y KL son sobre texto (inglés y coreano); no hay evaluación multimodal publicada.
- El modelo base es pre-trained only, pensado para fine-tuning e in-context learning, no para interacción directa según Qwen; su uso en chat requiere aplicar el chat template.
- Riesgo de alucinación no cuantificado en la información proporcionada: no hay benchmarks de verdad factual.
- Idiomas: aunque Qwen3.5 declara 201 idiomas, la evaluación KL de esta cuantización cubre solo inglés y coreano; en otros idiomas la fidelidad tras cuantización no está verificada.
- Licencia Apache 2.0 heredada; el repositorio incluye `LICENSE` y `NOTICE` con cambios, y aclara que no está afiliado a Tenstorrent Inc.
- Restricciones de hardware: no se ha validado en Wormhole en la información disponible; los tests son sobre Blackhole p300c.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tensix-BFP8
- Modelo base Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Runner `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Proyecto de cuantificación `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-tenstorrent-tensix/
- Chat oficial Qwen: https://chat.qwen.ai
- BENCHMARKS.md del repositorio: ./BENCHMARKS.md (referenciado en la model card)

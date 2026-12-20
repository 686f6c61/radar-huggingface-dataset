# Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8

## Resumen

Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8 es una cuantización comunitaria del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs y adaptada específicamente para aceleradores Tenstorrent Tensix (arquitectura Blackhole/Wormhole). El modelo original es un modelo de lenguaje causal multimodal de 4B parámetros desarrollado por Alibaba Qwen, con arquitectura híbrida que combina Gated Delta Networks y Mixture-of-Experts disperso, entrenado con fusión temprana de tokens multimodales y cobertura de 201 idiomas.

Esta versión concreta redistribuye los pesos en dos carpetas con formatos de bloque flotante propietarios de Tenstorrent: `bfloat4_b` (4 bits) y `bfloat8_b` (8 bits), empaquetados en tiles Tensix. El objetivo es ejecutar el modelo sobre hardware Tenstorrent (TT-QuietBox 2, Blackhole p300c) mediante el runtime `tensix-runner`, ofreciendo una alternativa de inferencia de bajo consumo energético (72-228 W según configuración) frente a GPUs convencionales.

Es relevante porque demuestra la viabilidad de cuantizar modelos multimodales modernos a formatos de bloque propietarios para aceleradores no-GPU, con métricas de fidelidad publicadas (KL medio de 0,00072 en bfp8 y 0,03398 en bfp4 frente a BF16) y datos de rendimiento reales en 1, 2 y 4 chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated Delta Networks y Mixture-of-Experts disperso; fusión temprana visión-lenguaje |
| Parametros totales | 4B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (4 bits) y `bfloat8_b` (8 bits) en tiles Tensix; resto en BF16/FP32 |
| Idiomas soportados | 201 idiomas y dialectos (según model card del modelo base); evaluación KL sobre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B-Base emplea una arquitectura híbrida que combina Gated Delta Networks (mecanismo de atención lineal con compuertas) con capas de Mixture-of-Experts disperso, lo que reduce el coste computacional en inferencia manteniendo capacidad de representación. Incorpora además fusión temprana de tokens multimodales (visión y texto) durante el entrenamiento, lo que permite paridad con modelos Qwen3 de solo texto y supera a Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual. El entrenamiento incluye RL escalado a entornos multi-agente y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto a entrenamiento solo de texto.

La cuantización de Xylolabs aplica GPTQ con formatos de bloque flotante específicos de Tensix: en `bfp4-packed`, atención, MLP y DeltaNet usan `bfloat4_b` (excepto los tensores `a`/`b` de DeltaNet, que quedan en `bfloat8_b`), mientras que el resto de tensores permanecen en BF16/FP32; en `bfp8-packed`, atención, DeltaNet y MLP usan `bfloat8_b`. Los pesos se empaquetan en tiles Tensix y requieren el runtime `tensix-runner` o desempaquetado previo con `tensix_bfp.packed unpack`.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Comprensión visual: el modelo base integra visión mediante fusión temprana de tokens.
- Razonamiento, código, matemáticas y tareas de agentes (según benchmarks del modelo base).
- Soporte multilingüe amplio: 201 idiomas y dialectos.
- Tokens de control (`<|im_start|>`, `<|im_end|>`) entrenados para permitir LoRA/PEFT eficiente con la plantilla de chat oficial.
- No es un modelo de chat por defecto: es un modelo base preentrenado, pensado para fine-tuning, in-context learning e investigación.
- Soporte de tool calling y agentes multi-paso: no disponible en la información proporcionada para esta versión cuantizada.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue en TT-QuietBox 2 (Blackhole p300c) usando `tensix-runner`, con decodificación greedy que reproduce la salida de Transformers en 32/32 posiciones (TP2/TP4 y 1 chip bfp4) y 31+1/32 en 1 chip bfp8.
- Investigación en cuantización de bajo bit: comparación directa entre `bfloat4_b` y `bfloat8_b` con métricas KL publicadas (0,03398 y 0,00072 respectivamente sobre 8.188 posiciones de inglés y coreano), útil para estudiar el impacto de formatos de bloque flotante en modelos híbridos MoE.
- Fine-tuning con LoRA/PEFT: el modelo base incluye tokens de control entrenados para PEFT eficiente, lo que permite adaptar el modelo a dominios específicos sin reentrenar embeddings pese al vocabulario amplio de Qwen3.5.
- Experimentos de in-context learning: el modelo base preentrenado es adecuado para evaluar few-shot prompting y capacidades emergentes sin sesgo de RLHF.
- Despliegue de bajo consumo energético: con 72,5 W en 1 chip bfp4 (0,764 J/token) y 212,4 W en 4 chips, encaja en escenarios con restricciones térmicas o de potencia donde una GPU no es viable.
- Evaluación comparativa de hardware: los datos de pp512, tg128 y d4096 en 1, 2 y 4 chips permiten caracterizar escalado de throughput y latencia en topologías `FABRIC_1D_RING`.
- Prototipado multimodal: al ser un modelo `image-text-to-text`, puede usarse para experimentos de comprensión visual tras desempaquetar los tiles a BF16.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, relojes de stock, batch 1, decodificación de texto trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.666,29 | 70,47 | 87,13 | 95,10 | 72,5 | 0,764 |
| `bfp4-packed/` | 2 | 3.908,79 | 116,80 | 115,53 | 127,38 | 117,2 | 0,920 |
| `bfp4-packed/` | 4 | 5.439,18 | 159,89 | 155,81 | 177,85 | 212,4 | 1,194 |
| `bfp8-packed/` | 1 | 3.022,34 | 69,03 | 67,80 | 69,34 | 73,2 | 1,056 |
| `bfp8-packed/` | 2 | 4.787,49 | 100,29 | 98,40 | 109,26 | 128,1 | 1,173 |
| `bfp8-packed/` | 4 | 4.614,22 | 139,96 | 135,85 | 153,21 | 227,9 | 1,488 |

Fidelidad de cuantización (KL medio frente a BF16 sobre 8.188 posiciones de inglés y coreano):

| Carpeta | Formato | Tamaño empaquetado (GB) | KL medio vs BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atención, MLP y DeltaNet (salvo `a`/`b`) en `bfloat4_b`; `a`/`b` en `bfloat8_b`; resto BF16/FP32 | 5,476 | 0,03398 |
| `bfp8-packed/` | Atención, DeltaNet y MLP en `bfloat8_b`; resto BF16/FP32 | 7,258 | 0,00072 |

Coincidencia con Transformers en decodificación greedy: 32/32 en TP2/TP4 y 1 chip `bfp4-packed`; 31+1/32 en 1 chip `bfp8-packed` (PCC mínimo por capa ≥ 0,999962).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta versión cuantizada.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para aceleradores Tenstorrent Tensix, no para GPUs con VRAM convencional.
- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2), en configuraciones de 1, 2 o 4 chips con topología `FABRIC_1D_RING` para TP2/TP4.
- Consumo: 72,5 W (1 chip bfp4) hasta 227,9 W (4 chips bfp8).
- Tamaño en disco: 5,476 GB (`bfp4-packed`) y 7,258 GB (`bfp8-packed`); repositorio total de 9,3 GB.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) con `ttnn 0.83.0`; desempaquetado opcional a BF16 con `python -m tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- GPU consumer: no disponible; no se documenta ejecución en GPUs.
- Throughput y latencia: ver tabla de benchmarks (tg128 de 69,03 a 159,89 tokens/s según formato y número de chips).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8 | 4B (sin verificar) | no disponible | Tiles Tensix bfp4/bfp8 | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | safetensors Transformers | Apache 2.0 | GPU/CPU (Transformers, vLLM, SGLang) |
| Otras cuantizaciones comunitarias de Qwen3.5-4B (GGUF, AWQ, GPTQ) | 4B | no disponible | GGUF/AWQ/GPTQ | Apache 2.0 | GPU/CPU |

La diferencia clave frente al modelo base y sus cuantizaciones estándar es el backend: esta versión solo es ejecutable en hardware Tenstorrent mediante `tensix-runner`, mientras que el modelo base y las cuantizaciones GGUF/AWQ/GPTQ se despliegan en ecosistemas GPU/CPU convencionales. No se dispone de datos comparativos de benchmarks de tareas frente a esas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base preentrenado, no un modelo de chat: el autor del modelo original indica que no está pensado para interacción directa, sino para fine-tuning e investigación.
- Dependencia total del ecosistema Tenstorrent: requiere `tensix-runner`, `ttnn 0.83.0` y hardware Blackhole/Wormhole; no es ejecutable en GPUs sin desempaquetado y conversión.
- La cuantización `bfloat4_b` introduce una divergencia KL media de 0,03398 frente a BF16, notablemente superior a la de `bfloat8_b` (0,00072); en 1 chip `bfp8-packed` la coincidencia greedy con Transformers es 31+1/32, no perfecta.
- El recuento de parámetros de 4B proviene del nombre del modelo base y está marcado como no verificado.
- No se documentan sesgos específicos, riesgos de alucinación ni limitaciones de contexto para esta versión; deben asumirse los del modelo base Qwen3.5-4B-Base.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente: no está afiliado ni respaldado por Tenstorrent Inc.
- Las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.; su mención no implica patrocinio.
- Los datos de rendimiento corresponden a configuraciones concretas (batch 1, MTP desactivado, relojes de stock); variaciones de entorno pueden alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai

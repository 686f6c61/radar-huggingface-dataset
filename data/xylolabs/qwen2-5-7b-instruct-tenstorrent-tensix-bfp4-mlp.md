# Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP es una cuantización en block floating point (BFP) de Qwen2.5-7B-Instruct, empaquetada en tiles Tensix con formato `bfloat4_b` para las capas MLP y `bfloat8_b` para la atención (el resto permanece en bf16). Está desarrollada por Xylolabs y orientada a NPUs de Tenstorrent (Wormhole y Blackhole) mediante la pila tt-metal/ttnn y el runtime tensix-runner. El objetivo es reducir el peso empaquetado del modelo a 6,269 GB (frente a 9,121 GB de la variante BFP8) manteniendo una fidelidad respecto a BF16 de KL media 0,0470 sobre 16.104 posiciones en texto inglés y coreano.

Es relevante para desarrolladores e investigadores que trabajan con hardware Tenstorrent, ya que permite ejecutar una versión instructiva de 7B de parámetros con cuantización de precisión mixta (4 bits por bloque en MLP, 8 bits en atención) a través de `tensix-runner`, con métricas de rendimiento y energía publicadas para Blackhole p300c en configuraciones de 1, 2 y 4 chips. La licencia Apache 2.0 coincide con la del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-7B-Instruct cuantizado en tiles Tensix; precisión mixta BFP) |
| Parámetros totales | no disponible (el recuento de la ficha no está verificado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `bfloat4_b` (MLP) + `bfloat8_b` (atención) + bf16 (resto) en BFP4; `bfloat8_b` (atención y MLP) + bf16 (resto) en BFP8; unpack a BF16 mediante tensix-bfp-gptq |
| Idiomas soportados | en (la evaluación de KL incluye texto inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetados en tiles Tensix dentro de carpetas `bfp4-packed/` y `bfp8-packed/` |

## Arquitectura y entrenamiento

La base es Qwen/Qwen2.5-7B-Instruct, un transformer de tipo instructivo. Xylolabs aplica una cuantización block floating point (BFP) con precisión por tipo de operación: en la variante BFP4, las capas MLP usan `bfloat4_b`, la atención usa `bfloat8_b` y el resto se conserva en bf16; en la variante BFP8, atención y MLP usan `bfloat8_b`. Los pesos se empaquetan en tiles Tensix con una precisión por carpeta y se ejecutan sobre NPUs Tenstorrent mediante tensix-runner, tensix-kernels y TT-NN.

La degradación frente al BF16 se mide como KL media sobre 16.104 posiciones de WikiText-2 (test) y Wikipedia en coreano: 0,0470 para BFP4 y 0,00158 para BFP8. Los resultados publicados indican que con decodificación greedy-32 se obtiene coincidencia con transformers de 31+1/32 en BFP4 (1, 2 y 4 chips) y 32/32 en BFP8 (1, 2 y 4 chips), con PCC mínimo por capa ≥ 0,999813. No se publican detalles sobre procesos de RLHF, DPO ni composición del dataset de cuantización.

## Capacidades

- Generación de texto en inglés, heredada de Qwen2.5-7B-Instruct.
- Ejecución en NPUs Tenstorrent (Blackhole p300c; el autor menciona también Wormhole) mediante `tensix-runner`.
- Precisión mixta configurable por carpeta (`bfp4-packed/` o `bfp8-packed/`) para equilibrar memoria y fidelidad.
- Desempaquetado a BF16 con `tensix-bfp-gptq` para inspección o reempaquetado.
- Integración con `tensix-kernels` (versión v0.4.0) y TT-NN 0.83.0; ejecución de kernels compilados la primera vez.
- Soporte de trazas en la ejecución (`--trace --kernels tensix-kernels`) para inspección.
- No se documentan en la ficha capacidades de tool calling, agentes, visión, audio o modo thinking.

## Casos de uso

- Inferencia en NPUs Tenstorrent: ejecutar Qwen2.5-7B-Instruct en Blackhole p300c con 1, 2 o 4 chips usando `bfp4-packed/`, aprovechando el bajo consumo (75,6 W en 1 chip) y el throughput sostenido declarado (57,98 tok/s, 79,50 tok/s y 102,11 tok/s respectivamente).
- Servicio de baja memoria: desplegar la variante BFP4 (6,269 GB empaquetados) en entornos con presupuesto de memoria reducido, aceptando la penalización de KL 0,0470 frente a BF16.
- Aplicaciones sensibles a fidelidad: usar `bfp8-packed/` (9,121 GB, KL 0,00158) cuando la calidad sea prioritaria sobre el ahorro de memoria.
- Desempaquetado e inspección: emplear `tensix-bfp-gptq` para convertir a BF16 y validar pesos, PCC por capa o preparar otras variantes.
- Despliegue multichip en infraestructura Tenstorrent: escalar a 2 o 4 chips para maximizar el prefill (6.781,93 y 9.213,78 tok/s en BFP4 con pp512).
- Integración en entornos de desarrollo con agentes: seguir el quickstart para agentes de la model card y ejecutar el modelo mediante `tensix-runner` en un flujo reproducible.

## Benchmarks y rendimiento

No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos publicados son de fidelidad numérica y rendimiento en Blackhole p300c (180 W TDP, batch 1, decodificación trazada simple con MTP off):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| `bfp4-packed/` | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| `bfp4-packed/` | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| `bfp8-packed/` | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| `bfp8-packed/` | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

Fidelidad: KL media 0,0470 (BFP4) y 0,00158 (BFP8) sobre 16.104 posiciones. Coincidencia greedy-32 con transformers: 31+1/32 en BFP4 (1c, 2c, 4c) y 32/32 en BFP8 (1c, 2c, 4c); PCC mínimo por capa ≥ 0,999813.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole, p. ej. TT-QuietBox 2; también Wormhole). No es un formato diseñado para GPU consumer.
- Memoria de pesos empaquetados: 6,269 GB para BFP4 y 9,121 GB para BFP8.
- Tamaño del repositorio: 13,2 GB (incluye ambas carpetas y archivos asociados).
- Configuraciones soportadas: ejecución en 1, 2 o 4 chips Blackhole p300c (180 W TDP).
- VRAM GPU recomendada: no aplica; el modelo está empaquetado en tiles Tensix. La variante BF16 obtenida mediante unpack requeriría memoria equivalente a un 7B en BF16, aunque no se proporciona cifra específica.
- Despliegue: `tensix-runner` con `tensix-kernels` v0.4.0 y TT-NN 0.83.0; nombre corto en oTensix `qwen2.5:7b`.
- Latencia y throughput: recogidos en la tabla de benchmarks (pp512, tg128, d4096, sustained tg, potencia y energía).
- Nota: la primera ejecución compila kernels y es más lenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma objetivo | Rendimiento declarado |
|---|---|---|---|---|---|---|
| Xylolabs BFP4 (este) | 7B (base Qwen2.5-7B-Instruct) | no disponible | bfloat4_b MLP + bfloat8_b atención + bf16 | Apache 2.0 | Tenstorrent Blackhole/Wormhole | KL 0,0470; 57,98 tok/s sostenido a 1 chip; 1,305 J/tok |
| Xylolabs BFP8 | 7B (base Qwen2.5-7B-Instruct) | no disponible | bfloat8_b atención y MLP + bf16 | Apache 2.0 | Tenstorrent Blackhole/Wormhole | KL 0,00158; 44,11 tok/s sostenido a 1 chip; 1,542 J/tok |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | no disponible | bf16 (original) | Apache 2.0 | GPU/CPU estándar | no disponible en esta información |

La comparativa con alternativas de la comunidad para Tenstorrent (otras cuantizaciones o modelos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está documentado para inglés (`language: [en]`), aunque la evaluación de KL incluyó texto coreano.
- La variante BFP4 introduce una degradación de fidelidad medible (KL media 0,0470) frente a BF16; no se han publicado evaluaciones de calidad intrínseca (MMLU, HumanEval, GSM8K) para cuantificar el impacto en tareas.
- El recuento de parámetros no está verificado en la ficha; no se debe inferir VRAM a partir de él.
- Formato específico para Tenstorrent Tensix: no es directamente ejecutable en GPU/CPU estándar sin desempaquetado previo.
- La primera ejecución requiere compilación de kernels, con mayor latencia inicial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0: uso comercial permitido, siempre que se respeten los términos de la licencia y se conserven las notas de modificación (NOTICE).
- Los benchmarks publicados se limitan al hardware y versiones de software indicados (Blackhole p300c, TT-NN 0.83.0, tensix-runner y tensix-kernels de diciembre de 2026); los resultados pueden variar con otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- Benchmarks: BENCHMARKS.md en el repositorio del modelo

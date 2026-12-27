# Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8

## Resumen

Llama-3.1-8B-Instruct-Tensix-BFP8 es una exportación cuantizada de meta-llama/Llama-3.1-8B-Instruct en formato block-floating-point (BFP) empaquetado en tiles, desarrollada por Xylolabs para aceleradores Tenstorrent Tensix (NPUs Wormhole y Blackhole). El modelo mantiene la arquitectura y las capacidades del Llama 3.1 8B Instruct original, pero reorganiza y comprime los pesos en bloques con formato `bfloat8_b` y, opcionalmente, `bfloat4_b`, de modo que el runtime `tt-metal`/`ttnn` pueda ejecutarlos de forma eficiente sobre la malla de núcleos Tensix.

El repositorio ofrece dos carpetas de pesos: `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en `bf16`, 9,535 GB) y `bfp4-packed/` (MLP gate/up en `bfloat4_b`, atención, MLP down y LM head en `bfloat8_b`, resto en `bf16`, 7,163 GB). La variante BFP8 presenta una divergencia media de KL de 0,00085 frente al modelo original, y la BFP4 de 0,02282, medidas sobre 16.056 posiciones en inglés y coreano.

Es relevante porque permite desplegar un modelo de 8B parámetros con licencia Llama 3.1 sobre hardware Tenstorrent de consumo profesional (TT-QuietBox 2), con rendimientos medidos de hasta 114,31 tokens/s en decodificación con 4 chips en TP4, algo que hasta ahora exigía GPUs NVIDIA o AMD. Está pensado para desarrolladores que trabajan con `tensix-runner` (v0.2.0 o superior) y quieren inferencia local sobre NPUs Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos en block-floating-point empaquetados en tiles |
| Parametros totales | 8B (modelo base Llama 3.1 8B Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (heredada de Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | `bfloat8_b`, `bfloat4_b`, `bf16` (BLOCK-FLOATING-POINT) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | safetensors empaquetados (carpetas `bfp8-packed/` y `bfp4-packed/`); convertible a `bf16` para Transformers |

## Arquitectura y entrenamiento

El modelo es una exportación cuantizada del Llama 3.1 8B Instruct de Meta, por lo que conserva su arquitectura transformer decoder-only con atención por grupos (GQA), RoPE, capas MLP SwiGLU y el mismo vocabulario. La cuantización se realiza en formato block-floating-point (BFP), que agrupa pesos en bloques y comparte un exponente por bloque, manteniendo mantisas de 8 o 4 bits. Los pesos se empaquetan en tiles compatibles con la unidad de cómputo Tensix, de forma que el runtime `ttnn` puede consumirlos sin reordenamientos en tiempo de ejecución.

No hay entrenamiento adicional por parte de Xylolabs: se parte del modelo ya instruido de Meta (que incluyó pretraining sobre ~15 billones de tokens, SFT y RLHF/DPO, según la documentación pública de Llama 3.1) y se aplica un proceso de cuantización post-entrenamiento, presumiblemente de tipo GPTQ según el nombre del repositorio `tensix-bfp-gptq`. La innovación técnica reside en el formato BFP empaquetado y en el runtime `tensix-runner`, que permite ejecutar el modelo con kernel tracing y paralelismo tensorial entre chips (TP2, TP4).

## Capacidades

- Generación de texto en ocho idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Razonamiento y matemáticas de nivel intermedio, heredados del Llama 3.1 8B Instruct.
- Generación de código y comprensión de instrucciones técnicas.
- Soporte de tool calling y function calling (propio del formato de chat de Llama 3.1 Instruct).
- Capacidad de agentes y razonamiento multi-paso mediante diálogo estructurado con roles system/user/assistant.
- Contexto largo de hasta 128K tokens para resúmenes y conversaciones extensas.
- Empaquetado optimizado para NPUs Tenstorrent Tensix con `tt-metall`, `ttnn` y `tt-forge`.
- Conversión a `bf16` para uso en Transformers mediante la utilidad `python -m tensix_bfp.packed unpack`.

## Casos de uso

- Inferencia local sobre TT-QuietBox 2: desplegar Llama 3.1 8B Instruct en un equipo con 1 a 4 chips Blackhole p300c usando `tensix-runner`, con throughput medido de 60,67 tokens/s en un chip y 114,31 tokens/s en cuatro, sin depender de GPUs NVIDIA.
- Atención al cliente multilingüe: el modelo cubre ocho idiomas y 128K de contexto, lo que permite gestionar conversaciones multi-turno extensas con historial largo y documentación adjunta en español, inglés o alemán.
- Asistentes de código en red local: el soporte de tool calling permite integrar el modelo en flujos agénticos que llaman a herramientas de edición y ejecución, con la ventaja de correr sobre NPU de bajo consumo (92 W en un chip).
- Resumen y análisis de documentos largos: el contexto de 128K tokens permite procesar informes extensos, contratos o artículos completos en una sola pasada, adecuado para entornos con privacidad de datos que no quieren enviar contenido a APIs externas.
- Prototipado de aplicaciones sobre hardware Tenstorrent: estudios y equipos que investigan el stack `tt-metal`/`ttnn` pueden usar esta exportación como referencia de cuantización BFP y medir el impacto de KL y throughput en Blackhole y Wormhole.
- Evaluación comparativa de cuantización: las carpetas `bfp8-packed` y `bfp4-packed` permiten comparar degradación (KL 0,00085 frente a 0,02282) y ahorro de memoria (9,535 GB frente a 7,163 GB) en aplicaciones reales sin reentrenar.

## Benchmarks y rendimiento

Estos son los benchmarks de rendimiento publicados en la model card, medidos en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, kernel tracing activado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.689 | 60,67 | 57,86 | 91,2 | 1,325 |
| `bfp4-packed/` | 2 (TP2) | 3.630 | 83,80 | 80,26 | 148,3 | 1,420 |
| `bfp4-packed/` | 4 (TP4) | 8.335 | 114,31 | 102,41 | 245,8 | 2,019 |
| `bfp8-packed/` | 1 | 3.153 | 49,35 | 49,31 | 88,7 | 1,568 |
| `bfp8-packed/` | 2 (TP2) | 3.848 | 77,30 | 66,96 | 150,6 | 1,710 |
| `bfp8-packed/` | 4 (TP4) | 7.035 | 104,48 | 94,34 | 246,9 | 2,242 |

Métricas de fidelidad de cuantización frente al modelo original (KL sobre 16.056 posiciones de WikiText-2 y Wikipedia en coreano):

| Carpeta | Tamaño | KL medio |
|---|---:|---:|
| `bfp4-packed/` | 7,163 GB | 0,02282 |
| `bfp8-packed/` | 9,535 GB | 0,00085 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/NPU: no aplica VRAM; el modelo se ejecuta sobre Tenstorrent Tensix (Wormhole o Blackhole). Tamaño de pesos empaquetados: 7,163 GB (`bfp4-packed`) y 9,535 GB (`bfp8-packed`), más buffers de activaciones y KV cache.
- GPU recomendadas: no aplica; el formato BFP empaquetado está pensado para `tt-metal`/`ttnn` y no para CUDA. Para ejecutarlo en GPU habría que descomprimir a `bf16` (requiere ~16 GB de VRAM para el modelo más buffers) y usar un runtime como vLLM o llama.cpp.
- ¿Cabe en GPU de consumo? Una vez descomprimido a `bf16`, el modelo de 8B ocupa ~16 GB, por lo que es viable en GPUs de 24 GB (RTX 4090, RTX 3090). En su formato nativo BFP está diseñado para NPUs Tensix, no para GPUs de consumo.
- Despliegue: `tensix-runner` (v0.2.0 o superior) sobre Tenstorrent Wormhole o Blackhole; conversión a Transformers mediante `python -m tensix_bfp.packed unpack` desde el repositorio `XylolabsInc/tensix-bfp-gptq`. Soporta paralelismo tensorial TP2 y TP4.
- Latencia y throughput: según la tabla anterior, 49,35 a 60,67 tokens/s en un chip según variante, hasta 114,31 tokens/s con TP4; prompt processing (pp512) entre 3.153 y 8.335 tokens/s. Consumo entre 88,7 y 246,9 W según número de chips y variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct-Tensix-BFP8 | 8B | 128K | Tenstorrent Tensix (Blackhole/Wormhole) | Llama 3.1 | Hugging Face, 45 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | GPU NVIDIA/AMD/Apple | Llama 3.1 | Hugging Face, ampliamente usado |
| Xylolabs Llama-3.1-8B-Instruct-Tenstorrent-Tensix | 8B | 128K | Tenstorrent Tensix | Llama 3.1 | Hugging Face (referenciado en la model card) |
| Llama 3.1 8B Instruct cuantizado en GGUF (Q4_K_M) | 8B | 128K | CPU, GPU de consumo, Apple Silicon | Llama 3.1 | Amplia disponibilidad en Hugging Face |

La diferencia clave frente al original es el formato BFP empaquetado para NPUs Tensix, que no es directamente compatible con runtimes de GPU/CPU. Frente a cuantizaciones GGUF o GPTQ convencionales, el modelo de Xylolabs está optimizado para un stack propietario (`tt-metal`, `ttnn`, `tensix-runner`), lo que limita su portabilidad pero ofrece el mejor rendimiento sobre hardware Tensix y consumo energético medido.

## Limitaciones y advertencias

- Sesgos: al derivar del Llama 3.1 8B Instruct hereda los sesgos de su pretraining y de los datos curados por Meta.
- Alucinación: el modelo es de 8B parámetros y presenta una propensión a alucinación típica de modelos de su escala; no se debe usar como fuente de verdad sin verificación.
- Idiomas: los ocho idiomas declarados no tienen igual calidad; el inglés es el más robusto y los idiomas de menor representación (hindi, tailandés) pueden mostrar menores prestaciones.
- Licencia: Llama 3.1 Community License y Acceptable Use Policy; el uso comercial está permitido con las restricciones de la licencia (notificar, incluir avisos, respetar políticas de uso). Requiere además cumplir las condiciones de redistribución de deriva.
- Dependencia de software: el formato BFP empaquetado solo funciona con `tensix-runner` v0.2.0 o superior y con `tt-metal`/`ttnn`; los cambios en versiones de estos runtimes pueden romper la compatibilidad.
- Degradación de la cuantización BFP4: la variante `bfp4-packed` tiene una divergencia KL de 0,02282, sensiblemente mayor que la BFP8 (0,00085), lo que puede notarse en tareas sensibles a la fidelidad de la salida.
- Estado del proyecto: es un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc. No se garantiza soporte a largo plazo.
- Baja adopción: 45 descargas y 1 like en el momento de redactar la ficha; documentación disponible limitada a la model card y a los repositorios enlazados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo zoo y guía de ejecución: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark completo: BENCHMARKS.md en el repositorio del modelo (https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tensix-BFP8/blob/main/BENCHMARKS.md)
- Referencia a Llama 3.1 Community License y Acceptable Use Policy: incluidos en el repositorio del modelo (LICENSE, USE_POLICY.md, NOTICE)

# Xylolabs/LFM3-1.7B-Tenstorrent-Tensix

## Resumen

LFM3-1.7B-Tenstorrent-Tensix es una exportación cuantizada del modelo LiquidAI/LFM3-1.7B, realizada por Xylolabs, destinada a ejecutarse en aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El paquete incluye dos variantes de cuantización en formato BFP: BFP8 (2,083 GB, 9,64 bits por peso) y BFP4 (1,350 GB, 6,25 bits por peso), con los pesos empaquetados en mosaicos nativos de 32x32 para el hardware Tensix. Los embeddings y las capas de normalización se mantienen en BF16.

El modelo base es un transformer de 1,7 mil millones de parámetros de Liquid AI, orientado a generación de texto y con soporte para 17 idiomas. Esta ficha se centra en la exportación para Tensix, que requiere `transformers >= 5.25.0` y el runtime `tensix-runner` de Xylolabs.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue en hardware no-GPU (ASIC Tensix) con métricas de precisión y rendimiento medidas en un chip Blackhole p300c, incluyendo consumo energético y eficiencia por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM3-1.7B de Liquid AI) |
| Parametros totales | 1,7 mil millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 y BFP4 (empaquetado 32x32 para Tensix); embeddings y normalizacion en BF16 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors (empaquetado en mosaicos Tensix) |

## Arquitectura y entrenamiento

La exportación parte de LiquidAI/LFM3-1.7B, un transformer de 1,7B parámetros. Xylolabs aplica una cuantización BFP (block floating point) con empaquetado en mosaicos nativos de 32x32 para las arquitecturas Blackhole y Wormhole de Tenstorrent. Las capas de embedding de tokens y de normalización permanecen en BF16.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card referencia el paper arXiv:2612.00514 como fuente técnica del modelo base.

## Capacidades

- Generación de texto en 17 idiomas (inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso, polaco).
- Ejecución en hardware Tensix mediante `tensix-runner` con soporte de trazado (`--trace`) y kernels (`--kernels`).
- Decodificación greedy verificada en el benchmark: 31+1/32 en ambos formatos (BFP8 y BFP4).
- Soporte de cuantización BFP8 y BFP4 con métricas de fidelidad frente a BF16 (KL media, acuerdo top-1, respuestas correctas en 40 ítems).
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: ejecución de generación de texto en chips Blackhole p300c o Wormhole usando `tensix-runner`, aprovechando el empaquetado nativo 32x32 y el bajo consumo energético medido (52,0 W en BFP8, 44,6 W en BFP4).
- Inferencia de bajo consumo energético: el formato BFP4 reporta 0,431 J/token frente a 0,576 J/token en BFP8, adecuado para entornos con restricciones térmicas o de potencia.
- Evaluación de fidelidad de cuantización: comparación de BFP8 (KL 0,001276, 97,7% acuerdo top-1) frente a BFP4 (KL 0,084742, 84,5% acuerdo top-1) para decidir el compromiso precisión/tamaño en producción.
- Generación de texto multilingüe: cobertura de 17 idiomas para tareas de generación en inglés, español, chino, árabe, hindi, entre otros.
- Prototipado en hardware no-GPU: validación de pipelines de inferencia en Tensix antes de migrar a GPUs o a despliegues en la nube.
- Benchmarking de rendimiento en decodificación: uso de las métricas pp512 (8.048 en BFP8, 8.384 en BFP4) y tg128 (86,17 en BFP8, 97,79 en BFP4) para dimensionar cargas de trabajo.

## Benchmarks y rendimiento

Métricas de fidelidad de cuantización (frente a BF16):

| Variante | Tamano (GB) | Bits/peso | KL media | Acuerdo top-1 | Respuestas (40) |
|---|---:|---:|---:|---:|---:|
| BFP8 | 2,083 | 9,64 | 0,001276 | 97,7% | 34/40 (BF16: 34/40) |
| BFP4 | 1,350 | 6,25 | 0,084742 | 84,5% | 33/40 (BF16: 34/40) |

Rendimiento medido en un chip Tenstorrent Blackhole p300c (batch 1, decodificación trazada, `--kernels`, relojes de stock, `ttnn 0.83.0`, media de 3 ejecuciones):

| Variante | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok | Greedy-32 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| bfp8 | 1 | 8.048 | 86,17 | 84,47 | 90,33 | 52,0 | 0,576 | 31+1/32 |
| bfp4 | 1 | 8.384 | 97,79 | 95,65 | 103,47 | 44,6 | 0,431 | 31+1/32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Blackhole (p300c) y Wormhole; el paquete está empaquetado en mosaicos nativos 32x32 para estas arquitecturas.
- VRAM: no aplica en el sentido tradicional; el despliegue es en memoria del chip Tensix. Tamaño en disco: 2,083 GB (BFP8) y 1,350 GB (BFP4).
- GPU recomendadas: no disponible (el modelo está orientado a Tensix, no a GPU).
- Consumo energético medido: 52,0 W (BFP8) y 44,6 W (BFP4) en decodificación, integrado desde TT-KMD `hwmon`.
- Opciones de despliegue: `tensix-runner` (runtime de Xylolabs) con `transformers >= 5.25.0`.
- Latencia y throughput: pp512 de 8.048 (BFP8) y 8.384 (BFP4); tg128 de 86,17 (BFP8) y 97,79 (BFP4) tokens/s; steady de 90,33 y 103,47 tokens/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| LFM3-1.7B-Tenstorrent-Tensix (BFP8) | 1,7B | no disponible | lfm1.0 | Tenstorrent Tensix |
| LFM3-1.7B-Tenstorrent-Tensix (BFP4) | 1,7B | no disponible | lfm1.0 | Tenstorrent Tensix |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | lfm1.0 | GPU/CPU (BF16) |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada para establecer comparativas cuantitativas adicionales.

## Limitaciones y advertencias

- El paquete está específicamente empaquetado para Tensix (Blackhole y Wormhole); no es directamente ejecutable en GPU o CPU sin conversión.
- La variante BFP4 reduce el acuerdo top-1 al 84,5% (frente al 97,7% de BFP8) y aumenta la KL media a 0,084742; puede no ser adecuada para tareas sensibles a la precisión.
- Requiere `transformers >= 5.25.0` y el runtime `tensix-runner`, lo que limita la portabilidad.
- La licencia lfm1.0 (LFM Open License v1.0) se hereda sin cambios del modelo base; deben revisarse las restricciones de uso comercial en el archivo LICENSE.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- No se dispone de información sobre sesgos, riesgo de alucinación ni límites de contexto en la documentación proporcionada.
- El número de descargas y likes es 0, lo que indica un modelo recién publicado sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper de referencia: arXiv:2612.00514
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/
- Consola de Liquid AI: https://console.liquid.ai/dashboard

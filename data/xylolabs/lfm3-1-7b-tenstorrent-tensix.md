# Xylolabs/LFM3-1.7B-Tenstorrent-Tensix

## Resumen

LFM3-1.7B-Tenstorrent-Tensix es una exportación cuantizada del modelo LFM3-1.7B de LiquidAI, preparada por Xylolabs para aceleradores Tenstorrent con arquitectura Tensix (chips Blackhole y Wormhole). El modelo base tiene 1.700 millones de parámetros y está orientado a generación de texto multilingüe en 17 idiomas, incluido el español. Xylolabs ofrece dos variantes cuantizadas en formatos BFP8 y BFP4, empaquetadas en tiles nativos de 32x32, manteniendo los embeddings y las capas de normalización en BF16.

La relevancia de esta ficha radica en que permite desplegar un modelo de 1,7B parámetros en hardware Tenstorrent sin necesidad de GPU convencional, con métricas de rendimiento medidas en un chip Blackhole p300c (hasta 103,47 tokens/s en decodificación sostenida con BFP4). Es un ejemplo de cuantización específica para hardware que va más allá de los formatos GGUF o AWQ habituales, apuntando a un ecosistema de inferencia alternativo. El repositorio ocupa 2,9 GB y se publicó el 10 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM3-1.7B); exportación cuantizada con tiles Tensix 32x32 para Blackhole/Wormhole |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b), BFP4 (bfloat4_b); embeddings y normalización en BF16 |
| Idiomas soportados | 17 idiomas: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License v1.0 (lfm1.0, licencia "other") |
| Formato de pesos | safetensors, empaquetados en tiles 32x32 para Tensix |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM3-1.7B, un transformer de 1,7B parámetros desarrollado por LiquidAI. La exportación de Xylolabs aplica cuantización de bloque en formato BFP (Block Floating Point) específica para la arquitectura Tensix de Tenstorrent: los pesos se empaquetan en tiles nativos de 32x32 compatibles con los chips Blackhole y Wormhole. Los embeddings de tokens y las capas de normalización se mantienen en BF16 para preservar precisión en esas operaciones sensibles.

No se dispone de información sobre el entrenamiento del modelo base en la documentación proporcionada: no se indican número de tokens, composición del dataset, ni si hubo RLHF o DPO. La cuantización se evalúa con métricas de fidelidad respecto al modelo original: BFP8 alcanza un KL medio de 0,001276 y un 97,7% de acuerdo top-1, mientras que BFP4 obtiene un KL medio de 0,084742 y un 84,5% de acuerdo top-1.

## Capacidades

- Generación de texto en 17 idiomas, incluidos inglés, español, francés, alemán, italiano, portugués, árabe, chino, japonés, coreano, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Modelo de pipeline `text-generation`, orientado a tareas de continuación y generación de texto.
- Inferencia en hardware Tenstorrent Tensix (Blackhole p300c y Wormhole), mediante el runner y los kernels de Xylolabs.
- Cuantización BFP8 y BFP4 con fidelidad medida respecto al modelo base.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo está empaquetado específicamente para chips Blackhole y Wormhole, permitiendo ejecutar generación de texto en hardware Tensix sin GPU convencional mediante `tensix-runner`.
- Inferencia de bajo consumo energético: las mediciones en un Blackhole p300c indican 0,576 J/token en BFP8 y 0,431 J/token en BFP4, lo que lo hace adecuado para entornos con restricciones energéticas o despliegues en borde con hardware Tenstorrent.
- Prototipado de chatbots multilingües: con soporte para 17 idiomas, incluidos español, árabe y varios idiomas asiáticos, sirve para asistentes conversacionales ligeros en mercados internacionales.
- Generación de texto en producción con BFP4: la variante BFP4 ocupa 1,350 GB empaquetados y alcanza 103,47 tokens/s en decodificación sostenida, adecuada para tareas de throughput en las que se tolera una fidelidad del 84,5% respecto al modelo original.
- Evaluación de fidelidad de cuantización: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con comparaciones frente a Q4_K_M, útil para equipos que investigan el impacto de la cuantización BFP en la calidad de salida.
- Integración en pipelines de agentes de código: la model card proporciona un prompt para que agentes de código ejecuten el modelo en `tensix-runner`, facilitando la automatización de pruebas de inferencia sobre hardware Tenstorrent.
- Investigación académica sobre cuantización específica de hardware: el paper asociado (arXiv:2612.00514) y los kernels abiertos permiten reproducir y extender el método BFP aplicado a arquitecturas Tensix.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (batch 1, decodificación trazada, `--kernels`, relojes de fábrica, ttnn 0.83.0, media de 3 ejecuciones, `pp32 + tg512` con 1.536 tokens):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | Vatios | J/token | Greedy-32 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| `bfp8` | 1 | 8.048 | 86,17 | 84,47 | 90,33 | 52,0 | 0,576 | 31+1/32 |
| `bfp4` | 1 | 8.384 | 97,79 | 95,65 | 103,47 | 44,6 | 0,431 | 31+1/32 |

Métricas de fidelidad de cuantización respecto al modelo base:

| Cuantizacion | Carpeta | Tamano empaquetado (GB) | KL medio | Acuerdo top-1 |
|---|---|---:|---:|---:|
| BFP8 | `bfp8/` | 2,083 | 0,001276 | 97,7% |
| BFP4 | `bfp4/` | 1,350 | 0,084742 | 84,5% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix, concretamente Blackhole (p300c) y Wormhole. No está pensado para ejecutarse en GPU convencional.
- VRAM/hardware: un chip Blackhole p300c es suficiente para ambas variantes; los pesos empaquetados ocupan 2,083 GB (BFP8) y 1,350 GB (BFP4).
- Consumo medido en decodificación: 52,0 W (BFP8) y 44,6 W (BFP4).
- No cabe en GPU consumer estándar (RTX 4090, etc.) porque el formato Tensix 32x32 y los kernels asociados dependen del hardware Tenstorrent.
- Opciones de despliegue: `tensix-runner` (v0.4.0 o superior) junto con `tensix-kernels` y `transformers >= 5.25.0`. La primera ejecución compila los kernels y tarda más.
- Latencia y throughput: en un Blackhole p300c, 8.048-8.384 tokens/s en prefilling (pp512), 84,47-95,65 tokens/s en decodificación con contexto de 4.096 tokens, y 90,33-103,47 tokens/s en decodificación sostenida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-1.7B-Tenstorrent-Tensix (BFP8/BFP4) | 1,7B | No disponible | 90,33-103,47 tok/s en Blackhole p300c | LFM1.0 | Hugging Face, tensix-runner |
| LiquidAI/LFM3-1.7B (base) | 1,7B | No disponible | Referencia de fidelidad; sin métricas en la información | LFM1.0 | Hugging Face |
| No disponible | — | — | — | — | — |

No se dispone de datos de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 degrada la fidelidad: 84,5% de acuerdo top-1 y KL medio de 0,084742, lo que puede afectar la coherencia en generación larga. BFP8 es la opción recomendada cuando prima la calidad.
- Exclusivo para hardware Tenstorrent Tensix; no es ejecutable en GPU NVIDIA/AMD ni en CPU mediante llama.cpp u Ollama sin trabajo adicional.
- Requiere `transformers >= 5.25.0` y la compilación de kernels en la primera ejecución, lo que alarga el arranque.
- La longitud de contexto no está documentada en la información disponible, por lo que no se puede garantizar el comportamiento en contextos largos.
- La licencia LFM Open License v1.0 puede imponer restricciones para uso comercial; es necesario revisar el archivo LICENSE antes de un despliegue en producción.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación inherente a modelos de 1,7B parámetros; no se han publicado evaluaciones de sesgos ni de toxicidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/lfm3-1.7b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación LiquidAI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground LiquidAI: https://playground.liquid.ai/
- Consola LiquidAI: https://console.liquid.ai/dashboard
- Paper: arXiv:2612.00514

# Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix

## Resumen

LFM3-Omni-2B-Tenstorrent-Tensix es una exportación cuantizada del decodificador de texto del modelo LiquidAI/LFM3-Omni-2B, preparada por Xylolabs para ejecutarse en los aceleradores Tensix de Tenstorrent (arquitecturas Blackhole y Wormhole). No es un modelo nuevo: se trata de los 24 capas del decodificador de texto empaquetadas en teselas nativas de 32x32 con cuantización BFP8 (bloque de punto flotante) para el hardware Tensix, manteniendo embeddings de tokens y capas de normalización en BF16.

El modelo resuelve un problema muy concreto: llevar un LLM de 2B parámetros al silicio de Tenstorrent con pérdida mínima de precisión y sin pasar por CUDA. Según la model card, la exportación BFP8 ocupa 2,083 GB empaquetados con 9,64 bits por peso, presenta una KL media frente a BF16 de 0,000715 y una tasa de coincidencia top-1 del 98,6 %, con idéntico resultado en la evaluación de 40 ítems (28/40 frente a 28/40 en BF16).

Es relevante ahora porque todos los módulos de audio, imagen y voz del modelo Omni original quedan fuera de esta exportación: solo se cubre la parte de generación de texto, y el ejecutable requiere `tensix-runner` además del checkpoint upstream para las modalidades restantes. La ficha describe, por tanto, una pieza de infraestructura de despliegue en hardware alternativo a NVIDIA más que un modelo autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador transformer de 24 capas (según model card); arquitectura completa del base LFM3-Omni no disponible en la información proporcionada |
| Parametros totales | 2B (designación del modelo base LFM3-Omni-2B); recuento exacto no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | BFP8 (bloque de punto flotante, 9,64 bits por peso contando embeddings BF16); embeddings y normalizaciones en BF16; empaquetado en teselas 32x32 para Blackhole y Wormhole |
| Idiomas soportados | 25: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr |
| Licencia | LFM Open License v1.0 (heredada del modelo upstream, sin cambios) |
| Formato de pesos | safetensors (empaquetado nativo Tensix, carpeta `bfp8/`) |

## Arquitectura y entrenamiento

Esta exportación contiene únicamente el decodificador de texto de 24 capas del modelo LFM3-Omni-2B, comprimido mediante cuantización de bloque en punto flotante (BFP8) y reorganizado en teselas de 32x32 para que las unidades de cómputo Tensix de Blackhole y Wormhole puedan consumir los pesos sin transformaciones en tiempo de ejecución. Los embeddings de tokens y las capas de normalización se conservan en BF16 para limitar la degradación de precisión en los puntos más sensibles del bloque.

La model card refleja una derivación de calibración tipo GPTQ (el repositorio asociado se llama `tensix-bfp-gptq`), aunque no se detalla el conjunto de calibración ni el número de pasos. Tampoco se publican datos sobre el régimen de entrenamiento del modelo base (tokens, composición del dataset, RLHF o DPO). La pérdida de calidad de la cuantización se documenta de forma empírica: KL media de 0,000715 frente a BF16, coincidencia top-1 del 98,6 % y la misma puntuación (28/40) en el conjunto de 40 ítems.

## Capacidades

- Generación de texto autoregresiva en 25 idiomas.
- Razonamiento y respuesta a preguntas generales (el ejemplo de la model card es "How do tides work?").
- Capacidades multimodales (audio, imagen y voz) del modelo base LFM3-Omni-2B: **no disponibles** en esta exportación, que requiere el checkpoint upstream para esos módulos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Decodificación con trazas y kernels explícitos (`--trace --kernels` en `tensix-runner`), orientada a depuración y perfilado en hardware.

## Casos de uso

- Inferencia de texto en aceleradores Tenstorrent: despliegue del modelo en uno o varios chips Blackhole p300c o Wormhole usando `tensix-runner`, útil para laboratorios que sustituyen GPU por silicio de Tenstorrent.
- Prototipado de infraestructura de cuantización BFP8: el repositorio `tensix-bfp-gptq` permite estudiar cómo se aplica GPTQ por bloques a un transformer de 2B y qué degradación introduce (KL de 0,000715, 98,6 % de coincidencia top-1).
- Evaluación de eficiencia energética: la model card publica 47,3 W de consumo en decodificación y 0,574 J/token, lo que permite comparar coste energético frente a GPU en un caso de uso de análisis de consumo.
- Servicio de chat multilingüe de baja potencia: con 25 idiomas soportados y un consumo medido de 47,3 W por chip, encaja en despliegues con restricciones de alimentación y refrigeración.
- Verificación de pipelines de compilación: el flujo de compilación en Tensix (teselas 32x32, kernels propios) se puede usar como test de regresión de compiladores y drivers `ttnn`.
- Investigación sobre cuantización de modelos pequeños: la comparativa `accuracy-by-size.csv` con referencias Q4_K_M permite usar este checkpoint como punto de referencia en estudios de cuantización.
- Generación de texto en conjuntos de evaluación cortos: el test greedy-32 (31+1/32) y la batería de 40 ítems son un banco de pruebas reproducible para validar cambios de versión de `tensix-runner`.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (QuietBox 2), batch 1, decodificación plana con trazas, `--kernels`, relojes de serie, `ttnn 0.83.0`, media de 3 ejecuciones, `tensix-runner` y `tensix-kernels` con fecha de código 2026-12-17:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Steady (tok/s) | Decode W | J/token | Greedy-32 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `bfp8` | 1 | 7.936 | 78,89 | 77,50 | 82,33 | 47,3 | 0,574 | 31+1/32 |

Precisión de la cuantización frente a BF16:

| Metrica | Valor |
| --- | --- |
| Tamano empaquetado (GB) | 2,083 |
| Bits por peso | 9,64 |
| KL media a BF16 | 0,000715 |
| Coincidencia top-1 | 98,6 % |
| Respuestas correctas (40 items) | 28/40 (BF16: 28/40) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Tensix, arquitecturas Blackhole y Wormhole. Las cifras de rendimiento corresponden a un único Blackhole p300c (QuietBox 2).
- VRAM: no aplica en el sentido convencional; en memoria de dispositivo, los pesos empaquetados ocupan 2,083 GB en BFP8 (9,64 bits por peso incluyendo embeddings BF16), por lo que caben holgadamente en un solo chip p300c.
- GPU recomendadas: ninguna. Esta exportación está empaquetada en teselas 32x32 nativas de Tensix y no está pensada para CUDA; para GPU se debe usar el checkpoint original `LiquidAI/LFM3-Omni-2B`.
- Opciones de despliegue: `tensix-runner` (GitHub, XylolabsInc/tensix-runner) con `transformers >= 5.25.0`. vLLM, llama.cpp, Ollama y TGI no son compatibles con el formato empaquetado Tensix.
- Latencia y throughput medidos (1 chip Blackhole p300c): prefill 7.936 tok/s (pp512), decodificación 78,89 tok/s a distancia 0, 77,50 tok/s a distancia 4096 y 82,33 tok/s en régimen estable; consumo de 47,3 W y 0,574 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Formato | Licencia |
| --- | --- | --- | --- | --- | --- |
| Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix (este) | 2B (decodificador de texto) | No disponible | Tenstorrent Blackhole / Wormhole | BFP8 empaquetado, 2,083 GB | LFM Open License v1.0 |
| LiquidAI/LFM3-Omni-2B (upstream) | 2B, incluye audio, imagen y voz | No disponible | GPU / CPU | Checkpoint completo upstream | LFM Open License v1.0 |
| Referencias Q4_K_M mencionadas en la model card | No disponible | No disponible | CPU/GPU (formato GGUF) | GGUF Q4_K_M | No disponible |

Las referencias Q4_K_M se citan en `BENCHMARKS.md` y `accuracy-by-size.csv` como base de comparación de precisión y tamaño, pero sus cifras concretas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo contiene el decodificador de texto: audio, imagen y voz requieren el checkpoint upstream de LiquidAI/LFM3-Omni-2B, y esta exportación no permite modalidades no textuales por sí sola.
- Licencia LFM Open License v1.0 heredada sin cambios: es una licencia "other", por lo que conviene revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- Dependencia estricta de versiones: requiere `transformers >= 5.25.0` y una versión concreta de `tensix-runner` y `tensix-kernels` (fuente del 2026-12-17); las cifras de rendimiento pueden variar con otras revisiones.
- Las métricas publicadas proceden de un único Blackhole p300c con batch 1; no hay datos de escalado multi-chip ni de otras configuraciones.
- Riesgo de alucinación estándar de un modelo de 2B: no hay datos publicados de evaluación de veracidad, y la batería de 40 ítems es demasiado pequeña para concluir nada sobre robustez factual.
- No hay información sobre sesgos, longitud de contexto efectiva, rendimiento por idioma ni comportamiento en tool calling.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Descargas 0 y 0 likes en el momento de la consulta (repositorio creado el 2026-12-10): ecosistema aún sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-Omni-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Model Zoo / guía de ejecución: https://modelzoo.xylolabs.com/m/lfm3-omni-2b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Playground de Liquid AI: https://playground.liquid.ai/talk
- Paper referenciado (arXiv): 2612.00514
- Licencia: LICENSE y NOTICE dentro del repositorio del modelo

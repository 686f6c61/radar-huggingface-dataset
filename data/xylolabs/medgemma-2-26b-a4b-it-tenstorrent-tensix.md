# Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix

## Resumen

MedGemma 2 26B-A4B-it es la variante instructiva de tipo Mixture-of-Experts (MoE) de la segunda generacion de MedGemma, una coleccion de modelos de Google derivada de Gemma 4 y especializada en texto e imagen medicos. El modelo base (`google/medgemma-2-26B-A4B-it`) esta disenado para tareas clinicas de razonamiento multimodal, con un total de 26.000 millones de parametros de los que solo se activan 4.000 millones por token (de ahi el sufijo A4B).

La ficha que se documenta aqui es la exportacion de Xylolabs (`Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix`), una cuantizacion en formato block-floating-point propietario de Tenstorrent (`bfloat4_b` y `bfloat8_b`) pensada para ejecutarse sobre aceleradores Tensix, Blackhole y Wormhole mediante la libreria `ttnn` / `tt-metal` y el runner `tensix-runner`. Incluye tambien los pesos del codificador de vision calibrados en `bfloat8_b`.

Es relevante porque permite desplegar un modelo sanitario multimodal de 26B (MoE) sobre hardware alternativo a las GPU de NVIDIA, con dos carpetas empaquetadas (`bfp4-packed` y `bfp8-packed`) y metricas de rendimiento y energia medidas en chips Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) basado en Gemma 4; encoder de vision multimodal |
| Parametros totales | 26.000 millones (según nomenclatura 26B) |
| Parametros activos | 4.000 millones (según nomenclatura A4B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block-floating-point Tensix); router, head y norms en `bf16` |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Health AI Developer Foundations Terms of Use (`health-ai-developer-foundations`) |
| Formato de pesos | Safetensors empaquetados para Tensix (`bfp4-packed/`, `bfp8-packed/`); libreria `transformers` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 sin modificaciones estructurales, configurada como Mixture-of-Experts con 26B parametros totales y 4B activos por token. El pipeline es `image-text-to-text`, por lo que integra un codificador de vision junto con el bloque transformer de lenguaje. La exportacion de Xylolabs mantiene el router, la head y las capas de normalizacion en `bf16`, mientras que los expertos enrutados, la atencion densa y el MLP compartido se cuantizan en `bfloat4_b` (carpeta `bfp4-packed`) o `bfloat8_b` (carpeta `bfp8-packed`). El codificador de vision se exporta en `bfloat8_b` con calibracion, reportando un PCC medio de 0,998762.

El card original de MedGemma 2 indica que el modelo esta orientado a razonamiento clinico sobre texto e imagen y a flujos asistenciales reales, tanto en despliegues de servidor como en entornos edge. No se detalla en la informacion proporcionada el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento clinico en el dominio medico.
- Comprension de imagen (pipeline `image-text-to-text`): entrada de imagenes medicas junto con texto.
- Razonamiento multimodal de tipo instruction-tuned, orientado a flujos asistenciales.
- Soporte de ejecucion en hardware Tenstorrent Tensix mediante `ttnn`, `tt-metal` y `tt-forge`, con imagenes procesadas en dispositivo (`--image`).
- Ejecucion por lotes en modo decodificacion trazada (`--kernels`) y paralelismo de tensor (TP2, TP4) entre chips.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no detallado en la informacion proporcionada; el card indica que MedGemma 2 apunta a modelos "reasoning-capable".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Triage de imagenes medicas en servidor: el modelo acepta prompt de texto mas imagen y devuelve descripcion o razonamiento clinico; al ser MoE con 4B activos el coste por token es manejable para volumen alto.
- Copiloto clinico para profesionales: consultas multi-turno sobre casos medicos usando el codificador de vision para radiografias, histologia o ecografias.
- Despliegue en entornos con restricciones de energia: la carpeta `bfp4-packed` en Blackhole p300c mide 55,4 W y 0,642 J/token con un chip, lo que permite inferencia a nivel edge en clinicas o dispositivos de campo.
- Investigacion medica sobre hardware alternativo: usar los benchmarks de KL/Top-1 del card (KL WikiText-2 de 0,25566 y Top-1 de 79,22 % en `bfp4`) para comparar fidelidad de cuantizacion frente al modelo original.
- Clasificacion y generacion documental:
- Validacion de pipelines de cuantizacion block-floating-point antes de portar modelos a silicio Tenstorrent, comparando `bfp4` (17,926 GB) y `bfp8` (30,168 GB) sobre el mismo conjunto de prompts.
- Extraccion estructurada de informes medicos con imagen asociada en un flujo de dos etapas (encoder de vision en `bfloat8_b` + generador en `bfloat4_b`/`bfloat8_b`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, MedQA, etc.) en la informacion disponible. Los unicos datos cuantitativos son las metricas de cuantizacion y de rendimiento en Blackhole p300c:

| Carpeta | Precision | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | `bfloat4_b` | 17,926 | 0,25566 | 79,22 % | 0,24526 | 81,72 % |
| `bfp8-packed/` | `bfloat8_b` | 30,168 | 0,09816 | 88,05 % | 0,08545 | 90,23 % |

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.491 | 83,82 | 76,93 | 55,4 | 0,642 |
| `bfp4-packed/` | 2 (TP2) | 3.269 | 112,92 | 105,30 | 113,9 | 0,903 |
| `bfp4-packed/` | 4 (TP4) | 3.492 | 105,77 | 101,41 | 196,4 | 1,699 |
| `bfp8-packed/` | 2 (TP2) | 2.845 | 93,60 | 88,11 | 119,0 | 1,164 |
| `bfp8-packed/` | 4 (TP4) | 3.195 | 96,37 | 92,23 | 204,9 | 1,881 |

Mediciones realizadas en Tenstorrent Blackhole p300c (TT-QuietBox 2, TDP 180 W, batch 1, decodificacion simple, kernels trazadas, `ttnn` 0.83.0). Los tiempos de prompt son solo texto; la entrada de imagen (`--image`) tambien esta soportada en dispositivo.

## Requisitos de hardware

- VRAM/VRAM-equivalente en chip Tensix: `bfp4-packed` ocupa 17,926 GB; `bfp8-packed` ocupa 30,168 GB.
- Hardware objetivo: aceleradores Tenstorrent Blackhole p300c o Wormhole; multi-chip con TP2 y TP4 documentado en Blackhole p300c.
- Compatibilidad con GPU consumer (NVIDIA RTX 4090, etc.): no disponible; el modelo no esta empaquetado para CUDA y requiere el runner `tensix-runner`.
- Lanzamiento: `hf download Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix --include "bfp8-packed/*" --local-dir ...` y `tensix-runner run .../bfp8-packed --chips 2 "<prompt>"`.
- Frameworks de despliegue soportados: `ttnn`, `tt-metal`, `tt-forge` y `tensix-runner`; vLLM, llama.cpp, Ollama y TGI no estan soportados en la informacion disponible.
- Rendimiento medido en Blackhole p300c: hasta 3.492 tok/s pp512 y 112,92 tok/s en tg128 d0 con TP2 sobre `bfp4-packed`; 96,37 tok/s tg128 d0 con TP4 sobre `bfp8-packed`.
- Consumo: 55,4 W en un chip con `bfp4-packed`; 204,9 W en cuatro chips con `bfp8-packed`.
- Eficiencia energetica: minimo documentado 0,642 J/token (1 chip, `bfp4-packed`).

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix` | 26B / 4B | No disponible | Health AI Developer Foundations | Hugging Face + tensorrent/tt-metal |
| `google/medgemma-2-26B-A4B-it` | 26B / 4B | No disponible | Health AI Developer Foundations | Hugging Face, Model Garden, GitHub |
| MedGemma 2 E4B (variante multimodal 4B) | 4B | No disponible | Health AI Developer Foundations | Hugging Face |
| MedGemma 1 / 1.5 | No disponible | No disponible | Health AI Developer Foundations | Hugging Face, Model Garden |

No se dispone de modelos de terceros con datos de rendimiento comparativo publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Uso restringido por los Health AI Developer Foundations Terms of Use: la Seccion 3.2 y la Prohibited Use Policy aplican a cualquier uso o redistribucion, tambien comercial.
- No es un dispositivo medico: cualquier uso en entornos clinicos requiere validacion regulatoria y supervision humana; el propio card posiciona el modelo como ayuda a desarrolladores.
- La cuantizacion `bfloat4_b` introduce degradacion medible: KL de 0,25566 y Top-1 de 79,22 % frente a KL 0,09816 y Top-1 de 88,05 % en `bfloat8_b`; evaluar el impacto en precision clinica antes de produccion.
- El codificador de vision se mantiene en `bfloat8_b` en ambas carpetas, por lo que la degradacion de la rama de lenguaje no cubre completamente el pipeline multimodal.
- Idiomas soportados no documentados: riesgo de peor rendimiento fuera de ingles en el modelo base.
- Riesgo de alucinacion inherente a modelos instruction-tuned en dominio sanitario; no se documenta un filtro o mecanismo de grounding en la informacion proporcionada.
- Requiere hardware Tenstorrent Tensix; no es ejecutable en CUDA, lo que limita su portabilidad.
- Proyecto comunitario: no afiliado ni patrocinado por Tenstorrent Inc.
- Las mediciones de rendimiento usan batch 1 y decodificacion simple; throughput con lotes mayores no esta documentado.

## Enlaces

- [Ficha de Hugging Face](https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix)
- [Modelo base google/medgemma-2-26B-A4B-it](https://huggingface.co/google/medgemma-2-26B-A4B-it)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-tenstorrent-tensix/)
- [XylolabsInc/tensix-runner (GitHub)](https://github.com/XylolabsInc/tensix-runner)
- [XylolabsInc/tensix-bfp-gptq (GitHub)](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Health AI Developer Foundations Terms of Use](https://developers.google.com/health-ai-developer-foundations/terms)
- [Documentacion HAI-DEF MedGemma](https://developers.google.com/health-ai-developer-foundations/medgemma)
- [Model card MedGemma 1.5](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5)
- [Model card MedGemma 1](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1)
- [Coleccion google/medgemma-2 en Hugging Face](https://huggingface.co/collections/google/medgemma-2)
- [Model Garden](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2)
- [GitHub google-health/medgemma](https://github.com/google-health/medgemma)
- [Launch Blog de MedGemma 2](https://blog.google/innovation-and-ai/technology/health/medgemma-2)
- [Research Blog de MedGemma 2](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers)
- [arXiv 2604.05081](https://arxiv.org/abs/2604.05081)
- [arXiv 2405.03162](https://arxiv.org/abs/2405.03162)
- [arXiv 2601.13918](https://arxiv.org/abs/2601.13918)
- [arXiv 2308.16458](https://arxiv.org/abs/2308.16458)
- [arXiv 2410.21591](https://arxiv.org/abs/2410.21591)
- [arXiv 2605.20176](https://arxiv.org/abs/2605.20176)
- [arXiv 2506.04405](https://arxiv.org/abs/2506.04405)
- [arXiv 2505.11733](https://arxiv.org/abs/2505.11733)
- [arXiv 2412.19260](https://arxiv.org/abs/2412.19260)
- [arXiv 2203.14371](https://arxiv.org/abs/2203.14371)
- [arXiv 2009.13081](https://arxiv.org/abs/2009.13081)
- [arXiv 2603.09018](https://arxiv.org/abs/2603.09018)
- [arXiv 1909.06146](https://arxiv.org/abs/1909.06146)
- [arXiv 2511.15718](https://arxiv.org/abs/2511.15718)
- [arXiv 2510.01179](https://arxiv.org/abs/2510.01179)
- [arXiv 2411.15640](https://arxiv.org/abs/2411.15640)
- [arXiv 1605.01397](https://arxiv.org/abs/1605.01397)
- [arXiv 2404.05590](https://arxiv.org/abs/2404.05590)
- [arXiv 2102.09542](https://arxiv.org/abs/2102.09542)

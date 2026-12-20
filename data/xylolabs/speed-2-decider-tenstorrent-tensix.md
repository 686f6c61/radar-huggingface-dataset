# Xylolabs/Speed-2-Decider-Tenstorrent-Tensix

## Resumen

Speed-2-Decider-Tenstorrent-Tensix es una distribucion cuantizada del modelo base sKT-Ai-Labs/Speed-2-Decider, publicada por Xylolabs y optimizada para los aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo original se ha remapeado sin perdida a la arquitectura `MixtralForCausalLM` (12 capas, 32 expertos, top-2) con embeddings BF16 atados, lo que permite ejecutar un modelo de tipo Mixture-of-Experts sobre hardware no-GPU mediante la pila `tt-metal`/`ttnn`.

La relevancia de esta publicacion radica en que ofrece una ruta de despliegue de modelos MoE en NPUs de Tenstorrent con dos niveles de cuantizacion en bloque (block floating point): BFP8 y BFP4. El formato BFP8 mantiene una fidelidad de decision muy alta (acuerdo tipado 19/20 y KL medio de 0,0074 frente a BF16), mientras que BFP4 reduce el peso empaquetado a 0,637 GB a costa de un ligero drift probabilistico (KL 0,0249, acuerdo 16/20).

El modelo esta pensado para tareas de decision estructurada (por ejemplo, responder `true`/`false` a preguntas con opciones) y se distribuye bajo licencia Apache 2.0, en ingles, con un tamano de repositorio de 1,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MixtralForCausalLM (transformer MoE, 12 capas, 32 expertos, top-2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b` en atencion y expertos enrutados; router, normas y embeddings en `bf16`) y BFP4 (`bfloat4_b` con GPTQ en expertos enrutados; atencion en `bfloat8_b`; resto en `bf16`) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (`bfp8-packed/`, `bfp4-packed/`), descomprimibles a BF16 |

## Arquitectura y entrenamiento

El modelo es una adaptacion cuantizada de sKT-Ai-Labs/Speed-2-Decider (commit `e2801430d4b3`), remapeada a `MixtralForCausalLM` con 12 capas, 32 expertos y enrutamiento top-2, embeddings BF16 atados y un fichero `calibration_params.json` para la cuantizacion. La cuantizacion emplea block floating point (BFP) especifico para la arquitectura Tensix: `bfloat8_b` para atencion y expertos enrutados en la variante BFP8, y `bfloat4_b` con GPTQ para los expertos enrutados en la variante BFP4, manteniendo router, normas y embeddings en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica destacable es el remapeo sin perdida a `MixtralForCausalLM` y la cuantizacion en bloque optimizada para las unidades Tensix, con metricas de fidelidad publicadas frente a BF16 (KL medio y acuerdo de decision tipada).

## Capacidades

- Generacion de texto en ingles con salida estructurada orientada a decisiones (por ejemplo, elegir entre opciones `true`/`false`).
- Razonamiento de tipo decision sobre esquemas de flujo de trabajo (se evalua con 20 prompts repartidos en cuatro esquemas upstream).
- Soporte de cuantizacion en bloque BFP8 y BFP4 para despliegue en NPUs Tensix.
- Ejecucion en hardware Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y `tensix-kernels`.
- Capacidad de descompresion a BF16 para inspeccion o reutilizacion fuera del NPU.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Decisiones binarias automatizadas: el modelo responde a preguntas con opciones `true`/`false` (por ejemplo, "Should we refund?"), lo que encaja en flujos de aprobacion o enrutamiento donde se requiere una salida tipada y consistente.
- Clasificacion de flujos de trabajo: al haberse evaluado con cuatro esquemas de workflow, puede emplearse para enrutar solicitudes hacia la rama correcta de un pipeline interno.
- Despliegue en infraestructura Tenstorrent: equipos con TT-QuietBox 2 o tarjetas Blackhole p300c pueden servir el modelo con bajo consumo (41,3 W en BFP8, 47,7 W en BFP4) y alta eficiencia energetica (0,063 J/token).
- Servicio de baja latencia en batch 1: con 645-670 tok/s en decodificacion tg128, es adecuado para aplicaciones interactivas de una sola peticion donde prima la latencia.
- Prefill de prompts largos: 8.426-8.901 tok/s en pp512 permiten procesar contextos de entrada extensos antes de la generacion.
- Evaluacion y prototipado de cuantizacion: los ficheros BFP8 y BFP4, junto con las metricas KL y de acuerdo, sirven para estudiar el impacto de la cuantizacion en bloque en modelos MoE.
- Investigacion en hardware alternativo: permite comparar el rendimiento de un MoE cuantizado en NPU Tensix frente a despliegues en GPU.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 (KL sobre 8.176 posiciones en WikiText-2 test y Wikipedia en coreano; acuerdo de decision tipada sobre 20 prompts en cuatro esquemas):

| Variante | Tamano empaquetado (GB) | KL medio a BF16 | Acuerdo de decision tipada |
|---|---:|---:|---:|
| Xylolabs BFP8 | 0,939 | 0,0074 | 19/20 |
| Xylolabs BFP4 | 0,637 | 0,0249 | 16/20 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decodificacion trazada simple):

| Variante | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 8.426,46 | 645,21 | 577,58 | 658,35 | 41,3 | 0,063 |
| `bfp4-packed/` | 1 | 8.901,38 | 670,34 | 574,11 | 757,06 | 47,7 | 0,063 |

Verificacion greedy-32 frente a `transformers`: BFP8 obtiene 32/32 coincidencias con PCC minimo por capa de 0,999658; BFP4 obtiene 30+1/32 con PCC minimo de 0,999664. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/VRAM equivalente: no aplica directamente; el modelo esta disenado para NPUs Tensix. El peso empaquetado es de 0,939 GB (BFP8) y 0,637 GB (BFP4).
- Hardware objetivo: Tenstorrent Wormhole y Blackhole; las mediciones publicadas se realizaron en un chip Blackhole p300c (TT-QuietBox 2, limite de placa 180 W).
- GPU consumer: no se documenta soporte ni rendimiento en GPU consumer (RTX 4090, etc.) en la informacion disponible.
- Despliegue: `tensix-runner` (commit `13a8df9`) con `tensix-kernels` (commit `2dae43e`) sobre TT-NN 0.83.0; descarga via `hf download` con `--include "bfp8-packed/*"`.
- Descompresion a BF16: `python -m tensix_bfp.packed unpack` desde el repositorio `tensix-bfp-gptq`.
- Latencia y throughput: prefill pp512 de 8.426-8.901 tok/s, decodificacion tg128 de 645-670 tok/s, decodificacion d4096 de 574-578 tok/s, tg sostenido de 658-757 tok/s, con 41,3-47,7 W y 0,063 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speed-2-Decider-Tenstorrent-Tensix (BFP8/BFP4) | MoE 12 capas, 32 expertos, top-2 (parametros totales no disponibles) | no disponible | KL 0,0074/0,0249; acuerdo 19/20 y 16/20; 645-670 tok/s en Blackhole | Apache 2.0 | Hugging Face (Xylolabs) |
| sKT-Ai-Labs/Speed-2-Decider (base) | no disponible | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |
| Otros MoE cuantizados en GPU (p. ej. Mixtral 8x7B en GPTQ/AWQ) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria; la comparativa se limita al modelo base y a la relacion entre las dos variantes cuantizadas.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta multilingue.
- La variante BFP4 introduce drift probabilistico (KL 0,0249) y reduce el acuerdo de decision tipada a 16/20, por lo que puede producir decisiones distintas a BF16 en prompts sensibles.
- No se documentan capacidades de tool calling, agentes, vision ni audio; su uso queda restringido a generacion de texto y decisiones estructuradas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni datos de entrenamiento del modelo base.
- La longitud de contexto no esta documentada, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- El despliegue requiere la pila especifica de Tenstorrent (`tensix-runner`, `tensix-kernels`, TT-NN 0.83.0) y hardware Wormhole/Blackhole; no hay soporte documentado para GPU o CPU.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/speed-2-decider-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)

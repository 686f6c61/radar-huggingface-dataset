# Xylolabs/Speed-2-Decider-Tenstorrent-Tensix

## Resumen

Speed-2-Decider-Tenstorrent-Tensix es una version cuantizada del modelo sKT-Ai-Labs/Speed-2-Decider preparada por Xylolabs para su ejecucion en aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo esta orientado a la generacion de texto y a la toma de decisiones tipadas: sigue un esquema de prompt estricto con opciones explicitas y produce respuestas como `true` o `false`.

La cuantizacion se realiza con block floating point (BFP) y se remapea sin perdidas al formato `MixtralForCausalLM`, lo que permite cargar los pesos en el stack de software de Tenstorrent (tt-metal, TT-NN). El repositorio incluye dos variantes empaquetadas: `bfp8-packed/` (0,939 GB), con expertos enrutados y atencion en `bfloat8_b` y el router, las normalizaciones y los embeddings en `bf16`, y `bfp4-packed/` (0,637 GB), con los expertos enrutados cuantizados a `bfloat4_b` mediante GPTQ.

Su relevancia es practica: demuestra que un modelo MoE puede ejecutarse en hardware NPU de Tenstorrent con una fidelidad alta respecto al modelo BF16 (KL media de 0,0074 en BFP8 y 0,0249 en BFP4 sobre 8.176 posiciones) y con unos costes de energia medidos de 0,063 J/token en un Blackhole p300c. El repo tiene licencia Apache 2.0, igual que el modelo base, y ocupa 1,6 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixtral (MoE, `MixtralForCausalLM`), 12 capas, 32 expertos, top-2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat8_b` (BFP8) y `bfloat4_b` con GPTQ (BFP4); router, normas y embeddings en `bf16`; embeddings `BF16` atados |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` empaquetados en las carpetas `bfp8-packed/` y `bfp4-packed/`, con `calibration_params.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mixtral de tipo mixture-of-experts, con 12 capas, 32 expertos y enrutamiento top-2, remapeada de forma sin perdidas a `MixtralForCausalLM`. Los embeddings estan atados y se mantienen en BF16. Los pesos provienen del modelo base `sKT-Ai-Labs/Speed-2-Decider` (revision `e2801430d4b3`) y se han adaptado al formato de bloque BFP utilizados por los kernels de Tenstorrent.

La cuantizacion usa block floating point en lugar de enteros: la variante BFP8 coloca los expertos enrutados y la atencion en `bfloat8_b`, mientras que el router, las normalizaciones y los embeddings quedan en `bf16`. La variante BFP4 lleva los expertos enrutados a `bfloat4_b` mediante GPTQ, mantiene la atencion en `bfloat8_b` y el resto en `bf16`. No se indica informacion sobre el dataset de entrenamiento, el numero de tokens, el uso de RLHF o DPO ni innovaciones como decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles con un esquema de prompts específico de toma de decisiones.
- Toma de decisiones tipadas: dado un prompt con opciones explicitas (por ejemplo `true: yes` / `false: no`), devuelve la opcion seleccionada.
- Seguimiento de esquemas de flujo de trabajo: la evaluacion de acuerdo de decisiones tipadas cubre los cuatro esquemas de workflow del upstream.
- Compatibilidad con cuantizacion y ejecucion en NPU Tensix (Wormhole y Blackhole) mediante `tensix-runner` y `tensix-kernels`.
- Desempaquetado a BF16 para validacion o ejecucion alternativa mediante `tensix-bfp-gptq`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Idioma único documentado: ingles. El modelo base parece orientado a tareas de decision, no se informan capacidades generalistas adicionales.

## Casos de uso

- Clasificacion binaria de solicitudes: en un sistema de atencion al cliente, el modelo recibe una solicitud y opciones como `true`/`false` y devuelve la decision; su fidelidad al modelo BF16 (acuerdo 19/20 en BFP8) lo hace adecuado para decisiones acotadas y auditables.
- Enrutamiento de flujos de trabajo: con los cuatro esquemas de workflow evaluados, puede elegir la siguiente rama de un flujo automatizado a partir de opciones explicitas.
- Validacion de politicas sobre NPU de Tenstorrent: el bajo consumo energético (0,063 J/token) y el throughput sostenido de hasta 757 tok/s en `bfp4-packed/` en Blackhole p300c permiten desplegar clasificadores de decisiones en entornos con restricciones de energia.
- Preprocesado en pipelines de ML: como modelo compacto (0,637-0,939 GB empaquetado), sirve para decidir si una entrada requiere procesamiento adicional antes de pasar a un modelo mayor.
- Despliegue en hardware Tenstorrent de borde: con un Blackhole p300c (limite de 180 W), el modelo cabe en un solo chip y puede integrarse en aplicaciones locales de decision.
- Evaluacion y benchmarking de cuantizacion BFP: los scripts y el repositorio permiten reproducir las mediciones de KL y acuerdo tipado para comparar configuraciones de cuantizacion en nuevos modelos MoE.

## Benchmarks y rendimiento

Metricas de fidelidad documentadas en la model card:

| Variante | Tamano empaquetado (GB) | KL media a BF16 | Acuerdo de decisiones tipadas |
|---|---:|---:|---:|
| BFP8 (`bfp8-packed/`) | 0,939 | 0,0074 | 19/20 |
| BFP4 (`bfp4-packed/`) | 0,637 | 0,0249 | 16/20 |

La KL se calcula sobre 8.176 posiciones del test de WikiText-2 y Wikipedia en coreano; el acuerdo tipado sobre 20 prompts de los cuatro esquemas de workflow del upstream.

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decode trazado simple):

| Variante | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 8.426,46 | 645,21 | 577,58 | 658,35 | 41,3 | 0,063 |
| `bfp4-packed/` | 1 | 8.901,38 | 670,34 | 574,11 | 757,06 | 47,7 | 0,063 |

Ademas, con decodificacion greedy-32 frente a `transformers`: `bfp8` obtiene 32/32 coincidencias con un PCC minimo por capa de 0,999658, y `bfp4` obtiene 30+1/32 con un PCC minimo de 0,999664. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El modelo esta disenado para NPU Tensix de Tenstorrent: Wormhole y Blackhole (la medicion de rendimiento usa un Blackhole p300c).
- El modelo cabe en un unico chip: las dos variantes ocupan 0,939 GB y 0,637 GB empaquetadas.
- No se documenta su ejecucion en GPU consumer (RTX, etc.); la ejecucion de referencia indicada es `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0.
- Herramientas de despliegue: `tensix-runner` (repositorio de Xylolabs) para ejecucion en NPU y `tensix-bfp-gptq` para desempaquetar a BF16.
- Latencia y throughput: en Blackhole p300c, prefill de 8.426-8.901 tok/s para pp512 y decode sostenido de 658-757 tok/s, con 41,3-47,7 W de consumo.
- No se han documentado opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para estas variantes BFP.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speed-2-Decider-Tenstorrent-Tensix | Mixtral MoE, 12 capas, 32 expertos, top-2 | no disponible | 658-757 tok/s en Blackhole; KL 0,0074 (BFP8) | Apache 2.0 | Hugging Face |
| sKT-Ai-Labs/Speed-2-Decider (base) | Modelo original BF16 | no disponible | Referencia de fidelidad (BF16) | Apache 2.0 (heredada) | Hugging Face |
| Otros MoE cuantizados para NPU Tensix | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de la misma categoria no esta disponible en la informacion proporcionada. El único punto de comparacion documentado es el modelo base BF16, frente al cual se miden las metricas de KL y de acuerdo de decisiones.

## Limitaciones y advertencias

- Orientado a la toma de decisiones tipadas en ingles; no se documentan capacidades generalistas de chat, codigo o matematicas.
- La variante BFP4 reduce el tamano pero introduce una deriva de probabilidades mayor (KL 0,0249 frente a 0,0074 en BFP8) y menor acuerdo tipado (16/20 frente a 19/20); para maximizar fidelidad debe usarse `bfp8-packed/`.
- El modelo es una cuantizacion remapeada de un tercero: puede heredar sesgos y alucinaciones del modelo base `Speed-2-Decider`, que no se documentan.
- La evaluacion de fidelidad cubre un conjunto limitado de posiciones (8.176) y prompts (20); no garantiza el comportamiento fuera de esos esquemas.
- Dependencia de hardware y software muy específicos: NPU Tensix de Tenstorrent y versiones concretas de TT-NN, `tensix-runner` y `tensix-kernels`; no hay rutas de despliegue estandar documentadas.
- El proyecto es independiente y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas mencionadas pertenecen a Tenstorrent.
- Licencia Apache 2.0: permite uso comercial, pero el repositorio no incluye aclaraciones adicionales sobre atribución al modelo base más allá de `NOTICE`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/speed-2-decider-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq

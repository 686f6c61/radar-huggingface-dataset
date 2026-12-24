# Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix

## Resumen

Tess-4.5-26B-A3B-Tenstorrent-Tensix es una cuantizacion especializada del modelo Tess-4.5-26B-A3B (un fine-tune de thinkingmachines/Inkling-2-Mini realizado por migtissera) preparada por Xylolabs para ejecutarse en aceleradores NPU Tenstorrent de arquitectura Tensix (Wormhole y Blackhole). Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 26B parametros totales y unos 3B activos por token, segun la nomenclatura del identificador, orientado a generacion de texto.

Su relevancia reside en que traslada un modelo MoE de codigo abierto a un formato de punto flotante por bloques (block floating point, BFP) especifico para el hardware Tenstorrent, con cuantizacion mixta `bfloat4_b` y `bfloat8_b`. El paquete de pesos ocupa 20,041 GB empaquetados, lo que permite ejecutar un modelo de 26B parametros en una sola chip Blackhole p300c.

La cuantizacion se valida con una divergencia KL media de 0,0102 frente a los pesos F32 descomprimidos, medida sobre fragmentos de 512 tokens de WikiText-2, con una concordancia top-1 del 95,56 %. Es un proyecto comunitario independiente, no afiliado a Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de tipo transformer; nomenclatura de bucle "inkling2-loop" en los tags |
| Parametros totales | 26B (segun el identificador del modelo) |
| Parametros activos | 3B (segun el identificador A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4: expertos enrutados gate/up en `bfloat4_b`; expertos enrutados down, proyecciones de atencion y LM head en `bfloat8_b`; embeddings, normas, convoluciones y pesos de router en `bf16`; biases de router y loop queries en `fp32` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso aceptable adicional de Thinking Machines Lab) |
| Formato de pesos | safetensors (`top.safetensors` y `layers-00.safetensors` a `layers-23.safetensors`), cada tensor almacenado como valores `bf16` sobre su rejilla Tensix BFP definida en `export.json` |

## Arquitectura y entrenamiento

El modelo deriva de migtissera/Tess-4.5-26B-A3B, a su vez un fine-tune de thinkingmachines/Inkling-2-Mini. La arquitectura es MoE, con 26B parametros totales y 3B activos, y los tags incluyen "inkling2-loop", lo que sugiere un mecanismo de bucle repetido en las capas. No se dispone de informacion publicada en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La contribucion tecnica de esta variante es la cuantizacion a block floating point para las rejillas nativas de Tensix. Los expertos enrutados usan precision reducida (4 bits para gate/up, 8 bits para down), mientras que las proyecciones de atencion y el LM head se mantienen en 8 bits, y los embeddings, normas, convoluciones y router se conservan en `bf16`, con `fp32` para los biases del router y los loop queries. La validacion mediante divergencia KL (0,0102 de media) y concordancia top-1 (95,56 %) frente a los pesos F32 de referencia es el unico dato publicado sobre la fidelidad de la cuantizacion.

## Capacidades

- Generacion de texto en el pipeline `text-generation`.
- Razonamiento y respuesta conversacional propia de un modelo de instrucciones; la model card no detalla tareas especificas.
- Arquitectura MoE con activacion dispersa (3B activos de 26B), pensada para eficiencia en inferencia.
- Ejecucion sobre hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante `tensix-runner`.
- Modo de traza (`--trace`) para benchmarks y comparacion eager frente a traced.
- No se documentan en la model card capacidades de tool calling, agentes, vision, audio ni multilingues.

## Casos de uso

- Inferencia local en entornos Tenstorrent: desplegar un modelo MoE de 26B en una chip Blackhole p300c con un presupuesto de memoria de unos 20 GB empaquetados, util para laboratorios y entornos de desarrollo que evitan GPUs convencionales.
- Investigacion sobre cuantizacion BFP: usar los pesos `bfloat4_b`/`bfloat8_b` y la metrica de divergencia KL publicada como base para estudiar el efecto de la cuantizacion por bloques en calidad de generacion.
- Referencia para desarrollo de kernels Tensix: servir como caso de prueba realista de 26B para trabajar con `tt-metal`, `ttnn` y `tensix-runner`.
- Evaluacion comparativa de hardware: usar las cifras de `tg128` y `pp512` para dimensionar latencia y consumo energetico (8,694 J/token, 43,1 W) en despliegues de una sola chip.
- Prototipado de generacion de texto conversacional en un chip de bajo consumo que compite en eficiencia energetica con soluciones GPU.
- Validacion de pipelines de cuantizacion: reproducir los scripts de exportacion (`export.json`) y la verificacion contra F32 para incorporar el flujo BFP a nuevas variantes cuantizadas.

## Benchmarks y rendimiento

Rendimiento medido en una chip Tenstorrent Blackhole p300c (QuietBox 2, `tensix-runner` y `tensix-kernels` del 2026-12-21, decodificacion de un solo usuario con traza, mediana de 3 ejecuciones; coincidencia greedy exacta 32/32 entre eager y traced). Las cifras se midieron antes del arreglo v0.2.1 y no se han repetido.

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d1024 (tok/s) | tg512 (tok/s) | Potencia de placa | Energia |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4/` | 1 | 4,20 | 4,83 | 4,80 | 4,96 | 43,1 W | 8,694 J/tok |

Calidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Mean KL a F32 (WikiText-2, 512 tokens, posiciones 256-510, 3 fragmentos) | 0,0102 |
| Concordancia top-1 | 95,56 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 20,041 GB empaquetados en `bfp4/` (el repo completo ocupa 52,2 GB por incluir otros contenidos; la model card solo describe la carpeta `bfp4/`).
- Hardware objetivo: NPUs Tenstorrent Tensix, concretamente Wormhole y Blackhole; la carpeta `bfp4/` se ejecuta en una sola chip Blackhole p300c.
- No es compatible con GPU convencionales (A100, H100, RTX 4090) ni con consumer GPU: los pesos estan almacenados sobre rejillas BFP Tensix, no en formato GGUF o safetensors estandar.
- Despliegue: exclusivamente mediante `tensix-runner` v0.2.1 o posterior, con `tensix-kernels`. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: pp512 4,20 tok/s, tg128 4,83 tok/s (d0), 4,80 tok/s (d1024) y tg512 4,96 tok/s en una Blackhole p300c, con 43,1 W y 8,694 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Rendimiento |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Tenstorrent-Tensix | 26B (3B activos) | no disponible | Apache 2.0 | Tenstorrent Tensix (`tensix-runner`) | pp512 4,20 tok/s; tg128 4,83 tok/s; KL 0,0102 |
| migtissera/Tess-4.5-26B-A3B (base) | 26B (3B activos) | no disponible | Apache 2.0 | GPU convencional, safetensors | no disponible |
| thinkingmachines/Inkling-2-Mini (modelo upstream) | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de la comparativa se limitan a lo que aparece en la model card de esta variante; no hay cifras publicadas de los modelos base o upstream en la informacion disponible.

## Limitaciones y advertencias

- LoR: no se dispone de informacion sobre sesgos del modelo, riesgo de alucinacion, idiomas ni longitud de contexto; estos datos no estan publicados en la model card.
- Compatibilidad de version: la version de `tensix-runner` anterior a la v0.2.1 intercambia las matrices gate y up de cada experto y provoca respuestas que repiten una misma frase; es obligatorio usar v0.2.1 o posterior.
- Las cifras de velocidad se midieron antes del arreglo v0.2.1 y no se han repetido en chip; el propio autor advierte que el arreglo solo se ejecuto en el simulador Blackhole, con modelos aleatorios pequenos, y que estos pesos no se han vuelto a ejecutar en chip desde entonces.
- Los pesos no son portables a GPU ni a entornos de inferencia standard; requieren hardware Tenstorrent y software especifico.
- Licencia Apache 2.0, pero el uso de modelos derivados de thinkingmachines/Inkling-2-Mini esta sujeto ademas a la Model Acceptable Use Policy de Thinking Machines Lab.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El rendimiento medido (menos de 5 tokens/s) esta lejos de ser interactivo; el caso de uso realista es de laboratorio o evaluacion, no de produccion de baja latencia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix
- Modelo base (Tess-4.5-26B-A3B): https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Modelo upstream (Inkling-2-Mini): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/tess-4.5-26b-a3b-tenstorrent-tensix/
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Release `tensix-runner` v0.2.1: https://github.com/XylolabsInc/tensix-runner/releases/tag/v0.2.1
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Politica de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo

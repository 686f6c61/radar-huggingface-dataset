# Xylolabs/granite-3.3-8b-base-Tenstorrent-Tensix

## Resumen

Granite 3.3 8B Base for Tenstorrent Tensix es una version cuantizada del modelo base `ibm-granite/granite-3.3-8b-base` de IBM, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent (Wormhole y Blackhole) mediante el stack `tt-metal`/`ttnn`. El modelo emplea cuantizacion en bloque de punto flotante (block-floating-point, BFP) con formatos `bfloat8_b` y `bfloat4_b` aplicados a las capas de atencion y MLP, mientras el resto de pesos permanece en bf16. Los pesos se almacenan como tiles nativos de Tensix, lo que permite carga directa en el hardware sin conversion en tiempo de ejecucion.

La relevancia de esta publicacion radica en que lleva un modelo de 8.000 millones de parametros a accelerators de Tenstorrent con un formato de cuantizacion disenado especificamente para la arquitectura Tensix, algo poco habitual frente al ecosistema dominado por CUDA. Con la variante BFP4 el despliegue ocupa 5,291 GB empaquetados y alcanza 32,21 tok/s sostenidos en un unico chip Blackhole p300c con 67,4 W de consumo; la variante BFP8 ocupa 9,275 GB y rinde 28,33 tok/s sostenidos con 71,1 W. Ambas variantes mantienen una divergencia baja respecto a BF16 (KL media de 0,05429 y 0,00103 respectivamente sobre 8.184 posiciones).

Se trata de un modelo base (no instruct), orientado a generacion de texto en ingles y pensado para investigadores y desarrolladores que quieran evaluar o desplegar Granite 3.3 sobre hardware Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base IBM Granite 3.3 8B) |
| Parametros totales | 8.000 millones (aproximado, segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block-floating-point: `bfloat4_b` (BFP4, atencion y MLP) y `bfloat8_b` (BFP8, atencion y MLP); resto en bf16 |
| Idiomas soportados | Ingles (segun la model card; las metricas KL se evaluaron sobre posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como Tensix tiles (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-3.3-8b-base`, un transformer decoder-only de aproximadamente 8.000 millones de parametros. Xylolabs no reentrena el modelo: aplica un proceso de cuantizacion post-entrenamiento (GPTQ sobre block-floating-point, segun el repositorio `tensix-bfp-gptq`) que convierte las matrices de atencion y MLP a formatos `bfloat4_b` o `bfloat8_b`, manteniendo el resto de pesos en bf16. Los tensores resultantes se empaquetan en tiles Tensix para su carga directa en Wormhole y Blackhole mediante `tt-metal` y `ttnn`.

La innovacion tecnica principal es el uso de block-floating-point como formato de cuantizacion nativo del hardware Tensix: cada bloque comparte un exponente y almacena mantisas de 4 u 8 bits, lo que reduce el espacio de almacenamiento y el ancho de banda de memoria con una perdida de fidelidad medible y controlada. La model card reporta una KL media frente a BF16 de 0,05429 para BFP4 y de 0,00103 para BFP8, calculada sobre 8.184 posiciones en ingles y coreano. No se proporcionan datos sobre el dataset de entrenamiento original de Granite 3.3 ni sobre si hubo RLHF o DPO, ya que esta ficha corresponde a una cuantizacion de un modelo base.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento y generacion de codigo heredados del modelo base Granite 3.3 8B.
- Ejecucion sobre aceleradores Tenstorrent Wormhole y Blackhole con el stack `tt-metal`/`ttnn`.
- Carga directa de pesos empaquetados como Tensix tiles mediante `tensix-runner`.
- Posibilidad de desempaquetar los pesos a BF16 con `tensix_bfp.packed unpack` para inspeccion o conversion.
- Decodificacion greedy verificada: coincidencia 32/32 con Transformers en BFP4 y 31/32 mas un empate en BFP8.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Evaluacion de hardware Tenstorrent en laboratorio: usar las dos variantes (BFP4 y BFP8) para medir throughput, consumo y fidelidad numerica en Wormhole o Blackhole antes de decidir un despliegue en produccion.
- Despliegue de bajo consumo en edge: la variante BFP4 ocupa 5,291 GB y consume 67,4 W en un Blackhole p300c, adecuada para entornos con restricciones termicas o de energia donde no hay GPU CUDA.
- Prototipado de pipelines de generacion de texto en ingles: servir el modelo con `tensix-runner` para tareas de completado y generacion de texto en aplicaciones internas.
- Fine-tuning posterior sobre el modelo base: desempaquetar la variante BFP8 a BF16 y reutilizarla como punto de partida para ajuste especifico, aprovechando la baja KL respecto al original (0,00103).
- Investigacion en cuantizacion block-floating-point: comparar el comportamiento de BFP4 frente a BFP8 en tareas de generacion para estudiar el impacto de la mantisa de 4 bits en atencion y MLP.
- Benchmarking de stacks alternativos: usar el modelo como carga de trabajo de referencia para medir el rendimiento de `tt-metal`/`ttnn` frente a otras versiones o configuraciones del runtime.
- Generacion de codigo asistida en entornos con aceleradores Tenstorrent: el modelo base hereda capacidades de codigo de Granite 3.3, utilizable en herramientas internas de autocompletado.

## Benchmarks y rendimiento

Rendimiento medido en Blackhole p300c (125 W TDP, batch 1, TT-NN 0.83.0 trazado, `tensix-runner` `f46e7e1`):

| Variante | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) | KL media vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BFP4 (`bfp4-packed/`) | 1 | 4.162 | 32,1 | 30,2 | 32,21 | 67,4 | 2,09 | 0,05429 |
| BFP8 (`bfp8-packed/`) | 1 | 4.163 | 28,7 | 26,5 | 28,33 | 71,1 | 2,51 | 0,00103 |

La KL se calculo sobre 8.184 posiciones en ingles y coreano. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 5,291 GB empaquetados para BFP4 y 9,275 GB para BFP8; el repositorio completo ocupa 13,8 GB.
- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole (medido en Blackhole p300c de 125 W TDP).
- No es ejecutable en GPU consumer NVIDIA ni en CPU mediante llama.cpp, Ollama o vLLM: los pesos estan en formato Tensix tile y requieren `tt-metal`/`ttnn`.
- Despliegue: `tensix-runner` (version `e4361257` o superior) o desempaquetado a BF16 con `tensix_bfp.packed unpack`.
- Throughput medido: 4.162-4.163 tok/s en prefill pp512 y 28,33-32,21 tok/s en generacion sostenida por chip.
- Eficiencia energetica: 2,09 J/tok en BFP4 y 2,51 J/tok en BFP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Granite 3.3 8B Base Tensix (BFP4/BFP8) | ~8B | no disponible | Tensix tiles (BFP4/BFP8 + bf16) | Apache 2.0 | Tenstorrent Wormhole/Blackhole |
| ibm-granite/granite-3.3-8b-base | ~8B | no disponible | safetensors BF16 | Apache 2.0 | GPU/CPU genericos |
| Otras cuantizaciones GGUF/AWQ de Granite 3.3 8B | ~8B | no disponible | GGUF, AWQ, GPTQ | Apache 2.0 | GPU consumer, CPU |

La diferencia clave frente al modelo base y a cuantizaciones convencionales es el backend: esta version solo es funcional sobre hardware Tenstorrent, a cambio de un formato nativo para Tensix y metricas de fidelidad y consumo publicadas.

## Limitaciones y advertencias

- Modelo base, no instruct: no esta alineado para seguir instrucciones ni para conversacion; requiere prompts de completado o fine-tuning.
- Solo ingles declarado en la model card, aunque las metricas KL incluyeron posiciones en coreano.
- No hay datos publicados sobre longitud de contexto, sesgos ni tasas de alucinacion en la informacion disponible.
- Dependencia total del stack Tenstorrent (`tt-metal`, `ttnn`, `tensix-runner`): no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- La cuantizacion BFP4 introduce una divergencia notablemente mayor que BFP8 (KL 0,05429 frente a 0,00103); en tareas sensibles a precision conviene usar BFP8 o desempaquetar a BF16.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 heredada del modelo base, con cambios documentados en `NOTICE`; permite uso comercial.
- El modelo tiene muy poca traccion en Hugging Face (46 descargas, 0 likes), por lo que el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq

# vcruz305/LFM3-1.7B-DFlash2-EXL3-4bpw-h3-bidir

## Resumen

`vcruz305/LFM3-1.7B-DFlash2-EXL3-4bpw-h3-bidir` es un borrador (*draft model*) para decodificacion especulativa, cuantizado en formato EXL3/REXL3 a 4 bits por peso (bpw) por el usuario vcruz305 a partir de `LiquidAI/LFM3-1.7B-DFlash2`. No es un modelo generativo autonomo: es una cabeza DFlash-2 bidireccional de 5 capas que propone 15 tokens por paso (con `block_size = 16`) para que un modelo objetivo mas grande, en concreto `vcruz305/LFM3-1.7B-SAGE-REXL3-8.00bpw`, los verifique en una sola pasada. El resultado es una decodificacion sin perdida (bit-exacta respecto al objetivo) con mayor throughput.

El modelo base pertenece a la familia LFM3 de Liquid AI y esta bajo la licencia LFM Open License v1.0. El borrador parte de la arquitectura `DFlash2DraftLfm3`, con 5 capas bidireccionales que consumen estados intermedios de las capas `[2, 6, 10, 18, 22]` del modelo objetivo. Su huella es de apenas 383.366.420 bytes (aproximadamente 365,6 MiB) en un unico `model.safetensors`, y comparte a tiempo de ejecucion los embeddings y la cabeza de salida con el checkpoint objetivo.

Su relevancia actual es practica: demuestra que se puede acelerar la inferencia de un modelo LFM3 de 1,7 B con un borrador de menos de 400 MB cuantizado a 4 bpw, integrado en el motor exllamav3/REXL3. La cuantizacion utiliza SAGE, un metodo de precision mixta propio del autor cuyo funcionamiento no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftLfm3` (borrador de decodificacion especulativa, 5 capas bidireccionales, `block_size = 16`, `prediction_tokens = 15`) |
| Parametros totales | 191.673.600 (191,7 M) segun metadatos del Hub |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 / REXL3 a 4 bpw (precision mixta SAGE) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | safetensors (exllamav3) |

Datos adicionales de configuracion: capas del objetivo consumidas como *tap layers* = `[2, 6, 10, 18, 22]`; tamano del payload = 383.366.420 bytes (365,6 MiB); modelo base = `LiquidAI/LFM3-1.7B-DFlash2` (relacion: cuantizado); libreria = `exllamav3`.

## Arquitectura y entrenamiento

El borrador replica la arquitectura `DFlash2DraftLfm3` del modelo original de Liquid AI: cinco capas de atencion bidireccional que predicen un bloque de tokens de una sola vez, tomando como entrada las activaciones de cinco capas concretas del modelo objetivo (2, 6, 10, 18 y 22). Con `block_size = 16` y `prediction_tokens = 15`, cada paso especulativo propone 15 tokens que el objetivo valida en paralelo; la verificacion garantiza que la distribucion de salida final sea identica a la del objetivo, por lo que la aceleracion no introduce degradacion de calidad. Al compartirse en tiempo de ejecucion los embeddings y la cabeza de salida con el checkpoint objetivo, el borrador solo almacena las capas internas.

El autor (vcruz305) ha aplicado una cuantizacion EXL3 a 4 bpw mediante SAGE, un metodo de precision mixta propio que no ha sido publicado. La model card no proporciona informacion sobre los datos de entrenamiento del borrador original (numero de tokens, composicion del dataset, uso de RLHF/DPO), por lo que esos detalles quedan como no disponibles.

## Capacidades

- Decodificacion especulativa sin perdida en combinacion con el modelo objetivo `vcruz305/LFM3-1.7B-SAGE-REXL3-8.00bpw`: propone 15 tokens por paso que el objetivo verifica de forma bit-exacta.
- Borrador de bloques (block drafting) bidireccional de 5 capas alimentado por las activaciones de las capas 2, 6, 10, 18 y 22 del objetivo.
- Compatible con el motor exllamav3 y con la implementacion REXL3 (soporte anadido mediante el PR REXL3/REXL3#250, que incluye soporte para la familia LFM3, DFlash-2 y prefill en FP8).
- Reutiliza a tiempo de ejecucion los embeddings y la cabeza de salida del checkpoint objetivo, lo que reduce su huella en memoria.
- No es un modelo autonomo: no genera texto por si mismo, no soporta tool calling, agentes ni capacidades multimodales propias. Estas dependen exclusivamente del modelo objetivo con el que se empareja.

## Casos de uso

- Aceleracion de la inferencia del modelo LFM3-1.7B en produccion: emparejando este borrador con `vcruz305/LFM3-1.7B-SAGE-REXL3-8.00bpw` en exllamav3/REXL3, cada paso de decodificacion propone 15 tokens que el modelo objetivo verifica en paralelo, aumentando el throughput sin alterar la distribucion de salida.
- Servicio de dos modelos en un unico nodo: la receta `TWOMODELS-ONESPARK` (DGX Spark GB10 + Hermes Agent) demuestra el despliegue conjunto de un modelo conversacional y el objetivo LFM3 con este borrador en el mismo hardware, lo que permite ofrecer generacion acelerada con un presupuesto de memoria muy ajustado (el borrador ocupa solo 365,6 MiB).
- Reduccion de latencia en respuestas largas: en aplicaciones interactivas (chat, autocompletado, generacion de codigo) la decodificacion especulativa es especialmente efectiva cuando el modelo tiende a generar tokens predecibles; el borrador de 5 capas amortiza el coste extra de verificacion con bloques de 16 tokens.
- Evaluacion de tecnicas de decodificacion especulativa: el modelo sirve como caso de estudio reproducible (con el PR REXL3#250 y la configuracion de *tap layers*) para investigadores que comparan esquemas de borradores cuantizados a 4 bpw frente a borradores en mayor precision.
- Despliegue en GPUs de consumo o nodos compactos: al pesar menos de 400 MB y reutilizar embeddings y cabeza de salida del objetivo, el coste marginal en VRAM del borrador es minimo, lo que lo hace viable junto al objetivo en GPUs de gama media/alta y en plataformas como GB10.
- Integracion en motores de inferencia con soporte EXL3: los desarrolladores de exllamav3/REXL3 pueden usar este checkpoint para validar la carga de borradores DFlash-2 cuantizados y medir la tasa de aceptacion con el tamano de bloque configurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 365,6 MiB de pesos (383.366.420 bytes) en EXL3 a 4 bpw, mas el estado de ejecucion de 5 capas y las activaciones de las *tap layers*.
- Memoria total: debe sumarse a la del modelo objetivo `vcruz305/LFM3-1.7B-SAGE-REXL3-8.00bpw` (alrededor de 1,7 B parametros a 8 bpw); el borrador reutiliza embeddings y cabeza de salida del objetivo, por lo que el incremento de VRAM es minimo.
- GPUs objetivo de la receta del autor: DGX Spark GB10 (nodo unico que sirve dos modelos a la vez).
- GPU de consumo: el tamano del borrador por si solo cabe en cualquier GPU consumer moderna (RTX 3060 de 12 GB en adelante); la viabilidad conjunta con el objetivo depende de la cuantizacion y del contexto, datos no disponibles.
- Opciones de despliegue: exllamav3 / REXL3 (con el soporte del PR REXL3/REXL3#250). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card no reporta tasa de aceptacion ni aceleracion medida.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|---|
| `vcruz305/LFM3-1.7B-DFlash2-EXL3-4bpw-h3-bidir` | Borrador especulativo DFlash-2 | 191,7 M | no disponible | EXL3/REXL3 4 bpw (SAGE) | LFM Open License v1.0 | Disponible en Hugging Face |
| `LiquidAI/LFM3-1.7B-DFlash2` | Borrador especulativo DFlash-2 (origen) | no disponible | no disponible | pesos originales | LFM Open License v1.0 | Disponible en Hugging Face |
| `vcruz305/LFM3-1.7B-SAGE-REXL3-8.00bpw` | Modelo objetivo LFM3 1.7B cuantizado | 1,7 B (segun nombre) | no disponible | EXL3/REXL3 8 bpw (SAGE) | no disponible | Disponible en Hugging Face |

No se dispone de datos de rendimiento comparativo (tasas de aceptacion, aceleracion o benchmarks) entre estas variantes.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador acoplado a un modelo objetivo compatible (disenado explicitamente para `vcruz305/LFM3-1.7B-SAGE-REXL3-8.00bpw`); no debe usarse para generar texto directamente.
- Dependencia de las *tap layers* `[2, 6, 10, 18, 22]`: cambios en la arquitectura del objetivo o en el numero de capas rompen la compatibilidad.
- El metodo de cuantizacion SAGE no esta publicado: la reproducibilidad de la cuantizacion es limitada y no se documentan perdidas de calidad (aunque la verificacion especulativa garantiza la distribucion de salida del objetivo).
- Requiere versiones concretas del motor: exllamav3 y el soporte REXL3 correspondiente al PR REXL3/REXL3#250; no hay soporte documentado para otros motores.
- Licencia LFM Open License v1.0: conviene revisar sus terminos de uso comercial y sus restricciones antes de desplegar en produccion.
- Idiomas y sesgos: no disponibles; el comportamiento linguistico heredado depende del modelo objetivo.
- Riesgo de alucinacion: heredado integramente del modelo objetivo, no del borrador.
- Documentacion escasa: la model card no detalla el contexto maximo, el rendimiento ni la tasa de aceptacion; los datos de parametros (191,7 M) provienen solo de los metadatos del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/LFM3-1.7B-DFlash2-EXL3-4bpw-h3-bidir
- Modelo base (borrador origen): https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Modelo base LFM3: https://huggingface.co/LiquidAI/LFM3-1.7B
- Checkpoint objetivo: https://huggingface.co/vcruz305/LFM3-1.7B-SAGE-REXL3-8.00bpw
- Receta de servicio (dos modelos en un Spark): https://github.com/vcruz305/TWOMODELS-ONESPARK-Muse-Glimmer-1.5-and-LFM3-REXL3
- PR de soporte REXL3 (LFM3 + DFlash-2 + FP8 prefill): https://github.com/REXL3/REXL3/pull/250
- Blog de Liquid AI sobre DFlash-2: https://www.liquid.ai/blog/lfm3-dflash2
- Documentacion de decodificacion especulativa de Liquid AI: https://docs.liquid.ai/lfm/key-concepts/speculative-decoding
- Paper citado en tags (arXiv 2612.00514): https://arxiv.org/abs/2612.00514
- Consola API de Liquid AI: https://console.liquid.ai/dashboard
- Playground de Liquid AI: https://playground.liquid.ai/

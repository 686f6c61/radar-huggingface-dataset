# Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4

## Resumen

Gemma 4 12B es un modelo multimodal any-to-any desarrollado por Google (Gemma Team), publicado bajo licencia Apache 2.0. Esta variante concreta, `Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4`, es una cuantizacion de los pesos originales realizada por Xylolabs para ejecutarse sobre las NPU Tensix de Tenstorrent (arquitectura Blackhole), empleando formatos de coma flotante por bloques (block floating point, BFP) de 4 y 8 bits.

El objetivo del modelo es permitir la inferencia de un LLM multimodal de aproximadamente 13.000 millones de parametros en hardware de aceleracion especifico de Tenstorrent, en lugar de GPU convencionales. La cuantizacion BFP4 reduce el peso empaquetado a 10,3 GB y la BFP8 a 15,7 GB, manteniendo una divergencia KL frente a BF16 de 0,073 y 0,002 respectivamente, medidas sobre 8.184 posiciones de texto en ingles y coreano.

La relevancia actual radica en la aparicion de un ecosistema de inferencia no-GPU (TT-Metal, TT-NN, TT-Forge) con herramientas propias de cuantizacion y ejecucion. El modelo base esta documentado en el informe tecnico de Gemma 4 (arXiv:2607.02770), aunque los detalles de arquitectura del modelo original no se recogen en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (any-to-any) del modelo base; pesos empaquetados como tiles Tensix |
| Parametros totales | 12.966.363.184 (12,97 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16); formatos block floating point de Tensix |
| Idiomas soportados | no disponible en la model card; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); safetensors en el repo; convertible a bf16 para Transformers |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo desde cero: es una cuantizacion post-entrenamiento (PTQ) de `google/gemma-4-12B`. La tecnica aplicada es block floating point con escalas compartidas por bloque, implementada en la herramienta `tensix-bfp-gptq` de Xylolabs. Las capas de atencion y MLP se cuantizan a bfloat4_b o bfloat8_b, mientras que el resto de componentes permanece en bf16. Los pesos se almacenan como bytes de tiles Tensix (formato nativo de la NPU) y se cargan mediante `tensix-runner`, o bien se desempaquetan a bf16 para su uso con Transformers.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La model card menciona que el modelo base incorpora una torre de vision, aunque esta no se ejecuta todavia en el dispositivo Tensix. La evaluacion de calidad de la cuantizacion se realiza mediante divergencia KL frente a BF16 sobre WikiText-2 y Wikipedia en coreano, con un limite de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto y respuesta a prompts en lenguaje natural (probado con prompts de texto en el dispositivo).
- Capacidades multimodales any-to-any heredadas del modelo base (segun el pipeline_tag), si bien la torre de vision no esta operativa en Tensix.
- Inferencia en decodificacion autoregresiva con coincidencia exacta de 32 tokens greedy frente a Transformers sobre los mismos pesos.
- Ejecucion en hardware Tenstorrent Blackhole con soporte de prefill y decode trazado.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada.
- Desempaquetado a bf16 para ejecutar el modelo en Transformers con las capacidades nativas del modelo base.

## Casos de uso

- Inferencia de LLM en hardware no-GPU: despliegue de un modelo de 13B en una NPU Tenstorrent Blackhole (TT-QuietBox 2) con un consumo medido de 61,3 W en decodificacion BFP4, adecuado para entornos con restricciones energeticas o de disponibilidad de GPU.
- Servicio de texto en produccion con latencia controlada: con 2.675 tok/s de prefill (pp512) y 18,5 tok/s de decode (tg128) en BFP4, resulta viable para asistentes conversacionales de baja concurrencia.
- Evaluacion de tecnicas de cuantizacion BFP: util como referencia para comparar la perdida de calidad (KL 0,073 en BFP4 frente a 0,002 en BFP8) en cargas reales de texto.
- Prototipado de pipelines any-to-any: al mantener el pipeline multimodal del modelo base, sirve para experimentar con entradas y salidas multimodales (con la salvedad de que la vision no corre en el dispositivo).
- Despliegue en entornos con licencia permisiva: la licencia Apache 2.0 facilita la integracion en productos comerciales sin las restricciones de otros modelos abiertos.
- Investigacion en ecosistemas TT-Metal/TT-NN: permite validar kernels y capas (se reporta PCC de al menos 0,99997 en las capas 0, 24 y 47) frente a la implementacion de referencia en Transformers.
- Ejecucion en local para pruebas de regresion: el desempaquetado a bf16 permite comparar salidas del dispositivo con Transformers en el mismo checkpoint.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificacion trazada, relojes de stock, media de 3 ejecuciones):

| Metrica | BFP4 | BFP8 |
|---|---:|---:|
| Prefill pp512 (tok/s) | 2.675 | 2.765 |
| Primer token, prompt de 512 tokens (ms) | 191,4 | 185,2 |
| Decode tg128 (tok/s) | 18,5 | 16,5 |
| Decode a profundidad 4096 (tok/s) | 17,9 | 16,0 |
| Potencia en decode (W) | 61,3 | 65,7 |
| Tamano empaquetado (GB) | 10,297 | 15,746 |
| KL media frente a BF16 | 0,07334 | 0,00201 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitectura Blackhole (probado en un chip de placa p300c / TT-QuietBox 2).
- No es un modelo para GPU convencional: los pesos estan empaquetados como tiles Tensix y requieren `tensix-runner` (version e4361257 o posterior).
- Espacio en disco: 10,3 GB para BFP4 y 15,7 GB para BFP8 (tamano del repo completo: 21,9 GB).
- Consumo medido en decodificacion: 61,3 W (BFP4) y 65,7 W (BFP8) a nivel de chip.
- Software: TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0.
- VRAM en GPU: no aplica; para ejecucion en Transformers es necesario desempaquetar a bf16 (aproximadamente 26 GB en bf16 para 12,97B parametros), lo que requiere GPU de 40 GB o superior o cuantizacion adicional.
- Opciones de despliegue: `tensix-runner` en Tensix; Transformers tras desempaquetar con `tensix_bfp.packed`.
- Throughput y latencia: ver tabla de benchmarks (prefill 2.675 tok/s, decode 18,5 tok/s en BFP4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-12B-Tenstorrent-Tensix-BFP4 | 12,97B | no disponible | Tenstorrent Blackhole | Apache 2.0 | Hugging Face |
| google/gemma-4-12B (modelo base) | 12,97B | no disponible | GPU/CPU | Apache 2.0 | Hugging Face |
| Variante BFP8 del mismo repo | 12,97B | no disponible | Tenstorrent Blackhole | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de calidad que permitan comparar frente a alternativas de la misma categoria; la comparacion se limita a formato, hardware y licencia.

## Limitaciones y advertencias

- La torre de vision no se ejecuta en el dispositivo Tensix; solo se soportan prompts de texto en esta variante.
- La cuantizacion BFP4 introduce una divergencia KL de 0,073 frente a BF16, superior a la de BFP8 (0,002); puede degradar tareas sensibles a la precision.
- Los pesos estan atados al hardware Tenstorrent y a `tensix-runner`; no son directamente utilizables en GPU sin desempaquetado previo.
- Solo se han validado 32 tokens greedy y las capas 0, 24 y 47 frente a Transformers; la equivalencia completa no esta garantizada.
- La evaluacion de calidad cubre unicamente ingles y coreano; el comportamiento en castellano no esta documentado.
- Riesgo de sesgos y alucinaciones heredado del modelo base; no se aportan datos especificos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se deben conservar los avisos de `NOTICE` con los cambios realizados.
- El modelo base `google/gemma-4-12B` debe consultarse para conocer limitaciones de contexto, idioma y alineacion, no recogidas aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-12B-Tenstorrent-Tensix/blob/main/LICENSE

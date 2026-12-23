# Xylolabs/granite-4.2-30b-Tenstorrent-Tensix

## Resumen

`Xylolabs/granite-4.2-30b-Tenstorrent-Tensix` es una cuantizacion del modelo `ibm-granite/granite-4.2-30b` de IBM, preparada por Xylolabs para ejecutarse sobre aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole). El modelo base es un transformer de 30.000 millones de parametros orientado a generacion de texto, y esta version redistribuye los pesos en formato `bfloat4_b` (block floating point de 4 bits) para atencion y MLP, manteniendo el resto en BF16.

La relevancia de esta ficha radica en que no es un checkpoint generico para GPU, sino un artefacto de despliegue especifico para hardware no-GPU: los pesos se empaquetan para el stack `tt-metal`/`ttnn` y se sirven mediante `tensix-runner` u oTensix. Con un repo de 17,7 GB empaquetado y una divergencia media de KL de 0,09391 frente a BF16, ofrece una alternativa de inferencia de bajo consumo (65,2 W en 1 chip, 183,7 W en 4 chips) para entornos que no quieren depender de CUDA.

La licencia Apache 2.0 del modelo base se mantiene, lo que facilita el uso comercial, aunque el proyecto es una iniciativa comunitaria independiente y no cuenta con respaldo de Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `ibm-granite/granite-4.2-30b`); pesos cuantizados con block floating point `bfloat4_b` en atencion y MLP, resto en BF16 |
| Parametros totales | 30.000 millones (segun nombre del modelo base; no se detalla desglose en la informacion disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point 4 bits) en atencion y MLP; BF16 en el resto; carpeta `bfp4-packed/` |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados para Tensix (`bfp4-packed/`); desembalables a BF16 con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

Esta publicacion no entrena un modelo desde cero: es una cuantizacion post-entrenamiento del checkpoint `ibm-granite/granite-4.2-30b`. El proceso aplica GPTQ con representacion `bfloat4_b` (block floating point de 4 bits con exponente compartido por bloque) a las capas de atencion y MLP, dejando el resto de tensores en BF16. El resultado se empaqueta en la carpeta `bfp4-packed/` para su carga directa en el stack `ttnn`/`tt-metal` sobre chips Wormhole y Blackhole.

La fidelidad de la cuantizacion se mide con una divergencia KL media de 0,09391 frente al modelo en BF16, calculada sobre 16.216 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en modo plano como con plantilla de chat. No se dispone de informacion sobre los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto en 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Inferencia en modo plano y con plantilla de chat (la evaluacion KL cubre ambos).
- Ejecucion sobre NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner` u oTensix.
- Soporte de paralelismo tensorial TP2 y TP4 en Blackhole (`FABRIC_1D_RING` en TP4).
- Decodificacion trazada (traced decode); MTP (multi-token prediction) desactivado en las mediciones publicadas.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada (dependen del modelo base y no se documentan aqui).

## Casos de uso

- Despliegue en clústeres Tenstorrent Blackhole (TT-QuietBox 2): el modelo esta empaquetado para `ttnn` y ofrece 10,17 tok/s sostenidos en 1 chip y 14,09 tok/s en 4 chips con 183,7 W, adecuado para entornos con NPU Tenstorrent y restricciones de consumo energetico.
- Servicio de chat multiidioma en produccion: la cobertura de 12 idiomas y la evaluacion KL en texto plano y con plantilla de chat permiten usarlo como backend de conversacion en aplicaciones con usuarios en espanol, aleman, japones, arabe, etc.
- Prototipado en hardware no-CUDA: equipos que quieran validar flujos de inferencia sin GPU pueden usar `tensix-runner run ... --chips 4` como punto de entrada reproducible.
- Evaluacion de cuantizacion block floating point: investigadores que estudien tecnicas de compresion pueden usar este checkpoint como referencia (KL 0,09391 frente a BF16 sobre 16.216 posiciones) y compararlo con otras tecnicas de cuantizacion.
- Generacion de texto por lotes con prefill intensivo: el rendimiento de prefill (1.338 tok/s en 1 chip, 1.924,94 tok/s en 4 chips para pp512) lo hace util para tareas de resumen o clasificacion sobre entradas largas.
- Inferencia energetica en el borde: con 6,410 J/token en 1 chip y 65,2 W, encaja en escenarios donde el coste por token en julios es un criterio de seleccion.
- Integracion via oTensix: el modelo se expone como `granite4.2:30b` en oTensix, por lo que puede actuar como backend de una API compatible con clientes de chat existentes.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (batch 1, decode trazado plano, MTP desactivado, `ttnn 0.83.0`; TP2/TP4 sobre `tensix-runner` del 2026-12-19 a 180 W TDP; 1 chip sobre fuente del 2026-12-12 a 125 W TDP):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.338,00 | 10,20 | 9,80 | 10,17 | 65,2 | 6,410 |
| `bfp4-packed/` | 2 | 1.905,20 | 13,38 | 12,73 | 13,31 | 103,4 | 7,772 |
| `bfp4-packed/` | 4 | 1.924,94 | 14,16 | 13,44 | 14,09 | 183,7 | 13,030 |

Fidelidad frente a BF16: KL medio de 0,09391 sobre 16.216 posiciones (WikiText-2 test y Wikipedia en coreano, plano y chat). No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole (`p300c` medido).
- Configuraciones validadas: 1, 2 y 4 chips Blackhole (TP2 y TP4 en `tensix-runner`); 1 chip con paridad 31+1/32 y 32/32 en TP2/TP4 con traced eager.
- TDP de referencia: 125 W por chip en la medicion de 1 chip; 180 W en las mediciones TP2/TP4.
- Tamano empaquetado: 17,658 GB en `bfp4-packed/` (repo total 17,7 GB).
- No cabe en GPU de consumo: los pesos estan empaquetados para Tensix, no para CUDA; para inferencia en GPU habria que desembalar a BF16 (unos 60 GB) o recurrir al modelo base.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o posterior) y oTensix (expone `granite4.2:30b`). vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato segun la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks (10,17 a 14,09 tok/s sostenidos segun numero de chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/granite-4.2-30b-Tenstorrent-Tensix` | 30B | No disponible | Tenstorrent Wormhole/Blackhole | Apache 2.0 | Hugging Face (36 descargas, 0 likes) |
| `ibm-granite/granite-4.2-30b` (base) | 30B | No disponible | GPU (BF16) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | 30B | No disponible | GPU/CPU | Apache 2.0 | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que no se proporcionan datos de modelos rivales especificos para NPU Tenstorrent. La diferencia clave frente al base es el formato de pesos (block floating point 4 bits para Tensix) y el hardware de ejecucion; frente a cuantizaciones GGUF/AWQ, el publico objetivo es distinto (NPU Tenstorrent en lugar de GPU/CPU).

## Limitaciones y advertencias

- Divergencia de cuantizacion: KL medio de 0,09391 frente a BF16, medido solo en ingles y coreano; el impacto en el resto de idiomas (incluido el espanol) no esta cuantificado.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; al heredar del modelo base, conviene revisar la model card de `ibm-granite/granite-4.2-30b`.
- Alucinacion: no se reportan tasas de alucinacion; el riesgo es el propio de un modelo de 30B sin datos de evaluacion de calidad publicados aqui.
- Contexto e idioma: la longitud de contexto no esta documentada en esta ficha; la evaluacion de fidelidad solo cubre dos idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero el proyecto es comunitario e independiente, sin respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Dependencia de hardware y software: requiere `tensix-runner` v0.2.0 o posterior y `ttnn 0.83.0`; no es portable a GPU sin desembalar a BF16.
- Adopcion muy baja: 36 descargas y 0 likes en el momento de la consulta; el ecosistema de herramientas es joven.
- MTP desactivado en las mediciones publicadas, por lo que el rendimiento de decodificacion podria variar con otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/granite-4.2-30b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
- BENCHMARKS.md: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix/blob/main/BENCHMARKS.md

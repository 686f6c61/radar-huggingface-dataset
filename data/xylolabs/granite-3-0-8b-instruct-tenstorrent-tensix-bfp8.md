# Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8` es una cuantizacion en bloque de punto flotante (block floating point) del modelo `ibm-granite/granite-3.0-8b-instruct` de IBM, publicada por Xylolabs y optimizada para aceleradores Tensix de Tenstorrent (Wormhole y Blackhole). El objetivo es ejecutar un modelo de 8.000 millones de parametros en NPUs de Tenstorrent con pesos almacenados como tiles Tensix empaquetados, reduciendo el peso en disco y el consumo energetico frente a la version BF16 original.

El repositorio ofrece dos variantes empaquetadas: BFP8 (`bfp8-packed/`, 9,277 GB) y BFP4 (`bfp4-packed/`, 5,292 GB). En ambas, las capas de atencion y MLP se cuantizan a `bfloat8_b` o `bfloat4_b` y el resto permanece en `bf16`. La variante BFP8 reporta una divergencia media de KL frente a BF16 de 0,00120 sobre 16.248 posiciones de texto en ingles y coreano, lo que indica una degradacion muy baja de la distribucion de salida.

Es relevante porque demuestra la viabilidad de servir un modelo instructivo de 8B en hardware NPU no-GPU con un throughput de decodificacion de 28,8 tok/s y un consumo de 67 W en un TT-QuietBox 2 con Blackhole p300c, a batch 1. El proyecto es una iniciativa comunitaria independiente, sin afiliacion con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Granite 3.0 8B Instruct), cuantizado en block floating point para Tensix |
| Parametros totales | 8B (heredado del modelo base; recuento sin verificar en el repo) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (`bfloat8_b` en atencion y MLP, resto `bf16`); BFP4 (`bfloat4_b` en atencion y MLP, resto `bf16`) |
| Idiomas soportados | no disponible en la informacion proporcionada (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); safetensors en el repo; convertible a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo subyacente es Granite 3.0 8B Instruct de IBM, un transformer denso de 8.000 millones de parametros afinado para instrucciones. Sobre ese base, Xylolabs aplica una cuantizacion post-entrenamiento en formato block floating point orientada a la unidad Tensix: las matrices de atencion y MLP se representan como `bfloat8_b` (BFP8) o `bfloat4_b` (BFP4) con bloques de exponente compartido, mientras que el resto de tensores (embeddings, normalizaciones, cabezas) se mantienen en `bf16`.

Los pesos se almacenan como tiles Tensix empaquetados y se cargan con `tensix-runner` (version `e4361257` o superior), o bien se desempaquetan a BF16 con `tensix-bfp-gptq`. La validacion de la cuantizacion se realiza midiendo la divergencia KL respecto al modelo BF16 sobre 16.248 posiciones de WikiText-2 y Wikipedia en coreano, con un limite de KL media de 1,5 veces la referencia Q4_K_M. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF o DPO especificos de esta publicacion; se heredan del modelo base.

## Capacidades

- Generacion de texto en modo instructivo, con plantilla de chat (chat template) compatible con el modelo base.
- Razonamiento y respuesta a instrucciones multi-turno, segun las capacidades del Granite 3.0 8B Instruct original.
- Generacion de codigo y tareas de matematicas basicas (capacidades heredadas del base, no verificadas en esta ficha).
- Soporte multilingue limitado: la evaluacion de cuantizacion cubre ingles y coreano; el conjunto completo de idiomas no esta documentado en la informacion disponible.
- Ejecucion en NPUs Tensix (Wormhole y Blackhole) mediante `tensix-runner`, con decodificacion trazada (traced decode) a batch 1.
- Compatibilidad de salida: la decodificacion greedy de 32 tokens coincide con la de `transformers`.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Inferencia de bajo consumo en edge/NPU: desplegar el modelo en un TT-QuietBox 2 con Blackhole p300c para servir generacion de texto a 28,8 tok/s con 67 W de consumo, adecuado para entornos con restricciones termicas o de potencia.
- Prototipado de aplicaciones de chat instructivo sobre hardware Tenstorrent: usar la variante BFP8 (KL 0,00120 frente a BF16) cuando se requiere fidelidad casi identica al modelo original en un nodo NPU.
- Evaluacion de cuantizacion en produccion: emplear la variante BFP4 (5,292 GB, KL 0,06716) para escenarios donde prima el ahorro de memoria y disco sobre la fidelidad exacta, comparando ambas variantes con `BENCHMARKS.md`.
- Investigacion en cuantizacion block floating point: reproducir el pipeline de `tensix-bfp-gptq` para desempaquetar a BF16 y medir el impacto de BFP8/BFP4 en tareas propias.
- Servicio de prefill intensivo: aprovechar los 4.181 tok/s de prefill (pp512) en Blackhole para procesar prompts largos de 512 tokens con un primer token en 122,5 ms.
- Integracion en pipelines de generacion de texto con `transformers`: cargar los safetensors del repo en flujos estandar cuando no se dispone de NPU Tensix, aunque el rendimiento optimizado requiere `tensix-runner`.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, batch 1, decodificacion trazada sin MTP, `tensix-runner` `f46e7e1` sobre TT-NN 0.83.0):

| Metrica | BFP8 (`bfp8-packed/`) |
|---|---|
| Prefill pp512 (tok/s) | 4.181 |
| Primer token, prompt de 512 tokens (ms) | 122,5 |
| Decode tg128 (tok/s) | 28,8 |
| Decode a profundidad 4096 (tok/s) | 26,9 |
| Potencia en decode (W) | 67,0 |

Calidad de cuantizacion (KL media frente a BF16 sobre 16.248 posiciones de ingles y coreano):

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP8 (`bfp8-packed/`) | 9,277 | 0,00120 |
| BFP4 (`bfp4-packed/`) | 5,292 | 0,06716 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: no aplica VRAM de GPU; requiere NPU Tensix (Wormhole o Blackhole). El peso empaquetado ocupa 9,277 GB (BFP8) o 5,292 GB (BFP4).
- GPU recomendadas: no disponible; el modelo esta orientado a NPUs Tenstorrent, no a GPUs NVIDIA/AMD.
- Cabe en consumer GPU: no disponible; no se documenta ejecucion en GPUs de consumo. La carga en `transformers` con safetensors es posible pero no es el objetivo de la publicacion.
- Opciones de despliegue: `tensix-runner` (`e4361257`+) para ejecucion en Tensix; `tensix-bfp-gptq` para desempaquetar a BF16; `transformers` para carga generica de safetensors.
- Latencia y throughput: en Blackhole p300c, 4.181 tok/s de prefill (pp512), 122,5 ms hasta el primer token con prompt de 512 tokens, 28,8 tok/s de decode (tg128) y 26,9 tok/s a profundidad 4096, con 67 W de consumo en decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-3.0-8b-instruct Tensix BFP8 | 8B | no disponible | KL 0,00120 a BF16; 28,8 tok/s decode en Blackhole | Apache 2.0 | Hugging Face (107 descargas) |
| Xylolabs granite-3.0-8b-instruct Tensix BFP4 | 8B | no disponible | KL 0,06716 a BF16; 5,292 GB empaquetado | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.0-8b-instruct (BF16) | 8B | no disponible en esta ficha | Referencia BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos con otras cuantizaciones (por ejemplo Q4_K_M, AWQ o GPTQ) mas alla de la referencia Q4_K_M citada como limite de KL en la model card.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,06716 frente a BF16, ordenes de magnitud mayor que BFP8 (0,00120); puede degradar tareas sensibles a la precision.
- El formato de pesos es propietario de Tensix (tiles empaquetados); requiere `tensix-runner` o desempaquetado previo con `tensix-bfp-gptq` para su uso en otros entornos.
- Dependencia de versiones concretas: `tensix-runner` `e4361257`+ y TT-NN 0.83.0; versiones distintas pueden no cargar los tiles correctamente.
- Proyecto comunitario independiente, sin afiliacion, respaldo ni patrocinio de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Los idiomas soportados no estan documentados en la informacion disponible; la validacion KL solo cubre ingles y coreano.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no deben asumirse.
- Riesgo de alucinacion y sesgos heredados del modelo base Granite 3.0 8B Instruct, no reevaluados en esta publicacion.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos ni el consumo de VRAM a partir de el.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las obligaciones de atribucion y el archivo `NOTICE` con los cambios realizados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repo: `BENCHMARKS.md` (en el propio repositorio de Hugging Face)
- Assets de marca Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg

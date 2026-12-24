# Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP

## Resumen

Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP es una version cuantizada en punto flotante de bloque (block floating point) de Qwen/Qwen2.5-7B, empaquetada en tiles Tensix para aceleradores NPU de Tenstorrent (Wormhole y Blackhole). La desarrolla Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc. El modelo contiene pesos en dos carpetas con precisiones distintas: la variante BFP4 (`bfp4-packed/`), que usa `bfloat4_b` en las capas MLP y `bfloat8_b` en atencion con el resto en bf16, y la variante BFP8 (`bfp8-packed/`), que usa `bfloat8_b` en atencion y MLP con el resto en bf16.

El objetivo es desplegar el modelo de 7.000 millones de parametros de Qwen2.5 sobre hardware Tensix con un formato de pesos nativo que explota los tiles del NPU, reduciendo el tamano de 13,2 GB (repo) a 6,269 GB empaquetado en BFP4 o 9,121 GB en BFP8. La variante BFP4 presenta un KL medio frente a BF16 de 0,05152 (medido sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano), mientras que BFP8 baja a 0,00133. Es relevante ahora porque permite ejecutar un LLM de 7B en NPUs de bajo consumo (una placa Blackhole p300c limitada a 180 W) con throughput medido de 57,82 tok/s en decodificacion batch 1 a un chip.

La ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face; no se dispone de informacion sobre arquitectura interna mas alla de lo heredado de Qwen2.5-7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen2.5-7B) |
| Parametros totales | no disponible en la informacion (el recuento de parametros esta sin verificar; tamano del repo 13,2 GB) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion (heredada del modelo base Qwen/Qwen2.5-7B) |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` en MLP (variante BFP4), `bfloat8_b` en atencion/MLP segun variante, resto en `bf16` |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | apache-2.0 (coincide con el modelo base) |
| Formato de pesos | safetensors empaquetado como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`), desempacable a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (post-training quantization, PTQ) del checkpoint Qwen/Qwen2.5-7B, realizada con la herramienta tensix-bfp-gptq de Xylolabs. La cuantizacion no altera la arquitectura interna del transformer base, sino que transforma los pesos a un formato de punto flotante de bloque compatible con los tiles Tensix del NPU. En la variante BFP4, las capas MLP se almacenan en `bfloat4_b` y la atencion en `bfloat8_b`, manteniendo el resto de tensores en bf16. En la variante BFP8, tanto atencion como MLP se guardan en `bfloat8_b`, con el resto en bf16.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO, ya que se trata de un modelo derivado por cuantizacion y no de un entrenamiento nuevo. La calidad de la cuantizacion se evalua mediante divergencia KL media frente a BF16 sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano: 0,05152 para BFP4 y 0,00133 para BFP8. La fidelidad de generacion codiciosa (greedy-32) frente a transformers fue verificada con coincidencia exacta de 32/32 tokens en configuracion de 1 chip y TP4, y 31+1/32 en TP2, con un PCC minimo por capa de al menos 0,999806.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline_tag: text-generation, idioma declarado: en).
- Razonamiento y seguimiento de instrucciones heredados de Qwen2.5-7B, aunque no se documentan capacidades especificas adicionales en la model card.
- Ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el runtime tensix-runner y las bibliotecas tt-metal, TT-NN y tt-forge.
- Desempacado a BF16 para uso con frameworks estandar mediante `python -m tensix_bfp.packed unpack`.
- Soporte de decodificacion trazada (plain traced decode) con MTP desactivado en los benchmarks; MTP no se detalla como capacidad activa.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (thinking) en la informacion disponible.

## Casos de uso

- Inferencia en NPU Tenstorrent Blackhole/Wormhole: desplegar un LLM de 7B en una TT-QuietBox 2 con 1 a 4 chips usando `tensix-runner`, aprovechando que los pesos empaquetados encajan en 6,269 GB (BFP4) o 9,121 GB (BFP8) y alcanzan 57,82 tok/s de decodificacion batch 1 a un chip con 70,3 W.
- Evaluacion de cuantizacion en punto flotante de bloque: comparar BFP4 frente a BFP8 midiendo KL medio frente a BF16 sobre WikiText-2 y Wikipedia en coreano, util para investigar el impacto de `bfloat4_b` en capas MLP.
- Servicio de generacion en ingles con restricciones termicas: en placas con limite de 180 W como Blackhole p300c, el modelo BFP4 a un chip consume 70,3 W y produce 58,27 tok/s sostenidos, lo que permite cargas en produccion con presupuesto energetico estricto.
- Despliegue escalado con tensor parallelismo: configuraciones TP2 y TP4 dan hasta 9.194,18 tok/s de prefill pp512 y 100,76 tok/s de decodificacion sostenida en 4 chips, adecuadas para procesar lotes en segundo plano.
- Pipeline de investigacion para hardware comunitario: desempacar los pesos a BF16 con tensix-bfp-gptq y ejecutar con transformers para reproducir resultados y comparar la fidelidad greedy-32 con el checkpoint original.
- Pruebas de integracion de tt-forge/tt-metal: usar este modelo como caso de prueba para validar kernels Tensix y la correccion de capas (PCC >= 0,999806) en nuevos releases del stack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card publica metricas de cuantizacion y throughput en Tenstorrent Blackhole (TT-QuietBox 2, p300c, limite 180 W, batch 1, TT-NN 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenida tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.296,26 | 57,82 | 53,67 | 58,27 | 70,3 | 1,206 |
| `bfp4-packed/` | 2 | 6.756,73 | 77,41 | 71,04 | 79,36 | 120,3 | 1,516 |
| `bfp4-packed/` | 4 | 9.194,18 | 98,56 | 87,61 | 100,76 | 214,7 | 2,131 |
| `bfp8-packed/` | 1 | 3.811,71 | 43,33 | 41,24 | 44,02 | 74,2 | 1,686 |
| `bfp8-packed/` | 2 | 6.195,61 | 59,71 | 57,11 | 64,23 | 133,3 | 2,076 |
| `bfp8-packed/` | 4 | 7.443,09 | 86,39 | 76,51 | 89,24 | 229,8 | 2,575 |

| Metrica de cuantizacion | BFP4 | BFP8 |
|---|---:|---:|
| Tamano empaquetado (GB) | 6,269 | 9,121 |
| KL medio vs BF16 (8.184 posiciones) | 0,05152 | 0,00133 |

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para NPUs Tenstorrent. El almacenamiento necesario es de 6,269 GB empaquetado en BFP4 y 9,121 GB en BFP8; el repo completo ocupa 13,2 GB.
- Hardware recomendado: Tenstorrent Wormhole y Blackhole; los benchmarks se han medido en Blackhole p300c dentro de TT-QuietBox 2 con 1, 2 y 4 chips.
- Consumo medido: de 70,3 W a 214,7 W segun configuracion y chips (limite de placa 180 W).
- GPU consumer: no disponible en la informacion; el formato de pesos empaquetado es especifico de Tensix, aunque puede desempacarse a BF16 para ejecutarse en frameworks estandar (no se detallan requisitos VRAM de esa via).
- Opciones de despliegue: `tensix-runner` (repositorio github.com/XylolabsInc/tensix-runner) con la opcion `--kernels`; el stack subyacente es tt-metal, tt-forge, TT-NN y ttnn. Desempacado a BF16 mediante `tensix-bfp-gptq`.
- Latencia y throughput: 57,82 tok/s de decodificacion tg128 con un chip en BFP4, hasta 100,76 tok/s sostenidos con 4 chips; prefill pp512 de 4.296,26 tok/s (1 chip) a 9.194,18 tok/s (4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP | 7B (recuento sin verificar) | no disponible | 57,82 tok/s decodificacion 1 chip (BFP4); KL 0,05152 vs BF16 | Apache 2.0 | Hugging Face, formato Tensix |
| Xylolabs/Qwen2.5-7B-Tensix-BFP8 | 7B (recuento sin verificar) | no disponible | 43,33 tok/s decodificacion 1 chip (BFP8); KL 0,00133 vs BF16 | Apache 2.0 | Hugging Face, formato Tensix |
| Qwen/Qwen2.5-7B (modelo base) | 7B | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | Hugging Face, safetensors BF16 |

No se dispone de datos de otros modelos cuantizados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documenta una evaluacion especifica; al ser una cuantizacion a 4 bits en MLP, la divergencia KL de 0,05152 frente a BF16 indica degradacion medible, ampliamente superior a la de BFP8 (0,00133).
- Sesgos: no se aportan datos sobre sesgos; el idioma declarado es unicamente ingles, por lo que el uso en otros idiomas puede degradar la calidad aunque la evaluacion KL incluya Wikipedia en coreano.
- Limitacion de idioma: los metadatos declaran `en`; conviene validar el comportamiento multilingue antes de produccion.
- Restricciones de licencia: Apache 2.0, igual que el modelo base, con modificaciones documentadas en `NOTICE`; no hay restricciones conocidas para uso comercial dentro de los terminos de la licencia.
- Acoplamiento a hardware: los pesos estan empaquetados como tiles Tensix; su uso directo requiere tensix-runner, tt-metal/tt-forge y los kernels correspondientes. Para frameworks convencionales hay que desempacar a BF16.
- Estado del proyecto: las pruebas de fidelidad (greedy-32 y PCC) se realizaron con versiones concretas del stack (TT-NN 0.83.0 y builds fechados del 14 al 18 de diciembre de 2026); cambios en las versiones pueden afectar la reproducibilidad.
- Marcas registradas: proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El recuento de parametros esta sin verificar en Hugging Face; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-tenstorrent-tensix/
- BENCHMARKS.md: disponible en la raiz del repositorio del modelo en Hugging Face

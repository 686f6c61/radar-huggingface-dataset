# Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix

## Resumen

Surogate3.7-35B-A3B-Tenstorrent-Tensix es una cuantizacion de los pesos del modelo base surogate/Surogate3.7-35B-A3B, empaquetada en tiles Tensix para aceleradores Tenstorrent (Wormhole y Blackhole). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35B parametros totales y 3B activos por token, disenado para generacion de texto. Esta version la publica Xylolabs (proyecto comunitario independiente, no afiliado a Tenstorrent Inc.) bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que no es un checkpoint generico para GPU, sino un formato especifico de despliegue en NPU: los pesos se almacenan en `bfp4-packed/` como tiles Tensix con cuantizacion block-floating-point (MLP y expertos enrutados en `bfloat4_b`, atencion en `bfloat8_b`, normas y embeddings en `bf16`). El repositorio ocupa 21,655 GB empaquetados y reporta una perdida media de KL frente a BF16 de 0,04871 con un Top-1 del 90,69 % en las pruebas del autor.

El modelo se publico en diciembre de 2026 y, en el momento de la consulta, no tiene descargas ni likes registrados. No se dispone de informacion sobre idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun el modelo base surogate/Surogate3.7-35B-A3B |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point: MLP y expertos enrutados `bfloat4_b`, atencion `bfloat8_b`, normas y embeddings `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix en `bfp4-packed/`; desempaquetables a BF16 con tensix-bfp-gptq |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Surogate3.7-35B-A3B: un transformer con capas de mezcla de expertos, con 35B parametros totales y 3B activos por token. Esta ficha no documenta detalles adicionales del modelo base (tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO o innovaciones concretas como decodificacion especulativa); esa informacion debe consultarse en la model card del checkpoint original.

La contribucion tecnica de esta variante es la cuantizacion orientada al hardware: los pesos se convierten a formatos block-floating-point (`bfloat4_b` y `bfloat8_b`) y se empaquetan en tiles Tensix compatibles con el stack tt-metal/ttnn. El autor reporta que la salida trazada (traced) coincide con la salida eager en 32 de 32 casos sobre silicio Blackhole, y que la referencia en float32 de 35B excede el limite de 200 GB de memoria del host, por lo que no se pudo ejecutar esa verificacion. El proceso de cuantizacion se documenta en el repositorio tensix-bfp-gptq.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base MoE; no se detallan evaluaciones especificas en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales: no disponible (no se mencionan modo thinking, vision ni audio).
- Ejecucion en aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante tensix-runner y tensix-kernels sobre TT-NN 0.83.0.

## Casos de uso

- Inferencia de texto en NPU Tenstorrent: el caso principal. El modelo se carga con `tensix-runner run` sobre tiles `bfp4-packed/`, lo que permite generar texto en Blackhole (por ejemplo, TT-QuietBox 2) sin GPU. Es adecuado porque el formato esta disenado para el stack tt-metal/ttnn y evita conversion en tiempo de ejecucion.
- Despliegue de bajo consumo energetico: en Blackhole p300c con limite de placa de 180 W y batch 1, el autor mide 60,6 W con 1 chip y 102,9 W con 2 chips, con 0,759 J/token y 1,073 J/token respectivamente. Encaja en entornos con restricciones termicas o de energia.
- Servicio con dos chips en tensor parallel: con TP2 se alcanza 2.460,84 tok/s en prefill pp512 y 86,60 tok/s en decode tg128, frente a 1.931,56 y 67,18 tok/s con un solo chip. Util para maximizar throughput en un nodo TT-QuietBox 2.
- Evaluacion y desarrollo de kernels: el checkpoint sirve como carga de trabajo representativa de 35B MoE para validar kerneles Tensix y comparar decodificacion eager frente a traced (el autor verifica coincidencia 32/32).
- Desempaquetado a BF16 para analisis: con `tensix_bfp.packed unpack` se reconstruye una version BF16 util para depuracion, comparacion de calidad o conversion a otros formatos.
- Prototipado de cuantizacion block-floating-point: el par de repositorios tensix-bfp-gptq y tensix-kernels permite reproducir el flujo de cuantizacion y medir KL frente a BF16 (0,04871 reportado) en otros modelos.

## Benchmarks y rendimiento

El autor publica metricas de calidad de cuantizacion y de rendimiento en Blackhole:

| Metrica | Valor |
|---|---|
| Tamano empaquetado | 21,655 GB |
| KL media frente a BF16 | 0,04871 |
| Top-1 (%) | 90,69 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, batch 1, decode traced sin MTP):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1.931,56 | 67,18 | 66,80 | 79,82 | 60,6 | 0,759 |
| 2 | 2.460,84 | 86,60 | 85,11 | 95,89 | 102,9 | 1,073 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores corresponden a tensix-runner `ce67aea` (1 chip) y `f80b900` (2 chips TP2) con tensix-kernels `02d7470` sobre TT-NN 0.83.0.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole). No es un checkpoint para GPU; los pesos estan empaquetados en tiles Tensix.
- Memoria: el repositorio empaquetado ocupa 21,655 GB; el desempaquetado a BF16 de un modelo de 35B requiere varias decenas de GB (el autor indica que la referencia float32 de 35B supera el limite de 200 GB de memoria del host).
- Configuracion medida: 1 chip Blackhole p300c (limite de placa 180 W) y 2 chips en TP2 en TT-QuietBox 2.
- Compatibilidad con GPU de consumo: no aplica en este formato; para GPU habria que usar el modelo base o desempaquetar a BF16 y convertir a otro formato.
- Despliegue: tensix-runner con tensix-kernels sobre TT-NN 0.83.0; descarga con `hf download --include "bfp4-packed/*"`.
- Latencia y throughput: ver tabla de benchmarks (67,18 tok/s decode con 1 chip, 86,60 tok/s con 2 chips en tg128).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| Surogate3.7-35B-A3B-Tenstorrent-Tensix | 35B totales, 3B activos | no disponible | Apache 2.0 | Tiles Tensix bfp4-packed, NPU Tenstorrent |
| surogate/Surogate3.7-35B-A3B (modelo base) | 35B totales, 3B activos | no disponible | Apache 2.0 | Pesos originales, uso general |
| Alternativas MoE de ~35B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria ni datos de rendimiento de tareas para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Dependencia de hardware: el formato `bfp4-packed/` solo es utilizable en NPU Tenstorrent con el stack tt-metal/ttnn; no se puede cargar directamente en vLLM, llama.cpp u Ollama sin desempaquetar y reconvertir.
- Perdida de calidad por cuantizacion: el autor reporta KL media de 0,04871 y Top-1 del 90,69 % frente a BF16; implica degradacion medible respecto al modelo base.
- Verificacion parcial: la comparacion traced frente a eager se hizo en 32/32 casos, pero no se pudo validar contra una referencia float32 completa por el limite de memoria del host.
- Idiomas y contexto: no disponibles en los metadatos; no se puede asumir soporte multilingue ni una ventana concreta.
- Sesgos y alucinacion: no documentados en esta ficha; deben evaluarse en el modelo base.
- Licencia: Apache 2.0, permisiva para uso comercial, con modificaciones anotadas en `NOTICE`.
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; ecosistema de herramientas (tensix-runner, tensix-kernels, tensix-bfp-gptq) en desarrollo activo con commits concretos citados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo

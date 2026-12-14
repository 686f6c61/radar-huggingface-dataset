# Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix

## Resumen

Mistral-7B-v0.3-Tenstorrent-Tensix es una distribucion cuantizada del modelo Mistral-7B-v0.3 de Mistral AI, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No es un modelo nuevo: reutiliza los pesos del transformer denso de 7.248 millones de parametros de Mistral-7B-v0.3, pero los almacena en formatos de bloque en coma flotante (block floating point, BFP) empaquetados como tiles de Tensix, de modo que se cargan directamente en el hardware sin conversion en tiempo de ejecucion.

El problema que resuelve es la brecha entre los checkpoints estandar de Hugging Face (safetensors en bf16/fp16) y el formato nativo que esperan las tarjetas de aceleracion de Tenstorrent. El repositorio ofrece dos variantes: BFP4 (atencion y MLP en bfloat4_b, resto en bf16, 4,466 GB) y BFP8 (atencion y MLP en bfloat8_b, 7,956 GB), con una divergencia de distribucion medida como KL medio frente a BF16 de 0,01882 y 0,00040 respectivamente.

Es relevante para quienes despliegan inferencia en hardware alternativo a GPU: la variante BFP8 alcanza 4.698 tok/s de prefill (pp512) y 30,8 tok/s de decodificacion (tg128) en un solo chip Blackhole de una placa p300c, con un consumo de 65,6 W en decodificacion. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Mistral-7B-v0.3), pesos almacenados como tiles Tensix en block floating point |
| Parametros totales | 7.248 millones (7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Mistral-7B-v0.3) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible (la evaluacion KL cubre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); no safetensors estandar, aunque el tag del repo incluya safetensors; convertible a bf16 con `tensix_bfp.packed` |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-v0.3, un transformer decoder-only denso de Mistral AI. Esta publicacion no reentrena ni afina el modelo: aplica cuantizacion post-entrenamiento de tipo block floating point (BFP) sobre las capas de atencion y MLP, manteniendo el resto de pesos en bf16. El resultado se empaqueta como bytes de tile Tensix para que tt-metal/ttnn los consuma directamente en las NPU Wormhole y Blackhole.

La innovacion tecnica esta en el pipeline de cuantizacion y empaquetado (proyecto tensix-bfp-gptq) y en el runner (tensix-runner). Los pesos empaquetados son identicos a la rejilla sin empaquetar salvo por el signo del cero (-0.0 se carga como +0.0). La validacion de precision se hace con divergencia KL sobre 8.184 posiciones de texto en ingles y coreano (test de WikiText-2 y Wikipedia en coreano), con un limite de KL medio de 1,5 veces la referencia Q4_K_M. En dispositivo, 32 tokens con decodificacion greedy igualan a transformers sobre los mismos pesos, y las capas 0, 16 y 31 coinciden con PCC de al menos 0,99998. No se detalla composicion del dataset de entrenamiento original ni si hubo RLHF/DPO, por ser informacion del modelo base no incluida aqui.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas del modelo base (la evaluacion documentada cubre ingles y coreano).
- Razonamiento y respuesta a preguntas de proposito general, heredados de Mistral-7B-v0.3.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Inferencia en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante tensix-runner.
- Decodificacion trazada (traced decode) para reducir overhead en el dispositivo.
- Conversion a bf16 para su uso en transformers si se necesita fuera de la NPU.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia en NPU Tenstorrent: cargar `bfp8-packed/` en un chip Blackhole y servir generacion de texto con 30,8 tok/s de decodificacion y 65,6 W, adecuado para entornos con restricciones de consumo energetico.
- Prototipado en placas TT-QuietBox 2: usar el modelo como carga de trabajo de referencia para validar pipelines tt-metal/ttnn y medir latencia de primer token (109 ms con prompt de 512 tokens).
- Evaluacion de cuantizacion BFP: comparar BFP4 (4,466 GB, KL 0,01882) frente a BFP8 (7,956 GB, KL 0,00040) para decidir el equilibrio precision/memoria en un despliegue concreto.
- Generacion de texto en lote pequeno: con batch 1 y decodificacion plana, sirve para asistentes de texto de baja concurrencia donde el coste energetico importa mas que el throughput agregado.
- Investigacion en hardware alternativo: reproducir los benchmarks de BENCHMARKS.md y comparar con GPU para estudiar el rendimiento de NPU en modelos de 7B.
- Integracion en pipelines de CI para hardware Tenstorrent: usar el runner para pruebas de regresion de precision (PCC por capa, igualdad de tokens greedy) antes de desplegar cambios en tt-metal.
- Exportacion a bf16: descomprimir con `tensix_bfp.packed` para reutilizar los pesos en transformers en un servidor con GPU cuando no se dispone de NPU.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip de placa p300c, batch 1, decodificacion plana sin MTP, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones con tensix-runner `580d273` sobre TT-NN 0.83.0:

| Metrica | BFP8 (`bfp8-packed/`) |
|---|---|
| Prefill pp512 (tok/s) | 4.698 |
| Primer token con prompt de 512 tokens (ms) | 109,0 |
| Decodificacion tg128 (tok/s) | 30,8 |
| Decodificacion a profundidad 4096 (tok/s) | 29,2 |
| Consumo en decodificacion (W) | 65,6 |

Precision frente a BF16 (KL medio sobre 8.184 posiciones de ingles y coreano):

| Variante | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| BFP4 | 4,466 | 0,01882 |
| BFP8 | 7,956 | 0,00040 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole; probado en un chip Blackhole de placa p300c (TT-QuietBox 2).
- Memoria: la variante BFP4 ocupa 4,466 GB empaquetada y la BFP8 7,956 GB; debe caber en la memoria del dispositivo Tensix elegido.
- Software: tensix-runner `e4361257` o posterior; TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0 en las pruebas publicadas.
- Despliegue: tensix-runner para ejecucion en dispositivo; `tensix_bfp.packed` (tensix-bfp-gptq) para descomprimir a bf16 y usar con transformers.
- GPU consumer: no aplica como destino principal; el modelo esta pensado para NPU Tenstorrent, no para CUDA.
- Latencia y throughput: ver tabla de benchmarks (prefill 4.698 tok/s, decodificacion 30,8 tok/s, primer token 109 ms en Blackhole).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Mistral-7B-v0.3-Tenstorrent-Tensix (BFP8) | 7B | no disponible | Tiles Tensix (NPU Tenstorrent) | Apache 2.0 | Hugging Face, 113 descargas |
| mistralai/Mistral-7B-v0.3 (original) | 7B | no disponible | safetensors bf16/fp16 (GPU/CPU) | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF de Mistral-7B-v0.3 (Q4_K_M como referencia) | 7B | no disponible | GGUF (CPU/GPU via llama.cpp) | Apache 2.0 | Hugging Face |

La comparativa de rendimiento con GPU no esta disponible en la informacion proporcionada; solo se aporta la referencia Q4_K_M como limite de KL, sin cifras de throughput comparables.

## Limitaciones y advertencias

- Dependencia de hardware: el modelo solo se ejecuta de forma nativa en NPU Tenstorrent Tensix; fuera de ese hardware requiere descompresion a bf16.
- Precision reducida en BFP4: KL medio de 0,01882 frente a BF16, muy superior al 0,00040 de BFP8; puede degradar tareas sensibles a la precision.
- Idiomas: la validacion KL solo cubre ingles y coreano; el rendimiento en castellano no esta documentado.
- Sesgos y alucinaciones: heredados de Mistral-7B-v0.3; no se documenta mitigacion adicional en esta publicacion.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; conviene consultar la model card del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero se deben conservar los avisos de licencia y el fichero NOTICE con los cambios.
- Versionado: el repositorio elimino las carpetas sin empaquetar (`bfp4/`, `bfp8/`) el 2026-12-12; scripts antiguos que apunten a esas rutas fallaran.
- Requiere tensix-runner `e4361257` o posterior; versiones anteriores no cargan los pesos empaquetados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix/blob/main/BENCHMARKS.md

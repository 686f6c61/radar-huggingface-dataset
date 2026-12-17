# Xylolabs/Qwen3-32B-Tenstorrent-Tensix

## Resumen

Qwen3-32B-Tenstorrent-Tensix es una cuantizacion de los pesos de Qwen/Qwen3-32B empaquetada especificamente para NPUs Tenstorrent Blackhole (arquitectura Tensix). El modelo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su proposito es permitir la ejecucion del modelo base de 32.000 millones de parametros en aceleradores Tensix mediante tiles empaquetados en formato block floating point de 4 bits (`bfloat4_b`).

La cuantizacion cubre las capas de atencion y MLP en `bfloat4_b` mientras el resto de tensores permanece en `bf16`, lo que reduce el repositorio a 20,678 GB empaquetados frente al tamano del modelo original en precision completa. La evaluacion reportada por el autor indica una divergencia media KL de 0,0533 respecto a BF16 y un top-1 del 90,61 % sobre 16.240 posiciones de WikiText-2 y Wikipedia en coreano, tanto en modo plano como con plantilla de chat.

Su relevancia radica en que demuestra inferencia de un modelo de 32B en hardware alternativo a GPU (Blackhole p300c con limite de 180 W por placa), con metricas de rendimiento y consumo energetico publicadas: hasta 2.462 tok/s de prefill y 45,3 tok/s de decodificacion en configuracion de 4 chips con TP4, con 5,402 J/token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-32B); pesos empaquetados como tiles Tensix |
| Parametros totales | 32B (modelo base Qwen3-32B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Block floating point 4 bits (`bfloat4_b`) en atencion y MLP; `bf16` en el resto |
| Idiomas soportados | No disponible (la evaluacion incluye WikiText-2 en ingles y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`), safetensors; desempaquetable a BF16 |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una cuantizacion post-entrenamiento de Qwen/Qwen3-32B, un transformer denso de 32B parametros. El proceso de cuantizacion, implementado en la herramienta `tensix-bfp-gptq` de Xylolabs, convierte las matrices de atencion y MLP a formato block floating point `bfloat4_b` y las empaqueta como tiles nativos de Tensix para su ejecucion directa sobre TT-NN (version 0.83.0) en NPUs Blackhole. El resto de tensores se mantiene en `bf16`.

Los pesos se distribuyen en el directorio `bfp4-packed/` con un tamano empaquetado de 20,678 GB. El autor reporta verificacion de fidelidad: en 1 chip y 2 chips, la decodificacion greedy de 32 tokens coincide con `transformers` en 31+1/32 y 30+2/32 respectivamente, con PCC por capa mayor o igual a 0,999946. No se dispone de informacion sobre el dataset de calibracion, el numero de tokens de entrenamiento del modelo base ni si hubo etapas de RLHF o DPO en Qwen3-32B.

## Capacidades

- Generacion de texto en modo plano y con plantilla de chat (evaluado en ambos formatos).
- Razonamiento y conversacion multi-turno heredados de Qwen3-32B.
- Capacidades multilingues del modelo base, con evaluacion parcial en coreano.
- Ejecucion en hardware Tenstorrent Blackhole mediante `tensix-runner` y kernels `tensix-kernels`.
- Soporte de paralelismo de tensor (TP2 y TP4) para escalar a 2 y 4 chips.
- Desempaquetado a BF16 para inspeccion o uso fuera de Tensix mediante `tensix-bfp-gptq`.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia en NPUs Tenstorrent Blackhole: despliegue de un modelo de 32B en TT-QuietBox 2 con 1, 2 o 4 chips, aprovechando el empaquetado nativo de tiles y el soporte TP de `tensix-runner`.
- Servicio de generacion de texto con restricciones energeticas: con 3,879 J/token en 1 chip y 90,4 W de consumo, es adecuado para entornos donde el presupuesto de potencia es limitado (p. ej. 180 W por placa p300c).
- Evaluacion de cuantizacion block floating point: util como referencia para investigadores que comparan `bfloat4_b` frente a BF16 con metricas KL y top-1 sobre WikiText-2 y Wikipedia en coreano.
- Prototipado de pipelines de decodificacion trazada: el modelo se ejecuta con decodificacion trazada plana (MTP desactivado), lo que permite medir latencia y throughput en configuraciones de 1 a 4 chips.
- Investigacion en hardware alternativo a GPU: permite validar cargas de trabajo LLM de 32B en aceleradores Tensix sin depender de CUDA.
- Conversacion con plantilla de chat: el autor valida el modelo en modo chat-templated, por lo que es apto para asistentes conversacionales sobre el stack de Tenstorrent.
- Desempaquetado y reutilizacion: los pesos pueden convertirse a BF16 con `tensix-bfp-gptq` para analisis de calidad o para servir como punto de partida en otras herramientas.

## Benchmarks y rendimiento

Calidad de cuantizacion (16.240 posiciones sobre WikiText-2 test y Wikipedia en coreano, plano y chat-templated):

| Formato | Mean KL a BF16 | Top-1 (%) |
|---|---:|---:|
| Xylolabs BFP4 (`bfp4-packed/`) | 0,0533 | 90,61 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decodificacion trazada plana, MTP off):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.085,94 | 22,92 | 21,14 | 23,30 | 90,4 | 3,879 |
| 2 | 1.866,56 | 37,23 | 33,82 | 38,66 | 163,3 | 4,224 |
| 4 (pre-pack grid) | 2.462,22 | 45,27 | 43,62 | 45,30 | 244,7 | 5,402 |

Fidelidad frente a `transformers`: coincidencia greedy-32 de 31+1/32 en 1 chip y 30+2/32 en 2 chips, con PCC por capa mayor o igual a 0,999946. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Blackhole (probado en p300c con limite de 180 W por placa y en TT-QuietBox 2).
- Tamano de pesos empaquetados: 20,678 GB en `bfp4-packed/`, lo que exige memoria de dispositivo suficiente para el modelo completo mas activaciones y KV cache.
- Escalado: configuraciones validadas de 1, 2 y 4 chips con TP1, TP2 y TP4 respectivamente.
- Consumo: 90,4 W (1 chip), 163,3 W (2 chips) y 244,7 W (4 chips) en las condiciones de benchmark indicadas.
- Despliegue: `tensix-runner` (commits `ce67aea` para 1c, `f80b900` para 2c TP2, `c8ea506` para 4c TP4) con `tensix-kernels` (`02d7470`) sobre TT-NN 0.83.0.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- No se dispone de datos de VRAM para GPU consumer; el formato esta orientado exclusivamente a Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-32B-Tenstorrent-Tensix (este) | 32B | No disponible | Tiles Tensix `bfp4-packed`, Blackhole | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |
| Qwen/Qwen3-32B (base) | 32B | No disponible en la informacion | BF16/safetensors, GPU | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-32B (p. ej. GPTQ/AWQ/GGUF) | 32B | No disponible | 4-8 bits, GPU/CPU | Apache 2.0 (heredada) | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otras cuantizaciones en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion `bfloat4_b` introduce perdida de calidad medible: KL media de 0,0533 y top-1 del 90,61 % respecto a BF16, por lo que no es equivalente al modelo base en precision completa.
- El formato esta empaquetado para Tensix/Blackhole; no es directamente cargable en GPUs sin desempaquetar a BF16 con `tensix-bfp-gptq`.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos de esta cuantizacion; hereda los del modelo base Qwen3-32B.
- La evaluacion de calidad se limita a WikiText-2 y Wikipedia en coreano (16.240 posiciones); no hay benchmarks estandar de razonamiento, codigo o matematicas.
- El proyecto es comunitario e independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio registra 0 descargas y 0 likes en la fecha de consulta, lo que indica un nivel de adopcion muy bajo y poca validacion externa.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el archivo `NOTICE`.
- No se dispone de informacion sobre la longitud de contexto efectiva tras la cuantizacion ni sobre el comportamiento en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-32B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3-32B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md

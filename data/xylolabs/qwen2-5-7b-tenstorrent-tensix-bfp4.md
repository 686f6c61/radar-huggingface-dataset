# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4 es una cuantizacion especifica de Qwen/Qwen2.5-7B orientada a aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo no es una variante nueva de Qwen, sino un empaquetado de pesos en formato de bloque en coma flotante (block floating point) adaptado a las tiles Tensix, con un precision por carpeta: la variante BFP4 usa `bfloat4_b` en las capas MLP, `bfloat8_b` en atencion y `bf16` en el resto.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 7B parametros sobre hardware NPU no-GPU con un consumo energetico moderado (70,3 W en un solo chip Blackhole p300c con limite de placa de 180 W) y velocidades de decodificacion de 57,82 tok/s en un chip, escalando hasta 98,56 tok/s con cuatro chips en TP4. El repositorio ocupa 13,2 GB e incluye dos carpetas empaquetadas (BFP4 de 6,269 GB y BFP8 de 9,121 GB), con una degradacion medida en KL respecto a BF16 de 0,05152 para BFP4 y 0,00133 para BFP8 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano.

La licencia es Apache 2.0, heredada del modelo base, y el proyecto se declara como iniciativa comunitaria independiente no afiliada a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B), pesos empaquetados en tiles Tensix con block floating point |
| Parametros totales | 7B (modelo base Qwen2.5-7B); recuento sin verificar en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en MLP, `bfloat8_b` en atencion, `bf16` en resto); BFP8 (`bfloat8_b` en atencion y MLP, `bf16` en resto); pesos empaquetados en tiles Tensix; posible desempaquetado a BF16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); desempaquetado a BF16 mediante `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-7B: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y capas MLP con activacion SwiGLU. La contribucion de Xylolabs no es el entrenamiento del modelo base, sino el proceso de cuantizacion post-entrenamiento (GPTQ con block floating point) y el empaquetado de pesos en el formato nativo de las tiles Tensix de Tenstorrent, de modo que la inferencia se ejecuta mediante el stack `tt-metal`/`ttnn` y `tt-forge`.

Los pesos se distribuyen en dos carpetas con precision distinta por tipo de capa. En BFP4, las capas MLP se cuantizan a `bfloat4_b`, la atencion a `bfloat8_b` y el resto permanece en `bf16`; en BFP8, atencion y MLP usan `bfloat8_b` y el resto `bf16`. La fidelidad respecto al modelo BF16 se mide con KL divergence sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano: 0,05152 para BFP4 y 0,00133 para BFP8. No se proporciona informacion sobre datos de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en esta ficha.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen2.5-7B (no se detallan capacidades especificas en la informacion disponible).
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante el stack `tt-metal`/`ttnn` y `tt-forge`.
- Inferencia con prefill y decode trazados (plain traced decode, MTP desactivado en las mediciones).
- Soporte de paralelismo tensorial (TP2 y TP4) con `FABRIC_1D_RING`.
- Decodificacion greedy verificada contra transformers: coincidencia 32/32 en 1 chip y TP4, 31+1/32 en TP2, con PCC minimo por capa >= 0,999806.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware NPU de bajo consumo: el modelo BFP4 en un solo chip Blackhole p300c consume 70,3 W y alcanza 57,82 tok/s en decode tg128, lo que lo hace adecuado para despliegues en el borde o en entornos con restricciones termicas y de potencia donde no se quiere depender de GPU.
- Servicio de generacion de texto en ingles con escalado horizontal: con TP4 se alcanzan 98,56 tok/s en decode tg128 y 9.194,18 tok/s en prefill pp512, util para servir peticiones concurrentes de chat o completado en un nodo TT-QuietBox 2.
- Prototipado y evaluacion de cuantizacion: las dos carpetas (BFP4 y BFP8) permiten comparar el compromiso entre tamano (6,269 GB frente a 9,121 GB), fidelidad KL (0,05152 frente a 0,00133) y rendimiento energetico (1,206 J/tok frente a 1,686 J/tok en 1 chip) antes de fijar una configuracion de produccion.
- Investigacion en formatos block floating point: el repositorio y la herramienta `tensix-bfp-gptq` permiten desempaquetar a BF16 y estudiar el impacto de `bfloat4_b`/`bfloat8_b` en capas concretas (MLP frente a atencion) sobre la calidad del modelo.
- Pipelines de generacion por lotes con requisitos de eficiencia energetica: la metrica de energia por token (1,206 J/tok en BFP4 con 1 chip) permite dimensionar costes operativos en despliegues con muchas peticiones cortas.
- Benchmarking de stacks de inferencia alternativos: el modelo sirve como carga de referencia para comparar `tt-metal`/`ttnn` frente a otras implementaciones, dado que se publican cifras de prefill, decode, potencia y energia por configuracion de chips.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), p300c con limite de placa de 180 W, batch 1, decode trazado simple (MTP off) sobre TT-NN 0.83.0:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sustained tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.296,26 | 57,82 | 53,67 | 58,27 | 70,3 | 1,206 |
| `bfp4-packed/` | 2 | 6.756,73 | 77,41 | 71,04 | 79,36 | 120,3 | 1,516 |
| `bfp4-packed/` | 4 | 9.194,18 | 98,56 | 87,61 | 100,76 | 214,7 | 2,131 |
| `bfp8-packed/` | 1 | 3.811,71 | 43,33 | 41,24 | 44,02 | 74,2 | 1,686 |
| `bfp8-packed/` | 2 | 6.195,61 | 59,71 | 57,11 | 64,23 | 133,3 | 2,076 |
| `bfp8-packed/` | 4 | 7.443,09 | 86,39 | 76,51 | 89,24 | 229,8 | 2,575 |

Fidelidad respecto a BF16 (KL divergence sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| `bfp4-packed/` | 6,269 | 0,05152 |
| `bfp8-packed/` | 9,121 | 0,00133 |

Coincidencia greedy-32 con transformers: 32/32 en 1 chip y TP4, 31+1/32 en TP2; PCC minimo por capa >= 0,999806. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo se ejecuta sobre NPUs Tenstorrent, no sobre GPU. El tamano empaquetado es de 6,269 GB (BFP4) y 9,121 GB (BFP8) en disco.
- GPU recomendadas: no aplica; el formato de pesos esta empaquetado para tiles Tensix de Wormhole y Blackhole. Para GPU habria que desempaquetar a BF16 con `tensix-bfp-gptq` y usar el modelo base Qwen2.5-7B.
- Cabe en consumer GPU: no en su formato empaquetado; el modelo base BF16 requiere aproximadamente 14-16 GB de VRAM para inferencia, lo que encaja en GPUs de 24 GB como la RTX 4090 tras desempaquetar.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con kernels Tensix; stack `tt-metal`/`ttnn` 0.83.0; `tt-forge`; descarga via `hf download` con `--include "bfp4-packed/*"`.
- Latencia y throughput: en 1 chip Blackhole p300c, 57,82 tok/s en decode tg128 y 4.296,26 tok/s en prefill pp512 con BFP4; en 4 chips, 98,56 tok/s en decode y 9.194,18 tok/s en prefill. Consumo de 70,3 W (1 chip) a 214,7 W (4 chips) y energia de 1,206 a 2,131 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4 | 7B | No disponible | Tiles Tensix empaquetadas (BFP4/BFP8), NPU Tenstorrent | Apache 2.0 | Hugging Face, 64 descargas |
| Qwen/Qwen2.5-7B (base) | 7B | No disponible en esta ficha | Safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-7B (GPTQ/AWQ/GGUF) | 7B | No disponible en esta ficha | GPTQ/AWQ/GGUF, GPU/CPU | Apache 2.0 | Hugging Face |

La diferencia clave frente a las alternativas es el backend: esta variante solo es directamente ejecutable en NPUs Tenstorrent, mientras que el modelo base y sus cuantizaciones habituales se ejecutan en GPU o CPU. En fidelidad, BFP8 (KL 0,00133) es practicamente indistinguible de BF16, mientras que BFP4 (KL 0,05152) introduce una degradacion medible a cambio de reducir el tamano de 9,121 GB a 6,269 GB y mejorar el throughput y la eficiencia energetica.

## Limitaciones y advertencias

- El modelo esta orientado exclusivamente a hardware Tenstorrent Tensix (Wormhole, Blackhole); no es ejecutable directamente en GPU sin desempaquetar a BF16.
- La model card declara solo ingles como idioma soportado, aunque la evaluacion KL incluye Wikipedia en coreano; no hay garantia de calidad multilingue.
- La cuantizacion BFP4 introduce una KL media de 0,05152 respecto a BF16, lo que puede degradar tareas sensibles a la precision (razonamiento numerico, codigo).
- El recuento de parametros del repositorio esta sin verificar; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento extendido; no asumirlas en produccion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las mediciones de rendimiento se realizaron con decode trazado simple (MTP off) y batch 1; el rendimiento con lotes mayores o MTP activado no esta documentado.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-7B; no se han publicado evaluaciones especificas de seguridad o sesgo para esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben reflejarse en el archivo NOTICE segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: ./BENCHMARKS.md (en el repositorio de Hugging Face)

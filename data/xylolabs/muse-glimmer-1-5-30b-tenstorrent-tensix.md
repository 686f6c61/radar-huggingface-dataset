# Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix

## Resumen

Muse-Glimmer-1.5-30B-Tenstorrent-Tensix es una exportacion cuantizada del modelo multimodal base meta-models/Muse-Glimmer-1.5-30B, publicada por Xylolabs para su ejecucion en aceleradores NPU de Tenstorrent con arquitectura Tensix (Blackhole y Wormhole). El modelo conserva el pipeline image-text-to-text del original: acepta texto e imagenes como entrada y genera texto, con el encoder de vision, los embeddings, las normas y la LM head mantenidos en BF16.

La relevancia de esta publicacion radica en que aplica cuantizacion en bloque de punto flotante (block-floating-point) con formatos propietarios `bfloat4_b` y `bfloat8_b`, empaquetados en tiles para los kernels de `tt-metal`/`ttnn`. Se ofrecen tres variantes: `bfp4-packed` (23,4 GB empaquetados), `bfp4-mlp-packed` (25,6 GB) y `bfp8-packed` (36,0 GB), lo que permite ajustar el equilibrio entre fidelidad y huella de memoria en hardware Tenstorrent.

A diferencia de las cuantizaciones GGUF o AWQ orientadas a GPU, este export esta disenado especificamente para el stack de software de Tenstorrent (`tensix-runner`, `tensix-kernels`, TT-NN 0.83.0) y no para transformers estandar, aunque el repositorio declara la libreria `transformers` para los metadatos. La licencia es Apache 2.0 con una politica de uso adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; familia de arquitectura no detallada en la informacion) |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8) en bloque, segun variante; resto en BF16 |
| Idiomas soportados | No disponibles (la evaluacion de KL incluye WikiText-2 y Wikipedia en coreano) |
| Licencia | Apache 2.0 (con politica de uso `USAGE_POLICY.md`) |
| Formato de pesos | safetensors empaquetados en tiles (`bfp4-packed`, `bfp4-mlp-packed`, `bfp8-packed`); desempaquetables a BF16 safetensors |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base meta-models/Muse-Glimmer-1.5-30B (numero de capas, tipo de atencion, dimension del encoder de vision ni composicion del dataset de entrenamiento) en la informacion proporcionada. La model card solo indica que el export es una cuantizacion del commit `4bc2b4050e6e` del modelo base y que el pipeline es image-text-to-text.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion en bloque de punto flotante implementado por `tensix-bfp-gptq`: matrices de atencion y MLP se almacenan en `bfloat4_b` o `bfloat8_b` con tiles empaquetados para Tensix, mientras que encoder de vision, embeddings, normas y LM head permanecen en BF16. Se reportan verificaciones de fidelidad: KL media frente a BF16 de 0,09073 (bfp4), 0,07303 (bfp4-mlp) y 0,00464 (bfp8) sobre 15.112 posiciones de WikiText-2 y Wikipedia coreana, con top-1 de 89,82 %, 91,07 % y 98,60 % respectivamente; y una coincidencia 32/32 entre decodificacion eager y traced greedy-32 en las cinco configuraciones medidas, con PCC por capa >= 0,999985 en `bfp4-packed`.

## Capacidades

- Generacion de texto a partir de imagenes y texto (pipeline image-text-to-text).
- Razonamiento multimodal heredado del modelo base (no se detallan modalidades adicionales).
- Ejecucion en NPUs Tenstorrent Blackhole y Wormhole mediante `tensix-runner` y `tensix-kernels`.
- Soporte de decodificacion traced y eager; la model card indica que MTP (multi-token prediction) estaba desactivado en las mediciones.
- Soporte de tensor-parallelismo (TP2, TP4) para repartir el modelo entre varios chips.
- Proceso de desempaquetado a BF16 safetensors para otras herramientas (`tensix_bfp.packed unpack`).
- No se documentan tool calling, function calling, capacidades de agente ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar el modelo en un TT-QuietBox 2 (1, 2 o 4 chips Blackhole p300c) usando `bfp4-packed`, con un throughput medido de 24,84 tok/s (1 chip) a 50,99 tok/s (4 chips, TP4) en tg128 d0.
- Escenarios con limite de memoria: la variante `bfp4-packed` reduce el peso empaquetado a 23,4 GB frente a los 36,0 GB de `bfp8-packed`, permitiendo cargar el modelo completo en configuraciones de 2 chips.
- Servicios de descripcion y analisis de imagenes: al ser un modelo image-text-to-text, permite generar descripciones o respuestas sobre contenido visual; requiere validar la calidad con datos propios por la ausencia de benchmarks publicados.
- Evaluacion comparativa de cuantizacion: usar las tres variantes y las metricas KL/top-1 publicadas para medir la degradacion real de fidelidad en tareas propias.
- Investigacion sobre cuantizacion en block-floating-point para NPUs: el stack `tensix-bfp-gptq` permite experimentar con tiles y formatos `bfloat4_b`/`bfloat8_b`.
- Integracion via el Model Zoo de Xylolabs: la model card apunta a una guia de ejecucion ([modelzoo.xylolabs.com](https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-tenstorrent-tensix/)) para desplegar el modelo en entornos de desarrollo asistidos por agentes.
- Punto de partida para portar el modelo a GPUs convencionales: el desempaquetado a BF16 safetensors permite reutilizar los pesos en otros pipelines, aunque con mayor huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican datos de fidelidad de cuantizacion y de rendimiento en Blackhole:

| Metrica | `bfp4-packed` | `bfp4-mlp-packed` | `bfp8-packed` |
|---|---:|---:|---:|
| Tamano empaquetado (GB) | 23,409 | 25,624 | 35,991 |
| KL media a BF16 | 0,09073 | 0,07303 | 0,00464 |
| Top-1 (%) | 89,82 | 91,07 | 98,60 |

Rendimiento en Blackhole p300c (limite 180 W, batch 1, decodificacion de texto traced, MTP desactivado):

| Variante | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed` | 1 | 1.227,93 | 24,84 | 23,98 | 25,15 | 82,3 | 3,273 |
| `bfp4-packed` | 2 (TP2) | 1.790,81 | 40,79 | 40,03 | 42,67 | 164,5 | 3,855 |
| `bfp4-packed` | 4 (TP4) | 2.164,01 | 50,99 | 49,87 | 55,04 | 277,3 | 5,038 |
| `bfp4-mlp-packed` | 4 (TP4) | 2.061,44 | 48,34 | 47,30 | 52,00 | 271,8 | 5,226 |
| `bfp8-packed` | 4 (TP4) | 1.678,72 | 39,20 | 38,61 | 41,46 | 282,4 | 6,812 |

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole y Wormhole); los datos de rendimiento se tomaron sobre Blackhole p300c con TT-QuietBox 2 de 1, 2 y 4 chips.
- Huella de memoria empaquetada: 23,4 GB (`bfp4-packed`), 25,6 GB (`bfp4-mlp-packed`) y 36,0 GB (`bfp8-packed`); el repositorio completo ocupa 66,5 GB.
- No se indica compatibilidad con GPUs NVIDIA/AMD ni con GPUs de consumo; no hay datos de VRAM para CUDA.
- Software requerido: `tensix-runner` (fuente del 2026-12-19), `tensix-kernels` (fuente del 2026-12-17) y TT-NN 0.83.0, con `FABRIC_1D` en 2 chips y `FABRIC_1D_RING` en 4 chips.
- Opciones de despliegue: `tensix-runner run` sobre directorios `*-packed`; desempaquetado a BF16 con `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack ...`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: segun la tabla de benchmarks de Blackhole (por ejemplo, 55,04 tok/s sostenidos con 4 chips en `bfp4-packed` a 277,3 W).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos Tenstorrent de la misma familia ni comparaciones con cuantizaciones de terceros del modelo base.

| Modelo | Variante | Tamano empaquetado | Hardware | Licencia |
|---|---|---:|---|---|
| Muse-Glimmer-1.5-30B-Tenstorrent-Tensix (bfp4) | BFP4/BFP8 block-FP | 23,4 GB | Blackhole/Wormhole | Apache 2.0 |
| Muse-Glimmer-1.5-30B-Tenstorrent-Tensix (bfp4-mlp) | BFP4 MLP + BFP8 atencion | 25,6 GB | Blackhole/Wormhole | Apache 2.0 |
| Muse-Glimmer-1.5-30B-Tenstorrent-Tensix (bfp8) | BFP8 en atencion y MLP | 36,0 GB | Blackhole/Wormhole | Apache 2.0 |
| meta-models/Muse-Glimmer-1.5-30B (base, BF16) | pesos originales | no disponible | GPU/NPU general | Apache 2.0 (segun export) |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) ni evaluaciones de alucinacion, sesgos o seguridad del modelo base.
- La evaluacion de cuantizacion se limita a 15.112 posiciones de WikiText-2 y Wikipedia coreana; puede no representar el comportamiento en idioma castellano ni en tareas de razonamiento largo.
- La variante `bfp4-packed` tiene un top-1 de 89,82 % frente a BF16, lo que implica degradacion perceptible; para uso sensible conviene `bfp8-packed` (98,60 %).
- El export esta orientado exclusivamente a Tenstorrent Tensix; no es directamente ejecutable con transformers, vLLM o llama.cpp estandar.
- La longitud de contexto y los idiomas soportados no se detallan en la informacion; no asumir cobertura multilingue amplia.
- La model card indica que MTP (multi-token prediction) estaba desactivado en las mediciones; el rendimiento con MTP activo no se documenta.
- Proyecto comunitario independiente: no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 va acompanada de una politica de uso (`USAGE_POLICY.md`) cuyo contenido no se reproduce en la informacion; conviene revisarla antes de uso comercial.
- Cambios respecto al modelo base documentados en `NOTICE`, no detallados en la informacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Detalle de benchmarks: `BENCHMARKS.md` en el repositorio del modelo
- Politica de uso: `USAGE_POLICY.md` en el repositorio del modelo

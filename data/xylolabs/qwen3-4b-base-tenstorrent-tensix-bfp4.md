# Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4 es una cuantizacion comunitaria del modelo Qwen/Qwen3-4B-Base de Alibaba Qwen, preparada por Xylolabs para ejecutarse en hardware Tenstorrent Tensix (familia Blackhole). El modelo mantiene la arquitectura causal decoder-only de 4.000 millones de parametros (3.600 millones sin embeddings) y 36 capas del original, pero cuantiza las matrices de atencion y MLP a formatos de bloque de coma flotante propietarios de Tensix (`bfloat4_b` y `bfloat8_b`), almacenados como tiles.

La distribucion incluye dos variantes empaquetadas: `bfp4-packed/` (3,607 GB, cuantizacion 4 bits en atencion y MLP, con el resto de tensores en BF16) y `bfp8-packed/` (5,424 GB, cuantizacion 8 bits). La degradacion medida frente al BF16 original es de una KL media de 0,04765 para BFP4 y 0,00126 para BFP8 sobre 8.184 posiciones de texto plano en ingles y coreano.

Es relevante porque muestra la via de despliegue de modelos Qwen3 sobre aceleradores Tenstorrent mediante las librerias `tt-metal`, `ttnn` y el runner comunitario `tensix-runner`, con resultados de rendimiento publicados en TT-QuietBox 2 (hasta 170,69 tok/s en generacion con 2 chips en BFP4). No es un modelo nuevo ni un fine-tuning: es un artefacto de inferencia cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (dense, GQA: 32 cabezas Q / 8 KV, 36 capas, qk layernorm) |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point de Tensix) en atencion y MLP; resto de tensores en BF16 |
| Idiomas soportados | No disponible en la model card (el modelo base Qwen3 se preentrena sobre 119 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Base, un transformer causal denso con 36 capas y atencion con query-key layernorm. Segun la model card heredada del modelo base, Qwen3 se preentreno sobre 36 billones de tokens en 119 idiomas mediante un esquema de tres fases: la primera centrada en modelado de lenguaje general, la segunda en razonamiento (STEM, codigo, logica) y la tercera en comprension de contexto largo, ampliando la longitud de secuencia hasta 32k tokens. Los hiperparametros se ajustaron mediante estudios de scaling law separados para modelos densos y MoE.

La intervencion de Xylolabs consiste en cuantizacion post-entrenamiento a bloques de coma flotante propietarios de Tensix: `bfloat4_b` para las matrices de atencion y MLP en la variante BFP4, y `bfloat8_b` en la variante BFP8, conservando BF16 en el resto de tensores y almacenando todo como tiles Tensix en lugar de tensores estandar. El pipeline de cuantizacion y desempaquetado reside en el repositorio `tensix-bfp-gptq` (modulo `tensix_bfp.packed`), y el runtime de ejecucion en `tensix-runner` (v0.4.0 o posterior) sobre `ttnn`. No se documenta en la informacion disponible si hubo RLHF, DPO o entrenamiento adicional sobre el modelo base.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas del modelo base; la cuantizacion se valida sobre texto en ingles y coreano.
- Modelado de lenguaje y conocimiento general heredado del preentrenamiento de Qwen3-4B-Base (no es un modelo instruct: es la variante Base, por lo que no incluye alineamiento conversacional ni modo thinking).
- Razonamiento matematico y de logica basico derivado de la fase 2 de preentrenamiento del modelo base.
- Capacidad de continuacion de codigo y texto tecnico.
- Procesamiento de contexto largo hasta 32.768 tokens.
- Ejecucion en hardware Tenstorrent Blackhole con decodificacion trazada (traced decode) y paralelismo tensorial TP2 y TP4 mediante `FABRIC_1D_RING`.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia de bajo coste energetico en Blackhole: con BFP4 en un solo chip se miden 0,616 J/token en decodificacion y 125,10 tok/s en regimen estable, lo que lo hace apto para despliegues con restricciones de consumo (por ejemplo, periferia con 180 W TDP para `p300c`).
- Servicio de generacion de texto en contexto largo: la ventana de 32.768 tokens permite tareas de resumen o continuacion sobre documentos extensos, manteniendo el modelo en un chip con BFP4 (3,607 GB empaquetados) o en dos chips si se requiere mayor throughput (170,69 tok/s estables).
- Procesamiento por lotes de textos multilingues: la cuantizacion se valida contra BF16 en 8.184 posiciones en ingles y coreano, por lo que es adecuado para clasificacion, etiquetado o generacion de lotes en estos idiomas con perdida controlada (KL 0,04765 en BFP4, 0,00126 en BFP8).
- Prototipado sobre aceleradores Tenstorrent: sirve como referencia para integrar un modelo Qwen3 denso en `tt-forge`, `ttnn` y `tensix-runner`, validando exactitud (greedy decode coincide 32/32 con Transformers en 1, 2 y 4 chips, PCC minima por capa >= 0,999965).
- Integracion en `oTensix` bajo el nombre corto `qwen3-base:4b` para entornos que gestionan varios modelos en un mismo dispositivo Tenstorrent.
- Sustituir el modelo de 8 bits por el de 4 bits en despliegues de dos chips: BFP4 en 2 chips alcanza 154,94 tok/s en tg128 con 128,9 W, frente a 121,69 tok/s y 135,6 W de BFP8, siendo preferible cuando el margen de calidad lo permite.
- Modelo base para experimentos de cuantizacion: sirve como punto de partida para investigadores que quieran estudiar el impacto de block floating point en modelos Qwen3 de 4B.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre Tenstorrent Blackhole `p300c` (180 W TDP, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`, TP2/TP4 con `FABRIC_1D_RING`):

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Estable (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.298,56 | 113,83 | 92,00 | 125,10 | 77,1 | 0,616 |
| `bfp4-packed/` | 2 | 8.107,77 | 154,94 | 129,04 | 170,69 | 128,9 | 0,755 |
| `bfp4-packed/` | 4 | 7.824,92 | 146,73 | 124,72 | 160,68 | 204,1 | 1,270 |
| `bfp8-packed/` | 1 | 4.116,11 | 84,53 | 64,85 | 88,64 | 80,9 | 0,913 |
| `bfp8-packed/` | 2 | 6.530,79 | 121,69 | 104,40 | 130,29 | 135,6 | 1,041 |
| `bfp8-packed/` | 4 | 7.692,98 | 131,67 | 113,68 | 143,78 | 225,5 | 1,568 |

Calidad frente a BF16 (KL media sobre 8.184 posiciones de ingles y coreano):

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| BFP4 (`bfloat4_b` en atencion y MLP) | 3,607 | 0,04765 |
| BFP8 (`bfloat8_b` en atencion y MLP) | 5,424 | 0,00126 |

Exactitud: coincidencia de decodificacion greedy 32/32 frente a Transformers en 1, 2 y 4 chips, con PCC minima por capa >= 0,999965. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica VRAM, el despliegue es sobre hardware Tenstorrent Blackhole; los tamanos empaquetados son 3,607 GB (BFP4) y 5,424 GB (BFP8).
- Hardware recomendado: Tenstorrent Blackhole `p300c` (180 W TDP); probado en TT-QuietBox 2 con 1, 2 y 4 chips. No hay resultados publicados para Wormhole ni para GPU convencionales.
- GPU consumer: el artefacto esta en tiles Tensix; para cargarlo en GPU habria que desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` (repositorio `tensix-bfp-gptq`) y usar un runtime estandar, pero no se documenta este flujo en la model card.
- Opciones de despliegue: `tensix-runner` v0.4.0 o posterior, `ttnn` 0.83.0, integracion en `oTensix` con el nombre `qwen3-base:4b`, y `tt-forge` como etiqueta del artefacto.
- Latencia y throughput: en BFP4 con 1 chip, pp512 5.298,56 tok/s y decodificacion a 125,10 tok/s; con 2 chips, 8.107,77 tok/s en prefill y 170,69 tok/s estables.
- La primera ejecucion compila los kernels y tarda mas tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Qwen3-4B-Base-Tenstorrent-Tensix BFP4 | 4,0B | 32.768 | tiles Tensix bfloat4_b + BF16 | Apache 2.0 | Blackhole (1/2/4 chips) | 125,10 tok/s estables en 1 chip; KL 0,04765 |
| Qwen3-4B-Base-Tenstorrent-Tensix BFP8 | 4,0B | 32.768 | tiles Tensix bfloat8_b + BF16 | Apache 2.0 | Blackhole (1/2/4 chips) | 88,64 tok/s estables en 1 chip; KL 0,00126 |
| Qwen/Qwen3-4B-Base | 4,0B | 32.768 | safetensors BF16 | Apache 2.0 | GPU/aceleradores via Transformers | No se documentan en la informacion disponible |

La comparativa frente a otros modelos cuantizados de 4B (por ejemplo, cuantizaciones GGUF o AWQ de Qwen3-4B-Base) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una KL media de 0,04765 frente a BF16, ordenes de magnitud mayor que la de BFP8 (0,00126); no es apta para tareas que exijan maxima fidelidad numerica.
- No es un modelo instructivo: es la variante Base de Qwen3-4B-Base, sin alineamiento conversacional ni etiquetas think; puede producir respuestas no alineadas o divagaciones.
- Al ser un modelo denso de 4B, el riesgo de alucinacion en conocimiento factual es el propio de su escala; conviene validar en dominios criticos.
- La validacion de calidad se limita a 8.184 posiciones de texto plano en ingles y coreano; el comportamiento en otros idiomas, codigo o tareas largas no esta medido en la model card.
- Los pesos estan almacenados como tiles Tensix; no se pueden cargar directamente con `transformers` en GPU sin desempaquetado previo a BF16.
- El proyecto es independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial segun la model card del modelo base; se recomienda revisar `NOTICE` para los cambios introducidos por Xylolabs.
- El recuento de parametros y las cifras de rendimiento corresponden a la documentacion del autor; no se han reproducido de forma independiente.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados sin capa adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-base-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq (etiquetas v0.4.0 en tensix-kernels)
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- BENCHMARKS.md del modelo: https://huggingface.co/Xylolabs/Qwen3-4B-Base-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Paper Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/

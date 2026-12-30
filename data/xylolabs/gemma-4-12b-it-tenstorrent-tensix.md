# Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix

## Resumen

Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix es una exportacion cuantizada en bloque de punto flotante (block-floating-point) del modelo google/gemma-4-12B-it, empaquetada en tiles nativos para las NPU Tensix de Tenstorrent. La publica el proyecto independiente Xylolabs y su proposito es permitir la ejecucion del modelo Gemma 4 de 12.000 millones de parametros sobre aceleradores Tenstorrent (Blackhole, Wormhole) mediante el runtime tensix-runner y la pila tt-metal/ttnn, en lugar de GPU convencionales.

El repositorio ofrece dos variantes: BFP4 (atencion y MLP en `bfloat4_b`, con cabeza de salida, vision, audio y resto en `bf16`), de 10,297 GB, y BFP8 (atencion y MLP en `bfloat8_b`), de 15,747 GB. La variante BFP8 presenta una divergencia de distribucion muy baja frente al modelo base (KL media de 0,00183 y top-1 del 98,35 % sobre 8.048 posiciones de plantilla de chat en ingles y coreano), mientras que BFP4 reduce el peso aproximadamente un 35 % a costa de mayor degradacion (KL 0,12030, top-1 87,96 %).

Es relevante ahora porque amplia el ecosistema de inferencia de Gemma 4 a hardware alternativo a NVIDIA/AMD, con benchmarks publicados en Blackhole p300c (hasta 77,15 tok/s en decodificacion con 4 chips en BFP4) y un modelo de licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base transformer multimodal de google/gemma-4-12B-it; pesos reempaquetados en tiles Tensix con cuantizacion block-floating-point (`bfloat4_b` / `bfloat8_b`) |
| Parametros totales | 12B (segun denominacion del modelo base google/gemma-4-12B-it) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en atencion y MLP; resto `bf16`) y BFP8 (`bfloat8_b` en atencion y MLP; resto `bf16`) |
| Idiomas soportados | No disponibles (la evaluacion de KL/top-1 cubre ingles y coreano) |
| Licencia | Apache 2.0 (declarada por el modelo base; cambios documentados en `NOTICE`) |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`) con metadatos safetensors/transformers; desembalable a `bf16` para Transformers 5.10+ |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada de google/gemma-4-12B-it. No se ha reentrenado: Xylolabs aplica una cuantizacion de punto flotante por bloques (block-floating-point) empaquetada en tiles Tensix, usando formatos `bfloat4_b` y `bfloat8_b` de la pila ttnn. En BFP4 y BFP8 las capas de atencion y MLP se cuantizan en 4 u 8 bits por bloque, mientras que la cabeza de salida con pesos atados, la vision, el audio y el resto de modulos permanecen en `bf16`.

La exportacion se distribuye como carpetas empaquetadas (`bfp4-packed`, `bfp8-packed`) que el runtime tensix-runner v0.4.0 o posterior descomprime y ejecuta con kernels nderes (tensix-kernels). Para uso con Transformers 5.10+ se incluye la herramienta `python -m tensix_bfp.packed unpack` del repositorio tensix-bfp-gptq, que desembala los pesos a `bf16`. No se dispone de informacion sobre datos de entrenamiento, RLHF/DPO ni innovaciones de decodificacion especulativa, ya que corresponden al modelo base y no se documentan en esta model card.

## Capacidades

- Generacion de texto y conversacion con plantilla de chat (se evaluan posiciones de plantilla de chat en ingles y coreano).
- Capacidades multimodales any-to-any heredadas del modelo base, con modulos de vision y audio conservados en `bf16`.
- Ejecucion sobre NPU Tenstorrent Tensix (Blackhole, Wormhole) mediante tensix-runner, tt-metal y ttnn.
- Inferencia trazada con kernels (`--kernels`, `--trace`) para reducir latencia de ejecucion.
- Escalado multi-chip: los benchmarks cubren 1, 2 y 4 chips Blackhole p300c.
- Desembalado a `bf16` para su uso en Transformers 5.10+.
- Integracion en oTensix bajo el nombre corto `gemma4-it:12b`.
- No se documentan capacidades explicitas de tool calling, agentes o modo de razonamiento en la informacion disponible.

## Casos de uso

- Inferencia en aceleradores Tenstorrent sin GPU: despliegue de un modelo de 12B en servidores con Blackhole p300c usando tensix-runner, apropiado cuando se busca eficiencia energetica (1,587 J/token en BFP4 con 1 chip).
- Prototipado de cargas multimodales en hardware alternativo: al mantener vision y audio en `bf16`, el modelo permite explorar entradas de imagen y audio en NPU Tensix.
- Servicio de chat de baja concurrencia en borde o laboratorio: con 45,53 tok/s en un solo chip BFP4, es adecuado para asistentes internos o entornos de investigacion con poco trafico.
- Escalado horizontal con 4 chips: la configuracion BFP4 de 4 chips alcanza 77,15 tok/s en decodificacion, util para servicios de generacion de texto con mayor demanda.
- Evaluacion de fidelidad de cuantizacion: los dos paquetes permiten comparar BFP4 (top-1 87,96 %) y BFP8 (top-1 98,35 %) para decidir el compromiso entre tamano y calidad.
- Integracion en pipelines existentes de Transformers: desembalando a `bf16` con `tensix_bfp.packed unpack`, se puede usar el modelo en entornos de desarrollo habituales para pruebas de regresion antes de portarlo a la NPU.
- Investigacion sobre formatos block-floating-point: el repositorio y sus benchmarks sirven como referencia empirica de calidad y rendimiento de `bfloat4_b`/`bfloat8_b` en modelos de 12B.

## Benchmarks y rendimiento

Calidad frente al modelo base (sobre 8.048 posiciones de plantilla de chat en ingles y coreano):

| Carpeta | Precision | Tamano (GB) | KL media | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-packed/` | `bfloat4_b` atencion/MLP; resto `bf16` | 10,297 | 0,12030 | 87,96 |
| `bfp8-packed/` | `bfloat8_b` atencion/MLP; resto `bf16` | 15,747 | 0,00183 | 98,35 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decodificacion simple, kernels trazados, ttnn 0.83.0, solo ruta de texto):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.189 | 45,53 | 44,23 | 74,1 | 1,587 |
| `bfp4-packed/` | 2 | 2.969 | 58,04 | 53,08 | 116,7 | 1,934 |
| `bfp4-packed/` | 4 | 4.864 | 77,15 | 73,56 | 233,0 | 2,777 |
| `bfp8-packed/` | 1 | 2.159 | 31,86 | 29,73 | 76,4 | 2,299 |
| `bfp8-packed/` | 2 | 3.261 | 52,46 | 50,00 | 144,7 | 2,614 |
| `bfp8-packed/` | 4 | 3.202 | 61,26 | 58,33 | 245,0 | 3,547 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c, Wormhole), no GPU CUDA.
- Tamano en disco: 10,297 GB para BFP4 y 15,747 GB para BFP8 (el repositorio completo ocupa 21,9 GB).
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c (TT-QuietBox 2).
- Runtime: tensix-runner v0.4.0 o posterior, kernels tensix-kernels (rama v0.4.0), ttnn 0.83.0.
- Despliegue alternativo: desembalado a `bf16` para Transformers 5.10+, lo que permite ejecutar el modelo en GPU con VRAM suficiente para 12B en bf16 (no se documenta una estimacion concreta).
- Latencia y throughput: entre 29,73 y 77,15 tok/s en decodificacion segun carpeta y numero de chips; prefilling de 512 tokens entre 2.159 y 4.864 tok/s.
- La primera ejecucion compila los kernels y tarda mas.
- Consumo medido: de 74,1 W (1 chip BFP4) a 245,0 W (4 chips BFP8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente al base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix (BFP4/BFP8) | 12B | No disponible | KL 0,12030 / 0,00183; top-1 87,96 % / 98,35 % | Apache 2.0 | Hugging Face, tensix-runner |
| google/gemma-4-12B-it (modelo base) | 12B | No disponible | Referencia | Apache 2.0 | Hugging Face, Transformers |
| Otras exportaciones cuantizadas de gemma-4-12B-it (p. ej. GGUF, GPTQ, AWQ para GPU) | 12B | No disponible | No disponible | Segun autor | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparacion se limita a la relacion con el modelo base y a la naturaleza del formato de exportacion.

## Limitaciones y advertencias

- La cuantizacion BFP4 provoca una degradacion notable: KL media de 0,12030 y top-1 del 87,96 %, frente al 98,35 % de BFP8. No se recomienda BFP4 para tareas sensibles a la coherencia.
- La evaluacion de fidelidad solo cubre 8.048 posiciones en ingles y coreano (WikiText-2 y Wikipedia coreana); no hay evidencia publicada sobre otros idiomas, codigo, matematicas ni tareas multimodales.
- El modelo esta orientado a hardware Tenstorrent Tensix; no funciona en GPU NVIDIA/AMD sin desembalar a `bf16` para Transformers 5.10+.
- Requiere tensix-runner v0.4.0 o posterior; versiones anteriores no son compatibles.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), lo que limita la comparacion con otros modelos.
- La documentacion no detalla sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base; deben consultarse en la model card de google/gemma-4-12B-it.
- La licencia Apache 2.0 se hereda del modelo base; el proyecto no esta afiliado ni respaldado por Tenstorrent Inc., y Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto comunitario joven con soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels (rama v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio oTensix: https://github.com/XylolabsInc/oTensix
- Tablas completas de benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)

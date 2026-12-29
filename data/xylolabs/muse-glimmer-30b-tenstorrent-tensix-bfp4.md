# Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4

## Resumen

Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4 es una version cuantizada en bloque (block floating point, `bfloat4_b`) de los pesos del modelo multimodal meta-models/Muse-Glimmer-30B, empaquetada especificamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack tt-metal, ttnn y tt-forge. La publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y distribuye los pesos en carpetas tile-packed con un formato por carpeta.

El modelo base es un modelo image-text-to-text de 30.000 millones de parametros (segun el nombre del checkpoint; el recuento de parametros del repo no esta verificado). La contribucion de esta ficha no es un modelo nuevo, sino un formato de cuantizacion optimizado para el bloque de matriz Tensix: atencion y MLP en `bfloat4_b` y el resto en `bf16`, con una carpeta alternativa en `bfloat8_b`. El paquete `bfp4-packed/` ocupa 23,409 GB y presenta una divergencia media de KL de 0,03407 frente a BF16 sobre 15.880 posiciones de texto en ingles y coreano.

Es relevante ahora porque permite ejecutar un modelo multimodal de 30B en hardware no-GPU (TT-QuietBox 2 con cuatro chips Blackhole p300c) con un throughput sostenido medido de 55 tok/s y 4,985 J/tok, lo que abre la evaluacion de NPUs Tensix como alternativa de inferencia en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; cuantizacion block floating point sobre Tensix) |
| Parametros totales | 30B segun el nombre del checkpoint (recuento del repo sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (mencionado por el tamano de cache: 1,7 GB para un contexto de 32K) |
| Tipos de cuantizacion | `bfloat4_b` (BFP4, atencion y MLP) y `bfloat8_b` (BFP8, atencion y MLP); resto en `bf16` |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0, con politica de uso (`USAGE_POLICY.md`) del modelo base |
| Formato de pesos | safetensors tile-packed para Tensix (`bfp4-packed/`, `bfp8-packed/`); desempacable a rejilla BF16 safetensors para Transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de su naturaleza multimodal image-text-to-text y su pipeline tag. Esta ficha describe una cuantizacion post-entrenamiento: los pesos originales en BF16 se transforman a block floating point con bloques `bfloat4_b` o `bfloat8_b` en las capas de atencion y MLP, manteniendo el resto en `bf16`. El empaquetado es tile-packed, con un formato por carpeta, y se ejecuta sobre el stack de Tenstorrent (tt-metal, ttnn, tt-forge) mediante kernels propios (`tensix-kernels` v0.4.0) y el runner `tensix-runner`.

La innovacion tecnica destacable es el uso de BFP4/BFP8 en lugar de cuantizacion entera: el bloque flotante preserva el rango dinamico por bloque y reduce el error de cuantizacion. La model card reporta una KL media de 0,03407 para BFP4 y 0,00089 para BFP8 frente a BF16, medida sobre 15.880 posiciones de WikiText-2 test y Wikipedia en coreano, tanto en texto plano como dentro de la plantilla de chat. No se indica si hubo entrenamiento adicional, RLHF o DPO en esta version; se trata de una conversion de pesos.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text heredado del modelo base).
- Razonamiento y generacion de codigo: capacidades del modelo base, no verificadas en esta cuantizacion.
- Soporte de plantilla de chat: la evaluacion KL incluye texto dentro de la plantilla de chat, lo que confirma compatibilidad con el formato conversacional.
- Capacidades multilingues: el modelo base no declara idiomas; la evaluacion cubre ingles y coreano.
- Decodificacion trazada (traced decode) en Tensix con MTP desactivado en las mediciones publicadas.
- No se documenta tool calling, function calling, modo thinking, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia multimodal en NPUs Tenstorrent: despliegue de un modelo de 30B en TT-QuietBox 2 con cuatro chips Blackhole p300c, aprovechando el empaquetado tile-packed y los kernels de `tensix-kernels` para evitar recompilaciones manuales.
- Evaluacion de cuantizacion BFP4 frente a BFP8: comparar la KL media (0,03407 frente a 0,00089) y el tamano en disco (23,409 GB frente a 35,991 GB) para decidir el compromiso calidad/memoria en un pipeline concreto.
- Prototipado de asistentes conversacionales con contexto de 32K: la cache de 32K ocupa 1,7 GB, lo que permite conversaciones multi-turno largas en dos o mas chips Blackhole.
- Investigacion en hardware no-GPU: medir throughput y eficiencia energetica (55 tok/s sostenidos, 4,985 J/tok a 274,2 W) para comparar NPUs Tensix con GPUs en tareas de generacion.
- Integracion con Transformers para validacion: desempacar `bfp4-packed/` a una rejilla BF16 safetensors y cargar con `AutoModelForImageTextToText` en Transformers >= 5.22.1 para comprobar la fidelidad de la cuantizacion.
- Despliegue en entornos con restricciones de memoria: la carpeta BFP4 (25,2 GB con cache de 32K) cabe en dos chips Blackhole de 32 GB, mientras que BFP8 (37,7 GB con cache) exige al menos dos chips y mas margen.
- Automatizacion de flujos con agentes de codigo: la model card incluye un prompt listo para que un agente de codigo ejecute el modelo en `tensix-runner`, util para pruebas reproducibles en CI.

## Benchmarks y rendimiento

Rendimiento medido en cuatro chips Blackhole p300c (limite TDP de 180 W, `FABRIC_1D_RING`), batch 1, decodificacion trazada sin MTP, con `tensix-runner` del 2026-12-19 y `tensix-kernels` del 2026-12-17:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 4 | 2.159,54 | 51,01 | 49,92 | 55,00 | 274,2 | 4,985 |

Calidad de cuantizacion (KL media frente a BF16 sobre 15.880 posiciones de ingles y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion y MLP `bfloat4_b`; resto `bf16` | 23,409 | 0,03407 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; resto `bf16` | 35,991 | 0,00089 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: `bfp4-packed/` ocupa 23,409 GB empaquetado y 25,2 GB con cache para un contexto de 32K (1,7 GB). `bfp8-packed/` ocupa 35,991 GB y 37,7 GB con cache.
- Chips recomendados: Tenstorrent Blackhole p300c (32 GB por chip). Con BFP4 se ejecuto en cuatro chips; BFP8 necesita al menos dos chips.
- Tambien soportado en Wormhole segun la model card, aunque no se publican mediciones para esa plataforma.
- No cabe en GPU de consumo: no hay rutas de despliegue en CUDA documentadas; la unica via es Tensix o el desempacado a BF16 para Transformers, que exigiria aproximadamente 60 GB en BF16 para 30B.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` v0.4.0; desempacado con `python -m tensix_bfp.packed unpack` y carga en Transformers >= 5.22.1 mediante `AutoModelForImageTextToText`.
- Latencia y throughput: pp512 de 2.159,54 tok/s, tg128 de 51,01 tok/s a d0 y 49,92 tok/s a d4096, sostenido de 55,00 tok/s con 274,2 W y 4,985 J/tok en cuatro chips Blackhole.
- Nota: la primera ejecucion compila los kernels y tarda mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4 | 30B (sin verificar) | 32K | BFP4 tile-packed para Tensix | Apache 2.0 | Hugging Face, 18 descargas |
| Muse-Glimmer-30B-Tenstorrent-Tensix-BFP8 | 30B (sin verificar) | 32K | BFP8 tile-packed para Tensix | Apache 2.0 | misma familia, 35,991 GB |
| meta-models/Muse-Glimmer-30B (base) | 30B (sin verificar) | no disponible | BF16 safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,03407 frente a BF16, aproximadamente 38 veces mayor que BFP8 (0,00089); para tareas sensibles a la precision conviene evaluar BFP8.
- El recuento de parametros de 30B procede del nombre del checkpoint y no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones idiomaticas del modelo base.
- La evaluacion de calidad solo cubre ingles y coreano; el rendimiento en castellano no esta medido.
- Restricciones de licencia: Apache 2.0 con la politica de uso del modelo base (`USAGE_POLICY.md`); revisar esa politica antes de uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Requiere hardware Tensix especifico (Wormhole o Blackhole) y compilacion de kernels en la primera ejecucion; no hay ruta CUDA documentada.
- Las mediciones publicadas usan decodificacion trazada con MTP desactivado y batch 1; el rendimiento con lotes mayores o MTP activo no esta documentado.
- El repo tiene 18 descargas y 0 likes, por lo que la validacion comunitaria es minima.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-30b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq

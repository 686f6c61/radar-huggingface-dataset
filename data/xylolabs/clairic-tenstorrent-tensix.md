# Xylolabs/clairic-Tenstorrent-Tensix

## Resumen

`clairic-Tenstorrent-Tensix` es una version cuantizada de los pesos del modelo base `Cloudflare/clairic`, empaquetada especificamente para aceleradores Tensix de Tenstorrent (Wormhole y Blackhole). El trabajo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su objetivo es permitir la inferencia de `clairic` en hardware NPU de Tenstorrent mediante el formato de tiles empaquetados `bfp4-packed/`.

La cuantizacion emplea block floating point: las capas MLP usan `bfloat4_b`, las capas de atencion usan `bfloat8_b` y las normas y embeddings permanecen en `bf16`. El repositorio ocupa 22,4 GB en formato empaquetado y se distribuye bajo licencia Apache 2.0, la misma que el modelo base. La relevancia actual reside en que ofrece una via concreta para ejecutar un modelo de generacion de texto en NPUs de Tenstorrent con un impacto de calidad medido (KL medio de 0,02552 frente a BF16 y Top-1 del 93,65 %) y con metricas de rendimiento y consumo energetico publicadas sobre Blackhole.

No se dispone de informacion sobre arquitectura interna, numero de parametros ni longitud de contexto del modelo base en la informacion proporcionada; esta ficha documenta lo que el autor publica y marca explicitamente como no disponible el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `Cloudflare/clairic`; empaquetado como tiles Tensix) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: MLP `bfloat4_b`, atencion `bfloat8_b`, normas y embeddings `bf16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-packed/`); el repositorio usa safetensors como tag; unpack a BF16 via `tensix-bfp-gptq` |
| Tamano del repositorio | 22,4 GB (22,452 GB empaquetado) |
| Modelo base | `Cloudflare/clairic` (relacion: quantized) |
| Hardware objetivo | Tenstorrent Tensix NPU (Wormhole, Blackhole) |
| Software requerido | `tensix-runner`, `tensix-kernels`, TT-NN 0.83.0 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `Cloudflare/clairic` (tipo de transformer, numero de capas, dimensiones, datos de entrenamiento o si hubo RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion aplicado por Xylolabs: un esquema de block floating point con precision diferenciada por tipo de capa, donde las MLP se comprimen a `bfloat4_b`, la atencion a `bfloat8_b` y las normas y embeddings se mantienen en `bf16`.

Los pesos resultantes se empaquetan como tiles Tensix en el directorio `bfp4-packed/`, disenados para ser consumidos directamente por el stack `tt-metal`/`ttnn` de Tenstorrent a traves de `tensix-runner` y `tensix-kernels`. El autor indica que la decodificacion greedy de 32 tokens coincide con la implementacion de referencia en `transformers` (32/32) y que la PCC por capa es igual o superior a 0,999995. Existe tambien una herramienta, `tensix-bfp-gptq`, para desempaquetar los pesos a BF16.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Inferencia sobre NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante tiles empaquetados.
- Decodificacion greedy verificada con coincidencia exacta (32/32) frente a `transformers`.
- Soporte de prefill y decode con metricas publicadas (pp512, tg128, d4096 y tg sostenido).
- Desempaquetado a BF16 para inspeccion o ejecucion en otros entornos mediante `tensix-bfp-gptq`.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes o multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en NPUs Tenstorrent: ejecutar `clairic` en Wormhole o Blackhole usando `tensix-runner` con los tiles de `bfp4-packed/`, evitando GPUs NVIDIA y aprovechando el stack `tt-metal`/`ttnn`.
- Despliegue en entornos con restriccion energetica: las metricas publicadas (77,5 W y 4,132 J/token en Blackhole p300c con limite de placa de 180 W) permiten estimar el coste energetico por token en despliegues de borde o centros de datos con presupuesto de potencia ajustado.
- Evaluacion de cuantizacion en produccion: usar la KL media (0,02552) y el Top-1 (93,65 %) frente a BF16 para decidir si la perdida de calidad es aceptable en una tarea concreta antes de adoptar el formato `bfloat4_b`/`bfloat8_b`.
- Prototipado y validacion de kernels: el repositorio sirve como caso de prueba para desarrolladores que escriben kernels en `tensix-kernels` o integran modelos en `tensix-runner`, con una verificacion de referencia (32/32 greedy) ya documentada.
- Investigacion sobre block floating point: el empaquetado con precision diferenciada por capa (MLP en 4 bits, atencion en 8 bits, normas en 16 bits) es un punto de partida reproducible para estudiar el impacto de la cuantizacion BFP en modelos de texto.
- Conversión y portabilidad de pesos: desempaquetar a BF16 con `tensix-bfp-gptq` permite reutilizar los pesos en pipelines de `transformers` o como base para otras cuantizaciones, manteniendo la licencia Apache 2.0 del modelo original.

## Benchmarks y rendimiento

Calidad de la cuantizacion frente a BF16 (datos del autor):

| Carpeta | Formatos | Tamano (GB, empaquetado) | KL media a BF16 | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`; atencion `bfloat8_b`; normas y embeddings `bf16` | 22,452 | 0,02552 | 93,65 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, 1 chip, Blackhole p300c con limite de placa de 180 W, batch 1, decode trazado sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 967,24 | 17,91 | 17,64 | 18,75 | 77,5 | 4,132 |

Condiciones declaradas: `tensix-runner` commit `ce67aea`, `tensix-kernels` commit `02d7470`, TT-NN 0.83.0; la decodificacion greedy de 32 tokens coincide con `transformers` (32/32) con PCC por capa >= 0,999995.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para NPUs Tenstorrent Tensix, no para GPU. El repositorio ocupa 22,4 GB en formato empaquetado.
- Hardware objetivo: Tenstorrent Wormhole y Blackhole. Las metricas publicadas corresponden a un unico chip Blackhole p300c en una TT-QuietBox 2 con limite de placa de 180 W.
- GPU consumer: no disponible; no se documenta ejecucion en GPUs NVIDIA o AMD.
- Software de despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`), `tensix-kernels` (`XylolabsInc/tensix-kernels`), TT-NN 0.83.0 y `tensix-bfp-gptq` para desempaquetar a BF16.
- Descarga: `hf download Xylolabs/clairic-Tenstorrent-Tensix --include "bfp4-packed/*" --local-dir clairic-Tenstorrent-Tensix`.
- Latencia y throughput: 967,24 tok/s en prefill pp512; 17,91 tok/s en decode tg128; 17,64 tok/s en decode d4096; 18,75 tok/s en tg sostenido; 77,5 W y 4,132 J/token en Blackhole p300c con batch 1.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada (ni sobre otras cuantizaciones de `Cloudflare/clairic`, ni sobre versiones del modelo base en otros formatos o hardware).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/clairic-Tenstorrent-Tensix` | No disponible | No disponible | KL 0,02552 vs BF16; Top-1 93,65 %; 967,24 tok/s prefill pp512 en Blackhole | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La informacion disponible no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base.
- No se especifica la longitud de contexto soportada; el decode d4096 sugiere al menos 4096 tokens de contexto en las pruebas, pero no se confirma el maximo.
- La cuantizacion introduce una perdida de calidad medible: KL media de 0,02552 y Top-1 del 93,65 % frente a BF16. Para tareas sensibles a la precision conviene validar con el desempaquetado a BF16.
- El modelo esta empaquetado exclusivamente para Tenstorrent Tensix; no es ejecutable directamente en GPUs ni en `llama.cpp`/vLLM sin desempaquetar a BF16.
- Requiere versiones concretas del stack (`tensix-runner` `ce67aea`, `tensix-kernels` `02d7470`, TT-NN 0.83.0); otras versiones pueden no ser compatibles.
- Las metricas de rendimiento se han medido con batch 1 y MTP desactivado; el throughput con batching o con MTP activado no se documenta.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar avisos de licencia y notificar modificaciones (el autor indica que las modificaciones estan en `NOTICE`).
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que el soporte de la comunidad y la madurez del ecosistema son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Documento de benchmarks del autor: `BENCHMARKS.md` en el repositorio del modelo (https://huggingface.co/Xylolabs/clairic-Tenstorrent-Tensix/blob/main/BENCHMARKS.md)
- Assets de marca de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg

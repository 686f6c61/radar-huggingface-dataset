# Xylolabs/clef-2-Tenstorrent-Tensix

## Resumen

Clef-2-Tenstorrent-Tensix es una version cuantizada de Cloudflare/clef-2 publicada por Xylolabs, empaquetada especificamente en el formato de tiles `tensix-bfp-tiles` v1 para aceleradores Tenstorrent Tensix (Blackhole). El repositorio ofrece dos variantes de pesos empaquetados, `bfp4-packed/` y `bfp8-packed/`, que permiten ejecutar el modelo multimodal image-text-to-text (tag `qwen4`, base `Cloudflare/clef-2`) sobre hardware de Tenstorrent mediante el runtime `tensix-runner`.

El valor principal de esta publicacion es la disponibilidad de pesos BFP4/BFP8 en formato nativo para Tensix, con cabecera conjunta (`joint_head.safetensors`), torre visual (`model.visual.*`), normas, routers y `embed_tokens` mantenidos en BF16. El repositorio pesa 145,4 GB en total y distribuye dos folders: `bfp8-packed/` (81,08 GB) y `bfp4-packed/` (64,58 GB). Se publican metricas de degradacion frente a BF16 y benchmarks de inferencia en un TT-QuietBox 2 con 4 Blackhole p300c.

Resulta relevante ahora porque permite desplegar un modelo multimodal de gran tamano sobre hardware no NVIDIA con un consumo medido de 189,4 W y 2,416 J/token en modo decodificacion, algo poco habitual en el ecosistema open source. La licencia es Apache 2.0 y el autor la presenta como proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cloudflare/clef-2, tag qwen4; cuantizado a tiles BFP4/BFP8 para Tenstorrent Tensix) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (limite operativo de `tensix-runner`, prompt y respuesta juntos) |
| Tipos de cuantizacion | bfp4 y bfp8 (folders `bfp4-packed/` y `bfp8-packed/`); BF16 para `joint_head.safetensors`, `model.visual.*`, normas, routers y `embed_tokens` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetado en tiles `tensix-bfp-tiles` v1 (incluye `joint_head.safetensors`) |
| Tarea (pipeline) | image-text-to-text |
| Modelo base | Cloudflare/clef-2 (revision `0fe0dd34811ce7402715d7f37ea48ae3147394df`) |
| Tamano del repo | 145,4 GB |
| Runtime requerido | `tensix-runner` v0.2.0 o superior, `ttnn 0.83.0` |

## Arquitectura y entrenamiento

No se publican detalles de arquitectura, numero de parametros, composicion del dataset ni proceso de entrenamiento en la informacion disponible. El modelo deriva de Cloudflare/clef-2, etiquetado con el tag `qwen4`, y su pipeline es `image-text-to-text`, por lo que se trata de un modelo multimodal con torre visual (`model.visual.*`) y una cabecera conjunta `JointSchemaHead` que aparece mencionada en la suite de evaluacion tipada de decisiones.

La innovacion tecnica de esta publicacion no reside en el entrenamiento sino en el empaquetado: Xylolabs convierte los pesos a tiles BFP4 y BFP8 nativos de Tensix, conserva en BF16 las partes sensibles (normas, routers, `embed_tokens`, torre visual y cabecera conjunta) y mantiene el runtime de inferencia (`tensix-runner`) como capa de ejecucion. No se indica si el modelo base empleo RLHF, DPO u otro metodo de alineamiento, ni se describe ninguna tecnica de decodificacion especulativa activa (el benchmark se mide en decodificacion plana, sin MTP).

## Capacidades

- Generacion multimodal image-text-to-text: el pipeline declarado es `image-text-to-text` y se conserva `model.visual.*` en BF16.
- Razonamiento de tipo decision tipada: la evaluacion incluye una suite de 20 registros y 49 preguntas sobre `JointSchemaHead`, con 49/49 de acuerdo en ambos folders.
- Generacion de texto en ingles evaluada (WikiText-2 y chat); no hay declaracion de idiomas soportados.
- Ejecucion sobre hardware Tenstorrent Blackhole mediante `tensix-runner` con tensor parallelism TP4.
- Sin datos sobre tool calling, function calling, agentes, modo thinking ni capacidades de audio.

## Casos de uso

- Despliegue multimodal en infraestructura Tenstorrent: ejecutar un modelo image-text-to-text sobre un TT-QuietBox 2 (4 x Blackhole p300c) sin depender de GPUs NVIDIA, usando `tensix-runner run` con `--chips 4`.
- Investigacion de cuantizacion BFP: comparar la degradacion de `bfp4-packed/` (64,577 GB) frente a `bfp8-packed/` (81,086 GB) en KL y top-1 sobre textos y suites tipadas, usando los CSV y graficas publicadas como referencia.
- Evaluacion de eficiencia energetica: medir throughput y energia por token (67,54-68,55 tok/s en tg128 a 189,4 W y 2,416 J/tok) para analisis de coste por inferencia en entornos con limite termico de 180 W TDP.
- Prototipos de decision estructurada: usar la cabecera `JointSchemaHead` para tareas de clasificacion/decision tipada, con 100 % de acuerdo frente a BF16 en la suite de 49 preguntas.
- Entornos de laboratorio con presupuesto de VRAM/VRAM equivalente reducido: la variante BFP4 ocupa 64,577 GB y reduce el peso distribuido por chip en configuracion TP4.
- Validacion de pipelines `tensix-runner`: comprobar la paridad entre modo eager y traced (32/32 en los benchmarks publicados) antes de pasar a produccion en un rack Tenstorrent.

## Benchmarks y rendimiento

Precision frente a BF16 (medido en NVIDIA H200 con PyTorch y `transformers 5.27.0`):

| Folder | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Decision agree | Decision KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 81,086 GB | 0,049692 | 91,52 % | 0,066466 | 0,042026 | 92,68 % | 49/49 (100,0 %) | 0,000289 |
| `bfp4-packed/` | 64,577 GB | 0,139474 | 86,28 % | 0,160347 | 0,133590 | 87,20 % | 49/49 (100,0 %) | 0,001802 |

Rendimiento en 4 x Tenstorrent Blackhole p300c (TT-QuietBox 2, TP4, batch 1, decodificacion plana sin MTP, solo ruta de texto):

| Folder | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d1536 (tok/s) | Consumo (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 4 (TP4) | 1.357 | 67,54 | 68,55 | 189,4 | 2,416 |

No se publican resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pesos: `bfp4-packed/` ocupa 64,577 GB y `bfp8-packed/` 81,086 GB; el repo completo descarga 145,4 GB.
- Hardware de referencia: 4 x Tenstorrent Blackhole p300c en TT-QuietBox 2 (180 W TDP), con TP4 y `FABRIC_1D_RING`.
- No se declara compatibilidad con GPU consumer (RTX 4090) ni con aceleradores NVIDIA; los benchmarks de precision se midieron en H200 como referencia, no como destino de despliegue.
- Runtime: `tensix-runner` v0.2.0 o superior con `ttnn 0.83.0`; descarga con `hf download Xylolabs/clef-2-Tenstorrent-Tensix --include "bfp4-packed/*"`.
- Contexto operativo limitado a 2.048 tokens por ejecucion en `tensix-runner`.
- Latencia y throughput observados: 1.357 tok/s en prefill pp512 y 67,54-68,55 tok/s en decodificacion tg128 segun profundidad de contexto.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-Tenstorrent-Tensix (`bfp4-packed/`) | 64,577 GB | 2.048 tokens (runtime) | 86,28 % top-1 WikiText-2; 68,55 tok/s tg128 d1536 | Apache 2.0 | Hugging Face + `tensix-runner` |
| clef-2-Tenstorrent-Tensix (`bfp8-packed/`) | 81,086 GB | 2.048 tokens (runtime) | 91,52 % top-1 WikiText-2 | Apache 2.0 | Hugging Face + `tensix-runner` |
| Cloudflare/clef-2 (BF16, modelo base) | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas fuera de Tenstorrent | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos sobre modelos comparables de terceros en la informacion proporcionada; la unica referencia directa es el modelo base Cloudflare/clef-2, cuya ficha no se ha consultado en detalle.

## Limitaciones y advertencias

- El limite de contexto operativo real es de 2.048 tokens en `tensix-runner`, muy por debajo de lo habitual en modelos multimodales de gran tamano.
- La cuantizacion BFP4 reduce significativamente la fidelidad frente a BF16: KL de 0,139 en WikiText-2 y top-1 de 86,28 % frente al 91,52 % de BFP8.
- Solo se han medido benchmarks en ruta de texto; no hay metricas publicadas de calidad en tareas de vision.
- No se especifican idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- Dependencia fuerte de un runtime propio (`tensix-runner` v0.2.0+), no integrado en los frameworks de inferencia habituales.
- Confusion potencial de marca: el proyecto se declara independiente y no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que el soporte comunitario y la madurez son limitados.
- Aunque la licencia es Apache 2.0, conviene revisar `LICENSE` y `NOTICE` del repo junto con las condiciones de Cloudflare/clef-2 antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de modelo en Model Zoo: https://modelzoo.xylolabs.com/m/clef-2-tenstorrent-tensix/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/clef-2-Tenstorrent-Tensix/blob/main/accuracy-by-size.csv

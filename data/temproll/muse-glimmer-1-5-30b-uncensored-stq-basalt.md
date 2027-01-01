# Temproll/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt es un paquete cuantizado en formato Basalt (`PAIR1` / STQ-Trellis) del modelo multimodal Muse Glimmer 1.5 30B, en su variante "uncensored" (abliterated), publicado por Temproll. Se ofrece en dos niveles de compresión: 3.00 bits por peso con atención a 3.50 ("3.00bpw / Attn 3.50") y 2.50 bits por peso con atención a 3.00 ("2.50bpw / Attn 3.00"), con tamanos de fichero de 13.86 GiB y 12.40 GiB respectivamente.

El objetivo declarado es permitir ejecutar un modelo de 30B con vision, contexto largo (hasta 131K–192K con cache KV en NVFP4) y decodificacion especulativa DFlash-2 (`spec 16`) dentro de una unica GPU Blackwell de 16 GB de VRAM, probado en una RTX 5070 Ti. La relevancia actual reside en que los packs NVFP4 de la misma familia ocupaban unos 17.98 GiB, lo que impedia encajar el modelo en 16 GB con margen para contexto largo e entrada multimodal.

Esta version v3 sustituye la calibracion previa por calibracion Hessian-LDLQ de rango completo sobre 65.408 tokens de WikiText-2, logrando una perplejidad de 6.27316 en el nivel de 3.00bpw (+0.130 % frente al STQ base equivalente) y 6.49808 en el nivel de 2.50bpw (+0.134 % frente al base). La licencia es Apache 2.0 y los idiomas declarados son ingles y japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base multimodal de tipo image-text-to-text; detalles internos no disponibles) |
| Parametros totales | 30B (segun denominacion del modelo; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 131K–192K con cache KV NVFP4 (configuracion recomendada: `max-context` 196608) |
| Tipos de cuantizacion | STQ-Trellis `PAIR1` en Basalt v2 (`stq dense pair1 v1`, codebook `pair1-w16-v1`); niveles 3.00bpw / Attn 3.50 y 2.50bpw / Attn 3.00; cache KV NVFP4; prefill opcional `nvfp4_mlp` / `mxfp8` |
| Idiomas soportados | en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`.basalt`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-1.5-30B` (Apache 2.0) y utiliza como fuente de pesos la variante abliterated `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` (revision `c3dfca9ffb812d77a89ea5976565de8da79242dc`). Sobre esa base, Temproll modifica 104 proyecciones (`attn_output` y `ffn_down`) a lo largo de 52 capas —260 tensores STQ en total— y mantiene 1.153 tensores no STQ bit a bit identicos al STQ base del mismo nivel. No se dispone de informacion sobre el corpus de preentrenamiento original, el numero de tokens ni el uso de RLHF o DPO.

La innovacion tecnica de la v3 es la calibracion mediante Hessian-LDLQ de rango completo sobre 128 fragmentos disjuntos de WikiText-2 (65.408 tokens, `damp=0.10`, sin solapamiento con los 32 fragmentos de test) y codificacion con `CUDA beam256 + pre/post svh`, equivalente bit a bit a `AVX2 beam256 + svh`. El objetivo de LDLQ es desplazar el error de cuantizacion fuera de las direcciones de alta importancia, lo que explica que el NMSE de pesos sin ponderar sea mayor (rango 0,00895–0,06420 en 3.00bpw y 0,01873–0,12603 en 2.50bpw) mientras la perplejidad de evaluacion mejora. El pack incorpora soporte de vision (`vision: dynamic`), decodificacion especulativa DFlash-2 con `spec 16` y verificacion de integridad mediante `tools/convert/verify_museglimmer_stq.py --base`.

## Capacidades

- Generacion de texto y razonamiento en ingles y japones.
- Entrada multimodal image-text-to-text: procesamiento de imagenes junto con texto, con modo de vision dinamico.
- Programacion: el autor reporta 24/24 en los casos iniciales de la suite de coding en los niveles `low` y `xhigh` con el pack de 3.00bpw.
- Contexto largo de hasta 131K–192K tokens con cache KV en NVFP4, con cache de prompt configurable (`prompt-cache: 3`).
- Decodificacion especulativa DFlash-2 (`spec 16`) para acelerar la generacion.
-japones como idioma secundario declarado.
- Variante "uncensored" (abliterated): se ha eliminado parte del comportamiento de rechazo del modelo base, lo que amplia el rango de respuestas generadas.
- Capacidades de tool calling y agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos e imagenes en local: el modelo acepta entrada image-text-to-text y mantiene hasta 192K tokens de contexto, por lo que puede procesar capturas, diagramas o paginas escaneadas junto a instrucciones extensas en una sola pasada sobre una GPU de 16 GB.
- Asistentes de codigo en estacion de trabajo: con el pack de 3.00bpw y `spec 16` se obtiene la mayor calidad (+0.130 % de PPL frente al base) y el autor reporta 24/24 en los casos iniciales de coding, adecuado para autocompletado y refactorizacion en IDE sin depender de la nube.
- Procesamiento por lotes de texto largo: el nivel de 2.50bpw deja 2.5–2.7 GiB libres a 192K en 16 GB, lo que permite resumir o clasificar documentos extensos en pipelines nocturnos en una unica RTX 5070 Ti.
- Generacion creativa sin filtros restrictivos: la variante abliterated esta pensada para casos donde los rechazos del modelo base resultan un obstaculo (ficcion, guiones, analisis de contenido sensible), con la advertencia de que aumenta el riesgo de salidas no deseadas.
- Despliegue de un servidor de inferencia local: el ejemplo de configuracion Basalt expone un endpoint HTTP en `127.0.0.1:8080` con alias de modelo, cache de prompt y reserva de VRAM, util para prototipos y demos internas.
- Traduccion y atencion tecnica ingles-japones: es uno de los dos idiomas declarados, con contexto largo para mantener coherencia en conversaciones o documentos extensos.
- Evaluacion comparativa de cuantizacion: los datos de PPL y Top-1 publicados permiten usar el pack como referencia reproducible de STQ-Trellis frente a `mxfp8` y `nvfp4_mlp`.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (`wikitext-2-raw-v1`, test, 32 fragmentos de 512 tokens, 8.160 tokens puntuados, `--kv nvfp4 --spec 0`):

| Modelo | `mxfp8` PPL | vs base del mismo nivel | `nvfp4_mlp` PPL | Top-1 vs base |
|---|---:|---:|---:|---:|
| Base STQ `3.00bpw` | 6.26500 | — | — | — |
| v1 Uncensored `3.00bpw` (`beam64`) | 6.350 | +1.36 % | — | 90.56 % |
| v2 Uncensored `3.00bpw` (`beam256 + svh`) | 6.32089 | +0.89 % | 6.29795 | 90.96 % |
| v3 Uncensored `3.00bpw` (`ldlq64k + beam256`) | 6.27316 | +0.130 % | 6.27132 | 92.17 % |
| Base STQ `2.50bpw` | 6.48940 | — | — | — |
| v2 Uncensored `2.50bpw` (`beam256 + svh`) | 6.61258 | +1.90 % | 6.58872 | 88.42 % |
| v3 Uncensored `2.50bpw` (`ldlq64k + beam256`) | 6.49808 | +0.134 % | 6.44248 | 90.11 % |

Notas: la v3 reduce la PPL un 0,755 % (3.00bpw) y un 1,732 % (2.50bpw) respecto a la v2; en 2.50bpw con prefill `nvfp4_mlp` mejora un 0,723 % respecto al base STQ `2.50bpw` con `mxfp8`. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible; la tabla de "Quality & Speed Suite" de la model card aparece truncada en los datos proporcionados.

## Requisitos de hardware

- VRAM: disenado para una unica GPU de 16 GB (Blackwell). Fichero de 13.86 GiB (3.00bpw) o 12.40 GiB (2.50bpw).
- GPU recomendadas: RTX 5070 Ti 16 GB (plataforma de pruebas del autor); cualquier Blackwell de 16 GB o superior. No se documentan pruebas en A100, H100 ni RTX 4090.
- Margen de VRAM: el nivel 2.50bpw deja 2,5–2,7 GiB libres a 192K de contexto en 16 GB; el ejemplo de configuracion usa `vram-reserve-mib: 64` (o 256 en las pruebas de la v3 3.00bpw).
- Motor de despliegue: Basalt (probado con Basalt v0.11.0 A+B+C). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.basalt` es propietario del runtime Basalt.
- Ajustes de rendimiento: `spec 16` (decodificacion especulativa DFlash-2), `kv: nvfp4`, `vision: dynamic`, `prompt-cache: 3`, `BASALT_MUSE_STQ_PROMPT=nvfp4_mlp`, `WS64=1`, `LOOKUP=1`.
- Latencia y throughput: no disponibles en la informacion proporcionada (la tabla de velocidad de la model card aparece truncada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt 3.00bpw (este) | 30B | 131K–192K | 6.27316 (`mxfp8`) / 6.27132 (`nvfp4_mlp`) | Apache 2.0 | Basalt `.basalt`, 13.86 GiB |
| Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt 2.50bpw (este) | 30B | 131K–192K | 6.49808 (`mxfp8`) / 6.44248 (`nvfp4_mlp`) | Apache 2.0 | Basalt `.basalt`, 12.40 GiB |
| Packs NVFP4 uncensored `.basalt` existentes | 30B | no disponible | no disponible | Apache 2.0 segun base | Basalt `.basalt`, 17.98 GiB (no cabe en 16 GB con contexto largo) |
| Base STQ `3.00bpw` / `2.50bpw` (sin abliterar) | 30B | no disponible | 6.26500 / 6.48940 | Apache 2.0 | Basalt `.basalt` |
| `meta-models/Muse-Glimmer-1.5-30B` (base original) | 30B | no disponible | no disponible | Apache 2.0 | Pesos completos, no disponibles en esta ficha |

## Limitaciones y advertencias

- La variante esta "abliterated": se ha reducido el comportamiento de rechazo del modelo base, por lo que puede producir contenido sensible o inapropiado sin aviso; en produccion conviene anadir filtros y politicas de contenido propias.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de facto-verificacion (MMLU, GSM8K, HumanEval) en la informacion disponible; ademas, la cuantizacion a 2.50bpw introduce un error adicional de +0.134 % de PPL frente al base STQ de su nivel, y el NMSE de pesos maximo llega a 0,12603.
- Idiomas limitados a ingles y japones; no hay garantia de calidad en castellano.
- El formato `.basalt` solo es utilizable con el runtime Basalt v2; no hay conversion documentada a GGUF ni a safetensors.
- El contexto maximo de 131K–192K depende de la cache KV NVFP4 y del margen de VRAM: en 3.00bpw con 16 GB el margen es menor que en 2.50bpw, y las pruebas de la v3 3.00bpw se hicieron con `max-context: 131072`.
- El repositorio ocupa 71.3 GB aunque los ficheros listados suman aproximadamente 28,2 GiB; la model card solo documenta dos `.basalt`, por lo que el contenido restante no esta descrito.
- La licencia Apache 2.0 cubre los pesos derivados, pero el autor original del modelo base (`meta-models/Muse-Glimmer-1.5-30B`) y sus terminos aplican en ultima instancia; conviene revisar la licencia del base antes de uso comercial.
- La model card esta parcialmente truncada en los datos recibidos (seccion de "Quality & Speed Suite" y resultados de coding incompletos).

## Enlaces

- Hugging Face: https://huggingface.co/Temproll/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos abliterated de partida: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- README en japones: https://huggingface.co/Temproll/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt/blob/main/README_ja.md
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/wikitext
- Repositorio o runtime Basalt: no disponible
- Paper: no disponible
- Demo: no disponible

# pora1245/Muse-Glimmer-1.5-30B-FITQ-2.0-t2-Lightning

## Resumen

Muse-Glimmer-1.5-30B-FITQ-2.0-t2-Lightning es una cuantizacion de 2 bits en formato FITQ 2.0 del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `pora1245`. El modelo base parte de unos 60 GB en BF16 y se comprime hasta un repositorio de 10,3 GB, con un conjunto de pesos activos en GPU de 5,79 GiB, lo que permite ejecutar un modelo de 30.000 millones de parametros en GPUs de 8 GB de VRAM.

La release incorpora un presupuesto no uniforme de 2,026 bits por peso (bpw) en el tronco decodificador de 52 capas, un cabezal de salida en `fq3`, embeddings en BF16 en host y un proceso denominado `fitq heal` con coste cero de parametros adicionales orientado a reducir alucinaciones (abstencion ante entidades inexistentes y rechazo de busquedas vacias). Ademas, se distribuyen dos borradores `DFlash-2` emparejados (`3l` y `5l`) para decodificacion especulativa, con entre el 94,1 % y el 96,2 % de la longitud de aceptacion del BF16.

Es relevante porque combina dos demandas crecientes: desplegar modelos grandes en hardware de consumo (8 GB) y mantener comportamiento fiable en uso con herramientas (tool use) y en coreano, dos areas donde la cuantizacion agresiva suele degradar el rendimiento. Requiere el runtime especifico HDLab Lightning v0.91.0 o superior con `quant = "fitq20"`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador de 52 capas (modelo base); cuantizacion FITQ 2.0 con presupuesto mixto no uniforme |
| Parametros totales | 30.000 millones (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card menciona evaluacion a 16K en KL de contexto largo) |
| Tipos de cuantizacion | FITQ 2.0 `t2`: 2,026 bpw en tronco, `fq3` en `lm_head`, Block-128 `A8`, embeddings BF16 en host; borradores `fq2` con `fc=fq3` y codebooks `Plain8` |
| Idiomas soportados | Ingles, coreano y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `fitq`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decodificador de 52 capas con unos 30.000 millones de parametros en BF16 (~60 GB). La version FITQ 2.0 aplica una cuantizacion de precision mixta: el tronco decodificador se codifica a 2,026 bpw, el cabezal `lm_head` a `fq3` (3 bits), los embeddings `embed_tokens` permanecen en BF16 en el host y se usan bloques de cuantizacion `A8` de tamano 128. Respecto al primer pase sin ajuste de comportamiento, reasignar 161 MiB desde un cabezal de 4 bits al tronco redujo la KL de forma transversal y un 35 % la KL en contexto largo de 16K.

El ajuste de comportamiento `fitq heal` (`+0 B`, sin pesos extra) recupera el uso fundamentado de herramientas, el rechazo ante busquedas vacias o fallidas y la contencion factual en coreano tras el empaquetado a 2 bits, con un guardian de inteligencia general sobre datos reservados. Los borradores `DFlash-2` (`3l` y `5l`) se entrenan con LDLQ consciente de la Hessiana para proteger proyecciones cuello de botella y descargan codebooks de 8 bits (`100,2 MiB`), manteniendo el 94,1 % (`3l`) y el 96,2 % (`5l`) de la longitud de aceptacion BF16. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion del dataset o el uso de RLHF/DPO.

## Capacidades

- Generacion de texto en ingles, coreano y otros idiomas (etiqueta multilingue).
- Uso de herramientas (tool calling) fundamentado: la model card reporta 96/100 en una prueba de 100 elementos sobre alucinacion y control de herramientas.
- Razonamiento de varios pasos con busqueda: rechazo del 100 % (10/10) ante busquedas vacias o fallidas.
- Abstencion ante entidades inexistentes: 100 % (25/25) en la evaluacion reportada.
- Retencion de conocimiento general sin rechazo excesivo: 100 % (25/25).
- Decodificacion especulativa acelerada con borradores `DFlash-2` (`3l` o `5l`).
- Modo solo texto: `vision = false` en el runtime FITQ 2.0; la variante con vision (`vision_t4`) esta en la suite hermana FITQ 1.0.
- Capacidades de codigo, matematicas o agentes multi-paso no se detallan de forma especifica en la informacion disponible.

## Casos de uso

- Asistente conversacional en coreano en GPUs de 8 GB: la cuantizacion mantiene una tasa de volteo de alta confianza del 0,38 % en KO16, inferior incluso a la variante de 3 bits, por lo que es adecuada para chat en produccion con hardware limitado.
- Agente con busqueda web y herramientas: el rechazo del 100 % ante busquedas vacias y el 96/100 en la prueba de control de alucinacion reducen respuestas inventadas cuando la herramienta no devuelve resultados.
- Atencion al cliente con abstencion controlada: ante entidades o productos inexistentes, el modelo se abstiene en el 100 % de los casos evaluados, evitando respuestas fabricadas en dominios regulados.
- Despliegue local en estaciones de trabajo con RTX 3060, 4060 o 4070 de 8 GB: los pesos activos ocupan 5,79 GiB, dejando entre 1,5 y 1,9 GiB para el borrador y la cache KV.
- Generacion acelerada en servidor con decodificacion especulativa: el borrador `5l` produce cadenas esperadas un 37,9 % mas largas que `3l`, util en entornos con presupuesto de VRAM de 12 GB o mas.
- Investigacion sobre cuantizacion extrema: el repositorio publica presupuestos, checksums y metricas comparativas con FITQ 1.0, util como referencia reproducible para estudiar la perdida de perplejidad a 2 bits.

## Benchmarks y rendimiento

| Metrica | FITQ 1.0 t2 | FITQ 1.0 t3 (3 bits) | FITQ 2.0 t2 (esta release) |
|---|---:|---:|---:|
| Encaje en GPU de 8 GB (pesos activos) | Si (5,60 GiB) | No (9,30 GiB) | Si (5,79 GiB) |
| Retencion de PPL frente a BF16 (STD24 / KO16) | 89,9 % / 86,0 % | 97,3 % / 97,5 % | 95,0 % / 93,5 % |
| Volteos de alta confianza en coreano (KO16) | 0,50 % | 0,43 % | 0,38 % |
| Prueba de alucinacion y control de herramientas (100 items) | 83/100 | No disponible (BF16: 92) | 96/100 |
| Abstencion ante entidades inexistentes | 60 % (15/25) | No disponible (BF16: 88 %) | 100 % (25/25) |
| Rechazo de busqueda vacia o fallida | 0 % (0/10) | No disponible (BF16: 0 %) | 100 % (10/10) |
| Retencion de conocimiento general | 88 % (22/25) | No disponible (BF16: 96 %) | 100 % (25/25) |
| Huella GPU del nucleo del borrador (`3l` / `5l`) | 409 / 817 MiB | 409 / 817 MiB | 337 / 745 MiB |

Respecto al BF16 ajustado en comportamiento del que deriva, FITQ 2.0 t2 anade solo un +6,2 % / +7,1 % de perplejidad (frente a +10,9 % / +13,8 % de FITQ 1.0 t2). No se publican resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5,79 GiB de pesos activos (5.932 MiB) para el tronco `t2`; el borrador anade 337 MiB (`3l`) o 745 MiB (`5l`).
- GPU de 8 GB: encaje completo con `3l` (unos 1,9 GiB libres) o `5l` (unos 1,5 GiB libres) para cache KV y contexto.
- Disco: 8,91 GB para `t2/`; descarga completa con borrador de unos 9,4 GB (`3l`) o 9,8 GB (`5l`).
- GPU de 12 a 16 GB o superiores: la model card recomienda las variantes 3 bits (`t3`) o 4 bits (`t4`) de la suite FITQ 1.0 si prima la precision en codigo, STEM o vision (`vision_t4`).
- Opciones de despliegue: runtime HDLab Lightning v0.91.0 o superior con `quant = "fitq20"` y configuraciones `configs/glimmer15_fitq20_dflash2_tp1.toml` o `configs/glimmer15_fitq20_tp1_8gb.toml`, con flags `--max-vram`, `--context` y `--slots`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan valores absolutos; solo mejoras relativas de aceptacion especulativa (94,1 % con `3l`, 96,2 % con `5l` frente a BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-2.0-t2-Lightning (esta release) | 30.000 M | No disponible | 96/100 alucinacion, 95,0 % / 93,5 % retencion PPL, 5,79 GiB GPU | Apache 2.0 | Hugging Face, runtime HDLab Lightning |
| Muse-Glimmer-1.5-30B-FITQ-Lightning (FITQ 1.0, suite `t3`/`t4`) | 30.000 M | No disponible | 97,3 % / 97,5 % retencion PPL, 9,30 GiB (t3) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (BF16) | 30.000 M | No disponible | 92/100 alucinacion, referencia PPL | No disponible | Hugging Face |
| Otros modelos de ~30B en 2 bits | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion proporcionada otros modelos cuantizados a 2 bits directamente comparables de otras familias.

## Limitaciones y advertencias

- Requiere obligatoriamente el runtime HDLab Lightning v0.91.0 o superior y la libreria `fitq`; no es compatible con formatos estandar como GGUF.
- La cuantizacion a 2,026 bpw implica una perdida de perplejidad de +6,2 % / +7,1 % frente al BF16 ajustado; para tareas de codigo, STEM o vision la model card recomienda las variantes `t3`/`t4`.
- El modo FITQ 2.0 es solo texto (`vision = false`); las capacidades de vision no estan cubiertas.
- Los idiomas disponibles son ingles y coreano, ademas de otros multilingues no detallados; no se garantiza calidad en castellano.
- Riesgo de alucinacion persistente: aunque la prueba interna reporta 96/100, no es perfecta y el modelo se evaluo con conjuntos pequenos (25 o 100 items).
- Las metricas provienen de la propia model card del autor (`pora1245`), un repositorio con cero descargas y cero likes en el momento de la consulta; no se ha verificado de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio incluye un `USAGE_POLICY.md` que conviene revisar antes de produccion.
- El repositorio es una cuantizacion generada por un usuario, no oficial del proveedor del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-2.0-t2-Lightning
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Suite FITQ 1.0: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-Lightning
- Runtime HDLab Lightning: https://github.com/pora1245/hdlab-Lightning
- Guia de agentes del runtime: https://github.com/pora1245/hdlab-Lightning/blob/main/AGENTS.md

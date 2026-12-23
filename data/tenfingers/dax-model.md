# tenfingers/dax-model

## Resumen

`tenfingers/dax-model` es una familia de tres artefactos GGUF publicados por el usuario tenfingers, especializados en la generacion, optimizacion y depuracion de DAX para Power BI y Microsoft Fabric. No es un modelo entrenado desde cero: son adaptaciones (LoRA y shards compactos de embeddings) sobre modelos base de Qwen, concretamente `Qwen/Qwen3-4B` y `Qwen4-35B-A3B` (via `unsloth/Qwen4-35B-A3B-GGUF` e `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF`).

El objetivo es permitir autoría de DAX en local con cero salida de datos (zero data egress), algo relevante para entornos empresariales con modelos semanticos confidenciales. El artefacto mas ligero (`qwen3_4b_dax_rl_champion_Q4_K_M.gguf`, 2,33 GiB) funciona en CPU de 2 nucleos, mientras que el LoRA de 77 MiB se aplica sobre un backbone MoE de 35B con 3B activos para obtener el mejor rendimiento.

La relevancia actual radica en que el dominio DAX tiene poca cobertura en modelos generalistas y en que el autor publica evaluaciones verificadas contra Microsoft Fabric Tabular en vivo, con resultados medidos y limites explicitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone `Qwen4-35B-A3B`) y transformer denso (`Qwen3-4B`); adaptaciones LoRA y shard PLE compacto |
| Parametros totales | 35B (variante flagship, backbone congelado) / 4B (variante starter) |
| Parametros activos | 3B (variante MoE `Qwen4-35B-A3B`) |
| Longitud de contexto | 8192 tokens (valor usado en los ejemplos de ejecucion de la model card) |
| Tipos de cuantizacion | Q8_0 (shard PLE), Q4_K_M (starter), UD-Q4_K_M y UD-IQ4_XS (flagship) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (via llama.cpp) |

## Arquitectura y entrenamiento

La familia se compone de tres artefactos diferenciados. El flagship `qwen4_35b_dax_l3_v3_rl.gguf` es un LoRA de rango 32 (77 MiB) aplicado sobre el backbone MoE `Qwen4-35B-A3B`, que segun el autor edita aproximadamente el 0,1% de los pesos y afecta solo a las capas de atencion. El starter `qwen3_4b_dax_rl_champion_Q4_K_M.gguf` es un merge completo en Q4_K_M sobre `Qwen3-4B` (2,33 GiB). El tercer artefacto, `dax_ple_128k_trained_q8_0.gguf` (285,49 MB), sustituye la tabla de embeddings por capa (Shard-2) de 11,52 GB del modelo stock por una tabla Q8_0 entrenada en DAX, 40,35 veces mas pequena, manteniendo el 100% de los pesos del backbone congelados y reduciendo el pico de RAM de 24,04 GiB a unos 14,8 GiB.

El entrenamiento se realizo sobre modelos semanticos sinteticos clean-room y recompensas verificables de ejecucion DAX, sin modelos de clientes ni datasets propietarios. El shard PLE compacto requiere un parche especifico de llama.cpp (`patches/qwen4_dax_ple_b13501.patch`, build b13501) y la variable `LLAMA_QWEN4_ENABLE_COMPACT_PLE=1`. No se especifica el numero de tokens de entrenamiento ni si se empleo RLHF o DPO, aunque el sufijo `_rl` de los nombres sugiere refuerzo por recompensa verificable.

## Capacidades

- Generacion y reescritura de medidas DAX para Power BI y Microsoft Fabric.
- Optimizacion de rendimiento: conversion de `FILTER(Fact, ...)` y `SUMX(..., IF(...))` a patrones `KEEPFILTERS` y `VAR` de Storage Engine sin romper slicers externos.
- Autoría de DAX empresarial: calendarios fiscales australianos julio-junio (`"6/30"`), relaciones de fecha inactivas con `USERELATIONSHIP`, tablas de presupuesto con `TREATAS`, cuotas con `ALLSELECTED` y snapshots semiaditivos.
- Restriccion activa contra antipatrones: cero violaciones de `IFERROR`/`ISERROR` en los benchmarks reportados.
- Capacidad de abstenerse cuando una medida ya es optima o cuando la columna solicitada no existe en el modelo.
- Ejecucion local en CPU mediante llama.cpp, sin salida de datos.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Autoría de medidas en Power BI Desktop sin conexion: el starter de 2,33 GiB corre en 2 nucleos de CPU con 4,45 GiB de RAM pico, lo que permite generar y revisar DAX en equipos de analistas sin GPU y sin enviar definiciones del modelo a la nube.
- Optimizacion de modelos semanticos existentes: el flagship reescribe medidas lentas basadas en iteradores (`SUMX`, `FILTER`) hacia patrones `VAR`/`KEEPFILTERS`, con un 80% de acierto Pass@1 en el conjunto Level-2 de 60 casos empresariales.
- Despliegue en Microsoft Fabric con huella reducida: el shard PLE de 285,49 MB permite ejecutar `Qwen4-35B-A3B` en un nodo de 2 vCore y 16 GiB, frente a los 24,04 GiB que exige el shard stock de 11,52 GB.
- Generacion de DAX para calendarios fiscales no estandar: el modelo esta entrenado especificamente para ejercicios julio-junio, relaciones inactivas y logica semiaditiva, casos que los modelos generalistas suelen fallar.
- Integracion en pipelines de validacion: el repositorio incluye un harness local (`dax_eval/`) que comprueba trampas comunes, como `KEEPFILTERS` alrededor de funciones de time intelligence, antes de promover una medida a produccion.
- Asistencia a equipos de BI en entornos regulados: al ejecutarse integramente en local con llama.cpp, cumple requisitos de cero egress de datos sobre modelos semanticos confidenciales.
- Evaluacion y depuracion de DAX en CI: el artefacto starter con `llama-server` (`-c 8192 -ngl 0`) puede levantar un endpoint HTTP local para revisiones automatizadas de sintaxis y semantica.

## Benchmarks y rendimiento

Resultados publicados por el autor, obtenidos en examenes ciegos con separacion entre pools de entrenamiento y test; los de Level-3 y DAX-Bench Hard se ejecutaron en vivo contra Microsoft Fabric Tabular (AU East).

Flagship `qwen4_35b_dax_l3_v3_rl.gguf` (LoRA de 77 MiB sobre `Qwen4-35B-A3B`):

| Suite | Base sin entrenar | + LoRA (UD-Q4_K_M) | + LoRA (UD-IQ4_XS, 4 nucleos) |
|---|---:|---:|---:|
| Level-1 (100 casos de optimizacion y autoría BI) | 49/100 (49%) | 92/100 (92%, 100% sintaxis, 30/30 autoría) | 91/100 (87% Pass@1, 99% sintaxis) |
| Level-2 (60 casos DAX empresarial) | 24/60 (40,0%) | 48/60 (80,0%, 100% sintaxis, 0 `IFERROR`) | 48/60 (80,0%, 73,3% Pass@1, 0 `IFERROR`) |
| Level-3 Sealed-300 (Fabric en vivo) | 55/300 estricto / 171/300 worlds (102/300 cutoffs) | 80/300 estricto / 183/300 worlds (0/300 cutoffs, 3,77x mas rapido) | no disponible |

Shard PLE compacto `dax_ple_128k_trained_q8_0.gguf` (285,49 MB, sustituto de Shard-2):

| Suite | Shard stock 11,52 GB Pass@1 | DAX-PLE Pass@1 | DAX-PLE + MBR-Exec + reparacion 1 turno |
|---|---:|---:|---:|
| DAX-Bench Hard v1 (24 tareas) | 9/24 (37,5%) | 11/24 (45,8%) | 12/24 (50,0%, 13/24 Pass@5) |
| DAX-Bench Hard v2 (18 tareas) | 4/18 (22,2%) | 4/18 (22,2%) | 4/18 (22,2%) |
| Combinado 42 tareas | 13/42 (31,0%) | 15/42 (35,7%) | 16/42 (38,1%, 17/42 Pass@5) |

Starter `qwen3_4b_dax_rl_champion_Q4_K_M.gguf` (2,33 GiB):

| Suite | `Qwen3-4B` sin entrenar | Starter Q4_K_M |
|---|---:|---:|
| Level-1 (100 casos) | 43/100 (43%) | 71/100 Pass@1 (80/100 con comprobacion de sintaxis local, 95% sintaxis valida) |

Rendimiento en CPU reportado: flagship con `UD-IQ4_XS` en 4 nucleos, 8,29 tok/s, 23,23 GiB de RAM pico y 18,94 s de latencia media en caliente; starter en 2 nucleos, 4,89 tok/s, 4,45 GiB de RAM pico y 0 cutoffs.

## Requisitos de hardware

- Flagship con LoRA sobre `Qwen4-35B-A3B` en `UD-IQ4_XS`: 23,23 GiB de RAM pico en 4 nucleos de CPU (medido por el autor); con el shard PLE compacto, el pico baja a unos 14,8 GiB, apto para un nodo Fabric de 2 vCore y 16 GiB.
- Flagship sin el shard compacto: 24,04 GiB de RAM pico (4 vCore), segun la model card.
- Starter `Qwen3-4B` Q4_K_M: 4,45 GiB de RAM pico en 2 nucleos de CPU; cabe en cualquier portatil moderno y en GPUs consumer con 6 GB o mas de VRAM.
- GPU recomendadas: no se especifican; la model card documenta ejecucion en CPU con llama.cpp. Por tamano, el flagship MoE de 35B en cuantizacion 4 bits encajaria en GPUs de 24 GB o superiores (RTX 4090, A100, H100), pero no hay mediciones publicadas en GPU.
- Opciones de despliegue: `llama-server` (llama.cpp). El shard PLE compacto exige el build b13501 con el parche `patches/qwen4_dax_ple_b13501.patch` y `LLAMA_QWEN4_ENABLE_COMPACT_PLE=1`. No se documentan soportes para vLLM, Ollama ni TGI.
- Throughput y latencia: 8,29 tok/s y 18,94 s de latencia media en caliente para el flagship en 4 nucleos; 4,89 tok/s para el starter en 2 nucleos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tenfingers/dax-model` (flagship) | 35B totales / 3B activos (LoRA de 77 MiB) | 8192 | Especialista DAX para Power BI y Fabric | Apache-2.0 | GGUF en Hugging Face |
| `tenfingers/dax-model` (starter) | 4B | 8192 | Especialista DAX, ejecucion en CPU | Apache-2.0 | GGUF en Hugging Face |
| `Qwen4-35B-A3B` (base) | 35B totales / 3B activos | no disponible en la informacion | Modelo generalista MoE | Apache-2.0 (segun el autor) | GGUF en Hugging Face |
| `Qwen3-4B` (base) | 4B | no disponible en la informacion | Modelo generalista denso | Apache-2.0 (segun el autor) | Hugging Face |

No se dispone de comparativas con otros especialistas en DAX en la informacion proporcionada.

## Limitaciones y advertencias

- El LoRA de 77 MiB modifica aproximadamente el 0,1% de los pesos del backbone y solo las capas de atencion; en casos limite de motor SQLBI no vistos durante el entrenamiento el rendimiento se estanca en torno al 61% de worlds (26,7% estricto) en Sealed-300.
- Toda medida generada debe validarse contra el modelo semantico real antes de desplegarla en produccion.
- No usar `KEEPFILTERS` alrededor de funciones de time intelligence; el harness `dax_eval/` detecta esta y otras trampas, pero la comprobacion es responsabilidad del usuario.
- El modelo esta entrenado y etiquetado unicamente en ingles; no hay soporte multilingue documentado.
- El shard PLE compacto requiere un parche y una variable de entorno especificos de llama.cpp (build b13501); sin ellos no funciona como sustituto directo del Shard-2.
- Los benchmarks son autoinformados por el autor; no hay evaluaciones independientes publicadas.
- El contexto documentado en los ejemplos de ejecucion es de 8192 tokens; no se especifica la longitud maxima nativa del backbone.
- El modelo base `Qwen4-35B-A3B` aparece referenciado en la model card; conviene verificar la disponibilidad y los terminos exactos de los repositorios upstream antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/tenfingers/dax-model
- Modelo base starter: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base flagship (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base del shard PLE: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.

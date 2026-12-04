# thestashthai/Broot-Family-Open-Previews

## Resumen

Broot-Family-Open-Previews es un repositorio de artefactos intermedios publicado por elstashthai (proyecto Canopy Seed) que acompaña a la familia Broot de modelos MoE con bucle (looped-MoE). No contiene pesos completos de un modelo, sino los adaptadores de bucle recortados (`T=2` loop adapters), perfiles de residencia en VRAM (`.prof`) y scripts reproducibles para construir tres variantes podadas del modelo base Qwen/Qwen3.8-Flash-Next: NE128 (~35B-A6B), NE64 (~20B-A6B) y NE32 (~12B-A6B).

El interés técnico reside en que estas variantes son "previews estructurales" zero-shot: se obtienen recortando de 256 a 128, 64 o 32 expertos por capa (1/4, 1/8 y 1/16 del total) mediante poda por frecuencia o por saliencia REAP (`T2_freq × ||W_down||_F`). El autor advierte explícitamente de que estas cotas sufren un colapso agudo de razonamiento y código más allá del 50% de poda, y que la siguiente fase (Stage 3) aplicará "router healing" y Loop-LoRA SFT para recuperar precisión.

La relevancia práctica es doble: por un lado, publica un método reproducible de slicing en unos 80 segundos a partir de Broot-65B-A6B; por otro, demuestra que las variantes NE64 y NE32 caben íntegramente en VRAM de 16 GB y 8-12 GB respectivamente, con velocidades de decodificación de 129-134 tok/s en una RTX 4070 Ti Super, a costa de una calidad todavía no curada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped-MoE), formato `.basalt`, adaptadores de bucle `T=2` |
| Parametros totales | ~35B (NE128), ~20B (NE64), ~12B (NE32); todos con ~6B activos (A6B) |
| Parametros activos | ~6B en las tres variantes |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en `LoopUD-IQ4_XS` (4 bits); adaptadores en safetensors; perfiles de residencia `.prof` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para scripts y perfiles; MIT para adaptadores de bucle; pesos base bajo Qwen Community License 1.0 |
| Formato de pesos | `.safetensors` (adaptadores), `.basalt` (modelo), `.prof` (perfiles), GGUF en el modelo base Broot-65B |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo desde cero: parte de Qwen/Qwen3.8-Flash-Next y de la familia Broot-65B-A6B, un MoE con bucle donde las capas L16-L31 se reutilizan con un adaptador de bucle `T=2`. Todas las variantes comparten una tabla PLE (per-layer token embedding) de n-gramas de ~27 GiB (`per_layer_token_embd.weight`), lo que permite reutilizar un único fichero PLE entre despliegues multi-tier mediante `--ple-gguf` en Adamant.

El proceso de poda es puramente estructural y zero-shot: `slice_broot_ne.py` recorta el adaptador de bucle y el perfil `.prof` a `--ne 128|64|32`, mientras que `reap_score_and_slice_128.py` recoge el routing `T=2` con `--dump-routing` de Adamant, calcula la saliencia REAP (`T2_freq × ||W_down||_F`) y genera `Broot-NE128-REAP.basalt`. Según el autor, REAP sustituye un 39,2% de expertos respecto al criterio de frecuencia pura. No se documentan tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO en esta información; la fase de curación (Router healing + Loop-LoRA `r=16` sobre las 48 puertas de router, 3,9-15,7M parámetros) está marcada como "in progress".

## Capacidades

- Generación de texto y razonamiento: las variantes NE128-REAP y NE64 conservan capacidad parcial (5/26 y 1/26 en el harness de razonamiento del autor), muy degradada frente a Stage 0/1.
- Código y matemáticas: NE128 y NE128-REAP obtienen 0/8 en código y 0-1/10 en matemáticas; NE64 y NE32 caen a 0/8 y 0/10.
- Tool calling / function calling: no documentado explícitamente; heredado del modelo base Qwen3.8-Flash-Next en la medida en que la poda lo preserve.
- Agentes y razonamiento multi-paso: no fiable en estas previews; el propio autor advierte del "sharp reasoning/coding cliff".
- Capacidades multilingües: no disponibles.
- Capacidad especial: decodificación con bucle `T=2` (reutilización de capas L16-L31) y residencia 100% en VRAM para NE64/NE32.

## Casos de uso

- Investigación sobre poda de MoE: usar `slice_broot_ne.py` y `reap_score_and_slice_128.py` para reproducir las cotas NE128/64/32 en ~80 segundos y comparar criterios de frecuencia frente a REAP.
- Despliegue en GPU consumer de 16 GB: NE64 (~7,5 GiB de expertos) cabe íntegramente en una RTX 4070 Ti Super y decodifica a 134,1 tok/s, útil para prototipos de chat de baja latencia donde la calidad no sea crítica.
- Despliegue en GPU de 8-12 GB: NE32 (~3,8 GiB de expertos) permite ejecutar un MoE de ~12B-A6B en tarjetas pequeñas a 129,0 tok/s para tareas de clasificación o extracción simple.
- Servicio de altísimo throughput: las tres variantes priorizan velocidad (71,6-134,1 tok/s) sobre precisión; adecuadas para generación de borradores o prellenado de pipelines que luego valida un modelo mayor.
- Reutilización de PLE compartido: en un despliegue multi-tier (65B + 35B + 20B + 12B) se carga una sola tabla PLE de ~27 GiB en lugar de duplicarla por modelo, reduciendo el footprint agregado.
- Base para router healing: los adaptadores y perfiles publicados sirven como punto de partida para entrenar las 48 puertas de router y el Loop-LoRA `r=16` de la Stage 3.
- Estudio de curvas de degradación: el harness `24/26`, `9/10`, `8/8`, `7/8` de Stage 0 frente a `0/26`, `0/10`, `0/8`, `0/8` de NE32 permite trazar la relación entre número de expertos y calidad por tarea.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (harness propio, no estándar; no se especifica la composición exacta de cada suite):

| Modelo | Expertos/capa | Total | Math | Code | Harness | Decode tok/s (4070 Ti Super) |
|---|---|---|---|---|---|---|
| BeQwause_no_qwen4 (125B-A6B) | 512 | 24/26 | 9/10 | 8/8 | 7/8 | 70,9 |
| Broot-65B-A6B (LoopUD-IQ4_XS) | 256 | 25/26 | 10/10 | 8/8 | 7/8 | 58,4 |
| Broot-NE128 (freq-only) | 128 | 2/26 | 0/10 | 0/8 | 2/8 | 83,5 |
| Broot-NE128-REAP | 128 | 5/26 | 1/10 | 0/8 | 4/8 | 71,6 |
| Broot-NE64 | 64 | 1/26 | 0/10 | 0/8 | 1/8 | 134,1 |
| Broot-NE32 | 32 | 0/26 | 0/10 | 0/8 | 0/8 | 129,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: NE128 ~15,1 GiB de expertos; NE64 ~7,5 GiB; NE32 ~3,8 GiB. A ello se suma la tabla PLE de ~27 GiB, que puede compartirse vía mmap entre tiers.
- GPU recomendadas: RTX 4070 Ti Super (16 GB) para NE64 y NE128; GPUs de 8-12 GB para NE32; A100/H100 no documentadas para estas previews.
- Cabe en consumer GPU: sí, NE64 en 16 GB y NE32 en 8-12 GB, con residencia 100% en VRAM según el autor.
- Opciones de despliegue: motor Adamant (fork de Basalt para Ada Lovelace/Ampere, a su vez fork de Strata, todos MIT) con soporte de bucle `T=2` mediante patch local; el modelo base Broot-65B se distribuye en GGUF (`LoopUD-IQ4_XS`). vLLM, llama.cpp, Ollama y TGI no están documentados para estas variantes.
- Latencia y throughput: 71,6 tok/s (NE128-REAP), 83,5 tok/s (NE128), 134,1 tok/s (NE64) y 129,0 tok/s (NE32) en una RTX 4070 Ti Super según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Calidad (harness autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Broot-NE128-REAP | ~35B | ~6B | no disponible | 5/26, 1/10, 0/8, 4/8 | Apache-2.0 (scripts) / MIT (adaptadores) | Preview en HF |
| Broot-NE64 | ~20B | ~6B | no disponible | 1/26, 0/10, 0/8, 1/8 | ídem | Preview en HF |
| Broot-NE32 | ~12B | ~6B | no disponible | 0/26, 0/10, 0/8, 0/8 | ídem | Preview en HF |
| Broot-65B-A6B (Stage 1) | ~65B | ~6B | no disponible | 25/26, 10/10, 8/8, 7/8 | Qwen Community License 1.0 | Producción |
| BeQwause_no_qwen4 (Stage 0) | ~125B | ~6B | no disponible | 24/26, 9/10, 8/8, 7/8 | Qwen Community License 1.0 | Producción |

## Limitaciones y advertencias

- Las tres variantes son previews estructurales sin curar: el autor advierte de un colapso agudo de razonamiento y código más allá del 50% de poda (256 → 128).
- NE32 obtiene 0/26, 0/10, 0/8 y 0/8 en el harness del autor; no es apto para tareas que requieran razonamiento o código.
- El repositorio no contiene pesos base de Qwen ni de Groot; para usar los adaptadores hace falta el modelo base bajo Qwen Community License 1.0, cuyos términos pueden restringir el uso comercial.
- La licencia Apache-2.0 se aplica solo a scripts y perfiles `.prof`; los adaptadores de bucle son MIT y los pesos base tienen licencia distinta.
- No se documentan sesgos, idiomas soportados, longitud de contexto ni comportamiento frente a alucinaciones.
- El soporte de bucle `T=2` en Adamant es un patch local separado, no integrado en el motor upstream; la reproducibilidad depende de ese parche.
- Los benchmarks son un harness propio del autor, no suites estándar, y no son directamente comparables con MMLU, HumanEval o GSM8K.
- El repositorio ocupa 0,8 GB y tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thestashthai/Broot-Family-Open-Previews
- Colección Broot Looped-MoE Family: https://huggingface.co/collections/thestashthai/the-broot-looped-moe-family-6b103189e5212571902dbb5b
- Modelo base Broot-65B-A6B-GGUF: https://huggingface.co/thestashthai/Broot-65B-A6B-GGUF
- BeQwause_no_qwen4-GGUF: https://huggingface.co/thestashthai/BeQwause_no_qwen4-GGUF
- Modelo base Qwen/Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Looped-Qwen3.8-Flash-Next (origen de adaptadores): https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- GrootTeam/Groot-65B-A6B-261023: https://huggingface.co/GrootTeam/Groot-65B-A6B-261023
- Paper LoopREAP: https://canopyseeds.com/knowledge/loopreap-looped-moe-pruning/
- Write-up Broot-65B: https://canopyseeds.com/knowledge/broot-65b-looped-quant/
- Repositorio BoB en GitHub: https://github.com/tyoung515-svg/bob
- Motor Adamant: https://github.com/nixcat-dev/adamant
- Motor Basalt: https://github.com/jesdga95/basalt
- Motor Strata: https://github.com/Niko1221/Strata
- Proyecto Canopy Seed: https://canopyseeds.com

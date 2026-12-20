# oneiron-dev/gemma-4-E2B-it-DFlash2-GGUF

## Resumen

`oneiron-dev/gemma-4-E2B-it-DFlash2-GGUF` es un modelo borrador (draft model) en formato GGUF para decodificacion especulativa sobre el modelo objetivo `google/gemma-4-E2B-it`. Lo publica el usuario `oneiron-dev` (Oneiron) a partir de la conversion del checkpoint `rasyosef/gemma-4-E2B-it-dflash2` con `block_size=8`, y esta pensado para usarse en `llama.cpp` upstream mediante el flag `--spec-type draft-dflash2`, cargandolo junto al modelo objetivo con `-md`.

El modelo no es un generador autonomo: es un drafter que propone tokens que el modelo objetivo verifica en paralelo, reduciendo el coste por token generado en inferencia local. Con 323.042.560 parametros de pesos completos (comparte embeddings y `lm_head` con el objetivo) y un tamano de repo de 0,6 GB, su objetivo declarado es la inferencia monousuario en una sola GPU (RTX 4090 o tarjetas de 24 GB o menos para objetivos de 2B) en cargas de codigo, matematicas, razonamiento y chat.

Es relevante ahora porque la decodificacion especulativa se ha consolidado como la via practica para acelerar modelos pequenos en hardware consumer, y este release documenta una medicion reproducible en RTX 4090 con un speed-up de 1,398x sobre decodificacion plana (Q8_0). No obstante, el propio autor marca esta version como **superseded**: recomienda `oneiron-dev/gemma-4-E2B-it-MTP-v1-GGUF`, publicado el 2026-12-18, que reporta 514 tok/s y 1,79x sobre decodificacion plana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model para decodificacion especulativa (DFlash2, `block_size=8`) sobre `google/gemma-4-E2B-it`; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 323.042.560 (metadatos del Hub; comparte embeddings y `lm_head` con el objetivo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las pruebas se hicieron con `-c 4096` junto al objetivo) |
| Tipos de cuantizacion | Q8_0 y Q4_K_M |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador para decodificacion especulativa de tipo DFlash2, con `block_size=8`, derivado de `rasyosef/gemma-4-E2B-it-dflash2` y asociado al modelo objetivo `google/gemma-4-E2B-it` (`base_model_relation: drafter`). Comparte con el objetivo los embeddings y la cabeza `lm_head`, de modo que el borrador propone bloques de tokens que el modelo objetivo verifica en una sola pasada. El mecanismo se expone en `llama.cpp` upstream con `--spec-type draft-dflash2`, sin parches ni cambios en el cliente.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card solo documenta el proceso de conversion a GGUF (Q8_0 y Q4_K_M), la verificacion de los ficheros con SHA-256 y la medicion del rendimiento en un benchmark held-out con 80 prompts balanceados en 8 categorias, decodificacion greedy, un solo usuario, `-c 4096` y cache KV `q8_0`, con orden A/B/B/A y dos baselines en frio (dispersion A/A del 3,29 %).

## Capacidades

- Generacion de texto asistida por decodificacion especulativa: acelera el modelo objetivo `gemma-4-E2B-it` en lugar de generar de forma autonoma.
- Especialmente eficaz en tareas de extraccion, matematicas y codigo, segun el desglose por categoria del benchmark.
- Compatible con `llama.cpp` upstream a partir de la build `b12377` mediante `--spec-type draft-dflash2`.
- Soporte de muestreo no greedy mediante `--spec-draft-sampling probabilistic`.
- Integracion con `llama-server` y endpoints compatibles (`endpoints_compatible` en los tags).
- No soporta tool calling, agentes ni vision por si mismo: esas capacidades dependen del modelo objetivo.
- Multilingue limitado: el tag de idioma declarado es unicamente `en`.

## Casos de uso

- Aceleracion de inferencia local en RTX 4090: cargando el draft Q8_0 junto a `gemma-4-E2B-it-Q4_K_M.gguf` con `-md` y `--spec-type draft-dflash2`, se obtiene un speed-up medido de 1,398x sobre decodificacion plana con un pico de 3000 MiB de VRAM, lo que permite servir un modelo 2B a mayor throughput en una sola GPU consumer.
- Asistencia de codigo en editor local: la categoria `coding` es la segunda con mayor ganancia (1,484x, longitud media aceptada de 3,22), adecuada para autocompletado y generacion de fragmentos en un flujo monousuario.
- Resolucion de problemas matematicos en local: la categoria `math` registra la mayor aceleracion (1,781x, longitud media aceptada de 4,03), util para tutoria o verificacion de ejercicios con un modelo 2B en hardware modesto.
- Extraccion estructurada de informacion: la categoria `extraction` alcanza 1,662x con 3,78 tokens aceptados de media, apropiada para pipelines de parsing de documentos donde la latencia por peticion importa.
- Chat y razonamiento de un solo usuario: con `-np 1` y `-c 4096`, el borrador mantiene ganancias de 1,398x en `reasoning` y 1,190x en `roleplay`, suficiente para prototipos de asistente conversacional en estaciones de trabajo.
- Evaluacion de tecnicas de decodificacion especulativa: el release incluye un benchmark reproducible (run `NE-109-gemma4-e2b-mtbench80-v5`) que sirve como referencia para comparar drafters alternativos como `ngram-mod` o MTP de Unsloth en el mismo servidor y build.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4090 con `llama.cpp` upstream (run `NE-109-gemma4-e2b-mtbench80-v5`, 80 prompts held-out, greedy, `-c 4096`, cache KV `q8_0`):

| Arm | Weighted tok/s | vs Plain (IC bootstrap) | vs `ngram-mod` | Longitud media aceptada | Divergencias de margen grande |
|---|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frio) | 223,49 | baseline | — | — | — |
| `ngram-mod` | 222,91 | 0,997x | baseline | — | — |
| Unsloth MTP | 360,68 | 1,614x | — | 3,14 | — |
| DFlash2 Q4_K_M | 297,63 | 1,332x [1,283; 1,385] | 1,335x | 3,04 | 0 |
| DFlash2 Q8_0 | 312,31 | 1,398x [1,347; 1,453] | 1,401x | 3,08 | 0 |

Desglose por categoria para DFlash2 Q8_0:

| Categoria | vs Plain | Longitud media aceptada |
|---|---:|---:|
| coding | 1,484x | 3,22 |
| extraction | 1,662x | 3,78 |
| humanities | 1,295x | 2,79 |
| math | 1,781x | 4,03 |
| reasoning | 1,398x | 3,11 |
| roleplay | 1,190x | 2,66 |
| stem | 1,323x | 2,86 |
| writing | 1,242x | 2,73 |

Pico de VRAM con objetivo `gemma-4-E2B-it-Q4_K_M`, draft ganador y cache KV `q8_0` (`-c 4096`): 3000 MiB.

## Requisitos de hardware

- VRAM estimada: 3000 MiB de pico medidos con objetivo Q4_K_M, draft Q8_0 y cache KV `q8_0` a `-c 4096`; el draft por si solo ocupa 359.252.928 bytes (Q8_0) o 203.043.776 bytes (Q4_K_M).
- GPU recomendadas: RTX 4090 (24 GB) es la plataforma de referencia; el autor indica que sirve para tarjetas de 24 GB o menos con objetivos de 2B.
- Cabe en GPU consumer: si, con margen amplio en tarjetas de 8 GB o superiores, siempre que el modelo objetivo quepa junto al draft.
- Opciones de despliegue: `llama.cpp` upstream build `b12377` o superior (`llama-server` con `-md`, `-ngl 99 -ngld 99`, `-fa on`, `--spec-type draft-dflash2`, `--spec-draft-n-max 7`, `--spec-draft-p-min 0`). No se documenta soporte en vLLM, TGI ni Ollama.
- Throughput: 312,31 tok/s ponderados con Q8_0 y 297,63 tok/s con Q4_K_M en el benchmark del autor, frente a 223,49 tok/s en decodificacion plana.
- Concurrencia: para dos a cuatro slots concurrentes se recomienda `-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4`; con batching intenso la decodificacion plana por lotes es mas rapida.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (RTX 4090) | Licencia | Estado |
|---|---|---|---|---|---|---|
| `oneiron-dev/gemma-4-E2B-it-DFlash2-GGUF` (este) | Draft DFlash2 GGUF | 323.042.560 | no disponible | 312,31 tok/s; 1,398x vs plain | apache-2.0 | Superseded |
| `oneiron-dev/gemma-4-E2B-it-MTP-v1-GGUF` | Draft MTP GGUF | no disponible | no disponible | 514 tok/s; 1,79x vs plain; 12,0 % mas rapido que el mejor drafter publico | no disponible | Recomendado por el autor |
| Unsloth MTP (referencia en el benchmark) | Draft MTP | no disponible | no disponible | 360,68 tok/s; 1,614x vs plain | no disponible | Activo |
| `ngram-mod` (integrado en llama.cpp) | Drafter basado en n-gramas | no aplica | no disponible | 222,91 tok/s; 0,997x vs plain | no disponible | Activo |

El propio autor advierte que la comparacion DFlash2 frente a MTP-v1 se midio en conjuntos de prueba o con medidas distintas, por lo que no es una comparacion homogenea.

## Limitaciones y advertencias

- Release marcado como superseded por el autor: se recomienda migrar a `oneiron-dev/gemma-4-E2B-it-MTP-v1-GGUF`.
- No es un modelo autonomo: sin el modelo objetivo `gemma-4-E2B-it` cargado con `-md` no genera texto util.
- Concurrencia alta: bajo batching intenso la decodificacion plana es mas rapida; requiere ajustes especificos (`-kvu`, `--cache-ram 0`, `--no-cache-idle-slots`, `--spec-draft-n-max 4`) para 2-4 slots.
- Empates greedy: la verificacion multi-fila puede alterar argmax en empates cercanos en matmuls cuantizados. En el run held-out, todos los prompts divergentes se replicaron secuencialmente sobre el objetivo plano y se confirmo 0 divergencias con margen de logit superior a 0,50.
- Idioma: solo `en` declarado; el rendimiento en castellano no esta medido.
- Dependencia de version: requiere `llama.cpp` `b12377` o superior para `--spec-type draft-dflash2`.
- Licencia apache-2.0 en el draft, pero el uso en produccion depende tambien de la licencia y condiciones del modelo objetivo `google/gemma-4-E2B-it`, que no se detallan en la informacion disponible.
- No se publican datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad para este draft.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E2B-it-DFlash2-GGUF
- Version recomendada (MTP v1): https://huggingface.co/oneiron-dev/gemma-4-E2B-it-MTP-v1-GGUF
- Checkpoint original del drafter: https://huggingface.co/rasyosef/gemma-4-E2B-it-dflash2
- Modelo objetivo: https://huggingface.co/google/gemma-4-E2B-it
- GGUF del objetivo (Unsloth): https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- Web del autor: https://oneiron.dev

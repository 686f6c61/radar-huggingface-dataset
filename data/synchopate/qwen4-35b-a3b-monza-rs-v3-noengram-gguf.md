# Synchopate/Qwen4-35B-A3B-Monza-RS-v3-NoEngram-GGUF

## Resumen

`Synchopate/Qwen4-35B-A3B-Monza-RS-v3-NoEngram-GGUF` es una familia de cuantizaciones GGUF "trunk-only" derivada del modelo base `Qwen/Qwen4-35B-A3B`, publicada por el usuario Synchopate. Se trata de un ajuste fino posterior (post-training) orientado a disciplina de razonamiento y calidad en italiano, del que se han eliminado las tablas de n-gramas Engram (`per_layer_token_embd.weight`, de 20.500 millones de parametros) para reducir el consumo de memoria. El resultado conserva el backbone MoE de 35.900 millones de parametros con 3.000 millones activos por token.

La relevancia de esta edicion radica en su enfoque de despliegue: los tres GGUF publicados (10,87 GiB, 19,68 GiB y 35,61 GiB) son 100 % compatibles con `llama.cpp` estandar y permiten acoplar externamente cualquier tabla `--ple` de n-gramas, ademas de acelerarse con `llama-modchip v4.2.0` en CPU e inferencia hibrida. El autor reporta mejoras medidas en evaluaciones ciegas sobre el modelo base en italiano empresarial (+10,37 pp), IFEval (+5,59 pp) y HumanEval+ (+1,43 pp).

La licencia Apache 2.0 permite uso comercial. La fecha de creacion registrada en el Hub es 2026-12-08 y la ultima actualizacion 2026-12-18, con 1.485 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B), con MTP NextN (`blk.40`) |
| Parametros totales | 35.896.231.808 (35,9B en el backbone; el modelo upstream completo tiene 56,8B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 32K en los tiers indicados (contextos mayores requieren RAM adicional de KV) |
| Tipos de cuantizacion | GGUF: Q8_0 (Q8-Smart), Q6_K (MaxQ-32GB), tipos `ggml` estandar <= 22 (MaxQ-16GB) |
| Idiomas soportados | Ingles, italiano y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (911 tensores estandar, sin `per_layer_token_embd.weight`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, una arquitectura de mezcla de expertos (MoE) con 35,9B de parametros en el trunk y 3B activos por token. Esta edicion "NoEngram" elimina las tablas de lookup Engram (`per_layer_token_embd.weight`, forma `[128, 160003584]`, 20,5B de parametros en el modelo upstream), de modo que el trunk queda desacoplado y puede emparejarse con tablas `--ple` externas en distintos formatos (BF16 de 40,96 GB, Q8_0 de 21,76 GB, MXFP4 de 10,88 GB o SignedQ2_0 de 5,76 GB). Los 911 tensores del trunk son bit-identicos a los de la version single-file del mismo autor.

El post-training "Monza-RS v3" se describe como un ajuste orientado a disciplina de razonamiento y alineacion de seguridad, con enfasis en italiano e IFEval. El modelo incorpora el MTP NextN oficial de `blk.40` procedente de `Qwen/Qwen4-35B-A3B@e45bb9529f2e` (fechado el 7 de diciembre). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. Como innovaciones tecnicas destacables, el autor cita la decodificacion especulativa `RouteCrack 2.0`, la aceleracion `SF1Bit` del LM-head, `SealKV` nativo en CPU, `--sparse-relu2`, cache MoE en RAM de CPU sin GPU y pooling de RAM multi-nodo, todas ellas a traves de `llama-modchip v4.2.0` (opcional).

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, con etiquetas think segun la model card.
- Generacion y evaluacion de codigo (el autor reporta 92,14 % en HumanEval+ blind).
- Seguimiento de instrucciones (IFEval blind: 79,44 % estricto).
- Razonamiento en italiano empresarial y multilingue (italiano, ingles y otros idiomas).
- Soporte de vision opcional mediante `--mmproj` (mmproj BF16 o F16 de `Synchopate/Qwen4-35B-A3B-MaxQ-GGUF`).
- Compatibilidad con endpoints y despliegue conversacional (tag `endpoints_compatible`, `conversational`).
- Capacidad de emparejarse con tablas PLE externas de n-gramas para recuperar memorizacion factual.
- Aceleracion opcional de decodificacion especulativa y cache KV en CPU mediante `llama-modchip`.
- No se documenta explicitamente tool calling ni function calling en la informacion disponible.

## Casos de uso

- Atencion al cliente en italiano: el modelo esta ajustado especificamente para italiano empresarial, con mejoras medidas de +10,37 pp en `italian_enterprise_blind`, lo que lo hace adecuado para asistentes conversacionales en ese idioma con 32K de contexto.
- Despliegue en hosts de 16 GB de RAM: la variante MaxQ-16GB (10,87 GiB) permite ejecutar un MoE de 35B en CPU con 16 GB de RAM a 32K de contexto, util para entornos sin GPU o con GPU de 12 GB.
- Inferencia CPU de alto rendimiento: con `llama-modchip v4.2.0` el autor reporta 25,16 tok/s en decodificacion pura en CPU y 103,0 tok/s en prefill emparejando la variante 16GB con una tabla `--ple` MXFP4.
- Generacion de codigo en pipelines: el rendimiento de 92,14 % en HumanEval+ blind y la ausencia de truncamientos (0/140) lo hacen viable para asistencia de codigo en produccion.
- Cumplimiento de instrucciones estructuradas: el 79,44 % estricto en IFEval blind lo posiciona para tareas de formateo, extraccion y generacion con restricciones.
- Asistentes con vision: emparejando el trunk con `mmproj-Qwen4-35B-A3B-BF16.gguf` se habilita procesamiento de imagenes en el mismo flujo conversacional.
- Recuperacion de conocimiento factual con tablas PLE: el diseno trunk-only permite intercambiar tablas n-grama (BF16, Q8_0, MXFP4, SignedQ2_0) segun el presupuesto de RAM, ajustando el equilibrio entre memoria y amplitud de memorizacion.
- Despliegue hibrido GPU+CPU: la cache MoE en RAM de CPU sin GPU y el pooling multi-nodo permiten escalar en entornos con VRAM limitada.

## Benchmarks y rendimiento

El autor publica una verificacion ciega pre-registrada (`LOCKED_BLIND`, n = 2.245) comparando `Base Q8-Smart @ effort=high`, `Base BF16 @ effort=low` y `Monza RS v3 @ effort=high`. Los resultados reportados en la model card son:

| Benchmark | Base Q8-Smart | Monza RS v3 | Delta | Significacion |
|---|---:|---:|---:|---|
| `italian_enterprise_blind` (164) | 72,56 % | 82,93 % | +10,37 pp | McNemar exacto p = 0,00049 (Holm win) |
| `ifeval_blind` (501 prompts / 777 instrucciones) | 73,85 % | 79,44 % estricto | +5,59 pp | McNemar exacto p = 0,00417 (Holm win) |
| `humaneval_plus_blind` (140) | 90,71 % | 92,14 % | +1,43 pp | `GO_NON_INFERIOR` |
| `italian_primary_blind` (1.350, 1-tok) | 79,78 % | 80,... (dato truncado en la informacion disponible) | no disponible | no disponible |

Datos adicionales reportados: en `ifeval_blind` el modelo supera a Base BF16 con `effort=low` (76,45 %) en +2,99 pp; en `humaneval_plus_blind` supera a Base BF16 `effort=low` (91,43 %). Reducciones de truncamientos: 43 -> 21 en italiano empresarial (-21,7 % de tiempo) y 55 -> 14 en IFEval (-23,7 % de tiempo). En `humaneval_plus_blind` se reporta -29,1 % de tiempo con 0/140 truncamientos. Se mencionan 3/164 salidas con CJK visible en `italian_enterprise_blind`. La metodologia completa esta en el repositorio hermano `Synchopate/Qwen4-35B-A3B-Monza-RS-v3-GGUF`.

## Requisitos de hardware

- VRAM/RAM de inferencia segun variante: 10,87 GiB (tier 16 GB), 19,68 GiB (tier 32 GB / 24 GB VRAM), 35,61 GiB (Q8-Smart, tier 64 GB RAM / alta VRAM).
- RAM adicional para la tabla `--ple` externa: BF16 40,96 GB, Q8_0 21,76 GB, MXFP4 10,88 GB o SignedQ2_0 5,76 GB, en funcion del presupuesto y de la calidad deseada.
- Memoria KV adicional para contextos superiores a 32K.
- GPU recomendadas: no se especifican modelos concretos; el autor indica compatibilidad con CUDA, Metal y Vulkan, y menciona "12 GB+ VRAM" para el tier 16 GB y "24 GB VRAM" para el tier 32 GB.
- Cabe en GPU de consumo: si, en el tier 16 GB con 12 GB o mas de VRAM; el tier 32 GB encaja en GPU de 24 GB.
- Opciones de despliegue: `llama.cpp` (b12981+), Ollama, LM Studio, CUDA, Metal, Vulkan; aceleracion opcional con `llama-modchip v4.2.0` (`v3.4.0+` minimo).
- Latencia y throughput medidos: 25,16 tok/s en decodificacion pura en CPU y 103,0 tok/s en prefill con `Monza-RS-v3-MaxQ-16GB-NoEngram.gguf` + `--ple Qwen4-35B-A3B-engram-MXFP4.gguf` en CPU. No se reportan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Synchopate/Qwen4-35B-A3B-Monza-RS-v3-NoEngram-GGUF` | 35,9B totales / 3B activos | 32K | IFEval 79,44 %; HumanEval+ 92,14 %; italiano empresarial 82,93 % | Apache 2.0 | GGUF trunk-only, requiere `--ple` externa |
| `Synchopate/Qwen4-35B-A3B-Monza-RS-v3-GGUF` | 56,8B upstream / 3B activos | no disponible | Mismos resultados verificados (trunk bit-identico) | Apache 2.0 | GGUF single-file, sin flag `--ple` |
| `Qwen/Qwen4-35B-A3B` (base) | 35,9B trunk / 3B activos | no disponible | IFEval 73,85 %; HumanEval+ 90,71 %; italiano empresarial 72,56 % (Q8-Smart, effort=high) | no disponible | Modelo base en Hugging Face |

No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes de tamano o categoria equivalentes.

## Limitaciones y advertencias

- La omision de las tablas Engram reduce la amplitud de memorizacion factual ("trades factual memorization breadth"), por lo que el modelo depende de una tabla `--ple` externa para recuperar ese conocimiento.
- Requiere el flag `--ple` y un archivo de n-gramas compatible; sin el, el comportamiento puede degradarse.
- En `italian_enterprise_blind` se detectaron 3/164 salidas con caracteres CJK visibles, lo que indica contaminacion linguistica residual.
- En la comparativa de `italian_primary_blind` el dato de Monza RS v3 aparece truncado en la informacion disponible (79,78 % -> 80,...), por lo que no puede confirmarse la magnitud de la mejora.
- Riesgo de alucinacion: no se reportan metricas especificas de factualidad; la eliminacion de tablas Engram agrava potencialmente este riesgo sin una tabla `--ple` adecuada.
- El ajuste se centra en italiano e ingles; el soporte de otros idiomas no esta verificado con benchmarks.
- Las mejoras reportadas provienen del propio autor en evaluaciones ciegas pre-registradas; no se dispone de replicacion independiente.
- La aceleracion con `llama-modchip v4.2.0` es opcional y no forma parte de `llama.cpp` estandar; su uso implica una dependencia adicional.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base `Qwen/Qwen4-35B-A3B` tiene su propia licencia que no se detalla en la informacion disponible y debe verificarse antes de produccion.
- El repositorio ocupa 71,0 GB, lo que implica un coste de almacenamiento considerable al descargar todas las variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Synchopate/Qwen4-35B-A3B-Monza-RS-v3-NoEngram-GGUF
- Repositorio hermano single-file: https://huggingface.co/Synchopate/Qwen4-35B-A3B-Monza-RS-v3-GGUF
- Tablas PLE y mmproj: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF
- Tablas n-grama GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/main/ngram
- Acelerador `llama-modchip`: https://github.com/synchopate/llama-modchip
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

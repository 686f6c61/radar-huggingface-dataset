# oneiron-dev/MiniCPM5-15B-A2.5B-DSpark-GGUF

## Resumen

MiniCPM5-15B-A2.5B-DSpark-GGUF es un drafter de decodificacion especulativa en formato GGUF, publicado por oneiron-dev, que acelera la inferencia del modelo objetivo openbmb/MiniCPM5-15B-A2.5B en llama.cpp. No es un modelo de chat autonomo: se carga como borrador junto al modelo objetivo y propone varios tokens por paso que el objetivo verifica, reduciendo la latencia de generacion sin cambiar la distribucion de salida.

El objetivo es un modelo MoE de 15B parametros totales con 2.5B activos, y este repo redistribuye el drafter DSpark que OpenBMB publico en BF16, recuantizado y calibrado sobre la cuantizacion realmente desplegada (cuerpo Q4_0, fusion/KV Q8_0 y cabeza de vocabulario Q4_0). Segun la model card, en una RTX 4090 con llama.cpp alcanza 392,10 tok/s frente a 283,15 tok/s del objetivo sin drafter (1,385x) y un 2,7 % por encima del mejor drafter publico comparable.

Es relevante porque la aceleracion especulativa solo rinde si el borrador se ajusta a la precision del objetivo desplegado; el repo ofrece dos variantes (vocabulario completo de 130.560 filas y una version compacta de 94.208 filas sesgada a ingles) con resultados medidos y reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa DSpark (borrador para el objetivo MoE MiniCPM5-15B-A2.5B); arquitectura interna del drafter no disponible |
| Parametros totales | 696.032.769 (metadatos del Hub) |
| Parametros activos | No aplica al drafter; el objetivo tiene 2,5B activos sobre 15B totales |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 en cuerpo y cabeza de salida, Q8_0 en fusion y KV; variante compacta con cabeza y markov_w2 recortados a 94.208 filas |
| Idiomas soportados | Ingles y chino (etiquetas del Hub); el companion compacto esta sesgado a ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Ficheros principales: `MiniCPM5-15B-A2.5B-DSpark-adapt-130560.gguf` (457.937.440 bytes) y `MiniCPM5-15B-A2.5B-DSpark-adapt-94208-bare4.gguf` (411.569.600 bytes). Tamano total del repo: 4,9 GB.

## Arquitectura y entrenamiento

El drafter DSpark es un modelo auxiliar de decodificacion especulativa que propone hasta `n=4` tokens por paso con `p=0`; el modelo objetivo los verifica y acepta en promedio 2,872 tokens por paso (2,856 en la variante compacta). El trabajo de oneiron-dev consiste en recuantizar el drafter original de OpenBMB a la precision desplegada del objetivo (Q4_0 + Q8_0) y calibrarlo sobre esa misma cuantizacion, de modo que las propuestas del borrador coincidan con lo que el objetivo cuantizado realmente acepta.

La variante compacta aplica dos recortes: elimina la cabeza de confianza `conf_proj` (innecesaria con `p=0`) y reduce `output.weight` y `markov_w2.weight` a 94.208 filas ordenadas de `d2t`, lo que la hace mas ligera y sesgada a ingles. No se dispone de datos sobre el dataset de calibracion, el numero de tokens de entrenamiento ni si hubo ajuste por RLHF o DPO.

## Capacidades

- Aceleracion de inferencia: decodificacion especulativa en llama.cpp con profundidad `n=4` y `p=0`, integrable con el objetivo `openbmb/MiniCPM5-15B-A2.5B-GGUF` (Q4_K_M).
- Generacion de texto: hereda las capacidades del objetivo (conversacional, generacion de texto), no las propias del drafter.
- Verificacion sin divergencias: 0 divergencias greedy especificas de borrador de gran margen en el banco de pruebas.
- Dos perfiles: vocabulario completo (130.560 filas, maxima calidad) y companion compacto (94.208 filas, sesgado a ingles, menor huella).
- Idiomas: el objetivo soporta ingles y chino; el drafter compacto prioriza ingles.
- Tool calling, agentes, vision, audio y modo de razonamiento: no disponibles en la informacion proporcionada (dependen del modelo objetivo).

## Casos de uso

- Servicio de chat en produccion con llama.cpp: cargar el objetivo Q4_K_M junto a `adapt-130560.gguf` para pasar de ~283 a ~392 tok/s en una RTX 4090, con el mismo texto de salida verificado por el objetivo.
- Despliegue en GPU de 16 GB: el pico medido es de 10.240 MiB, por lo que el par objetivo+drafter cabe en tarjetas consumer de 12-16 GB con cuantizacion Q4_K_M.
- Generacion de codigo en pipelines locales: HumanEval forma parte del banco de evaluacion del autor; la aceleracion reduce el tiempo de respuesta en tareas de autocompletado y generacion repetitiva.
- Instrucciones con formato estricto (IFEval): evaluado sobre 80 prompts deterministicos de `google/IFEval`; util cuando se generan respuestas con restricciones de formato y se necesita throughput alto.
- Entornos con restricciones de idioma: usar el companion `bare4+text94` cuando el trafico es mayoritariamente en ingles y se quiere menor huella (10.196 MiB) con practicamente la misma velocidad.
- Evaluacion comparativa de drafters: el repo documenta un protocolo con paneles intercalados forward/reverse y baselines A/A (dispersion 1,96 %), reutilizable para medir otros borradores en la misma maquina.
- Inferencia por lotes en un solo servidor: el ahorro de ~1,38x en tok/s se traduce directamente en mayor concurrencia efectiva sin cambiar el modelo objetivo.

## Benchmarks y rendimiento

Banco del autor en RTX 4090 con llama.cpp, `ifeval_input_data.jsonl` (80 prompts de `google/IFEval`, greedy, KV en q8_0, `n=4`, `p=0`):

| Arm | Repo / tipo | Tok/s | vs Plain | vs mejor publico | Tokens aceptados | VRAM pico (MiB) |
|---|---|---:|---:|---:|---:|---:|
| Objetivo sin drafter (2 runs) | `openbmb/MiniCPM5-15B-A2.5B-GGUF` | 283,15 | baseline | — | — | 9220 |
| `ngram-mod` | llama.cpp upstream | 289,69 | 1,023x | — | — | 9220 |
| keinebenutzer Q4_K_M (mejor publico) | `draft-dspark` | 381,69 | 1,348x | baseline | 2,864 | 10046 |
| dbstraffin Q4_K_M | `draft-dspark` | 380,08 | 1,342x | — | 2,863 | 10046 |
| Soulfate24 Paretrix-Balanced | `draft-dspark` | 379,05 | 1,339x | — | 2,882 | 10090 |
| dbstraffin Q8_0 | `draft-dspark` | 375,58 | 1,327x | — | 2,887 | 10244 |
| openbmb BF16 | `draft-dspark` | 348,60 | 1,231x | — | 2,885 | 10636 |
| **adapt 130560 (recomendado)** | `draft-dspark` | **392,10** | **1,385x [1,346-1,425]** | **1,027x [1,019-1,036]** | **2,872** | **10240** |
| adapt 94208 bare4+text94 | `draft-dspark` | 391,40 | 1,382x | 1,025x [1,014-1,036] | 2,856 | 10196 |

No se han publicado resultados de benchmarks de calidad del modelo objetivo (MMLU, GSM8K, HumanEval) en la informacion disponible; los numeros anteriores miden velocidad de decodificacion especulativa.

## Requisitos de hardware

- VRAM del drafter: ~458 MB (adapt 130560) o ~412 MB (bare4+text94) en disco; el pico total del par objetivo+drafter medido es de 10.240 MiB y 10.196 MiB respectivamente.
- GPU de referencia: RTX 4090 (24 GB), con 392,10 tok/s y 2,872 tokens aceptados por paso.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas con el objetivo en Q4_K_M; en 8 GB no hay datos.
- Despliegue: llama.cpp con soporte `draft-dspark`; el repo indica compatibilidad con endpoints; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 1,385x sobre el objetivo sin drafter y 1,027x sobre el mejor drafter publico en el mismo banco.

## Comparativa con modelos similares

| Drafter | Tipo | Tok/s (RTX 4090) | VRAM pico | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| oneiron-dev adapt 130560 | Q4_0+Q8_0 calibrado | 392,10 | 10240 MiB | Apache-2.0 | Hugging Face |
| oneiron-dev bare4+text94 | Q4_0+Q8_0 compacto | 391,40 | 10196 MiB | Apache-2.0 | Hugging Face |
| keinebenutzer Q4_K_M | Q4_K_M | 381,69 | 10046 MiB | no disponible | Hugging Face |
| dbstraffin Q4_K_M | Q4_K_M | 380,08 | 10046 MiB | no disponible | Hugging Face |
| Soulfate24 Paretrix-Balanced | mixto | 379,05 | 10090 MiB | no disponible | Hugging Face |
| openbmb BF16 | BF16 original | 348,60 | 10636 MiB | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un drafter, no un modelo autonomo: requiere el objetivo `openbmb/MiniCPM5-15B-A2.5B-GGUF` y una version de llama.cpp con soporte `draft-dspark`.
- Los resultados de velocidad son de una unica configuracion (RTX 4090, `n=4`, `p=0`, KV q8_0, greedy); no hay datos para otras GPU, otros valores de `n`/`p` ni muestreo no greedy.
- El companion `bare4+text94` recorta el vocabulario a 94.208 filas y esta sesgado a ingles; puede degradar la aceptacion en chino o en vocabulario fuera de ese subconjunto.
- Riesgo de alucinacion y sesgos: dependen del modelo objetivo; el drafter no los altera porque el objetivo verifica cada token.
- Licencia Apache-2.0 en el repo; las licencias de los drafters rivales no estan disponibles en la informacion.
- La model card no documenta el dataset de calibracion ni el proceso de entrenamiento, por lo que la reproducibilidad del ajuste es limitada.
- Las cifras provienen del propio autor; no hay evaluacion independiente publicada.

## Enlaces

- Repo Hugging Face: https://huggingface.co/oneiron-dev/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Objetivo GGUF: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Drafter original DSpark GGUF: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark-GGUF
- Rival keinebenutzer: https://huggingface.co/keinebenutzer/MiniCPM5-15B-A2.5B-DSpark-Q4_K_M.gguf
- Rival dbstraffin: https://huggingface.co/dbstraffin/MiniCPM5-DSpark-GGUF
- Rival Soulfate24: https://huggingface.co/Soulfate24/MiniCPM5-15B-A2.5B-DSpark-Paretrix-GGUF
- Version v1: https://huggingface.co/oneiron-dev/MiniCPM5-15B-A2.5B-DSpark-GGUF/tree/v1
- Version v0: https://huggingface.co/oneiron-dev/MiniCPM5-15B-A2.5B-DSpark-GGUF/tree/v0
- Checksum del fichero principal: https://huggingface.co/oneiron-dev/MiniCPM5-15B-A2.5B-DSpark-GGUF/blob/v1/MiniCPM5-15B-A2.5B-DSpark-adapt-130560.gguf

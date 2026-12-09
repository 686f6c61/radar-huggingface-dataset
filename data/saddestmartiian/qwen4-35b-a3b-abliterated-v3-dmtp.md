# saddestmartiian/Qwen4-35B-A3B-Abliterated-v3-dmtp

## Resumen

Qwen4-35B-A3B-Abliterated-v3-dmtp es un paquete de pesos auxiliares de decodificacion especulativa publicado por el usuario saddestmartiian sobre el modelo base Qwen4-35B-A3B en su variante Abliterated v3 (NVFP4) de satellitedown. No es un modelo generativo autonomo, sino un conjunto de dos artefactos complementarios: un overlay MTP T1 de 857,3 millones de parametros en BF16 y un drafter DMTP de 5 capas de 125 millones de parametros, ambos disenados para acelerar la inferencia del modelo objetivo dentro del motor qwengine.

El repositorio ocupa 2,4 GB y declara 358.857.216 parametros en safetensors, correspondientes a la suma de ambos componentes auxiliares. La propuesta tecnica se centra en la decodificacion especulativa con verificacion por rejection sampling exacto, lo que garantiza que la distribucion de salida del modelo objetivo se mantiene intacta (lossless). Segun la model card, la combinacion de ambos artefactos eleva la aceptacion especulativa combinada de 2,7611 a 3,0816 sobre 17.109 bloques retenidos del modelo v3.

Su relevancia es acotada pero concreta: sirve para desplegar el modelo Qwen4-35B-A3B-Abliterated v3 con aceleracion especulativa en GPUs de consumo, con resultados medidos en una RTX 5090 que alcanzan 741 tok/s a 1K de contexto y 371 tok/s a 1M de contexto con KV en k4v4. La licencia es Apache 2.0 y el pipeline de inferencia no esta declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay MTP T1 (31 tensores BF16: 29 densos + 256 expertos enrutados descongelados) + drafter DMTP de 5 capas con selector de candidatos |
| Parametros totales | 358.857.216 (suma de componentes auxiliares) |
| Parametros activos | no disponible (el modelo objetivo es MoE A3B, pero este repo solo contiene pesos auxiliares) |
| Longitud de contexto | hasta 1.048.576 tokens en el motor qwengine (k4v4); 262.144 con k8v8 |
| Tipos de cuantizacion | BF16 en origen; el overlay MTP se cuantiza a NVFP4 en GPU al cargar; soporte de INT8 A8W8 (H64), PLE INT4 y DMTP FP8 en qwengine |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El repositorio contiene dos artefactos diferenciados. El primero es `Qwen4-35B-A3B-v3-mtp-t1-unfrozen.safetensors`, un overlay de 857,3 millones de parametros (1,6 GiB) con 31 tensores BF16 que incluye 29 tensores densos y 256 expertos enrutados descongelados. Se aplica mediante la variable `QWENGINE_MTP_OVERRIDE` como sustituto del cabezal MTP nativo T1, sin mutacion de pesos, y se cuantiza a NVFP4 en GPU en el momento de la carga, con coste declarado de cero latencia y cero VRAM adicionales. El segundo es `model.safetensors` + `config.json`, un drafter DMTP autodestilado de 5 capas y 125 millones de parametros (685 MiB) con un selector de candidatos, entrenado con la variante `dmtp-ft2` y el flag `--dflash-dir`.

El entrenamiento se realizo por autodestilacion sobre el profesor Abliterated v3. La model card reporta una verificacion de emparejamiento optimo entre ambos artefactos con `e_accept = 3,0816` sobre 17.109 bloques retenidos, usando `QWENGINE_DRAFT_SHAPE=0.6/0.9`. La innovacion principal es la verificacion por rejection sampling exacto: las propuestas especulativas se validan de forma que la distribucion de salida del modelo objetivo queda intacta al 100%, por lo que la aceleracion no introduce degradacion de calidad. El repositorio no documenta el volumen de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Aceleracion de decodificacion especulativa del modelo Qwen4-35B-A3B-Abliterated v3 dentro de qwengine, con verificacion lossless.
- Mejora de la tasa de aceptacion especulativa: `e_accept` combinado de 2,7611 a 3,0816 sobre 17.109 bloques retenidos.
- Soporte de contexto largo verificado hasta 1M tokens con KV k4v4 (3/3 needles PASS en 0,1 / 0,5 / 0,9).
- Integracion con MTP nativo T1 mediante overlay sin mutacion de pesos y cuantizacion NVFP4 en carga.
- Compatibilidad con modos de cuantizacion INT8 A8W8 (H64), PLE INT4 y DMTP FP8 para contextos de 1M en GPUs de 32 GB.
- No es un modelo generativo autonomo: no soporta tool calling, agentes ni capacidades multimodales por si mismo; hereda las del modelo objetivo.
- Idiomas soportados: no disponible.

## Casos de uso

- Servicio de inferencia de alta velocidad en GPU de consumo: desplegar Qwen4-35B-A3B-Abliterated v3 con `qwengine-serve` y este paquete permite alcanzar 741 tok/s medianos a 1K de contexto en una RTX 5090, adecuado para aplicaciones interactivas con muchos usuarios concurrentes.
- Analisis de documentos extensos: con contexto de 262.144 tokens en k8v8 y 1.048.576 en k4v4, el modelo objetivo puede procesar libros tecnicos, expedientes o bases de codigo completas manteniendo 564,9 tok/s medianos a 256K y 371 tok/s a 1M.
- Evaluacion de calidad en produccion: el screen de 114 items (MMLU-Pro 42, IFEval 60, LCB v6 12) con 89/114 aciertos y 582,7 tok/s efectivos sirve como referencia para validar despliegues antes de promover a produccion.
- Pipelines de generacion de codigo asistida: la aceleracion especulativa lossless permite servir completaciones y refactorizaciones con baja latencia sin alterar la distribucion del modelo base, integrable en editores y CI/CD.
- Investigacion en decodificacion especulativa: el par overlay MTP + drafter DMTP con metricas reproducibles de `e_accept`, `alpha` por posicion y KL constituye un banco de pruebas para estudiar tecnicas de draft y verificacion.
- Despliegue en hardware limitado a 32 GB de VRAM: con `QWENGINE_DMTP_FP8=1`, KV k4v4 y PLE INT4, el conjunto permite servir contexto de 1M tokens en una unica GPU de 32 GB, escenario inviable con el modelo objetivo sin aceleracion.

## Benchmarks y rendimiento

| Metrica | Stock v3 | Con este paquete | Delta |
|---|---|---|---|
| PyTorch BF16 `alpha[0]` | 0,8289 | 0,8364 | +0,75 pp |
| PyTorch BF16 `greedy0` | 0,8359 | 0,8458 | +0,99 pp |
| KL | 0,3368 | 0,3193 | -0,0175 |
| Contexto largo 16K-100K | 0,7940 | 0,8035 | +0,95 pp |
| CUDA NVFP4 `alpha[0]` | 0,8278 | 0,8349 | +0,71 pp |
| `e_accept` combinado (17.109 bloques) | 2,7611 | 3,0816 | +0,3205 |

Resultados en vivo (RTX 5090, `loop OFF`, `QWENGINE_PLE_INT4=1`, t=1,0):

| Prueba | Resultado |
|---|---|
| Screen de calidad 114 items | 89/114 (78,1%): MMLU-Pro 35/42, IFEval 48/60, LCB 6/12 |
| Throughput efectivo | 582,7 tok/s (464,2 s total) |
| 1K contexto | 741,4 med / 879,0 max tok/s |
| 64K contexto | 28,2K cold pp / 599,0 med (643,9 max) tok/s |
| 256K contexto | 28,1K cold pp / 564,9 med (567,2 max) tok/s |
| 512K contexto (k4v4) | 23,6K cold pp / 507,3 med (512,5 max) tok/s |
| 1M contexto (k4v4) | 371,0 med / 410,0 max tok/s; 3/3 needles PASS |

## Requisitos de hardware

- VRAM estimada: el paquete auxiliar ocupa 2,4 GB en disco (1,6 GiB overlay + 685 MiB drafter); en carga, el overlay se cuantiza a NVFP4 en GPU, por lo que el consumo adicional es minimo. El modelo objetivo Qwen4-35B-A3B-Abliterated v3 en NVFP4 requiere el grueso de la VRAM.
- GPU recomendadas: RTX 5090 (resultados verificados), GPUs de 32 GB para contexto de 1M con `QWENGINE_DMTP_FP8=1` y KV k4v4; GPUs de mayor capacidad para k8v8 a 262.144 tokens.
- Cabe en GPU de consumo: si, en RTX 5090 y GPUs de 32 GB con las configuraciones indicadas.
- Opciones de despliegue: exclusivamente `qwengine-serve` (repositorio satellitedown/qwengine con PRs #10, #12, #14, #15, #16). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 741,4 tok/s medianos a 1K, 371,0 tok/s a 1M, 582,7 tok/s efectivos en el screen de calidad, medidos en RTX 5090 con INT8 A8W8 H64 y PLE INT4.

## Comparativa con modelos similares

| Modelo | Parametros auxiliares | Contexto | `e_accept` | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v3-dmtp | 857,3M overlay + 125M drafter | 1M (k4v4) | 3,0816 | Apache 2.0 | qwengine |
| Qwen4-35B-A3B-NVFP4-Abliterated (v3) | sin drafter | 1M (k4v4) | 2,7611 | Apache 2.0 | qwengine |
| Piggy12/Qwen4-35B-A3B-dmtp | no disponible | no disponible | no disponible | no disponible | qwengine |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Qwen4-35B-A3B-NVFP4-Abliterated v3 y el motor qwengine; no funciona con vLLM, llama.cpp, Ollama ni TGI.
- Dependencia de version concreta: la model card fija el commit `e0eb70d3` del modelo base y los PRs #10, #12, #14, #15 y #16 de qwengine; cambios de version pueden invalidar el emparejamiento.
- Los benchmarks de calidad (89/114) son un screen reducido de 114 items, no una evaluacion completa de MMLU-Pro, IFEval o LiveCodeBench.
- El modelo base es una variante Abliterated, lo que puede implicar una reduccion de los mecanismos de rechazo y un aumento del riesgo de respuestas inapropiadas o sesgadas; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la verificacion lossless garantiza fidelidad a la distribucion del modelo objetivo, no correccion factual.
- Idiomas soportados no declarados; el comportamiento multilingue depende del modelo base y no esta verificado.
- Resultados de rendimiento medidos unicamente en RTX 5090 con configuracion especifica (INT8 A8W8 H64, PLE INT4, t=1,0); no hay datos para otras GPUs.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion independiente por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la variante Abliterated del modelo base puede conllevar obligaciones o caveats adicionales no detallados aqui.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartiian/Qwen4-35B-A3B-Abliterated-v3-dmtp
- Modelo base (v3): https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Modelo base (dmtp): https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Motor de inferencia: https://github.com/satellitedown/qwengine

# Quat3rnion/DeepSeek-V4.1-Flash-1214-VQ13-VQ12-Halogen-Loom

## Resumen

DeepSeek-V4.1-Flash-1214 en formato Halogen Loom (VQ13-INT8 + VQ12 + Q4_K + DSpark + Engram) es una publicacion de solo pesos (`parameter/*.safetensors`) realizada por Quat3rnion a partir del checkpoint upstream `deepseek-ai/DeepSeek-V4.1-Flash-1214` (MIT) y de la base calibrada `Baekpica/DeepSeek-V4.1-Flash-1214-VQ-GGUF`. El paquete esta diseñado para ejecutarse mediante el programa Loom 0.3.0 del repositorio `peonist-ai/textiles` sobre AMD Strix Halo (`gfx1151`, Radeon 8060S, 128 GiB de RAM unificada).

No se trata de un checkpoint de Transformers ni de un GGUF: es un empaquetado de cuantizacion mixta especifico de Halogen que combina atencion MLA, capas MoE con 384 expertos enrutados por capa (40 capas), embeddings y LM head en Q4_K, y un cabezal especulativo nativo DSpark de 3 torres y 5 tokens. El interes inmediato es que permite ejecutar un modelo MoE de gran tamano con 107,98 GB residentes en un pool de 110 GB sobre hardware consumer de AMD, con tasas de decodificacion medidas de 27,62 tok/s en corto y 34,01-34,28 tok/s con DSpark activo.

La relevancia practica radica en la eficiencia de almacenamiento: el repositorio ocupa 315,8 GB, pero el diseño de tablas Engram respaldadas en disco y el streaming bajo demanda de indices en las capas 38-39 mantienen la huella residente muy por debajo del peso total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA (Multi-head Latent Attention) y cabezal especulativo DSpark |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | No disponible de forma explicita; se evaluan prefills sin cache de 9,8K, 17,0K y 19,5K tokens con preset `p2048` |
| Tipos de cuantizacion | Mixta: VQ13-INT8 (codebook 8192x8, indices de 13 bits) en capas 0-13, VQ12 (codebook 4096x8 F16, indices de 12 bits) en capas 14-39, Q4_K en embeddings, LM head, atencion y expertos compartidos, BF16/F32 en HC4 y routers |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors por bloques (`parameter/*.safetensors`), empaquetado Loom 0.3.0; no compatible con Transformers ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con atencion MLA, con 40 capas y 384 expertos enrutados por capa, segun la distribucion de ficheros del repositorio: capas 0-13 en `routed_1mad13_00_06.safetensors` y `routed_1mad13_07_13.safetensors` (19 GiB cada uno) con cuantizacion VQ13-INT8; capas 14-39 en `routed_vq12_14_26.safetensors` y `routed_vq12_27_39.safetensors` (31 GiB cada uno) con cuantizacion VQ12. Se incluye un modulo denominado Engram con tablas hash respaldadas en disco (`engram_1.safetensors` y `engram_14.safetensors`, 94,4 GiB cada uno, no residentes en RAM) y pesos WKV.

El componente DSpark (`mtp.safetensors`, 2,9 GiB) es un borrador especulativo nativo de 3 torres y 5 tokens, con 128 expertos top-3 en VQ12, parte densa en Q4_K y una cabeza Markov de rango 256. Las capas 38-39 transmiten sus indices bajo demanda mediante `read_indirect`, lo que reduce la memoria residente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva con el pipeline `text-generation`.
- Razonamiento y resolucion de problemas: la evaluacion Hard Mode reporta 67/100 en el servidor stock.
- Generacion y completado de codigo: HumanEval+ reporta 92,68/100.
- Matematicas: GSM8K reporta 96,21/100.
- Soporte de tool calling: Tool Eval reporta 100/100.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa nativa mediante DSpark (borrador de 3 torres y 5 tokens), con ganancias medidas frente a la decodificacion sin borrador.
- Memoria auxiliar Engram con tablas respaldadas en disco accedidas bajo demanda.
- Capacidades de vision o audio: no disponible. Modo de pensamiento explicito: no disponible.

## Casos de uso

- **Inferencia local en estaciones Strix Halo:** el paquete esta orientado y validado sobre `gfx1151` con 128 GiB de RAM unificada y un pool de 110 GB, con 107,98 GB residentes; es el escenario principal para ejecutar un MoE de 40 capas sin GPU discreta de datacenter.
- **Asistentes de codigo en local:** el modelo obtiene 92,68/100 en HumanEval+ y admite tool calling con 100/100 en Tool Eval, por lo que puede integrarse en flujos de autocompletado y ejecucion de herramientas sobre hardware AMD consumer.
- **Agentes multi-paso:** la combinacion de atencion MLA, contexto evaluado hasta 19,5K tokens sin cache y soporte de tool calling permite construir agentes que encadenen llamadas a herramientas externas.
- **Generacion aumentada por recuperacion:** las tablas Engram respaldadas en disco mediante `read_indirect` resultan adecuadas para escenarios con memoria externa de gran volumen que no cabe residente en RAM.
- **Atencion al cliente automatizada:** las tasas de 27,6 tok/s (hasta 54,22 tok/s con concurrencia C4) permiten conversaciones multi-turno en tiempo real con presupuestos de latencia moderados.
- **Servir bajo demanda con pico de concurrencia:** los datos medidos indican 44,31 tok/s en C2 y 49,04-51,30 tok/s en C4 con DSpark, lo cual sirve para dimensionar despliegues con batching pequeno.
- **Evaluacion y benchmarking reproducible:** el paquete enlaza scorecards de BetterBench en `bench.quaternion.sh/deepseek-v41-flash`, util para comparaciones controladas entre cuantizaciones VQ.

## Benchmarks y rendimiento

Resultados medidos en `gfx1151`, 128 GiB, servidor stock `halogen-flash-server:0.24.2`, pool de 110 GB:

| Contexto / carga | Preset | Prefill | Decodificacion | Notas |
|---|---|---:|---:|---|
| Corto (`C1`, 6 prompts) | `d=0, p2048` | — | 27,24-27,80 tok/s (media 27,62 tok/s) | Mediana 36,0 ms/ep; C2=37,81 tok/s; C4=52,15-54,22 tok/s; ΔPPL=+0,00%; 100% Top-1/Top-5 |
| Sin cache, 9,8K / 17,0K / 19,5K | `d=5, p2048` | 1.086-1.191 tok/s | — | `d=0`: 1.132-1.165 tok/s; replay en RAM de 9,8K en 0,71 s exacto |
| DSpark `d=5` (`C1`, 6 prompts) | `d=5, p2048` | — | 26,98-43,48 tok/s (media 34,01-34,28 tok/s) | Vocabulario completo de 129.280; mediana 72,7-73,0 ms/ep; C2=44,31-44,88 tok/s; C4=49,04-51,30 tok/s |

Evaluaciones con `halogen-flash-server:0.24.2`:

| Benchmark | Resultado |
|---|---:|
| Tool Eval | 100/100 |
| Hard Mode | 67/100 |
| HumanEval+ | 92,68/100 |
| GSM8K | 96,21/100 |

No hay tabla de MMLU ni de comparaciones publicadas frente a modelos equivalentes en la informacion disponible; los resultados anteriores corresponden al paquete Loom concreto y no necesariamente al modelo upstream sin cuantizar.

## Requisitos de hardware

- **VRAM/RAM residente:** 107,98 GB bajo el pool de 110 GB del servidor Halogen; el paquete completo en disco ocupa 295 GiB (repositorio de 315,8 GB).
- **GPU objetivo:** AMD Strix Halo `gfx1151` (Radeon 8060S) con 128 GiB de memoria unificada, que es la plataforma para la que se ha validado.
- **GPU discretas (A100, H100, RTX 4090):** no disponible; el formato de pesos no es un checkpoint de Transformers ni GGUF, por lo que no se puede cargar directamente con stacks convencionales.
- **Consumer GPU:** el modelo no cabe en GPUs de 24-48 GB; los requisitos minimos conocidos son la plataforma Strix Halo de 128 GiB.
- **Despliegue:** servidor stock `halogen-flash-server:0.24.2`; el programa Loom 0.3.0 se instala con `python3 tools/install.py Quat3rnion/deepseek-v41-flash --run` desde `peonist-ai/textiles`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** decodificacion medida de 27,62 tok/s de media en `C1` (mediana 36,0 ms/ep) y 34,01-34,28 tok/s con DSpark `d=5`; prefill de 1.086-1.191 tok/s encontextos sin cache de 9,8K a 19,5K con `d=5` (1.132-1.165 tok/s con `d=0`).
- **Almacenamiento:** necesita espacio para 295 GiB de pesos mas el repositorio completo de 315,8 GB, dado que las tablas Engram se leen desde disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 Halogen Loom (este) | No disponible | Prefills medidos hasta 19,5K tokens | MIT | Safetensors + Loom 0.3.0 | HF + repo `peonist-ai/textiles` |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | No disponible | No disponible | MIT | Checkpoint upstream | HF |
| `Baekpica/DeepSeek-V4.1-Flash-1214-VQ-GGUF` | No disponible | No disponible | MIT | GGUF | HF |

El resto de comparaciones (por ejemplo, frente a otros MoE cuantizados o a modelos de tamano similar) no esta disponible en la informacion proporcionada. Las dos alternativas listadas son los padres directos de este paquete y comparten licencia MIT; su rendimiento numerico y sus parametros no figuran en los datos consultados.

## Limitaciones y advertencias

- **Formato no estandar:** no es un checkpoint de Transformers ni un GGUF; la carga exige el programa Loom 0.3.0 y el servidor `halogen-flash-server:0.24.2`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- **Hardware muy restringido:** validado solo sobre AMD Strix Halo `gfx1151`; fuera de esa plataforma no hay resultados publicados.
- **Requisito de almacenamiento:** 315,8 GB de repositorio y 295 GiB de pesos, con tablas Engram de 94,4 GiB cada una leidas desde disco; la latencia dependera de la velocidad del disco.
- **Cuantizacion agresiva:** VQ13-INT8 y VQ12 se aplican a los expertos enrutados; las evaluaciones publicadas son de herramienta, codigo y matematicas, sin evaluación de MBPP ni MMLU que permita descartar degradacion general.
- **Sesgos e idiomas:** los idiomas soportados no estan disponibles, por lo que no se garantiza el rendimiento en castellano. Los sesgos conocidos no se documentan.
- **Riesgo de alucinacion:** no se cuantifica en la informacion; Hard Mode (67/100) sugiere margen de mejora en tareas de razonamiento dificiles.
- **Licencia:** MIT en este paquete y en los modelos base; aun asi, verificar las condiciones de los checkpoints upstream antes de uso comercial.
- **Estado del repositorio:** creado el 2026-12-25 y actualizado el 2026-12-26, con 0 descargas y 4 likes; el ecosistema de herramientas asociado es muy reciente.
- **Contexto:** no hay una longitud de contexto nativa declarada; las cifras de 9,8K-19,5K corresponden a prefills sin cache con preset `p2048`.

## Enlaces

- Hugging Face: https://huggingface.co/Quat3rnion/DeepSeek-V4.1-Flash-1214-VQ13-VQ12-Halogen-Loom
- Modelo base upstream: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base calibrado (GGUF): https://huggingface.co/Baekpica/DeepSeek-V4.1-Flash-1214-VQ-GGUF
- Programa Loom 0.3.0 en `peonist-ai/textiles`: https://github.com/peonist-ai/textiles/tree/main/programs/Quat3rnion/deepseek-v41-flash
- Repositorio de programas: https://github.com/peonist-ai/textiles
- Scorecards BetterBench: https://bench.quaternion.sh/deepseek-v41-flash

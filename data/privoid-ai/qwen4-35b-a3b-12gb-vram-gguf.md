# Privoid-ai/Qwen4-35B-A3B-12GB-VRAM-GGUF

## Resumen

Qwen4-35B-A3B-12GB-VRAM-GGUF es una compresión comunitaria del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La release la firma Privoid-ai y aplica una poda de expertos REAP que conserva 192 de los 256 expertos originales (un 25 % menos) y una cuantización IQ2_S con matriz de importancia (imatrix) orientada especificamente a codigo y tool calling. El objetivo es claro: hacer que un MoE de 35B parametros activos de 3B quepa en una GPU de 12 GB de VRAM, algo imposible con la cuantizacion convencional.

La clave tecnica esta en la arquitectura `qwen4exp`, que incorpora una tabla de lookup n-grama de embeddings por capa (`per_layer_token_embd.weight`) de unos 11,5 GB y 20,5B parametros. Al ser una operacion O(1) de indexado y no una multiplicacion matricial densa, puede mantenerse en RAM del sistema (`-ot "per_layer_token_embd\.weight=CPU"`), dejando solo 8,23 GB de pesos en GPU y un pico medido de 9,2 GiB a 32K de contexto. El resultado es un unico fichero GGUF de 20 GB que corre en una RTX 3060 de 12 GB o una RTX 4070.

Es relevante ahora porque demuestra que la poda de expertos combinada con cuantizacion de baja precision puede conservar aproximadamente el 81 % de la puntuacion de codigo y tool calling del modelo completo en Q8_0, muy por encima de una cuantizacion ingenua sin poda (4,6 veces mejor segun el autor). La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`) con tabla de embeddings por capa (PLE) tipo lookup n-grama |
| Parametros totales | 47.459.759.232 (47,46B, incluye ~20,5B de la tabla PLE) |
| Parametros activos | 3B por token (8 expertos de 192 tras poda) |
| Longitud de contexto | 32.768 tokens (32K) en la configuracion medida |
| Tipos de cuantizacion | IQ2_S para el backbone, IQ4_NL para la tabla PLE, Q5_K para la cabeza de salida |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero `Qwen4-35B-A3B-REAP25-IQ2_S.gguf`, 20,0 GB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos por capa y 8 activos por token. Sobre esa base, esta release aplica la tecnica REAP (expert pruning), que reduce el numero de expertos de 256 a 192 eliminando el 25 % menos relevante, lo que baja el backbone de aproximadamente 35B a unos 27B parametros. La segunda pieza es la tabla `per_layer_token_embd.weight`, un lookup n-grama de embeddings por capa de unos 20,5B parametros almacenados en IQ4_NL; al ser un indexado directo y no una operacion matricial densa, su coste computacional es minimo y puede residir en RAM del sistema sin penalizar apenas la velocidad de generacion.

La cuantizacion se realizo con imatrix especifica para codigo y tool calling, lo que prioriza la preservacion de pesos relevantes para esas tareas. No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni la composicion del dataset; tampoco se confirma si hubo RLHF o DPO. La model card menciona un modo de razonamiento (thinking) desactivable mediante `enable_thinking: false` y `reasoning_effort: "off"` en la peticion a la API, lo que sugiere que el modelo base incorpora etiquetas think para razonamiento explicito.

## Capacidades

- Generacion de texto y razonamiento general en ingles, con modo de razonamiento explicito (etiquetas think) que puede desactivarse para obtener respuestas directas.
- Generacion de codigo: la cuantizacion esta optimizada para HumanEval+ y MBPP+, con un rendimiento medido de 66,5 y 60,6 respectivamente.
- Tool calling y function calling nativo, con soporte de llamadas simples, multiples, paralelas y multiples en paralelo (BFCL).
- Flujos de codificacion agentica: integracion con Claude Code, Cline, Roo Code, OpenCode y Aider mediante servidor compatible con la API de OpenAI (`llama-server --jinja`).
- Conversacion multi-turno con contexto de hasta 32K tokens.
- Capacidades multilingues limitadas: la model card solo declara ingles.
- Despliegue con llama.cpp (build `2fff9e6` o posterior con soporte `qwen4exp`), LM Studio y cualquier launcher que permita reglas de override de tensores.

## Casos de uso

- Asistente de codigo en local para desarrolladores con GPU de 12 GB: con 32K de contexto y un servidor compatible con OpenAI, se puede conectar a Cline o Roo Code para autocompletado, refactorizacion y explicacion de codigo sin depender de la nube.
- Agente de codificacion autonomo: el soporte nativo de tool calling y llamadas paralelas permite encadenar pasos (leer fichero, editar, ejecutar tests) en pipelines tipo Aider o Claude Code sobre una unica GPU consumer.
- Automatizacion de tareas de CI/CD: integrado como servidor local, el modelo puede revisar diffs, generar parches o redactar mensajes de commit en un runner con RTX 3060 o 4070, reduciendo costes frente a APIs externas.
- Prototipado de asistentes con function calling: BFCL de 69,0 en la version podada permite construir demos de agentes que invocan APIs (calendario, correo, busqueda) en un portatil con GPU de 12 GB.
- Laboratorio de investigacion en compresion de modelos: sirve como referencia reproducible para estudiar el impacto de la poda REAP y la cuantizacion IQ2_S frente al modelo completo y frente a cuantizaciones ingenuas.
- Atencion al cliente o soporte tecnico en ingles: la ventana de 32K permite gestionar conversaciones multi-turno con historial largo y documentos de referencia, aunque el alcance linguistico se limita al ingles.
- Evaluacion de despliegue edge: util para medir latencia y throughput de un MoE de 3B activos en hardware de gama media antes de invertir en GPUs de mayor capacidad.

## Benchmarks y rendimiento

| Build | VRAM pico (32K ctx) | Cabe en 12 GB | HumanEval+ | MBPP+ | BFCL | Media | Top-1 vs completo (codigo) | KLD (codigo) |
|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B Q8_0 (referencia, 256E) | 35,9 GiB | No | 87,8 | 74,1 | 79,6 | 80,5 | 100,0 % | 0,000 |
| IQ1_M sin poda (256E, no alojado) | 9,2 GiB | Si | 6,7 | 13,2 | 22,6 | 14,2 | 79,3 % | 0,584 |
| REAP25-IQ2_S (este repo, 192E) | 9,2 GiB | Si | 66,5 | 60,6 | 69,0 | 65,4 | 88,2 % | 0,230 |

| Build | BFCL simple | BFCL multiple | BFCL paralelo | BFCL paralelo multiple | BFCL irrelevancia | BFCL total |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B Q8_0 (referencia) | 91,5 | 90,0 | 64,5 | 73,0 | 79,2 | 79,6 |
| IQ1_M sin poda | 14,0 | 12,5 | 2,0 | 0,5 | 83,8 | 22,6 |
| REAP25-IQ2_S (este repo) | 81,2 | 79,5 | 59,0 | 58,0 | 67,5 | 69,0 |

Velocidad de generacion medida en A100: aproximadamente 69,2 tok/s. No se han publicado datos de throughput en GPUs consumer en la informacion disponible.

## Requisitos de hardware

- VRAM: 9,2 GiB de pico (9.373 MiB) a 32K de contexto, dejando unos 2,8 GiB libres para sistema y pantalla en una GPU de 12 GB.
- RAM del sistema: aproximadamente 16 GB libres para alojar la tabla PLE de 11,5 GB con `-ot "per_layer_token_embd\.weight=CPU"`.
- GPUs objetivo: RTX 3060 12 GB, RTX 4070 / 4070 Super, RTX 3080 12 GB, RTX 5070, RX 6700 XT y RX 7700 XT.
- GPU recomendada para mayor throughput: A100 (69,2 tok/s de generacion medidos); no hay datos de H100 ni de RTX 4090 en la informacion disponible.
- Cabe en GPU consumer de 12 GB con la configuracion de offload descrita; no cabe en GPUs de 8 GB ni en 10 GB sin reducir contexto o precision.
- Despliegue: llama.cpp (build `2fff9e6` o posterior), `llama-server` con `--jinja` para compatibilidad OpenAI, `llama-cli` para chat interactivo, LM Studio y launchers que permitan reglas de override de tensores.
- Latencia y throughput: solo se conoce el dato de A100 (~69,2 tok/s); para GPUs consumer no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Codigo (HumanEval+) | Tool calling (BFCL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B Q8_0 (completo) | 35B activos 3B | no disponible | 87,8 | 79,6 | Apache 2.0 | Requiere 35,9 GiB VRAM |
| Qwen4-35B-A3B-12GB-VRAM (este repo) | 47,46B totales, 3B activos | 32K | 66,5 | 69,0 | Apache 2.0 | GGUF, 12 GB VRAM |
| IQ1_M sin poda (256E) | 47,46B totales, 3B activos | no disponible | 6,7 | 22,6 | Apache 2.0 | No alojado |

No se dispone de datos de otros modelos comparables de la misma categoria (por ejemplo, alternativas de 30B-40B MoE en GGUF) en la informacion proporcionada.

## Limitaciones y advertencias

- La poda REAP elimina el 25 % de los expertos, lo que provoca una perdida medible frente al modelo completo: la media de codigo y tool calling cae de 80,5 a 65,4 y el BFCL de 79,6 a 69,0.
- La cuantizacion IQ2_S es agresiva; el autor reporta una divergencia KLD de 0,230 en codigo frente al modelo completo, lo que puede traducirse en errores en tareas de codigo complejas o poco representadas.
- El modelo solo declara soporte de ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion de baja precision en tareas de codigo y llamadas a funciones.
- Requiere una version reciente de llama.cpp con soporte `qwen4exp`; versiones antiguas no cargaran el modelo.
- El offload de la tabla PLE a CPU es obligatorio para mantenerse en 12 GB de VRAM; omitir el flag `-ot` hara que el modelo no quepa en la GPU.
- El rendimiento en GPUs consumer no esta documentado; el unico dato de velocidad procede de una A100 y no es extrapolable directamente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo podado; conviene validar en el dominio concreto antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Privoid-ai/Qwen4-35B-A3B-12GB-VRAM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/Privoid-ai
- Paper de referencia REAP: https://arxiv.org/abs/2510.13999
- llama.cpp: https://github.com/ggml-org/llama.cpp

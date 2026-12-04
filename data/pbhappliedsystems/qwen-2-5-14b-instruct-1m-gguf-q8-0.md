# pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-Q8-0

## Resumen

Qwen2.5-14B-Instruct-1M es un modelo de lenguaje de tipo transformer decoder-only desarrollado por Alibaba Qwen, resultado de la extension de la ventana de contexto del modelo Qwen2.5-14B hasta 1.000.000 de tokens manteniendo las capacidades de instruccion. Este repositorio concreto, publicado por PBH Applied Systems, LLC, no contiene los pesos del modelo en si, sino la documentacion de una evaluacion conductual del artefacto cuantizado en formato GGUF con precision Q8_0, identificado por un hash SHA-256 especifico.

El modelo base resuelve el problema de procesar y razonar sobre documentos y conversaciones de longitud extrema (hasta un millon de tokens) sin perder fidelidad en tareas de seguimiento de instrucciones, generacion de JSON estructurado y tool calling. Es relevante para desarrolladores que necesitan desplegar inferencia local o en infraestructura propia con llama.cpp u otros runners compatibles con GGUF, manteniendo una calidad cercana al modelo en BF16.

La ficha documenta tanto las caracteristicas del modelo base como la evaluacion de cuantizacion publicada, que compara el rendimiento del Q8_0 frente a la linea base BF16 en ocho familias de tareas (JSON, JSON multistep, seguimiento con estado, MCQ, tool calling y fuzz).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 14.700 millones (aproximado, modelo base de 14B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.000.000 de tokens (modelo base) |
| Tipos de cuantizacion | Q8_0 (este repositorio); F16, Q4_K_M y Q5_K_M en repositorios hermanos |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0); tamano del artefacto evaluado: 15.701.597.984 bytes |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct-1M es un transformer decoder-only denso de aproximadamente 14.700 millones de parametros, derivado de Qwen2.5-14B mediante tecnicas de extension de contexto que elevan la ventana efectiva hasta 1.000.000 de tokens. El modelo original incorpora entrenamiento supervisado y optimizacion por preferencias (RLHF/DPO) segun la practica habitual de la familia Qwen2.5, aunque la informacion proporcionada no detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento.

Este repositorio no aporta pesos nuevos: documenta la conversion a GGUF Q8_0 y una evaluacion conductual con el contrato `canonical_agentic_contract_v7.22.44_stateful_crossed_fuzz_dual_design_backend_state_isolation_qwen25_complete_publisher_decoding:evaluation` y fixtures v7.22.25 (hash `b3222c104c01e1450b08e0ea6dcd098a41ab1c6a04dae6d90fd91b916f61accd`, split `evaluation`). La comparacion es pareada frente a una linea base BF16 congelada (`Qwen2.5_14B_Instruct_1M_20261110_100235`) que se genero una sola vez y se reutilizo en las tres precisiones evaluadas, por lo que no constituye tres replicaciones independientes.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.000.000 de tokens.
- Razonamiento y respuesta a preguntas de opcion multiple (familia `mcq` evaluada).
- Generacion de JSON estructurado, incluido JSON multistep.
- Tool calling y function calling (familias `toolcall` y `toolcall_only`).
- Seguimiento de estado en conversaciones con multiples turnos (`stateful_followup`).
- Capacidad multilingue del modelo base Qwen2.5 (idiomas concretos no disponibles en la informacion).
- No se documentan capacidades de vision ni audio en esta informacion.

## Casos de uso

- Analisis de documentos extensos: el contexto de 1.000.000 de tokens permite ingerir libros completos, expedientes o bases de codigo y formular preguntas sobre ellos sin fragmentacion.
- Generacion de JSON en produccion: la familia `json` y `json_multistep` evaluadas muestran que el modelo mantiene la estructura de salida bajo cuantizacion Q8_0, adecuado para pipelines que consumen respuestas estructuradas.
- Agentes con tool calling: la preservacion en `toolcall` (95,0% en ambas precisiones) respalda su uso en orquestadores de agentes que invocan APIs externas.
- Asistentes conversacionales con memoria de sesion: `stateful_followup` se mantiene al 81,5% en Q8_0 y BF16, util para bots de atencion al cliente con historial largo.
- Despliegue local en GGUF: el formato Q8_0 (15,7 GB) permite ejecucion con llama.cpp u Ollama en estaciones de trabajo con suficiente memoria.
- Evaluacion de cuantizacion: el repositorio sirve como referencia metodologica para equipos que quieran medir el impacto de la cuantizacion en tareas agenticas.

## Benchmarks y rendimiento

Resultados de la evaluacion conductual publicada (contrato v7.22.44, fixtures v7.22.25, 200 casos por familia):

| Familia | BF16 baseline | Q8_0 | Delta (puntos), IC 95% | p bruto | p Holm | Veredicto |
|---|---:|---:|---|---:|---:|---|
| json | 58,0% | 56,0% | -2,0 [-7,7, +3,8] | 0,387695 | 1 | inconcluso |
| json_multistep | 63,5% | 62,0% | -1,5 [-5,6, +2,7] | 0,375 | 1 | inconcluso |
| stateful_followup | 81,5% | 81,5% | +0,0 [-2,5, +2,5] | 1 | 1 | preservado dentro del margen |
| mixed_brief_json | 76,5% | 77,0% | +0,5 [-3,7, +4,7] | 1 | 1 | preservado dentro del margen |
| mcq | 95,5% | 92,5% | -3,0 [-8,6, +2,7] | 0,145996 | 1 | inconcluso |
| toolcall | 95,0% | 95,0% | +0,0 [-2,5, +2,5] | 1 | 1 | preservado, techo del rango probado |
| toolcall_only | 88,0% | 88,0% | +0,0 [-2,5, +2,5] | 1 | 1 | preservado dentro del margen |
| fuzz | 64,5% | 67,0% | +2,5 [-1,5, +6,4] | 0,0625 | 0,5 | preservado dentro del margen |

Replay exogeno secundario: baseline 45,0%, cuantizado 44,5%, veredicto `secondary_diagnostic_only` (no forma parte de la familia Holm primaria).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para Q8_0: aproximadamente 15,7 GB solo para pesos, mas overhead de contexto KV; con contexto largo la memoria crece de forma significativa.
- VRAM estimada para Q4_K_M (repositorio hermano, 8,99 GB) y Q5_K_M (10,51 GB): opciones para hardware mas limitado.
- GPU recomendadas: A100 40/80 GB, H100 para contexto completo de 1M tokens; RTX 4090 (24 GB) puede ejecutar Q8_0 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con Q8_0 y contexto limitado; Q4_K_M en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama y runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-14B-Instruct-1M (Q8_0) | ~14,7B | 1.000.000 | Apache-2.0 | GGUF | Este artefacto; evaluacion conductual publicada |
| Qwen2.5-14B-Instruct-1M (BF16) | ~14,7B | 1.000.000 | Apache-2.0 | safetensors | Linea base de la comparacion |
| Qwen2.5-14B-Instruct (sin extension) | ~14,7B | 32.768 (tipico) | Apache-2.0 | safetensors/GGUF | Menor contexto, mismo tamano |
| Qwen2.5-14B-Instruct-1M (Q4_K_M) | ~14,7B | 1.000.000 | Apache-2.0 | GGUF | 8,99 GB; menor huella de memoria |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: el SHA-256 evaluado no estaba presente en el repositorio en el momento de la verificacion de release; los archivos descargables, si existen, tienen identidades distintas y los resultados no deben atribuirse a ellos.
- La linea base BF16 se genero una sola vez y se reutilizo en las tres precisiones; no son replicaciones independientes.
- Los veredictos "inconcluso" (json, json_multistep, mcq) no equivalen a preservacion de capacidad.
- El resultado de `toolcall` esta limitado por el techo del rango de fixtures probado; no establece capacidad mas alla de ese rango.
- La recomendacion de despliegue con estado (`stateful_followup`) esta suprimida sin cualificacion; aplica solo la banda de construccion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, aunque son inherentes a los modelos de lenguaje.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la procedencia de los pesos descargados dado el aviso de disponibilidad del artefacto evaluado.
- El contexto de 1M tokens implica un coste computacional y de memoria elevado; la latencia en contextos muy largos no esta cuantificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-Q8-0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio F16: https://huggingface.co/pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-F16
- Repositorio Q4_K_M: https://huggingface.co/pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-Q4-K-M
- Repositorio Q5_K_M: https://huggingface.co/pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-Q5-K-M
- Resumen JSON de evaluacion: https://huggingface.co/pbhappliedsystems/qwen-2.5-14B-instruct-1m-gguf-Q8-0/blob/main/evaluation_summary.json
- Resultados del modelo: https://pbhappliedsystems.com/models/qwen2.5-14b-instruct-1m
- Demo de agente: https://pbhappliedsystems.com/assistant
- Arena de comparacion: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Web de PBH Applied Systems: https://pbhappliedsystems.com

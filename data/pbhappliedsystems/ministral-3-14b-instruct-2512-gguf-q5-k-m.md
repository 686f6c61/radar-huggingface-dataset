# pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q5-K-M

## Resumen

Ministral-3-14B-Instruct-2512 es un modelo de lenguaje de tipo transformer denso desarrollado por Mistral AI, con 13.506.073.600 parametros. Esta ficha documenta una conversion a GGUF con cuantizacion Q5_K_M realizada por PBH Applied Systems, LLC, que ademas publica una evaluacion comparativa entre el artefacto BF16 original y esta version cuantizada. El modelo base esta pensado para tareas conversacionales, generacion de codigo, razonamiento y uso de herramientas en entornos agénticos.

El interes de esta publicacion no reside tanto en el modelo en si (cuya autoria corresponde a Mistral AI) como en la metodologia de evaluacion de cuantizacion: PBH Applied Systems compara el rendimiento del modelo BF16 con el del Q5_K_M sobre un corpus fijo de familias de tareas (json, json_multistep, stateful_followup, mixed_brief_json, mcq, toolcall, toolcall_only y fuzz), con 200 casos por familia y un contrato de evaluacion versionado. Esto permite a un desarrollador decidir si la perdida de precision justifica el ahorro de memoria.

La relevancia practica es directa: el repo pesa 9,6 GB y contiene pesos en formato GGUF Q5_K_M, lo que permite ejecutar un modelo de 13,5 mil millones de parametros en GPUs de consumo con 12-16 GB de VRAM. La licencia Apache-2.0 del modelo base facilita el uso comercial, aunque la ficha de evaluacion advierte de que los resultados solo aplican al artefacto concreto cuyo SHA-256 se documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral AI) |
| Parametros totales | 13.506.073.600 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (esta publicacion); el autor referencia tambien F16 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 9,6 GB |
| Bytes de pesos evaluados | 9.620.571.136 |
| SHA-256 del artefacto evaluado | 827da9f5595169b5af7c7de43833d389296e3a2031a36439823b71195e11f891 |
| Modelo base | mistralai/Ministral-3-14B-Instruct-2512-BF16 |
| Fecha de creacion | 2026-10-06 |
| Descargas | 65 |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base mas alla de su naturaleza transformer densa y su nombre (Ministral-3-14B-Instruct-2512). No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion alternativa.

Lo que si documenta esta publicacion es el proceso de cuantizacion: conversion del checkpoint BF16 a GGUF con cuantizacion Q5_K_M, generando un artefacto de 9.620.571.136 bytes. La evaluacion se realiza con el framework quant_eval v7.22.45 bajo el contrato `canonical_agentic_contract_v7.22.44_stateful_crossed_fuzz_dual_design_backend_state_isolation`, con fixtures versionadas (v7.22.25, split `evaluation`) y un baseline congelado generado una sola vez y reutilizado entre precisiones. La metodologia emplea comparacion pareada por familia con intervalos de confianza al 95 % y correccion de Holm para comparaciones multiples.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational` del repositorio.
- Razonamiento y respuesta a preguntas de opcion multiple (familia `mcq` evaluada al 100 % en ambos formatos).
- Generacion de JSON estructurado, incluyendo JSON multi-paso (familias `json` y `json_multistep`).
- Seguimiento de estado conversacional en dos turnos (familia `stateful_followup`, con 99,5 % en BF16 y 97,0 % en Q5_K_M).
- Tool calling y function calling (familias `toolcall` y `toolcall_only`, con 95 % y 88-90 % respectivamente).
- Generacion de JSON breve mezclado con texto (familia `mixed_brief_json`).
- Robustez ante entradas fuzzeadas (familia `fuzz`, diagnostico secundario).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo mantiene estado conversacional en dos turnos con alta fidelidad (97 % en Q5_K_M frente a 99,5 % en BF16), lo que permite gestionar dialogos con seguimiento de contexto y respuestas coherentes en produccion.
- Extraccion de datos estructurados: la familia `json` muestra un rendimiento del 48 % en Q5_K_M (incluso ligeramente superior al 46 % de BF16 dentro del margen de error), adecuado para pipelines que convierten texto libre en JSON validable.
- Agentes con tool calling: la familia `toolcall` alcanza el 95 % en ambos formatos, lo que permite integrar el modelo en orquestadores de agentes que invocan APIs, bases de datos o servicios externos.
- Clasificacion y triaje con opcion multiple: el 100 % en `mcq` (con techo de dificultad limitado) lo hace util para enrutamiento de tickets, etiquetado de categorias y decisiones discretas en pipelines automatizados.
- Generacion de codigo asistida: aunque no se publican benchmarks especificos de HumanEval o similares, el modelo base esta orientado a instrucciones y puede integrarse en asistentes de IDE o revision de codigo mediante servidores compatibles con la API de OpenAI.
- Despliegue en infraestructura de consumo: con 9,6 GB de pesos Q5_K_M, cabe en GPUs de 12-16 GB, lo que permite ejecutar un asistente local en estaciones de trabajo sin GPU de datacenter.
- Evaluacion de cuantizacion en CI: el repo incluye `evaluation_summary.json` y un SHA-256 verificable, lo que permite reproducir la comparacion BF16 vs Q5_K_M como parte de un pipeline de validacion de artefactos.

## Benchmarks y rendimiento

Los datos disponibles son de evaluacion conductual propia (quant_eval v7.22.45), no benchmarks academicos estandar. Se presentan como comparacion pareada BF16 vs Q5_K_M sobre 200 casos por familia.

| Familia | BF16 baseline | Q5_K_M | Delta (puntos), IC 95 % | Holm p | Veredicto |
|---|---:|---:|---|---:|---|
| json | 46,0 % | 48,0 % | +2,0 [-2,9, +6,8] | 1 | preservado dentro del margen |
| json_multistep | 58,5 % | 58,5 % | +0,0 [-3,3, +3,3] | 1 | preservado dentro del margen |
| stateful_followup | 99,5 % | 97,0 % | -2,5 [-6,4, +1,5] | 0,4375 | no concluyente |
| mixed_brief_json | 61,0 % | 56,0 % | -5,0 [-11,5, +1,7] | 0,24707 | no concluyente |
| mcq | 100,0 % | 100,0 % | +0,0 [-2,5, +2,5] | 1 | preservado (techo de dificultad) |
| toolcall | 95,0 % | 95,0 % | +0,0 [-2,5, +2,5] | 1 | preservado (techo de dificultad) |
| toolcall_only | 90,0 % | 88,0 % | -2,0 [-5,7, +1,8] | 0,75 | no concluyente |
| fuzz | 60,0 % | 57,5 % | -2,5 [-8,7, +3,9] | 1 | no concluyente |

Replay exogeno secundario: baseline 45,0 %, cuantizado 41,0 %, marcado como diagnostico secundario y no incluido en la familia Holm principal.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,6 GB solo para pesos Q5_K_M; con overhead de contexto y KV cache, prever 11-13 GB para ventanas moderadas.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), L4 (24 GB), A10G (24 GB). En A100/H100 sobra capacidad y se puede aumentar el contexto o el batch.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070 12 GB, RTX 4060 Ti 16 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, servidores compatibles con la API de OpenAI (el repo incluye el tag `endpoints_compatible`). vLLM y TGI requieren conversion a safetensors o soporte GGUF especifico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Ministral-3-14B-Instruct-2512 Q5_K_M (esta ficha) | 13,5 B | no disponible | GGUF | Apache-2.0 | Evaluacion de cuantizacion publicada con SHA-256 |
| Ministral-3-14B-Instruct-2512 BF16 (base) | 13,5 B | no disponible | safetensors BF16 | Apache-2.0 | Referencia de maxima precision; 27 GB de pesos |
| Ministral-3-14B-Instruct-2512 Q4_K_M (mismo autor) | 13,5 B | no disponible | GGUF | Apache-2.0 | Menor huella de memoria, mayor perdida esperada |
| Ministral-3-14B-Instruct-2512 F16 (mismo autor) | 13,5 B | no disponible | GGUF | Apache-2.0 | Equivalente en precision al BF16, formato GGUF |

No se dispone de datos de benchmarks academicos que permitan comparar con alternativas de otros fabricantes (Qwen, Llama, Gemma) en igualdad de condiciones.

## Limitaciones y advertencias

- Los resultados de evaluacion aplican exclusivamente al artefacto con SHA-256 `827da9f5...f891`; cualquier re-descarga o re-cuantizacion debe verificarse antes de asumir equivalencia.
- Varias familias (`stateful_followup`, `mixed_brief_json`, `toolcall_only`, `fuzz`) se marcan como "no concluyente": no se puede afirmar preservacion de rendimiento frente a BF16 en esos casos.
- Los resultados en `mcq` y `toolcall` estan limitados por el techo de dificultad de las fixtures; no implican ausencia de fallos en produccion.
- El seguimiento de estado solo se ha evaluado en un diseno de dos turnos; no hay evidencia para dialogos mas largos.
- La familia `fuzz` es evidencia de regresion, no de capacidad general.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni comportamiento multilingue en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor de la conversion no ofrece garantias sobre el artefacto; conviene validar en el dominio propio.
- El modelo base es de Mistral AI; esta publicacion es una conversion de terceros, no una version oficial.
- La model card advierte de que la demo y el arena de comparacion son independientes de la medicion y que las puntuaciones del arena solo aplican si el hash servido coincide con el evaluado.

## Enlaces

- Repositorio Hugging Face (esta publicacion): https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q5-K-M
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Resumen JSON de evaluacion: https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q5-K-M/blob/main/evaluation_summary.json
- Resultados actuales del modelo: https://pbhappliedsystems.com/models/ministral-3-14b-instruct-2512
- Demo de agente en vivo: https://pbhappliedsystems.com/assistant
- Arena de comparacion de modelos: https://huggingface.co/spaces/pbhappliedsystems/quant-eval-agent-arena
- Version F16 (mismo autor): https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-F16
- Version Q4_K_M (mismo autor): https://huggingface.co/pbhappliedsystems/ministral-3-14b-instruct-2512-gguf-Q4-K-M
- Web de PBH Applied Systems: https://pbhappliedsystems.com

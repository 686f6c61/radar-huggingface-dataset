# praex/Faber-III

## Resumen

Faber III es un adaptador LoRA de tipo PEFT desarrollado por Praex, diseñado para tareas de agente de codigo y terminal, que se aplica sobre el modelo base DeepSeek-V4.1-Flash-1017. El adaptador ocupa 291 MiB y se distribuye bajo licencia MIT, lo que permite su uso comercial sin restricciones. El modelo esta orientado a la generacion de codigo, el uso de herramientas (tool calling) y la operacion autonoma en entornos de terminal.

La propuesta tecnica destaca por ejecutarse sin fusionar sobre el checkpoint MXFP4 original, preservando el rendimiento nativo en FP4 y la decodificacion especulativa DSpark-5, con un throughput declarado de entre 955 y 1.430 tokens por segundo en configuraciones de 8 GPU H200 o B200. El contexto maximo configurado en los ejemplos de despliegue es de 131.072 tokens. Su relevancia actual radica en que propone un enfoque de post-entrenamiento ligero (LoRA sobre un modelo base grande) para especializar agentes de codigo sin sacrificar la eficiencia del modelo subyacente.

La informacion disponible proviene de la model card del autor y de las etiquetas del repositorio de Hugging Face; no se han publicado detalles completos de composicion del dataset de entrenamiento ni del proceso de RLHF o DPO en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer DeepSeek-V4.1-Flash-1017; el modelo base usa cuantizacion MXFP4 y decodificacion especulativa DSpark-5 |
| Parametros totales | No disponible para el adaptador; el modelo base es DeepSeek-V4.1-Flash-1017 (tamano no especificado en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens (segun la configuracion de despliegue documentada) |
| Tipos de cuantizacion | MXFP4 (checkpoint base); KV cache en FP8 en el ejemplo de despliegue |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA/PEFT); el modelo base se sirve como checkpoint MXFP4 |

## Arquitectura y entrenamiento

Faber III no es un modelo completo, sino un adaptador LoRA de 291 MiB que se aplica sobre DeepSeek-V4.1-Flash-1017. El modelo base emplea una arquitectura transformer con cuantizacion MXFP4 y soporte para decodificacion especulativa DSpark-5, que el adaptador aprovecha al ejecutarse sin fusionar. En el ejemplo de despliegue con vLLM se emplean tensor parallelism de 8, LoRA totalmente sharded con rango maximo 64, y un parser de razonamiento y de tool calling especifico de DeepSeek V4.1.

El entrenamiento se organizo en etapas (Stage 2, Stage 3 y Stage 4, segun la model card). El hallazgo principal documentado es que el truncado de las cadenas de razonamiento (`reasoning_content`) a 1.600 caracteres en el 22,3 % de los turnos de self-play colapso la profundidad de razonamiento en tiempo de inferencia hasta 4,4 veces y redujo Terminal-Bench 4.0 de 5/20 a 1/20. Mantener las cadenas de razonamiento sin truncar en Stage 4 recupero el rendimiento (de 1/20 a 3/20), mientras que la version publicada como Champion corresponde a Stage 2, con una puerta de comportamiento de 32/32. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en ingles, con cadenas de razonamiento extensas sin truncar.
- Generacion y ejecucion de codigo en Python y otros lenguajes, verificado en HumanEval-164 con ejecucion limpia.
- Uso de herramientas (tool calling / function calling) con parser dedicado `deepseek_v41`.
- Operacion como agente en terminal y entornos de linea de comandos, con tareas multi-paso.
- Razonamiento multi-paso y agentes autonomos dentro de la CLI de Praex.
- Capacidades de matematicas, JSON estructurado, traduccion y conocimiento evaluadas en gBench v0.6.0.
- Cumplimiento de comportamiento y paridad con la CLI (32/32 y 20/20 respectivamente).
- No se documentan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Agente de terminal autonomo: el modelo puede resolver tareas de linea de comandos de varios pasos dentro de la CLI de Praex, con 67/89 tareas resueltas en Terminal-Bench 2.1 y un tiempo mediano de turno de 13,4 segundos en la CLI.
- Generacion de codigo en produccion: con 157/164 en HumanEval-164 y 258/341 en LiveCodeBench release_v6, es adecuado para asistencia de codigo y parcheo de repositorios, integrándose en pipelines donde se requiera tool calling.
- Reparacion de bugs en repositorios reales: en DeepSWE v1.1 resolvio 76/113 repos con un 95,46 % de F2P medio, lo que lo hace util para tareas de resolucion de issues y parches automatizados.
- Asistente de desarrollo integrado en IDE o CLI: su soporte de function calling y de razonamiento multi-paso permite integrarlo en flujos de edicion de codigo con contexto de 131.072 tokens.
- Evaluacion comparativa de agentes: sirve como referencia de codigo abierto (MIT) para comparar contra agentes propietarios en tareas de terminal y codigo, dado que el autor publica resultados frente a Claude Opus 5.5 y Claude Fable 5.2.
- Despliegue en infraestructura propia con VPC europea: al ser un adaptador LoRA MIT sobre un modelo base, puede autoalojarse en configuraciones de 8 GPU H200/B200 con vLLM, segun la guia de self-hosting del autor.
- Automatizacion de tareas estructuradas: el 13/13 en gBench (JSON estructurado, matematicas, traduccion) lo hace apto para extraccion y transformacion de datos con salida estructurada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparacion / Detalles |
|---|---|---|
| Terminal-Bench 2.1 (89 tareas, single-try) | 67/89 (75,28 %) | +6,48 pts sobre Praex Lucia III (68,8 %) |
| Terminal-Bench 4.0 (20 tareas live H2H, 1.200 s) | 5/20 (25,0 %, 0 rechazos) | Claude Opus 5.5: 4/20 (20,0 %, 1 rechazo); Claude Fable 5.2: 0/20 (0,0 %, 2 rechazos) |
| DeepSWE v1.1 (113 repos, limite oficial 3.600 s) | 76/113 (67,26 % estricto) | F2P medio 95,46 %; parcial medio 98,51 %; 0/113 timeouts |
| LiveCodeBench (release_v6, 341 problemas) | 258/341 (75,66 % pass@1) | Facil 83/84 (98,8 %), Medio 95/105 (90,5 %), Dificil 80/152 (52,6 %) |
| gBench v0.6.0 Golden Set (13 checks no seguridad) | 13/13 PASS (100,0 %) | 16/16 tokens deepseek_v41 sin fugas |
| MiMo-64 Terminal Eval (disjoint) | 41/64 (64,06 %) | Evaluacion estrictamente held-out |
| Paridad de comportamiento y CLI | 32/32 y 20/20 | Turno mediano CLI 13,4 s; 0 rechazos; 0 fugas de token |
| HumanEval-164 | 157/164 (95,7 %) | Ejecucion limpia de Python |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es un checkpoint MXFP4 de gran tamano y el ejemplo de despliegue usa 8 GPU H200 o B200 con tensor parallelism de 8 y KV cache en FP8.
- GPU recomendadas: 8x H200 o 8x B200 para el despliegue de referencia con vLLM, LoRA sin fusionar y DSpark-5.
- Cabe en GPU de consumo: no disponible; el despliegue documentado requiere 8 GPU de datacenter, por lo que no se indica compatibilidad con RTX 4090 u otras GPU consumer.
- Opciones de despliegue: vLLM (vllm-openai:latest) con `--enable-lora`, `--fully-sharded-loras`, `--max-lora-rank 64`, `--tensor-parallel-size 8`, `--disable-custom-all-reduce`, `--kv-cache-dtype fp8`, `--max-model-len 131072` y configuracion especulativa DSpark-5 con `enable_adaptive_verification: false`.
- Latencia y throughput: 955 a 1.430 tokens/s con DSpark-5 en el despliegue de referencia; turno mediano de CLI de 13,4 segundos.
- El autor ofrece tambien un hermano mas ligero, Velox-IV (35B MoE / 3B activos, una sola GPU de 96 GB), como alternativa de tier gratuito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faber III (este) | Adaptador LoRA 291 MiB sobre DeepSeek-V4.1-Flash-1017 | 131.072 tokens | TB 2.1 75,28 %; HumanEval 95,7 %; LiveCodeBench 75,66 % | MIT | Hugging Face, API y CLI |
| Praex Lucia III | No disponible | No disponible | TB 2.1 68,8 % | No disponible en la informacion | Hugging Face |
| Praex Velox-IV | 35B MoE / 3B activos | No disponible | Tier gratuito, una GPU de 96 GB | No disponible en la informacion | Hugging Face |
| Claude Opus 5.5 | No disponible | No disponible | TB 4.0 4/20 (20,0 %) | Propietaria | API |
| Claude Fable 5.2 | No disponible | No disponible | TB 4.0 0/20 (0,0 %) | Propietaria | API |

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta soporte multilingue.
- Es un adaptador LoRA, no un modelo autonomo: requiere el checkpoint base DeepSeek-V4.1-Flash-1017 para funcionar.
- El despliegue de referencia exige 8 GPU H200 o B200, lo que limita su uso en entornos con hardware reducido.
- El truncado de cadenas de razonamiento degrada gravemente el rendimiento (hasta 4,4x en profundidad de razonamiento y caida de TB 4.0 de 5/20 a 1/20), por lo que no debe aplicarse en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks publicados son autoinformados por el autor en sandboxes oficiales.
- La version publicada corresponde a Stage 2 y no a Stage 4, que recupero parte del rendimiento de razonamiento; conviene verificar si existe una version posterior.
- La licencia MIT del adaptador no exime de revisar la licencia del modelo base DeepSeek-V4.1-Flash-1017 antes de uso comercial.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/praex/Faber-III
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Web y API: https://praex.ai
- API endpoint: https://api.praex.ai/v1 (modelo `faber-iii`)
- CLI open source: https://github.com/ailucius/praex-cli
- Write-up tecnico: https://praex.ai/blog/gen-3-faber-iii-velox-iv
- Guia de self-hosting: https://praex.ai/self-hosted
- Descarga CLI y Desktop: https://praex.ai/download
- Comparativa con otras CLI: https://praex.ai/compare
- Praex Tune: https://praex.ai/tune
- Modelo hermano Velox-IV: https://huggingface.co/praex/Velox-IV
- Modelo hermano Lucia III: https://huggingface.co/praex/Lucia-III

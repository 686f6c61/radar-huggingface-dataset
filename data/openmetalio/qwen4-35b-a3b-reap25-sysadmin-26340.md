# openmetalio/Qwen4-35B-A3B-REAP25-SysAdmin-26340

## Resumen

Qwen4-35B-A3B-REAP25-SysAdmin-26340 es una variante podada del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por openmetalio. Se ha aplicado la tecnica REAP (Router-weighted Expert Activation Pruning, arXiv:2510.13999) para eliminar 64 de los 256 expertos enrutados de cada capa MoE, conservando 192 por capa. El resultado es un checkpoint un 15 % mas pequeno (97,1 GB en bf16 frente a 113,7 GB) sin reentrenamiento ni cuantizacion: los pesos conservados son los originales del modelo base.

La poda se calibro sobre una mezcla propia de tareas de administracion de sistemas, terminal e infraestructura, por lo que el modelo esta orientado a trabajo de shell, Linux y agentes de terminal. El contexto se mantiene en 1 millon de tokens y el pipeline es image-text-to-text, conservando el codificador de vision del modelo base sin cambios.

Es relevante porque demuestra una via practica de reducir el coste de servicio de un MoE grande manteniendo paridad en codigo y tareas de terminal (Terminal-Bench 2.1: 49/89 en ambos), a cambio de una perdida medida en conocimiento cientifico general (GPQA Diamond de 0,803 a 0,702, concentrada en quimica). La licencia es Apache 2.0 y los pesos estan en safetensors para transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con cabeza MTP para decodificacion especulativa |
| Parametros totales | 47.906.330.480 (segun safetensors; el nombre comercial "35B-A3B" no coincide con el recuento real del checkpoint) |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (numero de parametros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | No se publican cuantizaciones; el checkpoint se distribuye en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM |

Otros datos: expertos enrutados por capa MoE 192 (base 256); tamano del repo 97,1 GB; VRAM de pesos cargados 52,6 GiB; VRAM de cache KV para una peticion de 1M tokens 24,3 GiB.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos (MoE): 256 expertos enrutados por capa, de los que se activan 8 mas 1 compartido por token, con un contexto de 1M tokens y capacidad multimodal de entrada imagen-texto. Sobre esa arquitectura, este checkpoint aplica REAP: se calcula la saliencia de cada experto ponderada por el router y se eliminan los 64 menos relevantes de forma independiente en cada capa (192 por capa, no un conjunto compartido). El router se renormaliza tras la poda; semilla 42.

No hay reentrenamiento ni ajuste fino posterior a la poda. La calibracion se hizo con una mezcla propia de administracion de sistemas, terminal e infraestructura, observada a 2K y 16K tokens por muestra (hashes sha256 `30e813bf...` y `f0a13ffa...`, del conjunto `2bd07c3af26304f2`, no liberado). La cabeza MTP (multi-token prediction) se conserva del modelo base, con sus expertos recortados a 192 mediante saliencia REAP observada sobre la propia cabeza en vLLM con el mismo conjunto de calibracion. El codificador de vision es el del base, sin cambios. Los ficheros `config.json`, `tokenizer_config.json` y `generation_config.json` son los generados por transformers 5.26.0 al guardar el modelo podado (recuento de expertos a 192); el resto de ficheros son los del base sin modificar.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (`reasoning_effort`: `off`, `high` por defecto).
- Generacion y edicion de codigo en multiples lenguajes, con paridad practica frente al base en HumanEval, MBPP y LiveCodeBench.
- Traduccion de lenguaje natural a comandos bash y ejecucion de tareas de administracion de sistemas.
- Trabajo como agente de terminal multi-paso (evaluado con Terminal-Bench 2.1 y el agente Terminus-2).
- Tool calling / function calling nativo, con parser `qwen4` en vLLM y `--enable-auto-tool-choice`.
- Entrada de imagenes (image-text-to-text); el encoder de vision es el del base, aunque no se publican benchmarks de vision.
- Contexto largo de hasta 1M tokens, adecuado para volcar logs, configuraciones o repositorios completos.
- Decodificacion especulativa mediante la cabeza MTP incluida (aceleracion medida de 1,43x).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de terminal autonomo: el modelo traduce instrucciones en lenguaje natural a secuencias de comandos bash y las ejecuta en bucle, con paridad medida frente al base en Terminal-Bench 2.1 (49/89). Adecuado para automatizar tareas de aprovisionamiento y diagnostico en servidores.
- Asistente de administracion Linux: dado un contexto de hasta 1M tokens, puede ingerir logs completos, ficheros de configuracion y salidas de `systemctl` o `dmesg` para diagnosticar fallos y proponer remedios.
- Automatizacion de infraestructura como codigo: genera y revisa manifiestos de Kubernetes, playbooks de Ansible o scripts de Terraform, apoyandose en tool calling para validar contra APIs reales.
- Integracion en pipelines de CI/CD: como paso de revision o generacion de scripts, con paridad en HumanEval (0,951) y MBPP (0,918) respecto al base, y despliegue en vLLM con el parser de tool calls activado.
- Atencion a operadores de soporte tecnico: conversaciones multi-turno con contexto largo para mantener el estado de una incidencia y las acciones ya ejecutadas, con modo thinking desactivable para reducir latencia en respuestas rutinarias.
- Servicio de alto rendimiento en una sola GPU: con 52,6 GiB de pesos y 24,3 GiB de cache KV para una peticion de 1M tokens, permite 2,75 peticiones de 1M tokens simultaneas en una H200, frente a 2,09 del base.
- Procesamiento de documentacion tecnica con imagenes: capturas de paneles de administracion, diagramas de red o salidas de terminal renderizadas, aprovechando la entrada multimodal.

## Benchmarks y rendimiento

Resultados publicados el 2026-12-07, medidos en una H200 NVL con vLLM, greedy (temperatura 0), mismo harness para ambas columnas. Una ejecucion por benchmark.

| Benchmark | Base | REAP25 | Notas |
|---|---|---|---|
| InterCode-ALFA (NL a bash, 300 tareas), juzgado | 0,730 | 0,687 | Sin thinking; fallos de formato en REAP25 |
| GPQA Diamond (198) | 0,803 | 0,702 | Thinking on, zero-shot, evalscope |
| - fisica (86) | 0,87 | 0,85 | |
| - quimica (93) | 0,76 | 0,60 | |
| - biologia (19) | 0,68 | 0,53 | |
| HumanEval / HumanEval+ | 0,939 / 0,909 | 0,951 / 0,909 | EvalPlus, sin thinking |
| MBPP / MBPP+ | 0,907 / 0,783 | 0,918 / 0,778 | EvalPlus, sin thinking |
| LiveCodeBench (2025-01 a 2025-07, 182) | 0,396 | 0,385 | lcb_runner, sin thinking |
| Terminal-Bench 2.1 (89 tareas) | 0,551 (49/89) | 0,551 (49/89) | Harbor con Terminus-2, un intento por tarea |

Notas de medicion: en InterCode-ALFA, REAP25 emitio texto espurio antes del comando en 6 de 300 respuestas (base 0), uso rutas de marcador de posicion 4 veces (base 0) e incluyo razonamiento en la respuesta 4 veces (base 2). En Terminal-Bench 2.1, 8 tareas pasaron solo en el base y 8 solo en REAP25; sobre las 84 tareas cuya solucion de referencia pasa en su harness, base obtuvo 47 y REAP25 49. Los resultados de REAP25 se midieron sin decodificacion especulativa; el base, con su cabeza MTP activada, lo que puede afectar a benchmarks limitados por tiempo de reloj. Con MTP activado (3 tokens borrador), REAP25 fue 1,43x mas rapido en 32 prompts de sysadmin (294,7 frente a 205,6 tokens/s), con 0,444 de tokens borrador aceptados.

## Requisitos de hardware

- VRAM de pesos cargados: 52,6 GiB en bf16 (frente a 68,0 GiB del base).
- Cache KV para una peticion de 1M tokens: 24,3 GiB.
- GPU recomendada: H200 NVL o H200 de 141 GB para servicio con contexto completo; una H200 permite 2,75 peticiones de 1M tokens simultaneas.
- A100 de 80 GB: viable para contexto completo con una sola peticion de 1M tokens (52,6 + 24,3 GiB), con margen limitado.
- GPU de consumo: no cabe en bf16 en RTX 4090 (24 GB) ni en RTX 3090; requeriria cuantizacion a 4-8 bits, no publicada por el autor.
- Despliegue: vLLM con `--trust-remote-code`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4` y `--enable-auto-tool-choice`; decodificacion especulativa opcional con `--speculative-config '{"method":"mtp",...}'`. Soporte en llama.cpp, Ollama o TGI no disponible.
- Rendimiento: 294,7 tokens/s con MTP y 205,6 tokens/s sin MTP en 32 prompts de sysadmin sobre H200 (medicion del autor). Throughput para otras configuraciones no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Terminal-Bench 2.1 | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 47,9B (256 expertos/capa) | 1M | 0,551 | 0,803 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-REAP25-SysAdmin (este) | 47,9B (192 expertos/capa) | 1M | 0,551 | 0,702 | Apache 2.0 | Hugging Face |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos publicados es frente al modelo base. No se dispone de resultados de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de conocimiento cientifico: GPQA Diamond cae 10,1 puntos, con la mayor parte del deterioro en quimica (-15 de 93 preguntas) y biologia (-15 puntos porcentuales). No usar para dominios cientificos fuera de fisica.
- Degradacion en traduccion a bash: InterCode-ALFA baja 4,3 puntos, con problemas de formato (texto espurio, rutas de marcador de posicion, razonamiento filtrado en la respuesta). Conviene postprocesar y validar la salida antes de ejecutarla.
- No hay ajuste fino posterior a la poda ni evaluacion de vision: el encoder es el del base, pero el autor no ejecuto benchmarks de vision, por lo que el rendimiento multimodal no esta verificado.
- Los resultados son una unica ejecucion greedy por benchmark, sin barras de error; diferencias pequenas pueden no ser significativas.
- El conjunto de calibracion no se libera, lo que dificulta reproducir la seleccion de expertos.
- El recuento real de parametros del checkpoint (47,9B) no coincide con el nombre comercial "35B-A3B"; verificar requisitos de memoria con el dato real.
- El rendimiento de Terminal-Bench 2.1 depende del tiempo de reloj y del harness (Terminus-2); no es comparable con otras versiones de Terminal-Bench ni con otros agentes.
- Con MTP activado, la salida greedy no es identica byte a byte a la de MTP desactivado (los borradores se verifican por lotes).
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de alucinacion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openmetalio/Qwen4-35B-A3B-REAP25-SysAdmin-26340
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de REAP: https://arxiv.org/abs/2510.13999
- Organizacion del autor: https://openmetal.io

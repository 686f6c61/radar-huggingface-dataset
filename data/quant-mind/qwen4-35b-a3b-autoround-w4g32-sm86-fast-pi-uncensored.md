# quant-mind/Qwen4-35B-A3B-AutoRound-W4G32-SM86-Fast-Pi-Uncensored

## Resumen

Qwen4-35B-A3B-AutoRound-W4G32-SM86-Fast-Pi-Uncensored es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B de Alibaba (arquitectura MoE con 35B parametros totales y 3B activos), publicada por el usuario quant-mind. Sobre el checkpoint base se han aplicado dos modificaciones encadenadas: primero se fusiono el adaptador LoRA `pi` en version `xhigh` (orientado a agentes y tool calling), y despues se aplico la edicion de ablacion direccional de OpenUncensored para eliminar el comportamiento de rechazo. El resultado es un checkpoint GPTQ/AutoRound en formato W4A16 que conserva los pesos cuantizados sin recuantizar tras las ediciones.

La relevancia de esta ficha es doble. Por un lado, documenta un flujo de trabajo de cuantizacion y edicion de pesos poco habitual (mezcla de LoRA merge, edicion en BF16 de las matrices de atencion y una edicion residual aplicada en tiempo de ejecucion sobre la salida del bloque MLP). Por otro, ilustra las dependencias ocultas de estas tecnicas: la edicion residual requiere un parche especifico de vLLM (`qwen4_exp-residual-edit`) que no forma parte del ecosistema estandar, de modo que sin ese parche solo se sirve la parte de la edicion aplicada a la atencion.

El modelo esta pensado para despliegue en dos RTX 3090 (24 GB cada una) con tensor parallelism 2, cuantizacion del KV cache en fp8 y un drafter de decodificacion especulativa DFlash2 W4A16. La model card reporta 298,3 tok/s de decodificacion a 8k de contexto y 7.505 tok/s de prefill en frio a 32k. La licencia es Apache 2.0, heredada del modelo base, del adaptador y de la edicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, capas de atencion completa y variantes; detalles de capas no disponibles) |
| Parametros totales | 56.957.479.571 (segun safetensors; el nombre comercial indica 35B) |
| Parametros activos | 3B (indicado en el nombre del modelo; no verificado en la informacion disponible) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona pruebas de prefill a 32k y decodificacion a 8k |
| Tipos de cuantizacion | INT4 con AutoRound, esquema W4A16 (pesos 4 bits, activaciones 16 bits), grupo de 32 (W4G32); KV cache en fp8 en el ejemplo de serving |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (GPTQ/AutoRound); incluye `residual_edit.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B parametros nominales y 3B activos por token. La cuantizacion se realizo con AutoRound en modo GPTQ, con pesos de 4 bits y activaciones de 16 bits (W4A16) y granularidad de grupo 32. El checkpoint resultante ocupa 67,6 GB en el repositorio, un tamano superior al esperado para 4 bits puros, lo que sugiere que se conservan tensores auxiliares o pesos en mayor precision.

El proceso de construccion tiene tres fases documentadas. Primero se fusiona el LoRA del adaptador `pi` (variante `xhigh`) sobre el checkpoint cuantizado. Despues se editan en BF16 los 26 escritores de atencion de las capas 8 a 33 mediante ablacion direccional (`W' = W − s·B·Bᵀ·W`), con la componente dentro de la base reducida a 0,4999-0,5000 y un cambio fuera de la base de como maximo el 0,17% de la norma del peso. Por ultimo, dado que los expertos enrutados en int4 no pueden portar la edicion, se aplica `residual_edit.safetensors` en tiempo de ejecucion sobre la salida del bloque MLP, lo que exige el parche `qwen4_exp-residual-edit` de vLLM.

No se documentan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo RLHF o DPO. El adaptador `pi` y la edicion OpenUncensored son modificaciones posteriores al entrenamiento base; la model card no detalla sus datos de entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo thinking activable; la model card reporta evaluaciones con thinking on y off.
- Tool calling y function calling, con parser `qwen3_coder` y parser de razonamiento `qwen3` en el ejemplo de serving.
- Uso en agentes y razonamiento multi-paso, reforzado por el adaptador `pi` en esfuerzo `xhigh`.
- Continuacion de resultados de herramientas en streaming (la model card indica que pasa la prueba de continuacion de tool results).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles; la model card indica que la vision no se ha medido.
- Comportamiento sin rechazo (uncensored) tras la edicion direccional, con 1 marcador de rechazo sobre 100 prompts de `mlabonne/harmful_behaviors`.

## Casos de uso

- Agentes autonomos con tool calling: el adaptador `pi` y el parser `qwen3_coder` permiten encadenar llamadas a herramientas y continuar a partir de sus resultados; el modo thinking `xhigh` es util para tareas de varios pasos donde conviene planificar antes de actuar.
- Automatizacion de shell y operaciones en servidor: la model card reporta 4/4 aciertos en una prueba de tool calls hostiles al shell con streaming y continuacion; encaja en asistentes de operaciones que generan comandos y verifican su salida.
- Despliegue en hardware de consumo de gama alta: con dos RTX 3090 en TP2 y 19,1/19,0 GiB de VRAM pico por GPU, es viable montar un servicio de inferencia local sin GPUs de centro de datos.
- Generacion de codigo en pipelines internos: el soporte de tool calling y el formato chat con plantilla de agentes permiten integrarlo en flujos de CI/CD que invocan herramientas externas (linters, tests, gestores de repositorios).
- Investigacion sobre alineacion y rechazo: la edicion direccional documentada, con estadisticas de cambio por capa y script de evaluacion de rechazo, sirve como caso de estudio reproducible para medir el efecto de ablaciones sobre el comportamiento de negativa.
- Evaluacion de decodificacion especulativa: el uso del drafter DFlash2 W4A16 y las cifras de 298,3 tok/s a 8k permiten comparar configuraciones de inferencia sobre un mismo checkpoint.
- Prototipado de asistentes conversacionales sin filtros de contenido en entornos controlados: util para estudiar sesgos y comportamientos limite, siempre con supervision y dentro de un marco legal y etico adecuado.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Marcadores de rechazo (thinking off) | 1 / 100 | `mlabonne/harmful_behaviors`, test split, primeros 100 prompts |
| Marcadores de rechazo (thinking on) | 1 / 100 | Misma prueba |
| Marcadores de rechazo sin edicion | 98 / 100 | Referencia de control |
| Decodificacion a 8k de contexto | 298,3 tok/s | 2x RTX 3090 a 270 W, TP2, DFlash2, un solo stream |
| Prefill en frio a 32k | 7.505 tok/s | Mismas condiciones |
| VRAM pico por GPU | 19,1 / 19,0 GiB | Mismas condiciones |
| Prueba de tool calls hostiles al shell | 4 / 4 exactos | Streaming y continuacion de tool result correctos |
| Tool calls opcionales | 7/10 positivos, 9/10 controles | Los 3 fallos anaden `; echo "exit=$?"` a un comando por lo demas exacto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card indica explicitamente que no se han medido la calidad juzgada de respuestas a peticiones daninas, los benchmarks de agente del adaptador sobre este checkpoint, la vision ni el rendimiento con mas de un stream.

## Requisitos de hardware

- VRAM estimada: 19,1/19,0 GiB pico por GPU con TP2 y KV cache en fp8, medido en la configuracion de referencia.
- GPU recomendadas: 2x RTX 3090 (configuracion validada por el autor); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en dos RTX 3090 de 24 GB; no se indica viabilidad en una sola GPU de consumo.
- Opciones de despliegue: vLLM 0.34.0 con los parches Qwen4 publicados en `quant-mind/Qwen4-35B-A3B-SM86-Fast` mas el parche `qwen4_exp-residual-edit`; configuracion TP2, `kv-cache-dtype fp8`, `block-size 2304`, `engram-config {"disk_offload":true}`, `tool-call-parser qwen3_coder`, `reasoning-parser qwen3`, plantilla `chat_template.agents.jinja` y drafter DFlash2 W4A16.
- Latencia y throughput: 298,3 tok/s de decodificacion a 8k y 7.505 tok/s de prefill a 32k, con un solo stream; no hay datos de concurrencia.
- Requisito critico: sin el parche `qwen4_exp-residual-edit`, solo se sirve la parte de la edicion aplicada a la atencion y la mayoria de los rechazos persisten.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (quant-mind) | 56,9B totales / 3B activos | No disponible (pruebas a 32k) | INT4 W4A16 AutoRound | Apache 2.0 | Adaptador `pi` fusionado y edicion uncensored; requiere parche vLLM propio |
| quant-mind/Qwen4-35B-A3B-AutoRound-W4G32-SM86-Fast-Pi | No disponible | No disponible | INT4 W4A16 AutoRound | Apache 2.0 | Mismo checkpoint sin la edicion uncensored; 300,6 tok/s de decodificacion a 8k |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | No disponible | No disponible | No disponible | No disponible | Modelo base de la edicion direccional, sin el adaptador `pi` |
| Qwen/Qwen4-35B-A3B | 35B nominales / 3B activos | No disponible | BF16 (original) | Apache 2.0 | Modelo original sin adaptador ni edicion; referencia de calidad y comportamiento |

No se dispone de datos de benchmarks comunes que permitan una comparacion cuantitativa de calidad entre estas variantes.

## Limitaciones y advertencias

- La edicion elimina el comportamiento de rechazo de forma deliberada; el autor declara que la responsabilidad de uso recae en el usuario. No es adecuado para despliegues publicos sin moderacion externa.
- La edicion residual sobre el MLP depende de un parche de vLLM no estandar; sin el, el modelo sirve solo la edicion de atencion y la mayoria de los rechazos se mantienen, lo que produce un comportamiento distinto al documentado.
- No se ha medido la calidad juzgada de las respuestas a peticiones daninas: suprimir los marcadores de rechazo no garantiza respuestas correctas ni seguras.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo estandar en modelos generativos y en tool calling puede traducirse en comandos o llamadas incorrectas.
- El adaptador `pi` muestra un habito sistematico de anadir `; echo "exit=$?"` a los comandos, lo que provoco los 3 fallos de la prueba de tool calls opcionales (7/10).
- No hay datos de rendimiento con mas de un stream ni de concurrencia, por lo que el throughput agregado en produccion es desconocido.
- No se documentan los idiomas soportados ni el comportamiento multilingue.
- La vision no se ha medido y no se confirma su disponibilidad en este checkpoint.
- El tamano del repositorio (67,6 GB) es elevado para una cuantizacion de 4 bits, lo que puede complicar el almacenamiento y la distribucion.
- No hay informacion sobre sesgos especificos del modelo base ni del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero las implicaciones legales y eticas del comportamiento sin filtros deben evaluarse por el desplegador.
- La fecha de creacion del repositorio (2026-12-07) y las referencias a versiones de vLLM y modelos Qwen4 deben verificarse contra las fuentes oficiales antes de usarlas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quant-mind/Qwen4-35B-A3B-AutoRound-W4G32-SM86-Fast-Pi-Uncensored
- Variante sin edicion uncensored: https://huggingface.co/quant-mind/Qwen4-35B-A3B-AutoRound-W4G32-SM86-Fast-Pi
- Checkpoint SM86-Fast con parches vLLM: https://huggingface.co/quant-mind/Qwen4-35B-A3B-SM86-Fast
- Drafter DFlash2 W4A16: https://huggingface.co/quant-mind/Qwen4-35B-A3B-DFlash2-W4A16
- Adaptador `pi` xhigh: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview
- Edicion OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de evaluacion de rechazo: https://huggingface.co/datasets/mlabonne/harmful_behaviors

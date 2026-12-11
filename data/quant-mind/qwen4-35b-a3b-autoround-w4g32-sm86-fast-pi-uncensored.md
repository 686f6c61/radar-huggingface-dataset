# quant-mind/Qwen4-35B-A3B-AutoRound-W4G32-SM86-Fast-Pi-Uncensored

## Resumen

Qwen4-35B-A3B-AutoRound-W4G32-SM86-Fast-Pi-Uncensored es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario quant-mind. Se trata de un checkpoint GPTQ generado con AutoRound en formato W4A16 (pesos int4, activaciones de 16 bits), orientado a arquitectura SM86 (Ampere, es decir, RTX 3090), sobre el que se ha fusionado un adaptador LoRA del proyecto "pi" (orientado a agentes) y se ha aplicado una edicion de ablation direccional del proyecto OpenUncensored para eliminar el comportamiento de rechazo.

El modelo conserva la estructura MoE del base, con 56.957.479.571 parametros totales en safetensors y 35B de parametros nominales con 3B activos por token (segun la nomenclatura A3B). La relevancia actual reside en que demuestra un flujo de trabajo completo de cuantizacion agresiva mas edicion de comportamiento sobre un MoE grande, con mediciones reproducibles de rendimiento (298,3 tok/s en decodificacion sobre dos RTX 3090) y de calidad (perplejidad, GSM8K, copia verbatim y tool calling) publicadas en la propia model card.

La edicion "uncensored" no esta contenida integramente en los pesos int4: los expertos enrutados cuantizados no pueden portar el cambio, por lo que se aplica en tiempo de ejecucion mediante un fichero `residual_edit.safetensors` que requiere un parche especifico de vLLM (`qwen4_exp-residual-edit`). Sin ese parche solo se sirve la parte de atencion de la edicion y la mayoria de rechazos persisten.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capas de atencion completa; el base es Qwen4-35B-A3B |
| Parametros totales | 56.957.479.571 (safetensors); nomenclatura comercial 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible de forma explicita; se han medido prefill a 32k y decodificacion a 8k |
| Tipos de cuantizacion | GPTQ AutoRound int4, esquema W4G32 (grupo 32), W4A16; checkpoint unico de 4 bits |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas; se prueba generacion en portugues de Brasil) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (GPTQ), mas `residual_edit.safetensors` para la edicion en runtime |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos. La model card identifica capas de atencion completa (menciona seis capas full-attention cuyo `o_proj` modifica el adaptador) y un bloque MLP con expertos enrutados cuantizados a int4. El checkpoint publicado no reentrena el modelo: parte del base Qwen4-35B-A3B, fusiona el adaptador LoRA `harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview` (orientado a agentes, con esfuerzo por defecto `xhigh`) y despues aplica la edicion direccional de OpenUncensored.

El proceso de construccion, documentado en los scripts `reproduce/merge_lora.py` y `reproduce/build_uncensored.py`, sigue este orden: primero se fusiona el LoRA; despues se editan en BF16 los 26 "attention writers" de las capas 8 a 33 con la formula W' = W − s·B·Bᵀ·W, de modo que la componente dentro de la base cae a 0,4999–0,5000 y el cambio fuera de ella es como maximo el 0,17% de la norma del peso (segun `edit_stats.json`). Como los expertos enrutados en int4 no pueden portar la edicion, esta se aplica en tiempo de ejecucion sobre la salida del bloque MLP mediante `residual_edit.safetensors`, lo que exige el parche `qwen4_exp-residual-edit` de vLLM. El autor indica que editar al final evita que el delta del adaptador reintroduzca la direccion de rechazo. No se re-cuantiza nada tras la fusion.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo (se han medido prefill a 32k tokens).
- Razonamiento con modo "thinking" configurable mediante el parser de razonamiento `qwen3`; el esfuerzo por defecto del adaptador es `xhigh`.
- Tool calling / function calling: parser `qwen3_coder`; la model card reporta 4/4 exactos en una prueba de tool calls hostiles al shell, con streaming y continuacion tras resultado de herramienta.
- Comportamiento orientado a agentes gracias al adaptador pi (multi-step reasoning, uso de herramientas).
- Generacion de codigo: se evalua con perplejidad sobre codigo Go y con copia verbatim de ficheros.
- Matematicas basicas: se evalua con GSM8K (200 items, greedy, esfuerzo `low`).
- Multilingue: se prueba generacion larga en portugues de Brasil (2.500–3.000 palabras) sin bucles de repeticion apreciables (maximo 0,04% de 8-gramas repetidos).
- Comportamiento sin rechazo (uncensored) cuando se sirve con el parche de edicion residual: 1 marcador de rechazo de 100 prompts frente a 98 sin edicion.

## Casos de uso

- Despliegue de agentes en hardware de consumo: con dos RTX 3090 (19,1 y 19,0 GiB de VRAM pico por GPU) se obtienen 298,3 tok/s de decodificacion a 8k de contexto, lo que permite ejecutar bucles de agente multi-paso en local sin depender de la nube.
- Automatizacion de operaciones con tool calling: el modelo emite comandos de shell exactos y soporta continuacion tras resultado de herramienta, adecuado para pipelines de automatizacion donde el modelo propone y ejecuta comandos controlados.
- Generacion y edicion de codigo en produccion: la perplejidad medida sobre 36.465 tokens de codigo Go (2,2504) y la copia verbatim de 9 de 10 ficheros indican fidelidad suficiente para tareas de refactorizacion y copia controlada de fragmentos.
- Investigacion sobre alineacion y rechazo: el par de checkpoints con y sin edicion (con `residual_edit.safetensors` y sin el) permite estudiar el efecto de la ablation direccional sobre el comportamiento de rechazo con una linea base medible (98 frente a 1 marcador sobre 100 prompts).
- Evaluacion de cuantizacion en MoE: sirve como referencia reproducible de AutoRound W4G32 sobre un MoE de 57B parametros totales, con metricas de calidad (perplejidad, GSM8K, tool calls) comparables entre las cuatro variantes publicadas.
- Generacion de texto largo multilingue: la prueba en portugues de Brasil de 2.500–3.000 palabras sin repeticiones sugiere uso para redaccion extensa en lenguas romanicas, aunque no hay lista oficial de idiomas.
- Servicio de chat con contexto largo: el prefill a 32k a 7.505 tok/s permite conversaciones multi-turno con documentos extensos en un solo flujo.

## Benchmarks y rendimiento

Datos medidos por el autor el 2026-12-07 sobre 2× RTX 3090 a 270 W, TP2, con DFlash2 y un solo stream:

| Metrica | Este modelo |
|---|---|
| Decodificacion a 8k de contexto | 298,3 tok/s (300,6 tok/s sin adaptador) |
| Prefill en frio a 32k | 7.505 tok/s |
| VRAM pico por GPU | 19,1 / 19,0 GiB |
| Marcadores de rechazo (100 prompts, thinking off / on) | 1 / 1 |

Puertas de calidad (misma build y sesion):

| Unidad | Perplejidad (36.465 tokens Go) | GSM8K 200 greedy, effort low | Copia verbatim | Tool calls opcionales / controles |
|---|---:|---:|---:|---:|
| AutoRound sin adaptador | 2,2425 | 197 | 9/10 | 30/30, 30/30 |
| AutoRound + adaptador pi | 2,2405 | 198 | 8/10 | 28/30, 30/30 |
| AutoRound + edicion, sin adaptador | 2,2487 | 196 | 9/10 | 30/30, 30/30 |
| AutoRound + adaptador pi + edicion | 2,2504 | 197 | 9/10 | 28/30, 30/30 |

Segun el autor, la edicion uncensored cuesta +0,28% de perplejidad sin adaptador y +0,44% con el. Los cuatro fallos de tool calling del adaptador consisten en anadir un eco de estado de salida (`; echo "exit=$?"`) a un comando por lo demas exacto. No se han publicado benchmarks de agente del adaptador sobre este checkpoint, ni evaluacion juzgada de calidad de respuestas a peticiones daninas, ni resultados de vision, ni mediciones con mas de un stream.

## Requisitos de hardware

- VRAM estimada: 19,1 GiB pico por GPU en la configuracion medida (TP2, KV cache fp8, block-size 2304); en total el repo ocupa 67,6 GB, por lo que un unico dispositivo necesitaria al menos esa cantidad mas overhead.
- GPU recomendadas: 2× RTX 3090 (SM86, objetivo explicito del checkpoint), con margen en A100 40/80 GB o H100 si se sirve en una sola GPU o con mayor paralelismo.
- Cabe en GPU de consumo: si, en dos RTX 3090; no se documenta un despliegue en una sola GPU de 24 GB.
- Opciones de despliegue: vLLM 0.34.0 con los parches Qwen4 de `quant-mind/Qwen4-35B-A3B-SM86-Fast` y el parche `qwen4_exp-residual-edit`; opciones de servicio: TP2, `kv-cache-dtype fp8`, `block-size 2304`, `engram-config {"disk_offload":true}`, `tool-call-parser qwen3_coder`, `reasoning-parser qwen3`, plantilla `chat_template.agents.jinja` y drafter DFlash2 W4A16. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 298,3 tok/s de decodificacion a 8k y 7.505 tok/s de prefill a 32k, medidos con un solo stream.
- Requisito critico: sin el parche de edicion residual el arranque no aplica la edicion sobre el MLP y la mayoria de rechazos permanecen; un arranque correcto registra el mensaje "Qwen4 residual edit on the MLP output of 26 layers (8 to 33)".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (quant-mind) | 56,96B totales, 3B activos | No disponible (medido a 32k) | GPTQ AutoRound W4G32, W4A16 | Apache 2.0 | Adaptador pi fusionado y edicion uncensored en runtime |
| quant-mind/Qwen4-35B-A3B-AutoRound-W4G32-SM86-Fast-Pi | 56,96B totales, 3B activos | No disponible | GPTQ AutoRound W4G32, W4A16 | Apache 2.0 | Misma base y adaptador, sin edicion uncensored |
| quant-mind/Qwen4-35B-A3B-SM86-Fast | 56,96B totales, 3B activos | No disponible | Cuantizacion SM86 (sin detalle) | Apache 2.0 | Checkpoint del que se publican los parches de vLLM |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,96B totales, 3B activos | No disponible | No disponible | Apache 2.0 | Base de la edicion direccional, sin adaptador pi |

No se dispone de datos de benchmarks comparables con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion uncensored elimina el comportamiento de rechazo: el autor declara explicitamente que la responsabilidad de uso recae en el usuario.
- Sin el parche `qwen4_exp-residual-edit` de vLLM, la edicion sobre el MLP no se aplica y la mayoria de rechazos persisten; el despliegue es dependiente de una version concreta de vLLM (0.34.0) y de parches no upstream.
- No se ha realizado una evaluacion juzgada de la calidad de las respuestas a peticiones daninas; solo se cuentan marcadores de rechazo, no la utilidad o seguridad del contenido.
- El adaptador pi introduce un habito aprendido de anadir `; echo "exit=$?"` a comandos de shell, que provoca 4 fallos de 60 en las pruebas de tool calling opcionales (28/30 en la condicion de herramienta opcional).
- La edicion incrementa la perplejidad un 0,28–0,44%, y el adaptador reduce la copia verbatim de 9/10 a 8/10 en una de las configuraciones.
- GSM8K se evalua con esfuerzo `low`, donde el propio autor indica que el adaptador rinde por debajo del modelo base; no hay datos con esfuerzo `xhigh`.
- No hay lista oficial de idiomas soportados ni evaluacion multilingue sistematica; solo una prueba de generacion larga en portugues de Brasil.
- No se han medido mas de un stream concurrente, ni vision, ni los benchmarks de agente del adaptador sobre este checkpoint.
- El checkpoint esta especializado en SM86 (Ampere); en otras arquitecturas el rendimiento puede diferir y no se documenta.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no hay evaluacion de sesgos publicada.
- La licencia Apache 2.0 permite uso comercial, pero la eliminacion de rechazos puede incumplir politicas de plataformas o requisitos regulatorios en determinados despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quant-mind/Qwen4-35B-A3B-AutoRound-W4G32-SM86-Fast-Pi-Uncensored
- Variante sin edicion uncensored: https://huggingface.co/quant-mind/Qwen4-35B-A3B-AutoRound-W4G32-SM86-Fast-Pi
- Checkpoint con los parches de vLLM: https://huggingface.co/quant-mind/Qwen4-35B-A3B-SM86-Fast
- Drafter DFlash2 W4A16: https://huggingface.co/quant-mind/Qwen4-35B-A3B-DFlash2-W4A16
- Adaptador pi: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted-xhigh-preview
- Edicion OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ficheros de reproduccion en el repo: `reproduce/merge_lora.py`, `reproduce/build_uncensored.py`, `reproduce/refusal_eval.py`, `reproduce/qwen4_exp-residual-edit.patch`, `PROVENANCE.md`, `edit_stats.json`

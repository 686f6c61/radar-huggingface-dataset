# staccs/Qwen3.5-4B-qwencoin

## Resumen

`staccs/Qwen3.5-4B-qwencoin` es un checkpoint de texto derivado de `Qwen/Qwen3.5-4B` publicado por el usuario `staccs` bajo licencia Apache 2.0. La model card lo describe explicitamente como un "open bake" (un intento de reempaquetado o adaptacion) que **no** debe confundirse con los proyectos que el autor llama "Qwencoin" o "Leanify": segun el propio README, el circuito que se pretendia introducir en los pesos "no esta probado en los pesos que corren en este commit", por lo que el repositorio no lleva ninguno de esos nombres.

El modelo se presenta como un fine-tune del Qwen3.5-4B orientado a tareas de tool-calling y a un ecosistema propio del autor relacionado con Bitcoin, ordinals y un sistema de nodos distribuidos. Los metadatos del Hub indican 7.660.604.096 parametros de pesos completos, un tamano de repositorio de 20,9 GB y un checkpoint en `safetensors` en `bfloat16` de 14,27 GiB repartido en tres ficheros.

Su relevancia actual es limitada y debe matizarse: la propia model card reconoce que el estado del "bake" es abierto y que varias comprobaciones del gate de calidad fallan o estan pendientes (por ejemplo, el config declara `Qwen3_5ForConditionalGeneration` mientras la receta nombra `Qwen3_5ForCausalLM`, y no existe manifiesto `qwencoin-circuits.json`). Es, por tanto, un artefacto experimental mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `model_type: qwen3_5`; el config declara `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 7.660.604.096 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio; solo `safetensors` en `bfloat16` (14,27 GiB en 3 ficheros) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`bfloat16`); no hay GGUF cuantizado en el repo |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un transformer de la familia Qwen3.5, y se distribuye como un fine-tune del mismo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos figuran como no disponibles. El checkpoint se sirve exclusivamente en `bfloat16` sobre `safetensors`, sin versiones cuantizadas.

La innovacion que el autor declara es la incorporacion de "circuitos" (archivos `qwencoin-circuits.safetensors` y un manifiesto `qwencoin-circuits.json`) orientados a un sistema de nodos y a un formato de "open bake". Sin embargo, la propia model card advierte de que el manifiesto no existe en este commit, que el fichero de circuitos no esta cubierto por ningun manifiesto y que la comprobacion `forward-reads-circuit` falla porque "el checkpoint preparado no tiene mapa de pesos". En la practica, no hay evidencia en el repositorio de que los pesos hayan sido modificados respecto al modelo base: la seccion de estado indica "card revision (no weights changed)". Tampoco se incluye plantilla de chat (`chat template: none upstream`).

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3.5-4B.
- Soporte de tool calling / function calling, segun las etiquetas del repositorio (`tool-calling`).
- Capacidades multilingues: no disponibles en la informacion proporcionada (los idiomas figuran como no disponibles).
- Capacidades de razonamiento, codigo o matematicas: no documentadas de forma especifica para este checkpoint; se asumen las del modelo base, pero no hay datos verificables en la ficha.
- Integracion con un ecosistema de nodos y "open bake" del autor (scripts `tools/pipeline.sh` con comandos `status`, `ask`, `chat`, `down`, `join`), aunque el propio README indica que el nodo ejecuta el modelo de 0,8B, no este checkpoint de 4B.
- Modo "thinking" o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion experimental de fine-tunes de Qwen3.5-4B: el checkpoint sirve para estudiar como se comporta un bake abierto frente al modelo base, comparando salidas en tareas de generacion de texto.
- Pruebas de tool calling en prototipos: gracias a la etiqueta `tool-calling`, puede integrarse en experimentos de llamadas a funciones, siempre que se valide primero la correccion del checkpoint (el gate actual falla en `stock-loader`).
- Investigacion sobre ecosistemas Bitcoin/ordinals: el autor lo asocia a un sistema de nodos y explorador de cadena (aichat.fyi), por lo que puede usarse en pruebas de concepto de agentes que consulten datos de cadena.
- Reproducibilidad de artefactos: al incluir un gate con estados (`pass`, `fail`, `pending`) y commits de referencia, es util como caso de estudio de trazabilidad y verificacion de checkpoints.
- Desarrollo de pipelines de inferencia con transformers o vLLM: el checkpoint en `safetensors` `bfloat16` puede cargarse en esos frameworks, aunque la plantilla de chat ausente obliga a construirla manualmente.
- Banco de pruebas de cuantizacion: al no incluir GGUF, sirve como punto de partida para generar cuantizaciones propias y medir su impacto, una vez resuelto el problema de configuracion (`Qwen3_5ForConditionalGeneration` frente a `Qwen3_5ForCausalLM`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en `bfloat16` ocupa 14,27 GiB de pesos y 14,52 GiB en total; la model card indica que cabe en GPU de 24 GB, 36 GB y en un Strix Halo de 128 GB.
- GPU recomendadas: tarjetas con al menos 24 GB de VRAM (por ejemplo, RTX 4090 o A10G) para `bfloat16` sin cuantizar; A100/H100 sobradas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) segun la tabla del autor; no se documentan opciones cuantizadas para GPUs de 8-16 GB porque el repo no incluye GGUF.
- Opciones de despliegue: `transformers` y `vLLM` con `safetensors`; TensorFold (ROCm, MLX, MPS) figura como "coming" con PRs abiertos y sin tokens generados aun desde ningun checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `staccs/Qwen3.5-4B-qwencoin` | 7.660.604.096 | no disponible | Apache 2.0 | Hugging Face (2353 descargas, 3 likes) | Bake abierto; gate con fallos y pendientes |
| `Qwen/Qwen3.5-4B` (modelo base) | no disponible en la informacion | no disponible | Apache 2.0 (heredada) | Hugging Face | Modelo upstream de referencia; plantilla de chat ausente segun la card |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El propio autor advierte de que el "bake" esta abierto y de que el circuito no esta probado en los pesos de este commit; no debe tratarse como un modelo validado.
- El gate de calidad presenta fallos y estados pendientes: `stock-loader` falla (config declara `Qwen3_5ForConditionalGeneration` y la receta nombra `Qwen3_5ForCausalLM`), `forward-reads-circuit` falla (sin mapa de pesos), y `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` estan pendientes.
- No hay plantilla de chat incluida, lo que complica el uso conversacional directo sin definirla manualmente.
- No se ofrecen datos de idiomas soportados, sesgos conocidos ni riesgo de alucinacion; al ser un fine-tune experimental, el riesgo de alucinacion debe considerarse al menos tan alto como el del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero la falta de validacion tecnica desaconseja su uso en produccion.
- El repositorio incluye un fichero `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, lo que anade opacidad sobre el contenido real de los pesos.
- No hay versiones cuantizadas (GGUF) en el repo, limitando el despliegue en hardware de consumo con poca VRAM.
- Los resultados de busqueda web devueltos corresponden a un juego de cartas llamado STACCS y no guardan relacion con el modelo; no aportan informacion tecnica relevante.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3.5-4B-qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de nodos/instalador: https://huggingface.co/staccs/qwencoin/resolve/main/install.sh
- Explorador y grafo: https://aichat.fyi/
- Grafo (vista): https://aichat.fyi/graph
- Grafo en texto plano: https://aichat.fyi/graph/agents.txt
- Radio del autor: https://fullstacc.fun
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6

# staccs/Qwen3-4B-Instruct-2507-Leanify

## Resumen

staccs/Qwen3-4B-Instruct-2507-Leanify es un repositorio derivado de Qwen/Qwen3-4B-Instruct-2507, el modelo denso de 4.000 millones de parametros publicado por Alibaba Qwen en julio de 2025. El autor, staccs, lo presenta como un "open bake": un intento de incorporar en los pesos del modelo una supuesta "circuito" de verificacion (funciones sha256, QWork/1 y Leanify/1) que el modelo podria invocar mediante tool calling. La model card, sin embargo, es explicita al afirmar que ese circuito no esta probado en los pesos de este commit y que el repositorio no merece ni el nombre "Qwencoin" ni el nombre "Leanify".

En la practica, el repositorio contiene los pesos stock del modelo base en bfloat16 (4.022.468.096 parametros, 7,49 GiB en tres ficheros safetensors) mas un fichero adicional `model-qwencoin-circuits.safetensors` que ninguna manifestacion cubre. La tabla de "gate" de la model card marca como pendientes o fallidos los controles de carga, identidad con el modelo base, lectura del circuito en el forward pass, conformidad SHA-256, conformidad Leanify y conformidad de nodo. Solo el control de la propia tarjeta pasa.

Por tanto, esta ficha describe un artefacto experimental sin validacion tecnica publicada. Es relevante para quien quiera auditar el proceso de "bake" o reutilizar los pesos stock de Qwen3-4B-Instruct-2507 desde este repositorio, pero no como un modelo con capacidades de verificacion demostradas. La licencia Apache 2.0 del modelo base se preserva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Qwen3ForCausalLM (model_type: qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | ninguno incluido en el repositorio; solo bfloat16 safetensors |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (terminos upstream preservados) |
| Formato de pesos | safetensors (bfloat16), 3 ficheros, 7,49 GiB de pesos, 8,62 GiB totales |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3 con 4.000 millones de parametros. La model card del repositorio derivado no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; solo indica que el checkpoint upstream es `cdbee75f17c01a7cc42f958dc650907174af0554` y que el commit del bake es `4291ec6425bba9ce826554d75ee8bc2d7102875788661aaff560ebe5e5aaec1d`.

La innovacion que declara el autor es la incorporacion de un "circuito" de verificacion con tres componentes (sha256, QWork/1 y Leanify/1) que el modelo deberia invocar en el slot nativo de tool calling de la familia Qwen (`qwen_hermes`/`qwen_hermes_json`, con sintaxis `<tool_call>{"name":...,"arguments":...}</tool_call>`). Sin embargo, el propio autor reconoce en la tabla de gate que la construccion no produjo tensores (`forward-reads-circuit: fail`), que no existe mapa de pesos del checkpoint staged y que no se ha ejecutado una carga completa con `from_pretrained`. No hay evidencia publicada de que el circuito funcione.

## Capacidades

- Generacion de texto conversacional y de instrucciones, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas a nivel de modelo de 4B, sin datos de benchmark publicados en este repositorio.
- Generacion de codigo, sujeta a la capacidad del modelo base.
- Soporte de tool calling mediante la sintaxis nativa qwen_hermes/qwen_hermes_json, segun la model card.
- Capacidad declarada (no demostrada) de emitir llamadas `sha256(hex)` y `leanify(fragment)` en el slot de herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado para este checkpoint; la model card no lo menciona.

## Casos de uso

- Auditoria del proceso de "bake": el repositorio permite inspeccionar como se intento anadir un circuito de verificacion a un modelo Qwen3 y que controles fallaron, util para investigadores que estudien tecnicas de edicion de pesos.
- Punto de partida para reimplementar la verificacion: un equipo puede partir de los pesos stock y disenar su propio pipeline de conformidad SHA-256 o Leanify, usando la work list del autor como checklist.
- Inferencia base con Qwen3-4B-Instruct-2507: al conservar los pesos stock en bfloat16, el repositorio sirve para desplegar el modelo base con transformers o vLLM sin modificaciones.
- Experimentos de tool calling: probar la sintaxis qwen_hermes en un entorno controlado para validar si el modelo emite llamadas bien formadas antes de anadir logica de verificacion.
- Docencia sobre reproducibilidad: la tabla de gate y los "non-claims" son un ejemplo didactico de como documentar (y no documentar) un artefacto experimental.
- Evaluacion de riesgos en produccion: util para decidir si conviene o no adoptar checkpoints derivados sin conformidad publicada, comparando con el modelo base oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y la tabla de gate marca como pendientes o fallidos los controles de conformidad que podrian servir como evidencia.

## Requisitos de hardware

- VRAM estimada: 8,62 GiB totales en bfloat16 (7,49 GiB de pesos), segun la tabla de la model card.
- Cabe en GPU de consumo con 24 GB (RTX 3090, RTX 4090) y en GPU de 36 GB; tambien en el Strix Halo de 128 GB.
- GPU recomendadas para produccion: A100, H100 o L40S si se quiere margen para contexto largo y batching.
- Despliegue: transformers y vLLM con safetensors. No hay GGUF ni cuantizaciones en el repositorio.
- TensorFold (ROCm, MLX, MPS): anunciado como "coming"; los loaders estan en PRs abiertos y, segun el autor, no se ha generado ningun token desde ningun checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/Qwen3-4B-Instruct-2507-Leanify | 4,02 B | no disponible | Apache 2.0 | Experimental, gate fallido |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | no disponible en esta ficha | Apache 2.0 | Oficial, mantenido por Qwen |
| Otros derivados de Qwen3-4B | no disponible | no disponible | variable | no disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye datos de rendimiento ni de contexto que permitan contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- El circuito de verificacion (sha256, QWork/1, Leanify/1) no esta probado en los pesos: el control `forward-reads-circuit` figura como `fail` en la model card.
- No existe `qwencoin-circuits.json` ni mapa de pesos del checkpoint staged; el fichero `model-qwencoin-circuits.safetensors` no esta cubierto por ninguna manifestacion.
- Los controles de conformidad SHA-256, Leanify y nodo estan pendientes; sin ellos no hay evidencia de que las funciones declaradas se ejecuten.
- El autor retira explicitamente las afirmaciones de tarjetas anteriores sobre "fleet bookends" y circuitos generados.
- Riesgo de alucinacion: no evaluado en este repositorio; se hereda el del modelo base, sin datos publicados aqui.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Uso comercial: la licencia Apache 2.0 se preserva del upstream, pero el estado experimental del artefacto desaconseja su uso en produccion sin auditoria propia.
- No es un decisor sobre que axiomas son correctos, ni un compilador de Mathlib, ni una cadena de consenso; la model card lo declara en sus "non-claims".

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-4B-Instruct-2507-Leanify
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6

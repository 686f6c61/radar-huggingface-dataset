# staccs/Qwen3-Coder-30B-A3B-Instruct-Qwencoin

## Resumen

`staccs/Qwen3-Coder-30B-A3B-Instruct-Qwencoin` es un repositorio derivado (un "open bake") del modelo `Qwen/Qwen3-Coder-30B-A3B-Instruct` de Alibaba Qwen, publicado por el usuario `staccs`. El modelo base es un transformer de arquitectura MoE (Mixture of Experts) con 30.532.122.624 parametros totales, orientado a generacion de codigo y tareas conversacionales de programacion. El repositorio se presenta explicitamente como un trabajo en curso: la model card declara estado "OPEN" y una puerta de validacion (gate) con la mayoria de filas en `pending` o `fail`, y retira afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 incrustados en los pesos.

El interes de este repositorio es limitado y fundamentalmente documental: no aporta pesos nuevos verificados, no incluye cuantizaciones GGUF y no ha superado las pruebas de conformidad que el propio autor define. Se distribuye unicamente en `safetensors` a precision completa (bfloat16, 56,87 GiB en 16 archivos), lo que exige hardware de alta gama (128 GB o mas de memoria unificada o GPU). La licencia declarada es Apache 2.0, heredada del modelo base.

Para evaluar el modelo en si, conviene consultar directamente el repositorio upstream `Qwen/Qwen3-Coder-30B-A3B-Instruct`; este fork no anade capacidades verificadas y su model card advierte de que "una tarjeta no hace un bake; el forward pass si".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_moe`, clase `Qwen3MoeForCausalLM`) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio (solo bfloat16 a precision completa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 56,87 GiB en 16 archivos; 66,6 GB de tamano de repo) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia `Qwen3MoeForCausalLM` (`model_type: qwen3_moe`), un transformer con capas de mezcla de expertos. El repositorio no documenta el numero de expertos, el numero de expertos activos por token ni la dimension de las capas, por lo que esos datos figuran como no disponibles. Tampoco se detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que la model card de este fork se centra en el estado del "bake" y no en el entrenamiento original.

La innovacion que el autor pretende introducir es la incrustacion de "circuitos" ejecutables (SHA-256, QWork/1 y Leanify/1) en los pesos, con la intencion de que el modelo emita llamadas `sha256(hex)` y `leanify(fragment)` dentro de la ranura nativa de tool calling de la familia (sintaxis `qwen_hermes`/`qwen35_xml`). Sin embargo, la propia model card indica que la fila `forward-reads-circuit` del gate esta en estado `fail`: "el checkpoint preparado no tiene mapa de pesos; una construccion que no produjo tensores no es un bake". Es decir, los circuitos no estan demostrados en los pesos de este commit. El commit de bake es `df47df07d010b1daab5f571041e2bc536d642e413e0d26531c650011d94b77b7` y el commit upstream es `b2cff646eb4bb1d68355c01b18ae02e7cf42d120`.

## Capacidades

- Generacion de texto y codigo, heredadas del modelo base Qwen3-Coder-30B-A3B-Instruct.
- Soporte de tool calling segun la sintaxis nativa de la familia (`qwen_hermes`/`qwen35_xml`), segun la model card.
- Razonamiento multi-paso y uso en agentes: no documentado de forma especifica en este repositorio.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub figura como no disponible).
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Circuitos SHA-256, QWork/1 y Leanify/1: declarados como objetivo del bake, pero no verificados (estado `fail` en el gate).

## Casos de uso

- Evaluacion del modelo base de codigo: el repositorio sirve para probar el checkpoint Qwen3-Coder-30B-A3B-Instruct en tareas de generacion de codigo con transformers o vLLM, aunque para ello es preferible usar el repositorio upstream.
- Investigacion sobre "bakes" y circuitos en pesos: util para estudiar la metodologia propuesta por el autor (incrustar circuitos en rutas residuales no ruteadas de un MoE) y su lista de trabajo abierta.
- Auditoria de reproducibilidad: los commits de bake y upstream documentados permiten verificar la procedencia de los pesos y comprobar que no se han modificado los tensores del modelo base (requisito `base-integrity` de la lista de trabajo).
- Integracion en pipelines de tool calling: si se confirma el soporte de la sintaxis `qwen_hermes`, podria usarse en entornos que requieran llamadas a funciones estructuradas, aunque sin garantias en este commit.
- Generacion de codigo asistida en entornos de alta memoria: con 56,87 GiB en bfloat16, solo es viable en nodos con 128 GB de memoria unificada (por ejemplo, Strix Halo) o GPU de gran capacidad.
- Referencia para pruebas de conformidad: las filas `conformance-sha256`, `conformance-leanify` y `conformance-node` definen vectores fijos que pueden servir como base para disenar tests de verificacion de circuitos en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni similares, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: 56,87 GiB de pesos en bfloat16; el total del repositorio es de 66,6 GB. La model card indica que no cabe en 24 GB ni en 36 GB, y que si cabe en 128 GB (Strix Halo).
- GPU recomendadas: no se especifican modelos concretos; por el tamano, se requiere una GPU con al menos 64-80 GB de VRAM o memoria unificada de 128 GB.
- Cabe en consumer GPU: no, segun la tabla de la model card (24 GB y 36 GB marcados como "no").
- Opciones de despliegue: transformers y vLLM con safetensors. No hay GGUF cuantizado en este repositorio. TensorFold (ROCm, MLX, MPS) figura como "coming", con loaders en PRs abiertos (#4, #5, #6) y sin tokens generados aun desde ningun checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3-Coder-30B-A3B-Instruct-Qwencoin | 30.532.122.624 (MoE) | no disponible | Apache 2.0 | safetensors bfloat16, gate sin superar | Fork de Qwen3-Coder-30B-A3B-Instruct con circuitos no verificados |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30.532.122.624 (MoE) | no disponible | Apache 2.0 | safetensors, modelo oficial | Modelo base upstream; recomendado para uso en produccion |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- El gate de validacion del propio autor tiene las filas `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` en estado `pending`, y `forward-reads-circuit` en `fail`. Solo la fila `card` esta en `pass`.
- Los circuitos SHA-256, QWork/1 y Leanify/1 no estan demostrados en los pesos de este commit; la model card retira explicitamente las afirmaciones anteriores sobre ellos.
- No hay cuantizaciones GGUF ni formatos ligeros; el despliegue exige precision completa y hardware de 128 GB.
- No hay plantilla de chat ("Chat template: none upstream"), lo que complica el uso conversacional directo.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre, lo que anade incertidumbre sobre su contenido.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un derivado del modelo base, hereda los del upstream.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los tensores anadidos, que no estan cubiertos por el gate.
- Para produccion se recomienda usar el modelo base oficial en lugar de este fork, dado el estado incompleto de las verificaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-Coder-30B-A3B-Instruct-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Radio del autor: https://fullstacc.fun
- Reproductor embebido: https://fullstacc.fun/embed
- Stream: https://fullstacc.fun/stream
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Commit upstream: `b2cff646eb4bb1d68355c01b18ae02e7cf42d120`
- Commit de bake: `df47df07d010b1daab5f571041e2bc536d642e413e0d26531c650011d94b77b7`

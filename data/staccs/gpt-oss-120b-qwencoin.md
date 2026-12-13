# staccs/gpt-oss-120b-Qwencoin

## Resumen

`staccs/gpt-oss-120b-Qwencoin` es un repositorio derivado de `openai/gpt-oss-120b`, el modelo de pesos abiertos de OpenAI. El autor, `staccs`, lo publica como un "open bake": una modificacion experimental que, segun la propia model card, pretende incorporar circuitos ejecutables (SHA-256, "QWork/1" y "Leanify/1") dentro de los pesos del modelo base. El repositorio se distribuye con licencia Apache 2.0 y en formato safetensors cuantizado en MXFP4.

El dato tecnico mas relevante es que el checkpoint publicado tiene 116.829.156.672 parametros (unos 116,8 mil millones) y un tamano de repositorio de 201,3 GB, con los pesos en 22 ficheros safetensors que suman 121,5 GiB. La model card reconoce explicitamente que el estado del "bake" es abierto y que la compuerta de validacion no esta superada: la fila `forward-reads-circuit` figura como `fail` y el resto de comprobaciones estan `pending`. Es decir, el autor no afirma que los circuitos esten efectivamente presentes y operativos en los pesos.

Por tanto, este repositorio debe tratarse como un experimento de investigacion en curso y no como un modelo listo para produccion. La familia arquitectonica es `GptOssForCausalLM` (`model_type: gpt_oss`), el mismo transformer MoE del modelo base de OpenAI, y el autor indica que no se ha modificado ningun tensor upstream: el "bake" solo anadiria tensores nuevos. La relevancia actual es la de un caso de estudio sobre como documentar (y no documentar) modificaciones de pesos en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia `GptOssForCausalLM`, `model_type: gpt_oss`), heredada de `openai/gpt-oss-120b` |
| Parametros totales | 116.829.156.672 (116,8 mil millones) |
| Parametros activos | no disponible (el modelo base es MoE; el numero exacto de parametros activos no figura en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (8-bit, segun tags); no hay GGUF en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mxfp4), 22 ficheros, 121,5 GiB de pesos / 121,8 GiB totales |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `openai/gpt-oss-120b`: un transformer con capas de mezcla de expertos (MoE) identificado en la familia `GptOssForCausalLM`. El autor no aporta detalles adicionales sobre el numero de capas, dimensiones ocultas, numero de expertos ni composicion del dataset de entrenamiento original; toda esa informacion corresponde a la model card de OpenAI, no incluida aqui. No se dispone de datos sobre tokens de entrenamiento, RLHF, DPO ni innovaciones tecnicas del modelo base en la informacion proporcionada.

Lo que si describe la model card es la propuesta de modificacion: anadir tensores ejecutables para tres componentes (SHA-256, QWork/1 y Leanify/1) en una "ruta residual/compartida no enrutada" que el forward estandar ejecute para cada token, manteniendo intactos todos los tensores upstream (nombres, dtype, forma y contenido). El autor advierte que cuantizar estos tensores de circuito en formatos de bajo bit rompe la exactitud bit a bit, por lo que propone mantenerlos sin cuantizar. Sin embargo, la compuerta de validacion indica que la construccion no ha producido tensores (`forward-reads-circuit: fail`) y que no existe manifiesto de circuitos (`qwencoin-circuits.json`) en el repositorio. El commit de "bake" es `240397a0...` y el commit upstream `b5c939de...`.

## Capacidades

- Generacion de texto conversacional: hereda las capacidades del modelo base `openai/gpt-oss-120b` (transformers, text-generation).
- Razonamiento y codigo: no disponible de forma especifica en la informacion proporcionada; dependen del modelo base.
- Tool calling / function calling: la model card menciona el "tool slot" nativo de la familia (`generic_openai_tools`, plantilla `openai_tools_jinja`), pero no confirma que el modelo emita correctamente las llamadas propuestas.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Multilingue: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Circuitos SHA-256 / Leanify: propuestos pero no validados; la compuerta `forward-reads-circuit` falla y no hay evidencias de conformidad (`SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json`, `NODE-CONFORMANCE.json` ausentes).

## Casos de uso

- Investigacion sobre modificacion de pesos en modelos abiertos: el repositorio sirve como ejemplo de como documentar (o no) un "bake" de circuitos en un transformer MoE, util para estudiar practicas de reproducibilidad y validacion.
- Auditoria de seguridad de checkpoints derivados: permite analizar como un tercero publica un derivado de `gpt-oss-120b` con afirmaciones no verificadas, y disenar procesos de revision antes de adoptar pesos de la comunidad.
- Estudio de cuantizacion MXFP4 en modelos de ~117 mil millones de parametros: el repositorio ofrece un caso real de distribucion en safetensors mxfp4 de 121,5 GiB, util para medir costes de almacenamiento y carga.
- Pruebas de carga con transformers y vLLM: el autor indica que el checkpoint funciona en transformers y vLLM (safetensors), lo que permite validar pipelines de despliegue con modelos de gran tamano.
- Docencia sobre limites de la model card como evidencia: el contraste entre las afirmaciones de la card y la tabla de compuerta es un material didactico sobre verificacion de artefactos.
- Base para experimentos de circuitos ejecutables: si se completara la construccion, seria un banco de pruebas para incrustar kernels deterministas (hash, verificacion) en pesos, aunque hoy no es funcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y la compuerta de validacion esta mayoritariamente en `pending` o `fail`.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint mxfp4 ocupa 121,5 GiB de pesos y 121,8 GiB totales; se necesita al menos esa cantidad de memoria, mas overhead de activaciones y KV cache.
- GPU recomendadas: no cabe en GPUs de 24 GB (RTX 4090) ni de 36 GB; la propia card indica "no" para 24 GB, 36 GB y 128 GB Strix Halo. Requiere configuraciones multi-GPU o nodos con memoria agregada superior a 128 GB.
- Cabe en consumer GPU: no, segun la tabla de la model card.
- Opciones de despliegue: transformers y vLLM (safetensors). No hay GGUF en el repositorio, por lo que llama.cpp y Ollama no son opciones directas. TensorFold (ROCm, MLX, MPS) esta "coming" con PRs abiertos y sin tokens generados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| `staccs/gpt-oss-120b-Qwencoin` | 116,8 B | no disponible | MXFP4 | Apache 2.0 | Experimental, compuerta no superada |
| `openai/gpt-oss-120b` | ~117 B (MoE) | no disponible en esta ficha | original | Apache 2.0 | Modelo base estable |
| Otros derivados de gpt-oss-120b | variable | no disponible | variable | segun autor | no disponible |

La comparacion con alternativas de la misma categoria (modelos MoE abiertos de ~100 B) no esta disponible en la informacion proporcionada. El unico contraste fiable es con el modelo base, del que este repositorio hereda arquitectura y pesos sin cambios declarados.

## Limitaciones y advertencias

- Estado de validacion incompleto: la compuerta `forward-reads-circuit` falla y las comprobaciones de identidad, SHA-256, Leanify y nodo estan pendientes; no hay evidencia de que los circuitos funcionen.
- Ausencia de manifiesto de circuitos: el repositorio incluye un fichero `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre, lo que impide verificar su contenido.
- Riesgo de alucinacion: heredado del modelo base; no hay evaluacion especifica en este derivado.
- Sesgos: no disponibles; dependen del modelo base y no se documentan en esta card.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no garantiza la integridad ni el funcionamiento de los tensores anadidos; el uso en produccion de un checkpoint no validado es desaconsejable.
- Requisitos de memoria muy elevados: 121,8 GiB impiden su uso en hardware de consumo.
- Afirmaciones retiradas: la card retira explicitamente afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos, lo que refuerza la necesidad de tratar el repositorio como experimental.
- Sin GGUF ni soporte en llama.cpp/Ollama: limita las opciones de despliegue ligero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/gpt-oss-120b-Qwencoin
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6

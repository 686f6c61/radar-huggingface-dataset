# staccs/Qwen4-35B-A3B-OBLITERATED-Qwencoin

## Resumen

`staccs/Qwen4-35B-A3B-OBLITERATED-Qwencoin` es un repositorio derivado del checkpoint `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`, una variante "abliterated" (sin rechazos) de un modelo de la familia Qwen4 MoE. El autor, `staccs`, lo publica como "open bake", es decir, una construccion experimental en la que se pretende insertar circuitos ejecutables (SHA-256, QWork/1 y Leanify/1) dentro de los pesos del modelo. La arquitectura declarada es `Qwen4MoeForConditionalGeneration` (`model_type: qwen4_moe`), con pipeline `image-text-to-text`, lo que indica un modelo multimodal con mezcla de expertos.

El dato mas relevante para un evaluador es que la propia model card reconoce que la construccion **no ha superado ninguna de las puertas de verificacion**: la fila `forward-reads-circuit` figura como `fail` y el resto como `pending`. El autor indica explicitamente que no hay conversion de este formato que haya pasado el gate, que no existe plantilla de chat upstream y que el modo del commit es `card revision (no weights changed)`. Se trata, por tanto, de un artefacto experimental sin validacion de inferencia documentada, no de un modelo listo para produccion.

El repo ocupa 209,6 GB y contiene safetensors en bfloat16 (104,2 GiB en 3 archivos) y cuantizaciones GGUF Q4_K_M (33,08 GiB) y Q8_0 (55,02 GiB). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Qwen4MoeForConditionalGeneration`, `model_type: qwen4_moe`) |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); bfloat16 (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 104,2 GiB en 3 archivos), GGUF (Q4_K_M 33,08 GiB; Q8_0 55,02 GiB) |
| Tamano del repositorio | 209,6 GB |
| Modelo base | `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED` |
| Pipeline | image-text-to-text |
| Plantilla de chat | no disponible (la card indica "none upstream") |

## Arquitectura y entrenamiento

La familia declarada es `Qwen4MoeForConditionalGeneration`, un modelo de mezcla de expertos con capacidad multimodal (`image-text-to-text`), derivado de un checkpoint "abliterated" de OBLITERATUS. El sufijo 35B-A3B sugiere 35.000 millones de parametros totales con 3.000 millones activos por token, pero el propio repositorio advierte que el recuento de parametros no esta verificado y que no debe inferirse tamano ni VRAM a partir de el.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO. La innovacion que el autor pretende introducir es la insercion de "circuitos" ejecutables (SHA-256, QWork/1, Leanify/1) en tensores del modelo, con la intencion de que el forward pass los ejecute y devuelva trazas a traves del canal de herramientas nativo (`qwen_hermes`/`qwen35_xml`). Sin embargo, la model card admite que la construccion no ha producido tensores validos (`forward-reads-circuit: fail`) y que no existe manifiesto `qwencoin-circuits.json` que cubra el archivo `model-qwencoin-circuits.safetensors` incluido en el repo. El autor retira explicitamente las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 presentes en los pesos.

## Capacidades

- Generacion de texto y razonamiento, segun la etiqueta `reasoning` de la model card.
- Capacidad multimodal de imagen a texto (`image-text-to-text`), heredada del pipeline declarado.
- Soporte de conversacion multi-turno (etiqueta `conversational`).
- Modelo "abliterated"/"uncensored": se ha eliminado o reducido el comportamiento de rechazo del checkpoint base.
- Soporte de tool calling: la card describe la sintaxis nativa `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>` para los formatos `qwen_hermes`/`qwen35_xml`, aunque el propio autor indica que el "tool-slot" esta pendiente de implementar.
- Ejecucion de circuitos SHA-256 y Leanify: **no verificado**; la puerta `forward-reads-circuit` figura como `fail`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de tecnicas de abliteration: el modelo sirve como caso de estudio para investigadores que analizan como afecta la eliminacion de rechazos a un MoE multimodal de 35B, comparando respuestas frente al checkpoint base de OBLITERATUS.
- Investigacion sobre insercion de circuitos en pesos: el repositorio documenta un intento de "bake" de circuitos SHA-256 y Leanify en un MoE, con una lista de trabajo abierta que puede servir de referencia metodologica para otros grupos.
- Pruebas de carga de la familia Qwen4 MoE en llama.cpp: el autor indica compatibilidad con builds HIP, Vulkan y Metal y con llama.cpp >= b12971 (PR #33626), por lo que puede usarse para validar el soporte nativo de `qwen4_moe` en esos runtimes.
- Experimentacion con cuantizacion GGUF de gran tamano: los archivos Q4_K_M (33,08 GiB) y Q8_0 (55,02 GiB) permiten estudiar el impacto de la cuantizacion en un MoE multimodal en equipos con 36 GB o 128 GB de memoria unificada.
- Analisis de seguridad y alineacion: al tratarse de un modelo sin rechazos, es util para estudiar riesgos de generacion de contenido no filtrado y disenar mitigaciones en pipelines de despliegue.
- Prototipado de agentes con tool calling: si se completa la integracion del canal de herramientas descrita en la work list, el modelo podria usarse en flujos de agente que invoquen funciones externas mediante la sintaxis `qwen_hermes`/`qwen35_xml`.
- Benchmarking de inferencia multimodal en Strix Halo: la tabla de requisitos del autor incluye una columna para 128 GB de memoria unificada, lo que sugiere su uso en pruebas de rendimiento sobre esa plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, y el autor senala que no se ha generado ningun token a partir de ningun checkpoint de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia (segun el autor): Q4_K_M ocupa 33,08 GiB y Q8_0 ocupa 55,02 GiB. Los safetensors en bfloat16 suman 104,2 GiB en 3 archivos.
- Compatibilidad declarada por el autor: Q4_K_M no cabe en 24 GB, si cabe en 36 GB y en 128 GB (Strix Halo). Q8_0 no cabe en 24 GB ni en 36 GB, y si cabe en 128 GB.
- GPU recomendadas: no disponible. El autor no especifica modelos concretos (A100, H100, RTX 4090, etc.); solo menciona builds HIP, Vulkan y Metal.
- Opciones de despliegue: llama.cpp (>= b12971, PR #33626, soporte nativo de qwen4) en builds HIP, Vulkan y Metal. TensorFold (ROCm, MLX, MPS) esta en desarrollo con PRs abiertos y, segun el autor, todavia no ha generado tokens desde ningun checkpoint.
- Latencia y throughput: no disponible.
- Nota: el propio repositorio advierte que el recuento de parametros no esta verificado y que no debe inferirse tamano de pesos ni VRAM a partir de el; las cifras anteriores son las que declara el autor en su tabla.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales declaradas.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `staccs/Qwen4-35B-A3B-OBLITERATED-Qwencoin` | 35B (3B activos, no verificado) | no disponible | Apache 2.0 | Experimental; gate de verificacion no superado |
| `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED` | 35B (3B activos, no verificado) | no disponible | no disponible | Checkpoint base del que deriva este repo |
| Qwen4 35B-A3B (familia original) | 35B (3B activos, no verificado) | no disponible | no disponible | Modelo upstream de la familia Qwen4 MoE |

No se han encontrado en la busqueda web modelos comparables adicionales con datos verificables.

## Limitaciones y advertencias

- **Construccion no verificada**: la puerta `forward-reads-circuit` figura como `fail` y el resto como `pending`. El autor indica que no hay conversion de esta familia que haya pasado el gate y que el commit es una revision de la card sin cambios en los pesos.
- **Sin plantilla de chat**: la card indica "none upstream", lo que complica el uso conversacional directo.
- **Sin benchmarks ni trazas de inferencia**: no se ha generado ningun token desde ningun checkpoint, segun el propio autor.
- **Afirmaciones retiradas**: el autor retira las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1 presentes en los pesos.
- **Modelo abliterated**: la eliminacion de rechazos implica un mayor riesgo de generar contenido inapropiado o danino; requiere filtros y politicas de uso en produccion.
- **Riesgo de alucinacion**: inherente a los modelos de lenguaje; no hay evaluacion publicada que lo cuantifique en este checkpoint.
- **Idiomas**: no disponibles; no se puede confirmar el soporte multilingue.
- **Licencia**: Apache 2.0, lo que permite uso comercial, pero el modelo base y los componentes derivados pueden tener condiciones adicionales no detalladas en la informacion disponible.
- **Tamano del repositorio**: 209,6 GB, lo que exige almacenamiento considerable y complica la distribucion.
- **Soporte de runtimes incompleto**: TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y no ha generado tokens; solo llama.cpp tiene soporte declarado.
- **Recuento de parametros no verificado**: el propio repositorio advierte que no debe inferirse tamano ni VRAM a partir del nombre del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-OBLITERATED-Qwencoin
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Radio del autor (enlace promocional en la model card): https://fullstacc.fun
- Reproductor embebido: https://fullstacc.fun/embed
- Stream: https://fullstacc.fun/stream
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- PR de llama.cpp con soporte nativo de qwen4: PR #33626 (referenciado en la model card, sin URL directa en la informacion disponible)
- Los resultados de busqueda web sobre "STACCS" corresponden a un juego de cartas homonimo y no guardan relacion con este modelo.

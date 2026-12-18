# staccs/Qwen3.5-0.8B-lecore-assimilated

## Resumen

staccs/Qwen3.5-0.8B-lecore-assimilated es un repositorio derivado de Qwen/Qwen3.5-0.8B, publicado por el usuario staccs el 16 de agosto de 2026 y actualizado el 17 de diciembre de 2026. Se presenta como un "open bake": un experimento de asimilacion de circuitos espectrales sobre los pesos del modelo base mediante la herramienta leCore (filtrado espectral basado en la distribucion de Marchenko-Pastur), con la intencion de incorporar componentes adicionales (SHA-256, QWork/1 y Leanify/1) sobre la arquitectura original. El modelo base es un Qwen3.5 de 0.8B parametros con arquitectura hibrida Gated DeltaNet + SwiGLU, orientado a generacion de texto y a tareas image-text-to-text.

La relevancia de esta ficha es fundamentalmente critica: la propia model card declara de forma explicita que el bake esta en estado abierto y que la mayoria de las comprobaciones de la "gate" fallan o estan pendientes. El repositorio no contiene pesos cuantizados (solo safetensors en bfloat16), no incluye plantilla de chat upstream y la construccion indica "none: no conversion of this family has passed the gate". Es decir, no hay evidencia publicada de que el circuito asimilado sea ejecutable en el forward pass del modelo.

A efectos practicos, el artefacto redistribuye los pesos del modelo base Qwen3.5-0.8B bajo licencia Apache-2.0, con 356 descargas y 0 likes en el momento de la consulta, y un tamano de repositorio de 8.1 GB que incluye ficheros auxiliares no cubiertos por manifiesto (como model-qwencoin-circuits.safetensors).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (atencion lineal) + SwiGLU; familia Qwen3_5ForConditionalGeneration (model_type: qwen3_5) |
| Parametros totales | 0.8B (segun el nombre del modelo base; recuento de parametros no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ninguno en este repositorio (solo bfloat16 full precision); la model card indica "Quant types: none in this repo" |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), 1.63 GiB en 1 fichero; el repo incluye tambien ficheros GGUF y un model-qwencoin-circuits.safetensors sin manifiesto asociado |

Otros datos del repositorio: tamano total 8.1 GB, pipeline text-generation, libreria transformers, tags adicionales image-text-to-text, lecore, unicron, marchenko-pastur, spectral-filtering, compression, open-bake. Modelo base: Qwen/Qwen3.5-0.8B. Commit upstream: 2fc06364715b967f1860aea9cf38778875588b17. Commit del bake: 831d5cd8aa2ac0ecd7e25d39760af4abde0b26e689929cc15c966fe9c2c44f38.

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen3.5, descrita en la model card como Gated DeltaNet + SwiGLU, con atencion lineal en capas adicionales. El modelo base Qwen3.5-0.8B no ha sido abliterado ("Abliterated: no (stock base)") y el repositorio se presenta como una derivacion de esos pesos sin cambios en los tensores originales, con la intencion declarada de anadir tensores nuevos para el circuito asimilado. Sin embargo, la propia gate indica que la construccion no ha producido tensores ejecutables: la fila forward-reads-circuit falla con la evidencia "staged checkpoint has no weight map; a construction that produced no tensors is not a bake".

El proceso de asimilacion se realizo con la herramienta leCore (MIT, de AnOversizedMooseWithSocks) en una RTX 3060 de 12 GB el 2026-08-16, con el comando assimilate.sh --eval y ajustes por defecto. La tecnica se basa en filtrado espectral con la distribucion de Marchenko-Pastur, orientada a compresion de pesos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO: el modelo base es un checkpoint upstream y este repositorio no documenta un entrenamiento adicional verificable. La model card retira explicitamente las afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 presentes en los pesos.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3.5-0.8B.
- Capacidad image-text-to-text declarada en los tags y en el pipeline del modelo base (Qwen3_5ForConditionalGeneration).
- Soporte de tool calling en el formato nativo de la familia (qwen_hermes / qwen35_xml), segun la seccion tool-slot de la model card; no obstante, la propia gate marca este punto como bloqueante y no resuelto.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; no hay evidencia de soporte de otros idiomas.
- Capacidades de agente y razonamiento multi-paso: no verificadas en este commit; la model card indica que el bake no ha superado la gate.
- Capacidades especiales de circuito (SHA-256, QWork/1, Leanify/1): declaradas como pendientes, sin tensores ejecutables probados.

## Casos de uso

- Evaluacion de tecnicas de compresion espectral: el repositorio sirve como banco de pruebas para investigar el filtrado de Marchenko-Pastur sobre pesos de un transformer pequeno, comparando la fidelidad del modelo derivado frente al checkpoint base Qwen3.5-0.8B.
- Prototipado de asimilacion de circuitos en modelos compactos: util para desarrolladores que quieran estudiar como se anaden tensores auxiliares a un modelo de 0.8B y disenar sus propias pruebas de conformidad (los ficheros SHA256-CONFORMANCE.json, LEANIFY-CONFORMANCE.json y NODE-CONFORMANCE.json son el mecanismo previsto).
- Generacion de texto en ingles en entornos con recursos limitados: al ser un modelo de 0.8B en bfloat16 (1.63 GiB de pesos, 1.72 GiB totales), cabe en GPUs consumer de 12 GB o incluso menos, lo que permite experimentar con inferencia local via transformers o vLLM.
- Base para fine-tuning ligero: al conservar la licencia Apache-2.0 y los tensores del modelo base, puede usarse como punto de partida para ajustes especificos en ingles, siempre que se verifique primero la integridad de los pesos frente al checkpoint upstream.
- Investigacion sobre reproducibilidad de checkpoints: el repositorio documenta commits, hashes y una gate de conformidad, lo que lo convierte en un caso de estudio sobre trazabilidad de artefactos en Hugging Face.
- Docencia y formacion en tecnicas de atencion lineal: la arquitectura Gated DeltaNet + SwiGLU del modelo base permite ilustrar mecanismos de atencion lineal en un modelo de escala reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, y la gate de conformidad del bake no presenta resultados numericos mas alla de estados pass/fail/pending.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1.72 GiB totales segun la propia model card (1.63 GiB de pesos), lo que deja margen amplio para cache KV y overhead en GPUs de 8 GB o superiores.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; la model card confirma compatibilidad con 24 GB, 36 GB y 128 GB Strix Halo. El bake se genero en una RTX 3060 de 12 GB.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria unificada.
- Opciones de despliegue: transformers y vLLM con safetensors (segun la model card, "Runs on now: transformers / vLLM (safetensors)"). No hay GGUF cuantizado en este repositorio, aunque el repo incluye ficheros GGUF en el tag; la model card indica explicitamente "No quantized GGUF in this repo". TensorFold para ROCm, MLX y MPS esta en PRs abiertos y sin tokens generados desde ningun checkpoint.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones de tokens por segundo ni de latencia en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3.5-0.8B-lecore-assimilated | 0.8B | No disponible | Apache-2.0 | Bake abierto, gate mayoritariamente fail/pending | Derivado experimental con circuito espectral no verificado |
| Qwen/Qwen3.5-0.8B | 0.8B | No disponible | Apache-2.0 | Checkpoint upstream estable | Modelo base del que deriva el anterior; sin circuito asimilado |
| Qwen3-0.6B (familia Qwen3) | 0.6B | No disponible | Apache-2.0 | Disponible | Alternativa de tamano similar de la generacion anterior, sin atencion lineal híbrida confirmada |

La comparativa se limita al modelo base y a alternativas de la misma familia porque la informacion proporcionada no incluye datos de rendimiento ni de contexto de otros modelos. No se dispone de comparaciones con Llama 3.2 1B, Gemma 3 1B u otros modelos de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Estado del bake: la gate declara fail en stock-loader (el config declara Qwen3_5ForConditionalGeneration pero la receta nombra Qwen3_5ForCausalLM), fail en forward-reads-circuit (no hay weight map en el checkpoint staged) y pending en base-identity, sha256-trace, leanify-trace y node-invariant. Solo la fila card pasa.
- Sin evidencia de que el circuito asimilado sea ejecutable: la model card afirma que "a construction that produced no tensors is not a bake" y que el forward pass no lee ningun circuito.
- Ficheros sin manifiesto: el repositorio incluye model-qwencoin-circuits.safetensors que ningun manifiesto cubre, lo que impide verificar su contenido.
- Sin plantilla de chat upstream: la model card indica "Chat template: none upstream", lo que complica el uso conversacional directo.
- Solo ingles declarado; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de 0.8B, cabe esperar tasas de alucinacion superiores a modelos mayores, pero no hay mediciones.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor del kit leCore es MIT y la model card aclara que la subida la hicieron "the openzoo crew", no el autor de leCore; conviene revisar atribuciones antes de uso en produccion.
- Advertencia de produccion: no debe desplegarse en entornos productivos sin antes superar la gate completa y verificar la integridad byte a byte frente al checkpoint upstream.
- La model card incluye enlaces promocionales a una radio online (fullstacc.fun) ajenos al contenido tecnico del modelo; no deben interpretarse como parte de la documentacion del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-lecore-assimilated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio leCore: https://github.com/AnOversizedMooseWithSocks/leCore
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Enlaces promocionales presentes en la model card (no tecnicos): https://fullstacc.fun, https://fullstacc.fun/embed, https://fullstacc.fun/stream
- Resultados de busqueda web no relacionados con el modelo: los resultados sobre STACCS (juego de cartas) en BoardGameGeek, STICCY y Amazon no guardan relacion con este repositorio y se descartan.

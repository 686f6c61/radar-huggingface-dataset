# staccs/MiniCPM5-15B-A2.5B-Qwencoin

## Resumen

MiniCPM5-15B-A2.5B-Qwencoin es una variante empaquetada del modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo Mixture of Experts (MoE) desarrollado por OpenBMB. Esta version concreta, publicada por el usuario staccs, mantiene intactos los pesos del modelo base en bfloat16 y anade dos shards adicionales: uno de circuitos de consenso Qwencoin (SHA-256 y QWork/1) y otro de firmware Leanify/1 en Lean 4. El modelo resuelve generacion de texto con contexto largo y soporte de tool calling, orientado a despliegue en dispositivos edge.

La arquitectura declarada es MiniCPM5MoEForCausalLM, con 15.002.556.640 parametros totales segun safetensors y un hidden_size de 2048 sobre 28 capas. El modelo base es de tipo MoE, lo que implica que solo una fraccion de parametros se activa por token, aunque el numero exacto de parametros activos no esta disponible en la informacion proporcionada. El vocabulario es de 130.560 tokens.

La relevancia de esta ficha radica en que el paquete anade capas de verificacion criptografica y de razonamiento formal (Lean 4) sobre un modelo de lenguaje, ademas de un template de chat con 61 herramientas integradas. No obstante, el repositorio se encuentra en estado "full-precision only", sin cuantizaciones GGUF, y los loaders alternativos (ROCm, MLX, MPS) estan en pull requests abiertos sin checkpoint validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (transformer MoE, model_type minicpm5_moe) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona long-context y KV a 8.192 tokens como referencia de calculo, no como limite) |
| Tipos de cuantizacion | ninguno en este repositorio (solo bfloat16); no hay GGUF |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16, 27,95 GiB en 6 shards) + shards de circuitos |
| Hidden size | 2048 |
| Capas | 28 |
| Vocabulario | 130.560 |
| Tensores base | 13.269 en 6 shards (30,01 GB, 0 bits modificados) |
| Shard Qwencoin | 505,08 MiB, 252 tensores (sha256, qwork.v1, qwencoin.aichat_fyi) |
| Shard Leanify | 2.394,03 MiB, 242 tensores (leanify.chip, leanify.fw) |
| Tensores totales unificados | 13.763 |
| Tamano del repo | 33,0 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 28 capas, hidden_size de 2048 y un vocabulario de 130.560 tokens. Los pesos base se distribuyen en 13.269 tensores sobre 6 shards en bfloat16, y esta variante los conserva bit a bit sin modificar (0 bits alterados), preservando el comportamiento del modelo original de OpenBMB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de este paquete reside en el empaquetado, no en el entrenamiento. Se anaden dos shards: uno de circuitos de consenso Qwencoin (164 tensores SHA-256 en F32/I32, 72 tensores QWork/1 en I16 y 16 tensores aichat.fyi) y otro de firmware Leanify/1 con 240 tensores de chip en BF16 y 2 de firmware, que implementa un canal de reclamacion en Lean 4 con verificacion formal. El layout de indices duales (model.safetensors.index.json mas indices de circuitos) permite que vLLM, SGLang y Transformers carguen el modelo base sin errores de claves inesperadas. El chat template integra 61 herramientas y usa la sintaxis `<tool_call>{"name":...,"arguments":...}</tool_call>`.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento de multiples pasos y soporte de tool calling con 61 herramientas integradas en el template de chat.
- Contexto largo (el modelo base esta etiquetado como long-context).
- Integracion con agentes mediante tool calling y modo de grounding a mitad de razonamiento.
- Verificacion criptografica de pesos mediante circuitos SHA-256 (53 vectores probados, 0 discrepancias).
- Canal de reclamacion formal en Lean 4 (Leanify/1) para matematicas, logica y reglas.
- Despliegue orientado a edge y on-device (etiquetas edge-ai y on-device).
- Capacidades de vision y audio no disponibles en la informacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y chino con soporte de tool calling, lo que permite consultar sistemas externos (pedidos, stock) desde el propio flujo de chat.
- Generacion de codigo y automatizacion de agentes: las 61 herramientas integradas y la sintaxis de tool call permiten encadenar llamadas a funciones en pipelines de CI/CD o asistentes de desarrollo.
- Verificacion de integridad en produccion: los circuitos SHA-256 permiten comprobar que los pesos no han sido alterados, util en entornos regulados donde se requiere trazabilidad del modelo.
- Razonamiento formal asistido: el shard Leanify/1 habilita un canal de reclamacion en Lean 4 para validar pasos matematicos o logicos, adecuado en entornos de investigacion y docencia.
- Despliegue en dispositivos edge: el modelo cabe en un presupuesto de 36 GB (28,16 GiB con KV a 8.192 tokens), lo que permite ejecutarlo en hardware de gama alta de escritorio o en placas como Strix Halo con 128 GB.
- Procesamiento de documentos largos: la ventana de contexto larga del modelo base permite resumir o extraer informacion de documentos extensos en ingles y chino.
- Asistentes multilingues para mercados angloparlantes y sinofonos: cobertura nativa de en y zh sin necesidad de traduccion intermedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta resultados de cualificacion interna de los circuitos: veredicto PASS, 53 vectores SHA-256 probados con 0 discrepancias, y coincidencia de ida y vuelta en QWork/1 (qwork_roundtrip_match=True).

## Requisitos de hardware

- VRAM para inferencia en bfloat16: 27,95 GiB de pesos mas 0,22 GiB de KV a 8.192 tokens, total 28,16 GiB (sin contar el estado de atencion lineal).
- No cabe en GPU de 24 GB (RTX 4090, A10, L4) con esta precision.
- Cabe en GPU de 36 GB o superiores (A100 40 GB, A6000 48 GB, H100 80 GB).
- Verificado para Strix Halo con 128 GB (pool HIP medido de 107,87 GiB).
- No hay cuantizaciones GGUF en el repositorio, por lo que no es posible desplegar en configuraciones de menor VRAM sin cuantizar externamente.
- Opciones de despliegue: transformers, vLLM y SGLang con safetensors. Loaders para ROCm, MLX y MPS en pull requests abiertos, sin checkpoint validado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Qwencoin | 15,0 B (MoE) | no disponible | apache-2.0 | solo bfloat16 | safetensors, vLLM, SGLang |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15,0 B (MoE) | no disponible | apache-2.0 | no disponible | safetensors |
| Alternativas de ~15 B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada. El unico comparable directo documentado es el modelo base upstream, del que esta variante hereda todos los pesos sin modificacion.

## Limitaciones y advertencias

- Estado "full-precision only": no hay cuantizaciones GGUF ni de menor precision, lo que limita el despliegue a hardware con al menos 36 GB de VRAM.
- Los loaders para ROCm, MLX y MPS estan en pull requests abiertos y, segun la propia model card, no se ha generado ningun token desde ningun checkpoint con ellos.
- El modo de circuitos esta en "pending bake": no existe manifiesto qwencoin-circuits.json en el repositorio, y el shard de circuitos no esta cubierto por ningun manifiesto.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado de forma especifica en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- La licencia apache-2.0 permite uso comercial, pero se debe preservar la licencia upstream del modelo base.
- El paquete anade shards de firmware (Leanify/1) y circuitos criptograficos que no forman parte del modelo de lenguaje estandar; su comportamiento en produccion no esta validado mas alla de las pruebas internas de cualificacion.
- El template de chat esta modificado respecto al stock (61 herramientas integradas), lo que puede afectar a la reproducibilidad de resultados frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/MiniCPM5-15B-A2.5B-Qwencoin
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull request TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6

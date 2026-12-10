# staccs/Qwen3.6-35B-A3B-Qwencoin

## Resumen

Qwen3.6-35B-A3B-Qwencoin es un derivado del modelo base Qwen/Qwen3.6-35B-A3B publicado por el usuario staccs en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text construido sobre la arquitectura Qwen3_5MoeForConditionalGeneration (model_type qwen3_5_moe), un transformer con mezcla de expertos (MoE) de 35.951.822.704 parametros totales segun los pesos en safetensors. El repositorio ocupa 77,5 GB y distribuye los pesos en precision completa bfloat16 (66,97 GiB en 26 shards).

La particularidad del modelo es la incorporacion de un shard adicional de "circuitos de consenso Qwencoin" (model-qwencoin-circuits.safetensors, 505,08 MiB, 252 tensores) que se empaqueta junto a los pesos del modelo base sin modificarlos: el autor afirma que los 1045 tensores del modelo base permanecen intactos (0 bits modificados). Este shard contiene tensores sha256 (F32/I32), qwork.v1 (I16) y qwencoin.aichat_fyi (U64/I32/U8), orientados segun la model card a verificacion criptografica y a un marco de razonamiento de agentes denominado Leanify/1.

El modelo es relevante para quienes investigan tecnicas de empaquetado de pesos, verificacion bit-exacta y extensiones de modelos MoE con shards auxiliares cargables de forma segura. No es un fine-tune convencional ni un modelo cuantizado: es una distribucion en precision completa con un diseno de indices duales pensado para que vLLM, SGLang y Transformers carguen el modelo base sin errores de claves inesperadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5MoeForConditionalGeneration (model_type: qwen3_5_moe), transformer MoE |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio (solo bfloat16 en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16), 26 shards, 66,97 GiB; shard adicional de circuitos en safetensors |
| Tamano del repositorio | 77,5 GB |
| Tensores totales | 1297 (1045 del modelo base + 252 de circuitos) |
| Precision de pesos base | bfloat16 (upstream default) |
| Indice de carga | dual-index-strict-safe (model.safetensors.index.json + qwencoin-circuits.safetensors.index.json + model.merged.safetensors.index.json) |
| Modelo base | Qwen/Qwen3.6-35B-A3B (commit 345d467b117d1fd5eda9b879a5988de9ae5f47a7) |
| Abliterated | no (base stock) |
| Estado de circuitos | pending bake (sin manifiesto qwencoin-circuits.json) |
| SHA-256 del shard de circuitos | 140d1f59087adc50e43c045aadcbe0b4801367c35b53dca33028fe2c03d2a4da |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE) de aproximadamente 36.000 millones de parametros totales. La model card no detalla el numero de parametros activos por token, el numero de capas ni el hidden_size (esos campos aparecen como "n/a" en la tabla de arquitectura del autor). Tampoco se especifican los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO: esa informacion corresponde al modelo base Qwen y no se reproduce en este repositorio.

La innovacion tecnica de esta distribucion no esta en el entrenamiento sino en el empaquetado. El autor anade un shard de 252 tensores (505,08 MiB) con circuitos de consenso Qwencoin y un diseno de indices duales que mantiene los pesos base bit-identicos. El proposito declarado es preservar la verificacion bit-exacta de los pesos SHA-256 y las matrices QWork/1 INT16, ya que cuantizar esos tensores a formatos de baja precision romperia el consenso. La model card menciona tambien un motor denominado TensorFold con soporte para ROCm, MLX y MPS, cuyos loaders estarian en pull requests abiertos y sin checkpoint que haya generado tokens todavia, segun el propio autor. Adicionalmente se describe un marco Leanify/1 de validacion de razonamiento de agentes en cuatro capas, basado en ledgers SHA-256 y comprobaciones de consistencia con limites de recursos.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.6-35B-A3B.
- Procesamiento image-text-to-text: el pipeline declarado es image-text-to-text, por lo que admite entradas de imagen y texto.
- Razonamiento y codigo: capacidades propias del modelo base, no documentadas de forma especifica en este repositorio.
- Tool calling: la plantilla de chat incorpora 50 herramientas Qwencoin y aichat.fyi, con sintaxis tool_call con function y parameter, y grounding activo a mitad de razonamiento.
- Soporte de agentes y razonamiento multi-paso: la model card describe el marco Leanify/1 con validacion de construccion de razonamiento, eleccion de premisas y axiomas, encuadre de problemas y puertas de accion.
- Verificacion criptografica: tensores sha256 y qwork.v1 integrados en el shard de circuitos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en empaquetado de pesos: el diseno de indices duales permite estudiar como anadir shards auxiliares a un modelo MoE sin romper la carga en vLLM, SGLang o Transformers, manteniendo los tensores base bit-identicos.
- Verificacion de integridad de modelos: los tensores sha256 del shard de circuitos permiten construir pipelines que comprueben la integridad bit-exacta de pesos en entornos de despliegue regulados.
- Experimentacion con razonamiento de agentes verificable: el marco Leanify/1 descrito en la model card sirve para prototipar flujos donde las afirmaciones del modelo se contrastan contra un ledger SHA-256 residente antes de aceptarse.
- Asistentes multimodales con tool calling: la plantilla de chat con 50 herramientas integradas permite construir asistentes que combinan entrada de imagen y texto con llamadas a funciones en un unico flujo conversacional.
- Analisis de consenso y juegos con pagos racionales: los tensores qwork.v1 y las primitivas nash_step descritas permiten experimentar con calculo de equilibrios en juegos finitos con informacion oculta.
- Base para fine-tuning posterior: al ser un modelo stock en precision completa con licencia Apache 2.0, puede servir como punto de partida para ajustes supervisados o DPO en dominios especificos.
- Docencia e investigacion sobre arquitecturas MoE: el repositorio documenta el recuento exacto de tensores y shards, lo que facilita su uso en materiales didacticos sobre arquitecturas de mezcla de expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos en bfloat16 de 66,97 GiB; con KV en fp16 a 8192 tokens el total asciende a 67,12 GiB (el estado de atencion lineal no se cuenta).
- GPU de 24 GB: no cabe en ningun formato de este repositorio.
- GPU de 36 GB: no cabe en ningun formato de este repositorio.
- Strix Halo de 128 GB: el autor indica que cabe usando su pool HIP medido de 107,87 GiB.
- GPU de datacenter recomendadas: no especificadas en la informacion; por tamano, se requiere una GPU con al menos 68 GiB de memoria, lo que apunta a A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Opciones de despliegue: transformers y vLLM con safetensors; tambien se menciona SGLang en la descripcion del layout de indices. No hay GGUF ni cuantizaciones en el repositorio, por lo que llama.cpp y Ollama no son viables sin conversion previa.
- TensorFold (ROCm, MLX, MPS): anunciado como proximo, con loaders en pull requests abiertos y sin checkpoint que haya generado tokens segun el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen3.6-35B-A3B-Qwencoin | 35.951.822.704 | no disponible | apache-2.0 | safetensors bf16 + shard de circuitos | 145 descargas, 0 likes |
| Qwen/Qwen3.6-35B-A3B | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | modelo base upstream |
| Alternativas de ~35B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada en la informacion proporcionada es con el modelo base Qwen/Qwen3.6-35B-A3B, del que este repositorio hereda todos los pesos sin modificacion y al que anade el shard de circuitos. No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos de la misma categoria en la informacion consultada.

## Limitaciones y advertencias

- Los circuitos estan en estado "pending bake": no existe manifiesto qwencoin-circuits.json en el repositorio y el shard incluido no esta cubierto por ningun manifiesto.
- El soporte de TensorFold para ROCm, MLX y MPS no esta disponible: los loaders estan en pull requests abiertos y, segun el autor, ningun checkpoint ha generado tokens todavia.
- No hay cuantizaciones GGUF ni de baja precision en el repositorio, lo que limita el despliegue a hardware con al menos 68 GiB de memoria.
- El modelo no ha sido abliterated: es el base stock, por lo que conserva los sesgos y el comportamiento del Qwen3.6-35B-A3B original.
- No se documentan idiomas soportados, longitud de contexto ni parametros activos, lo que dificulta la planificacion de despliegues en produccion.
- El repositorio tiene 145 descargas y 0 likes, con fecha de creacion en diciembre de 2026, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.
- El marco Leanify/1 y el consenso Qwencoin son propuestas del autor sin evidencia publica de rendimiento ni de validacion independiente en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el shard de circuitos y las herramientas integradas en la plantilla de chat pueden incorporar dependencias adicionales no cubiertas por esa licencia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo general de los modelos generativos de este tamano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.6-35B-A3B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull request #4 de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request #5 de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request #6 de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/6
- Especificaciones Leanify: https://github.com/staccDOTsol/qwencoin/tree/main/leanify/spec
- Trazas de ejemplo Leanify: https://huggingface.co/datasets/staccs/leanify-1-samples
- Kernel y recibos Leanify: https://huggingface.co/staccs/Leanify-1-Kernel
